"""性能基准运行脚本（数据驱动版）。

功能:
1) 运行多轮基准并输出统计（avg/min/max/p95）
2) 依据阈值自动判定 PASS/FAIL
3) 持久化 JSON 基线到 benchmarks/ 目录
4) 支持和历史基线做回归对比
"""

from __future__ import annotations

import argparse
import json
import platform
import statistics
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

sys.path.insert(0, str(Path(__file__).parent))

from config import Config
from kalman_tracker import DetectionObservation, MultiObjectKalmanTracker

DEFAULT_TARGETS = {
    "init_ms_max": 10.0,
    "single_ms_max": 2.0,
    "multi_10_ms_max": 5.0,
    "switch_ms_max": 1.0,
    "stability_min": 95.0,
    "id_changes_max": 3,
    "fps_overhead_pct_max": 15.0,
}


def _percentile(values: List[float], p: float) -> float:
    if not values:
        return 0.0
    if len(values) == 1:
        return values[0]
    values_sorted = sorted(values)
    rank = (len(values_sorted) - 1) * p
    lower = int(rank)
    upper = min(lower + 1, len(values_sorted) - 1)
    fraction = rank - lower
    return values_sorted[lower] * (1 - fraction) + values_sorted[upper] * fraction


def _stats(values: List[float]) -> Dict[str, float]:
    return {
        "avg": statistics.fmean(values),
        "min": min(values),
        "max": max(values),
        "p95": _percentile(values, 0.95),
    }


def benchmark_tracker_initialization() -> float:
    start = time.perf_counter()
    _ = MultiObjectKalmanTracker(
        process_noise=Config.KALMAN_PROCESS_NOISE,
        measurement_noise=Config.KALMAN_MEASUREMENT_NOISE,
        max_misses=Config.KALMAN_MAX_MISSES,
        iou_threshold=Config.KALMAN_IOU_THRESHOLD,
        distance_threshold=Config.KALMAN_DISTANCE_THRESHOLD,
    )
    return (time.perf_counter() - start) * 1000


def benchmark_single_target_update() -> float:
    tracker = MultiObjectKalmanTracker()
    observations = [
        DetectionObservation(
            class_name="cup",
            center=(320.0, 240.0),
            bbox=(300.0, 220.0, 340.0, 260.0),
            confidence=0.9,
        )
    ]
    start = time.perf_counter()
    _ = tracker.update(observations)
    return (time.perf_counter() - start) * 1000


def benchmark_multi_target_update(num_targets: int) -> Tuple[float, int]:
    tracker = MultiObjectKalmanTracker(max_tracks=64)
    observations = [
        DetectionObservation(
            class_name="cup" if i % 3 == 0 else ("bottle" if i % 3 == 1 else "glass"),
            center=(100.0 + i * 40, 240.0),
            bbox=(80.0 + i * 40, 220.0, 120.0 + i * 40, 260.0),
            confidence=0.85,
        )
        for i in range(num_targets)
    ]
    start = time.perf_counter()
    tracked = tracker.update(observations)
    return (time.perf_counter() - start) * 1000, len(tracked)


def benchmark_scenario_switching() -> float:
    start = time.perf_counter()
    for key, value in Config.ScenarioProfiles.WAREHOUSE.items():
        setattr(Config, key, value)
    return (time.perf_counter() - start) * 1000


def benchmark_tracking_stability(frames: int = 30) -> Tuple[float, int]:
    tracker = MultiObjectKalmanTracker()
    ids_seen: List[int] = []
    for frame_idx in range(frames):
        observations = [
            DetectionObservation(
                class_name="cup",
                center=(320.0 + frame_idx * 10, 240.0),
                bbox=(300.0 + frame_idx * 10, 220.0, 340.0 + frame_idx * 10, 260.0),
                confidence=0.95,
            )
        ]
        tracked = tracker.update(observations)
        if tracked:
            ids_seen.append(tracked[0].track_id)

    id_changes = sum(1 for i in range(1, len(ids_seen)) if ids_seen[i] != ids_seen[i - 1])
    stability = (1 - id_changes / max(1, len(ids_seen) - 1)) * 100
    return stability, id_changes


