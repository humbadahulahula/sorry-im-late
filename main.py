"""Entry for the sorry-im-late make.fun bounty.

Prints exactly one line (at most 160 characters) and, when /output
exists, also writes it to /output/entry.txt for the bounty harness.
"""

import os

ENTRY = "Sorry for the late reply — I typed a whole answer yesterday, felt very organised about it, then realised I never actually hit send."


def main() -> None:
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
