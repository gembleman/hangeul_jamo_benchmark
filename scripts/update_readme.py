"""Update README.md with benchmark results."""

from pathlib import Path


def update_readme():
    """Update README.md with benchmark results from benchmark_results.md."""
    readme_path = Path("README.md")
    benchmark_results_path = Path("benchmark_results.md")

    # Read benchmark results
    if not benchmark_results_path.exists():
        print("benchmark_results.md not found!")
        return

    benchmark_content = benchmark_results_path.read_text(encoding="utf-8")

    # Read existing README
    if readme_path.exists():
        readme_content = readme_path.read_text(encoding="utf-8")
    else:
        readme_content = ""

    # Define markers for benchmark section
    start_marker = "<!-- BENCHMARK_RESULTS_START -->"
    end_marker = "<!-- BENCHMARK_RESULTS_END -->"

    # Check if markers exist
    if start_marker in readme_content and end_marker in readme_content:
        # Replace content between markers using string split/join instead of regex
        parts = readme_content.split(start_marker)
        if len(parts) == 2:
            before = parts[0]
            after_parts = parts[1].split(end_marker)
            if len(after_parts) == 2:
                after = after_parts[1]
                updated_readme = f"{before}{start_marker}\n\n{benchmark_content}\n\n{end_marker}{after}"
            else:
                # Fallback to appending
                updated_readme = (
                    readme_content
                    + f"\n\n{start_marker}\n\n{benchmark_content}\n\n{end_marker}\n"
                )
        else:
            # Fallback to appending
            updated_readme = (
                readme_content
                + f"\n\n{start_marker}\n\n{benchmark_content}\n\n{end_marker}\n"
            )
    else:
        # Add benchmark section at the end
        if readme_content and not readme_content.endswith("\n\n"):
            readme_content += "\n\n"
        updated_readme = (
            readme_content + f"{start_marker}\n\n{benchmark_content}\n\n{end_marker}\n"
        )

    # Write updated README
    readme_path.write_text(updated_readme, encoding="utf-8")
    print("README.md updated successfully!")


if __name__ == "__main__":
    update_readme()
