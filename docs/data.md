# Leaderboard data

[leaderboard.json](../leaderboard.json) is the source of truth. Schema version 1 uses an append-only list of entries in acceptance order. Breaking changes require a new schema version. The upstream revision and campaign tree identify the last synchronized snapshot.

Filter by `active` for current scores. Each entry has a stable numeric ID, [puzzle ID](../puzzles.json), category (`normal`, `c`, `h`), score array in cycles/nodes/instructions order, author, source, and optional method, model and ancestry. Imported author strings are preserved. Recognized AI names in upstream credits imply method `ai`.

The repository-relative file path and SHA-256 identify a save. Both are null for score-only entries, which have no verification receipt. Inactive saves live under `archive/`. A disqualification reason excludes an entry from restoration.

The receipt records the simulator commit, inclusive seed ranges, SHA-256 of the puzzle's Python JSON-encoded extra seed list, passed and executed random test counts, and first reported failure. To replay, build with `sh tools/build.sh` and run the executable under `.cache/<commit>/build/` with `-l PUZZLE -j 1 -S --seeds RANGES FILE`. Join ranges with commas. Use `-r 0` instead of `--seeds` for empty ranges. Git history preserves previous receipts.
