"""Comprehensive benchmark comparison of Korean Hangul libraries.

This script compares four libraries:
1. python-jamo (jamo)
2. hangul-jamo
3. hangeul_jamo_py (Pure Python implementation)
4. hangeul_jamo_rs (Rust-backed implementation)

Run this to see which library performs best!
"""

import io
import sys
import time
from collections import defaultdict
from typing import Callable

# Set UTF-8 encoding for Windows console
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

# Import all libraries
import hangeul_jamo_py
import hangeul_jamo_rs
import hangul_jamo
import jamo
from tabulate import tabulate


class Timer:
    """Context manager for timing operations."""

    def __init__(self):
        self.elapsed = 0.0

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        self.elapsed = time.perf_counter() - self.start


def benchmark(func: Callable, iterations: int = 10000) -> tuple[float, float]:
    """Benchmark a function.

    Returns:
        Tuple of (average time in ms, operations per second)
    """
    with Timer() as timer:
        for _ in range(iterations):
            func()

    avg_time_ms = (timer.elapsed / iterations) * 1000
    ops_per_sec = iterations / timer.elapsed if timer.elapsed > 0 else float("inf")

    return avg_time_ms, ops_per_sec


def format_time(ms: float) -> str:
    """Format time in milliseconds."""
    if ms < 0.001:
        return f"{ms * 1000:.3f} µs"
    elif ms < 1:
        return f"{ms:.6f} ms"
    else:
        return f"{ms:.4f} ms"


def format_ops(ops: float) -> str:
    """Format operations per second."""
    if ops >= 1_000_000:
        return f"{ops / 1_000_000:.2f}M ops/s"
    elif ops >= 1_000:
        return f"{ops / 1_000:.2f}K ops/s"
    else:
        return f"{ops:.0f} ops/s"


def print_header(title: str):
    """Print a formatted section header."""
    print(f"\n{'=' * 80}")
    print(f"  {title}")
    print(f"{'=' * 80}")


def print_subheader(title: str):
    """Print a formatted subsection header."""
    print(f"\n{title}")
    print(f"{'-' * 80}")