def _regression_report(current: Dict, baseline: Dict) -> List[str]:
    lines: List[str] = []
    pairs = [
        ("init", "avg", "↓越小越好"),
        ("single", "avg", "↓越小越好"),
        ("switch", "avg", "↓越小越好"),
    ]

    for metric_name, field, hint in pairs:
        cur = current["metrics"][metric_name][field]
        old = baseline["metrics"][metric_name][field]
        delta_pct = ((cur - old) / old * 100) if old else 0.0
        lines.append(
            f"  - {metric_name}.{field}: 当前={cur:.4f}ms, 基线={old:.4f}ms, Δ={delta_pct:+.1f}% ({hint})"
        )

    cur_multi = current["metrics"]["multi"]
    old_multi = baseline["metrics"]["multi"]
    common_targets = sorted(set(cur_multi.keys()) & set(old_multi.keys()), key=int)
    for t in common_targets:
        cur = cur_multi[t]["avg"]
        old = old_multi[t]["avg"]
        delta_pct = ((cur - old) / old * 100) if old else 0.0
        lines.append(
            f"  - multi[{t}].avg: 当前={cur:.4f}ms, 基线={old:.4f}ms, Δ={delta_pct:+.1f}% (↓越小越好)"
        )

    return lines


def run_benchmark(
    init_iters: int,
    single_iters: int,
    multi_iters: int,
    multi_targets: List[int],
    switch_iters: int,
    stability_frames: int,
) -> Dict:
    init_times = [benchmark_tracker_initialization() for _ in range(init_iters)]
    single_times = [benchmark_single_target_update() for _ in range(single_iters)]
    switch_times = [benchmark_scenario_switching() for _ in range(switch_iters)]

    multi_stats: Dict[str, Dict[str, float]] = {}
    for n in multi_targets:
        times = []
        last_count = 0
        for _ in range(multi_iters):
            elapsed, count = benchmark_multi_target_update(n)
            last_count = count
            times.append(elapsed)
        current = _stats(times)
        current["tracked_count"] = float(last_count)
        multi_stats[str(n)] = current

    stability, id_changes = benchmark_tracking_stability(stability_frames)
    frame_time_ms = 1000 / 60.0
    multi_10_avg = multi_stats.get("10", multi_stats[str(multi_targets[0])])["avg"]

    return {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "env": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "processor": platform.processor() or "unknown",
        },
        "metrics": {
            "init": _stats(init_times),
            "single": _stats(single_times),
            "multi": multi_stats,
            "switch": _stats(switch_times),
            "stability": {
                "stability_pct": stability,
                "id_changes": id_changes,
                "frames": stability_frames,
            },
            "fps_budget": {
                "frame_time_60fps_ms": frame_time_ms,
                "kalman_overhead_single_pct": _stats(single_times)["avg"] / frame_time_ms * 100,
                "kalman_overhead_multi10_pct": multi_10_avg / frame_time_ms * 100,
                "remaining_budget_ms": frame_time_ms - multi_10_avg,
            },
        },
        "targets": DEFAULT_TARGETS,
    }


def evaluate(result: Dict) -> Tuple[bool, Dict[str, bool]]:
    checks = {
        "init": result["metrics"]["init"]["avg"] < DEFAULT_TARGETS["init_ms_max"],
        "single": result["metrics"]["single"]["avg"] < DEFAULT_TARGETS["single_ms_max"],
        "multi10": result["metrics"]["multi"].get("10", {"avg": 999.0})["avg"] < DEFAULT_TARGETS["multi_10_ms_max"],
        "switch": result["metrics"]["switch"]["avg"] < DEFAULT_TARGETS["switch_ms_max"],
        "stability": result["metrics"]["stability"]["stability_pct"] > DEFAULT_TARGETS["stability_min"],
        "id_changes": result["metrics"]["stability"]["id_changes"] < DEFAULT_TARGETS["id_changes_max"],
        "fps_overhead": result["metrics"]["fps_budget"]["kalman_overhead_multi10_pct"] < DEFAULT_TARGETS["fps_overhead_pct_max"],
    }
    return all(checks.values()), checks


