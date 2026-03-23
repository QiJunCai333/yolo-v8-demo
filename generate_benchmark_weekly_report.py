"""从 benchmarks 历史 JSON 自动生成周报趋势。

用法:
python generate_benchmark_weekly_report.py
python generate_benchmark_weekly_report.py --days 7 --input-dir benchmarks --output benchmarks/weekly_report.md
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path
from statistics import fmean
from typing import Dict, List, Optional


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="生成性能周报（Markdown）")
    parser.add_argument("--input-dir", type=str, default="benchmarks")
    parser.add_argument("--output", type=str, default="benchmarks/weekly_report.md")
    parser.add_argument("--days", type=int, default=7)
    return parser.parse_args()


def _try_parse_time(payload: Dict, fallback: datetime) -> datetime:
    raw = payload.get("timestamp", "")
    if not raw:
        return fallback
    try:
        return datetime.fromisoformat(raw)
    except ValueError:
        return fallback


def _collect_runs(input_dir: Path) -> List[Dict]:
    files = sorted(input_dir.glob("benchmark_*.json"))
    runs: List[Dict] = []
    for fp in files:
        try:
            payload = json.loads(fp.read_text(encoding="utf-8"))
            ts = _try_parse_time(payload, datetime.fromtimestamp(fp.stat().st_mtime))
            payload["__file"] = fp.name
            payload["__time"] = ts
            runs.append(payload)
        except Exception:
            continue
    runs.sort(key=lambda x: x["__time"])
    return runs


def _safe_get(run: Dict, key: str) -> Optional[float]:
    try:
        if key == "init.avg":
            return float(run["metrics"]["init"]["avg"])
        if key == "single.avg":
            return float(run["metrics"]["single"]["avg"])
        if key == "multi10.avg":
            return float(run["metrics"]["multi"]["10"]["avg"])
        if key == "switch.avg":
            return float(run["metrics"]["switch"]["avg"])
        if key == "stability":
            return float(run["metrics"]["stability"]["stability_pct"])
        if key == "overhead":
            return float(run["metrics"]["fps_budget"]["kalman_overhead_multi10_pct"])
    except Exception:
        return None
    return None


def _trend(start: float, end: float, lower_better: bool) -> str:
    if start == 0:
        return "n/a"
    delta = (end - start) / start * 100
    if lower_better:
        status = "改善" if delta < 0 else "退化"
    else:
        status = "提升" if delta > 0 else "下降"
    return f"{status} {delta:+.1f}%"


def _format_series(values: List[float], digits: int = 4) -> str:
    return ", ".join(f"{v:.{digits}f}" for v in values)


def build_report(runs: List[Dict], days: int) -> str:
    now = datetime.now()
    cutoff = now - timedelta(days=days)
    window = [r for r in runs if r["__time"] >= cutoff]

    header = [
        "# 性能基准自动化周报",
        "",
        f"- 生成时间: {now.isoformat(timespec='seconds')}",
        f"- 统计窗口: 最近 {days} 天",
        f"- 样本数: {len(window)}",
        "",
    ]

    if not window:
        header.append("暂无足够样本，请先运行 run_performance_benchmark.py 生成 benchmark_*.json。")
        return "\n".join(header)

    keys = ["init.avg", "single.avg", "multi10.avg", "switch.avg", "stability", "overhead"]
    lower_better = {
        "init.avg": True,
        "single.avg": True,
        "multi10.avg": True,
        "switch.avg": True,
        "stability": False,
        "overhead": True,
    }

    lines = header
    lines.append("## 趋势总览")
    lines.append("")
    lines.append("| 指标 | 首值 | 末值 | 均值 | 趋势 |")
    lines.append("|---|---:|---:|---:|---|")

    for key in keys:
        series = [v for v in (_safe_get(r, key) for r in window) if v is not None]
        if len(series) < 2:
            continue
        start, end = series[0], series[-1]
        avg = fmean(series)
        trend_text = _trend(start, end, lower_better=lower_better[key])
        lines.append(f"| {key} | {start:.4f} | {end:.4f} | {avg:.4f} | {trend_text} |")

    lines.append("")
    lines.append("## 最近样本")
    lines.append("")
    lines.append("| 时间 | 文件 | init.avg(ms) | single.avg(ms) | multi10.avg(ms) | overhead(%) |")
    lines.append("|---|---|---:|---:|---:|---:|")

    for run in window[-10:]:
        ts = run["__time"].strftime("%Y-%m-%d %H:%M:%S")
        name = run.get("__file", "-")
        init_avg = _safe_get(run, "init.avg")
        single_avg = _safe_get(run, "single.avg")
        multi10_avg = _safe_get(run, "multi10.avg")
        overhead = _safe_get(run, "overhead")
        lines.append(
            f"| {ts} | {name} | {init_avg:.4f} | {single_avg:.4f} | {multi10_avg:.4f} | {overhead:.2f} |"
        )

    lines.append("")
    lines.append("## 原始序列")
    lines.append("")
    for key in keys:
        series = [v for v in (_safe_get(r, key) for r in window) if v is not None]
        if series:
            lines.append(f"- {key}: {_format_series(series, 4)}")

    lines.append("")
    lines.append("---")
    lines.append("说明: 本报告由脚本自动生成，可用于周会追踪和性能回归讨论。")

    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    input_dir = Path(args.input_dir)
    output = Path(args.output)

    if not input_dir.exists():
        print(f"输入目录不存在: {input_dir}")
        return 1

    runs = _collect_runs(input_dir)
    report = build_report(runs, days=args.days)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    print(f"周报已生成: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
