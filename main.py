# SPDX-License-Identifier: MIT
"""Pigeon Pitch, One Line.

A pigeon pitches its startup in exactly one line. The pitch is a
fixed string, so every run prints byte-identical output.
"""

LINE = (
    "I'm seeking $2 million for PigeonPost: we hand-deliver your "
    "messages by wing, for breadcrumbs — zero last-mile infrastructure, "
    "a 100% coo-to-conversion rate, and our only churn is birds "
    "literally flying away."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
