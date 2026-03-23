"""性能门禁测试：将基准脚本接入 pytest。"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BENCHMARK_SCRIPT = ROOT / "run_performance_benchmark.py"
BASELINE_JSON = ROOT / "benchmarks" / "latest.json"


def test_performance_regression_redline_gate() -> None:
    """multi[10].avg 回归超过20%时应失败；未超线应通过。"""
    assert BENCHMARK_SCRIPT.exists(), f"缺少脚本: {BENCHMARK_SCRIPT}"
    assert BASELINE_JSON.exists(), (
        "缺少性能基线文件 benchmarks/latest.json。"
        "请先运行: python run_performance_benchmark.py"
    )

    cmd = [
        sys.executable,
        str(BENCHMARK_SCRIPT),
        "--no-save",
        "--compare",
        str(BASELINE_JSON),
        "--fail-on-regression",
        "--regression-key",
        "multi[10].avg",
        "--regression-threshold-pct",
        "20",
        "--init-iters",
        "8",
        "--single-iters",
        "20",
        "--multi-iters",
        "20",
        "--switch-iters",
        "20",
    ]

    completed = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)

    assert completed.returncode == 0, (
        "性能门禁失败。\n"
        f"stdout:\n{completed.stdout}\n"
        f"stderr:\n{completed.stderr}"
    )
