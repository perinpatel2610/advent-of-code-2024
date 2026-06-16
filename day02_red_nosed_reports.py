"""
Advent of Code 2024 - Day 2: Red-Nosed Reports

This solution counts how many reports are safe.
A report is safe when:
1. Levels are all increasing or all decreasing.
2. Each adjacent difference is at least 1 and at most 3.
"""


def is_safe(report):
    """Return True if a report follows the safety rules."""
    diffs = [report[i] - report[i - 1] for i in range(1, len(report))]

    increasing = all(1 <= diff <= 3 for diff in diffs)
    decreasing = all(-3 <= diff <= -1 for diff in diffs)

    return increasing or decreasing


def count_safe_reports(file_path):
    """Read reports from a file and count how many are safe."""
    safe_count = 0

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            report = list(map(int, line.split()))

            if is_safe(report):
                safe_count += 1

    return safe_count


if __name__ == "__main__":
    result = count_safe_reports("input.txt")
    print(result)
