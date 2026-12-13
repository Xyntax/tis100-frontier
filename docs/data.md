# Leaderboard data

[leaderboard.json](../leaderboard.json) is the source of truth. Schema version 2 uses an append-only list of entries in acceptance order. Breaking changes require a new schema version. The upstream revision and campaign tree identify the last synchronized snapshot.

Filter by `active` for current scores. Each entry has a stable numeric ID, [puzzle ID](../puzzles.json), category (`normal`, `c`, `h`), score array in cycles/nodes/instructions order, credits, source, and optional method, model and ancestry. Version 2 replaces `author` with `credits`, a display string. Imported credits retain the exact upstream spelling and formatting. Recognized AI names in upstream credits imply method `ai`.

For submissions, `source.submitter` is the GitHub account that opened `source.pr`. The optional `based_on` array contains numeric entry IDs or pinned community save URLs. Resolve IDs against the full list, including archived entries. Each submission stores the combined credits at acceptance, while program links follow later moves into the archive.

The repository-relative file path and SHA-256 identify a save. Both are null for score-only entries, which have no verification receipt. Inactive saves live under `archive/`. A disqualification reason excludes an entry from restoration.

The receipt records the simulator commit, inclusive seed ranges, SHA-256 of the puzzle's Python JSON-encoded extra seed list, passed and executed random test counts, and first reported failure. To replay, build with `sh tools/build.sh` and run the executable under `.cache/<commit>/build/` with `-l PUZZLE -j 1 -S --seeds RANGES FILE`. Join ranges with commas. Use `-r 0` instead of `--seeds` for empty ranges. Git history preserves previous receipts.