def main():
    """Run comprehensive benchmarks."""
    print_header("🏆 Korean Hangul Libraries Performance Comparison")
    print(f"\nPython {sys.version}")
    print("\nLibraries:")
    print(f"  • jamo:            {jamo.__version__}")
    print("  • hangul-jamo:     (0.0.12?)")
    print(f"  • hangeul_jamo_py: {hangeul_jamo_py.__version__} (Pure Python)")
    print("  • hangeul_jamo_rs: 1.0.0 (Rust-backed)")

    results = defaultdict(dict)

    # ========================================================================
    # Test 1: Single Syllable Decomposition
    # ========================================================================
    print_header("Test 1: Single Syllable Decomposition (한)")

    iterations = 100000

    # jamo (h2j)
    avg_time, ops = benchmark(lambda: jamo.h2j("한"), iterations)
    results["Single Syllable Decompose"]["jamo"] = (avg_time, ops)

    # hangul-jamo
    avg_time, ops = benchmark(lambda: hangul_jamo.decompose("한"), iterations)
    results["Single Syllable Decompose"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py
    avg_time, ops = benchmark(lambda: hangeul_jamo_py.decompose_hcj("한"), iterations)
    results["Single Syllable Decompose"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs
    avg_time, ops = benchmark(lambda: hangeul_jamo_rs.decompose_hcj("한"), iterations)
    results["Single Syllable Decompose"]["hangeul_jamo_rs"] = (avg_time, ops)

    # Print results
    table_data = []
    for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Single Syllable Decompose"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 2: Short Text Decomposition (5 syllables)
    # ========================================================================
    print_header("Test 2: Short Text Decomposition (안녕하세요)")

    text = "안녕하세요"
    iterations = 50000

    # jamo
    avg_time, ops = benchmark(lambda: jamo.h2j(text), iterations)
    results["Short Text Decompose"]["jamo"] = (avg_time, ops)

    # hangul-jamo
    avg_time, ops = benchmark(lambda: hangul_jamo.decompose(text), iterations)
    results["Short Text Decompose"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py
    avg_time, ops = benchmark(lambda: hangeul_jamo_py.decompose_hcj(text), iterations)
    results["Short Text Decompose"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs
    avg_time, ops = benchmark(lambda: hangeul_jamo_rs.decompose_hcj(text), iterations)
    results["Short Text Decompose"]["hangeul_jamo_rs"] = (avg_time, ops)

    table_data = []
    for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Short Text Decompose"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 3: Medium Text Decomposition (50 syllables)
    # ========================================================================
    print_header("Test 3: Medium Text Decomposition (50 syllables)")

    text = "대한민국의 수도는 서울특별시입니다. 한글은 세계에서 가장 과학적인 문자입니다. 우리는 한글을 사랑합니다."
    iterations = 10000

    # jamo
    avg_time, ops = benchmark(lambda: jamo.h2j(text), iterations)
    results["Medium Text Decompose"]["jamo"] = (avg_time, ops)

    # hangul-jamo
    avg_time, ops = benchmark(lambda: hangul_jamo.decompose(text), iterations)
    results["Medium Text Decompose"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py
    avg_time, ops = benchmark(lambda: hangeul_jamo_py.decompose_hcj(text), iterations)
    results["Medium Text Decompose"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs
    avg_time, ops = benchmark(lambda: hangeul_jamo_rs.decompose_hcj(text), iterations)
    results["Medium Text Decompose"]["hangeul_jamo_rs"] = (avg_time, ops)

    table_data = []
    for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Medium Text Decompose"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 4: Large Text Decomposition (1000 syllables)
    # ========================================================================
    print_header("Test 4: Large Text Decomposition (1000 syllables)")

    text = "한글" * 500
    iterations = 1000

    # jamo
    avg_time, ops = benchmark(lambda: jamo.h2j(text), iterations)
    results["Large Text Decompose"]["jamo"] = (avg_time, ops)

    # hangul-jamo
    avg_time, ops = benchmark(lambda: hangul_jamo.decompose(text), iterations)
    results["Large Text Decompose"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py
    avg_time, ops = benchmark(lambda: hangeul_jamo_py.decompose_hcj(text), iterations)
    results["Large Text Decompose"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs
    avg_time, ops = benchmark(lambda: hangeul_jamo_rs.decompose_hcj(text), iterations)
    results["Large Text Decompose"]["hangeul_jamo_rs"] = (avg_time, ops)

    table_data = []
    for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Large Text Decompose"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 5: Single Syllable Composition
    # ========================================================================
    print_header("Test 5: Single Syllable Composition (ㅎ + ㅏ + ㄴ)")

    iterations = 100000

    # jamo
    avg_time, ops = benchmark(lambda: jamo.j2h("ㅎ", "ㅏ", "ㄴ"), iterations)
    results["Single Syllable Compose"]["jamo"] = (avg_time, ops)

    # hangul-jamo
    avg_time, ops = benchmark(
        lambda: hangul_jamo.compose_jamo_characters("ㅎ", "ㅏ", "ㄴ"), iterations
    )
    results["Single Syllable Compose"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py - single jamo composition from text
    avg_time, ops = benchmark(lambda: hangeul_jamo_py.compose_hcj("ㅎㅏㄴ"), iterations)
    results["Single Syllable Compose"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs - single jamo composition from text
    avg_time, ops = benchmark(lambda: hangeul_jamo_rs.compose_hcj("ㅎㅏㄴ"), iterations)
    results["Single Syllable Compose"]["hangeul_jamo_rs"] = (avg_time, ops)

    table_data = []
    for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Single Syllable Compose"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 6: Short Text Composition
    # ========================================================================
    print_header("Test 6: Short Text Composition (5 syllables)")

    jamo_text = "ㅇㅏㄴㄴㅕㅇㅎㅏㅅㅔㅇㅛ"
    iterations = 50000

    # jamo doesn't have a compose function for text

    # hangul-jamo
    avg_time, ops = benchmark(lambda: hangul_jamo.compose(jamo_text), iterations)
    results["Short Text Compose"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py
    avg_time, ops = benchmark(
        lambda: hangeul_jamo_py.compose_hcj(jamo_text), iterations
    )
    results["Short Text Compose"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs
    avg_time, ops = benchmark(
        lambda: hangeul_jamo_rs.compose_hcj(jamo_text), iterations
    )
    results["Short Text Compose"]["hangeul_jamo_rs"] = (avg_time, ops)

    table_data = []
    for lib in ["hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Short Text Compose"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 7: Validation Operations
    # ========================================================================
    print_header("Test 7: Validation Operations")

    iterations = 200000

    print_subheader("7.1: is_hangul_syllable('한')")

    # jamo
    avg_time, ops = benchmark(lambda: jamo.is_hangul_char("한"), iterations)
    results["Validation Syllable"]["jamo"] = (avg_time, ops)

    # hangul-jamo
    avg_time, ops = benchmark(lambda: hangul_jamo.is_syllable("한"), iterations)
    results["Validation Syllable"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py
    avg_time, ops = benchmark(
        lambda: hangeul_jamo_py.is_hangul_syllable("한"), iterations
    )
    results["Validation Syllable"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs
    avg_time, ops = benchmark(
        lambda: hangeul_jamo_rs.is_hangul_syllable("한"), iterations
    )
    results["Validation Syllable"]["hangeul_jamo_rs"] = (avg_time, ops)

    table_data = []
    for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Validation Syllable"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 8: Round-trip (Decompose + Compose)
    # ========================================================================
    print_header("Test 8: Round-trip (Decompose + Compose)")

    text = "안녕하세요"
    iterations = 25000

    # hangul-jamo
    def hangul_jamo_roundtrip():
        decomposed = hangul_jamo.decompose(text)
        hangul_jamo.compose(decomposed)

    avg_time, ops = benchmark(hangul_jamo_roundtrip, iterations)
    results["Roundtrip"]["hangul-jamo"] = (avg_time, ops)

    # hangeul_jamo_py
    def hangeul_jamo_py_roundtrip():
        decomposed = hangeul_jamo_py.decompose_hcj(text)
        hangeul_jamo_py.compose_hcj(decomposed)

    avg_time, ops = benchmark(hangeul_jamo_py_roundtrip, iterations)
    results["Roundtrip"]["hangeul_jamo_py"] = (avg_time, ops)

    # hangeul_jamo_rs
    def hangeul_jamo_rs_roundtrip():
        decomposed = hangeul_jamo_rs.decompose_hcj(text)
        hangeul_jamo_rs.compose_hcj(decomposed)

    avg_time, ops = benchmark(hangeul_jamo_rs_roundtrip, iterations)
    results["Roundtrip"]["hangeul_jamo_rs"] = (avg_time, ops)

    table_data = []
    for lib in ["hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        avg_time, ops = results["Roundtrip"][lib]
        table_data.append([lib, format_time(avg_time), format_ops(ops)])

    print(tabulate(table_data, headers=["Library", "Time", "Ops/Sec"], tablefmt="grid"))

    # ========================================================================
    # Test 9: Throughput Test
    # ========================================================================
    print_header("Test 9: Throughput (Characters/Second)")

    text = "한글" * 10000  # 20,000 characters
    iterations = 100

    print_subheader("9.1: Decomposition Throughput")

    # jamo
    with Timer() as timer:
        for _ in range(iterations):
            jamo.h2j(text)
    throughput = (len(text) * iterations) / timer.elapsed
    results["Throughput Decompose"]["jamo"] = throughput

    # hangul-jamo
    with Timer() as timer:
        for _ in range(iterations):
            hangul_jamo.decompose(text)
    throughput = (len(text) * iterations) / timer.elapsed
    results["Throughput Decompose"]["hangul-jamo"] = throughput

    # hangeul_jamo_py
    with Timer() as timer:
        for _ in range(iterations):
            hangeul_jamo_py.decompose_hcj(text)
    throughput = (len(text) * iterations) / timer.elapsed
    results["Throughput Decompose"]["hangeul_jamo_py"] = throughput

    # hangeul_jamo_rs
    with Timer() as timer:
        for _ in range(iterations):
            hangeul_jamo_rs.decompose_hcj(text)
    throughput = (len(text) * iterations) / timer.elapsed
    results["Throughput Decompose"]["hangeul_jamo_rs"] = throughput

    table_data = []
    for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
        tp = results["Throughput Decompose"][lib]
        table_data.append([lib, f"{tp:,.0f} chars/sec"])

    print(tabulate(table_data, headers=["Library", "Throughput"], tablefmt="grid"))

    # ========================================================================
    # Overall Summary
    # ========================================================================
    print_header("🏆 Overall Performance Summary")

    print("\nWinner Analysis (by category):\n")

    categories = [
        "Single Syllable Decompose",
        "Short Text Decompose",
        "Medium Text Decompose",
        "Large Text Decompose",
        "Single Syllable Compose",
        "Short Text Compose",
        "Validation Syllable",
        "Roundtrip",
    ]

    winner_count = defaultdict(int)
    summary_table = []

    for category in categories:
        if category in results:
            libs = results[category]
            # Find fastest (lowest time)
            fastest_lib = min(libs.items(), key=lambda x: x[1][0])
            winner_count[fastest_lib[0]] += 1

            fastest_time = format_time(fastest_lib[1][0])
            summary_table.append([category, fastest_lib[0], fastest_time])

    print(
        tabulate(
            summary_table, headers=["Category", "Winner", "Best Time"], tablefmt="grid"
        )
    )

    print("\n" + "=" * 80)
    print("  🥇 Overall Winner Count")
    print("=" * 80 + "\n")

    winner_table = []
    for lib, count in sorted(winner_count.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / len(categories)) * 100
        winner_table.append([lib, count, f"{percentage:.1f}%"])

    print(
        tabulate(winner_table, headers=["Library", "Wins", "Win Rate"], tablefmt="grid")
    )

    # Determine overall champion
    champion = max(winner_count.items(), key=lambda x: x[1])

    print("\n" + "=" * 80)
    print(f"  🎉 OVERALL CHAMPION: {champion[0].upper()}")
    print(
        f"  Wins: {champion[1]}/{len(categories)} categories ({(champion[1] / len(categories) * 100):.1f}%)"
    )
    print("=" * 80)

    # Performance ratio analysis
    print_header("📊 Performance Ratio Analysis (vs slowest)")

    ratio_table = []
    for category in categories:
        if category in results:
            # Find the slowest library for this category
            slowest = max(results[category].items(), key=lambda x: x[1][0])
            slowest_lib = slowest[0]
            slowest_time = slowest[1][0]

            row = [category, slowest_lib]
            for lib in ["jamo", "hangul-jamo", "hangeul_jamo_py", "hangeul_jamo_rs"]:
                if lib in results[category]:
                    lib_time = results[category][lib][0]
                    ratio = slowest_time / lib_time if lib_time > 0 else 0
                    if lib == slowest_lib:
                        row.append("1.00x (slowest)")
                    else:
                        row.append(f"{ratio:.2f}x faster")
                else:
                    row.append("N/A")

            ratio_table.append(row)

    print(
        tabulate(
            ratio_table,
            headers=[
                "Category",
                "Slowest",
                "jamo",
                "hangul-jamo",
                "hangeul_jamo_py",
                "hangeul_jamo_rs",
            ],
            tablefmt="grid",
        )
    )

    print("\n" + "=" * 80)
    print("  Benchmark completed! 🎊")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
