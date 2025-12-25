"""Run benchmarks and output results in markdown format."""

import io
import sys
from datetime import datetime, UTC
from contextlib import redirect_stdout

from hangul_benchmark.compare_benchmark import main

if __name__ == "__main__":
    # Capture benchmark output
    output_buffer = io.StringIO()

    with redirect_stdout(output_buffer):
        main()

    benchmark_output = output_buffer.getvalue()

    # Print markdown formatted output
    print("# Benchmark Results")
    print()
    print(f"**Last Updated:** {datetime.now(UTC).strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print()
    print("## Performance Comparison")
    print()
    print("```")
    print(benchmark_output)
    print("```")
    print()
    print("---")
    print()
    print("*Benchmarks run on GitHub Actions with Python 3.13*")