def save_result(result: Dict, save_dir: Path) -> Tuple[Path, Path]:
    save_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_path = save_dir / f"benchmark_{ts}.json"
    latest_path = save_dir / "latest.json"
    run_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    latest_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return run_path, latest_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="YOLOv8 + Kalman 性能基准工具")
    parser.add_argument("--init-iters", type=int, default=20)
    parser.add_argument("--single-iters", type=int, default=60)
    parser.add_argument("--multi-iters", type=int, default=40)
    parser.add_argument("--switch-iters", type=int, default=40)
    parser.add_argument("--stability-frames", type=int, default=30)
    parser.add_argument("--multi-targets", type=str, default="1,5,10,20,32")
    parser.add_argument("--save-dir", type=str, default="benchmarks")
    parser.add_argument("--compare", type=str, default="", help="与指定基线JSON对比")
    parser.add_argument(
        "--regression-threshold-pct",
        type=float,
        default=20.0,
        help="回归红线阈值，默认20表示当前值较基线上升超过20%即视为回归",
    )
    parser.add_argument(
        "--regression-key",
        type=str,
        default="multi[10].avg",
        help="回归红线检测指标，支持: init.avg, single.avg, switch.avg, multi[10].avg",
    )
    parser.add_argument(
        "--fail-on-regression",
        action="store_true",
        help="启用回归红线检查：超过阈值时进程返回非0",
    )
    parser.add_argument(
        "--fail-on-threshold",
        action="store_true",
        help="启用阈值门禁：若关键指标有FAIL则进程返回非0",
    )
    parser.add_argument("--no-save", action="store_true")
    return parser.parse_args()


def _resolve_metric_value(payload: Dict, metric_key: str) -> float:
    if metric_key == "init.avg":
        return float(payload["metrics"]["init"]["avg"])
    if metric_key == "single.avg":
        return float(payload["metrics"]["single"]["avg"])
    if metric_key == "switch.avg":
        return float(payload["metrics"]["switch"]["avg"])
    if metric_key.startswith("multi[") and metric_key.endswith("].avg"):
        target = metric_key[len("multi[") : metric_key.index("]")]
        return float(payload["metrics"]["multi"][target]["avg"])
    raise ValueError(f"不支持的回归指标: {metric_key}")


def _evaluate_regression(
    current: Dict, baseline: Dict, metric_key: str, threshold_pct: float
) -> Tuple[bool, str]:
    cur = _resolve_metric_value(current, metric_key)
    old = _resolve_metric_value(baseline, metric_key)
    if old == 0:
        return True, f"{metric_key}: baseline=0，跳过回归百分比判定"

    delta_pct = ((cur - old) / old) * 100
    ok = delta_pct <= threshold_pct
    msg = (
        f"{metric_key}: 当前={cur:.4f}, 基线={old:.4f}, Δ={delta_pct:+.2f}%"
        f" (红线 +{threshold_pct:.2f}%)"
    )
    return ok, msg


