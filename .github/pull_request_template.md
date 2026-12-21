## Description

## Related Issue

Closes #

## Type of Change

• [ ] Bug fix (move generation, rule edge cases, draw detection, etc.)
• [ ] Engine feature (search algorithm, evaluation heuristic, transposition table, UCI support)
• [ ] Performance optimization (speedup, node reduction, memory/caching)
• [ ] Refactoring, tests, or documentation

## Chess & Engine Verification

• [ ] Move generation (perft): Verified node counts match expected values on standard and edge-case FENs (promotions, castling, en passant)
• [ ] Tactical / Puzzle suite: Ran test positions (e.g., Bratko-Kopec, WAC) with no regressions
• [ ] Self-play / SPRT: Played benchmark games against the baseline version (include Elo diff or W/D/L record below)
• [ ] UCI protocol: Verified compatibility with a chess GUI (e.g., Cute Chess, Arena, En Croissant)

## Benchmark / Perft Results (if applicable)

text
<!-- Paste nodes/sec, depth reached, or W/D/L results here -->
Use code with caution.

## Checklist

• [ ] pytest passes locally with no regressions
• [ ] Code passes linting and type checks (e.g., ruff, mypy/ty)
• [ ] Added unit tests for new rules, board states, or search edge cases
• [ ] Updated docstrings or README if public APIs or UCI options changed
