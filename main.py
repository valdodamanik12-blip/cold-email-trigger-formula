"""Write one cold-email subject-line formula plus a filled example."""

import os

# Candidates considered:
# - "[Name], [peer] fixed [pain] in [timeframe] - want the playbook?"
# - "[Name], how are you handling [pain] after [trigger]?"
# - Trigger + peer proof + a small time ask.
# The third won: the trigger proves it is not mass mail, the peer
# result gives a reason to open, and the minute count lowers the cost.
ENTRY = (
    "Formula: [Name] — saw [trigger event]; we helped [peer company] "
    "[measurable result]. Open to [minutes] min?\n"
    "Example: Ana — saw you hired 12 sales reps; we helped "
    "Loopwork cut ramp time 31%. Open to 15 min?"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