def main() -> int:
    args = parse_args()
    multi_targets = [int(x.strip()) for x in args.multi_targets.split(",") if x.strip()]

    print("\n" + "=" * 76)
    print("YOLOv8 + Kalman 性能基准测试（数据驱动版）")
    print("=" * 76)
    print(
        f"配置: init={args.init_iters}, single={args.single_iters}, "
        f"multi={args.multi_iters}, targets={multi_targets}, switch={args.switch_iters}"
    )

    result = run_benchmark(
        init_iters=args.init_iters,
        single_iters=args.single_iters,
        multi_iters=args.multi_iters,
        multi_targets=multi_targets,
        switch_iters=args.switch_iters,
        stability_frames=args.stability_frames,
    )

    passed, checks = evaluate(result)
    init_avg = result["metrics"]["init"]["avg"]
    single_avg = result["metrics"]["single"]["avg"]
    switch_avg = result["metrics"]["switch"]["avg"]
    stability_pct = result["metrics"]["stability"]["stability_pct"]
    id_changes = result["metrics"]["stability"]["id_changes"]
    multi_10_avg = result["metrics"]["multi"].get("10", {"avg": 0.0})["avg"]
    fps_overhead = result["metrics"]["fps_budget"]["kalman_overhead_multi10_pct"]

    print("\n关键指标:")
    print(f"  - init.avg: {init_avg:.4f}ms {'PASS' if checks['init'] else 'FAIL'}")
    print(f"  - single.avg: {single_avg:.4f}ms {'PASS' if checks['single'] else 'FAIL'}")
    print(f"  - multi[10].avg: {multi_10_avg:.4f}ms {'PASS' if checks['multi10'] else 'FAIL'}")
    print(f"  - switch.avg: {switch_avg:.4f}ms {'PASS' if checks['switch'] else 'FAIL'}")
    print(f"  - stability: {stability_pct:.2f}% {'PASS' if checks['stability'] else 'FAIL'}")
    print(f"  - id_changes: {id_changes} {'PASS' if checks['id_changes'] else 'FAIL'}")
    print(f"  - overhead@60fps: {fps_overhead:.2f}% {'PASS' if checks['fps_overhead'] else 'FAIL'}")

    print("\n多目标延迟 (avg ms):")
    for target in sorted(result["metrics"]["multi"].keys(), key=int):
        stat = result["metrics"]["multi"][target]
        print(f"  - {target} targets: avg={stat['avg']:.4f}, p95={stat['p95']:.4f}, max={stat['max']:.4f}")

    baseline = None
    regression_ok = True
    regression_msg = "未执行回归红线检查"
    if args.compare:
        baseline_path = Path(args.compare)
        if baseline_path.exists():
            baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
        else:
            print(f"\n警告: 基线文件不存在: {baseline_path}")

    if not args.no_save:
        run_path, latest_path = save_result(result, Path(args.save_dir))
        print(f"\n已保存: {run_path}")
        print(f"已更新: {latest_path}")

    if baseline is not None:
        print("\n与基线对比:")
        for line in _regression_report(result, baseline):
            print(line)

        if args.fail_on_regression:
            try:
                regression_ok, regression_msg = _evaluate_regression(
                    current=result,
                    baseline=baseline,
                    metric_key=args.regression_key,
                    threshold_pct=args.regression_threshold_pct,
                )
            except Exception as exc:
                regression_ok = False
                regression_msg = f"回归检测失败: {exc}"

            print("\n回归红线检查:")
            print(f"  - {regression_msg}")
            print(f"  - 结果: {'PASS' if regression_ok else 'FAIL'}")

    print("\n结论:")
    if passed:
        print("  PASS: 所有关键阈值通过，可作为当前性能基线。")
        print("  建议: 在后续改动后运行 --compare benchmarks/latest.json 做回归检查。")
    else:
        print("  FAIL: 存在未达标指标，不建议直接作为发布基线。")
        print("  建议: 先优化失败项，再重复运行基准。")

    should_fail_threshold = args.fail_on_threshold and (not passed)
    should_fail_regression = args.fail_on_regression and (not regression_ok)

    if should_fail_threshold:
        print("\n门禁结果: FAIL（关键阈值未通过）")
    if should_fail_regression:
        print("\n门禁结果: FAIL（触发回归红线）")

    print("=" * 76 + "\n")

    if should_fail_threshold or should_fail_regression:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
