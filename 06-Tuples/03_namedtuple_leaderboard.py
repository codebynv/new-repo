"""Typed NamedTuple records, multi-key sorting, and tie-aware leaderboard ranking.

Level: Advanced
Author: Nirav Vala

Sample Output:
    #1 Asha  - 950 pts (120s)
    #1 Rohan - 950 pts (120s)
    #3 Maya  - 950 pts (150s)
"""

from typing import NamedTuple


class PlayerScore(NamedTuple):
    """Immutable player submission record."""

    name: str
    points: int
    duration_sec: int


def rank_leaderboard(entries: list[PlayerScore]) -> list[tuple[int, PlayerScore]]:
    """Sort players by highest points, then lowest time, then name, with tie ranks.

    Competition ranking (1, 1, 3) is applied when both points and duration tie.
    """
    if not entries:
        return []

    for entry in entries:
        if not entry.name.strip():
            raise ValueError(f"Player name cannot be empty: {entry}")
        if isinstance(entry.points, bool) or isinstance(entry.duration_sec, bool):
            raise TypeError(f"Invalid boolean field in score entry: {entry}")
        if entry.points < 0 or entry.duration_sec <= 0:
            raise ValueError(f"Invalid score entry: {entry}")

    ordered = sorted(
        entries,
        key=lambda e: (-e.points, e.duration_sec, e.name.lower()),
    )

    ranked: list[tuple[int, PlayerScore]] = []
    current_rank = 1
    for idx, entry in enumerate(ordered):
        if idx > 0:
            prev = ordered[idx - 1]
            if (entry.points, entry.duration_sec) != (prev.points, prev.duration_sec):
                current_rank = idx + 1
        ranked.append((current_rank, entry))
    return ranked


def main() -> None:
    """Demonstrate NamedTuple sorting and tie-aware leaderboard ranking."""
    players = [
        PlayerScore("Maya", 950, 150),
        PlayerScore("Rohan", 950, 120),
        PlayerScore("Asha", 950, 120),
        PlayerScore("Kiran", 880, 100),
    ]

    board = rank_leaderboard(players)
    assert [(rank, p.name) for rank, p in board] == [
        (1, "Asha"),
        (1, "Rohan"),
        (3, "Maya"),
        (4, "Kiran"),
    ]

    for rank, player in board:
        print(
            f"#{rank} {player.name:<6} - "
            f"{player.points} pts ({player.duration_sec}s)"
        )


if __name__ == "__main__":
    main()
