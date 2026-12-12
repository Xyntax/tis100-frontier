# Submit a solution

1. Fork the repository and add one unmodified TIS-100 save as `submissions/solution.txt`. The file must be at most 64 KiB. Change nothing else.
2. Optionally run `python3 tools/verify.py submissions/solution.txt` from the repository root.
3. Open a pull request against `main`. Check the MIT license box if you have the right to license the solution under MIT.
4. Read the bot's comment. You can correct the file or edit the form on an open PR. For a closed rejection, reopen with an improved solution.

The bot detects the puzzle and checks [every frontier the program qualifies for](docs/scoring.md). It commits accepted saves under canonical filenames, labels the PR **accepted**, and closes it. The submission branch stays separate from the leaderboard history.

## Optional fields

- **Author** defaults to your GitHub login. Use up to 100 characters.
- **Method** accepts `human`, `ai`, `hybrid`, or `other`.
- **Model** names a model or tool in up to 100 characters.
- **Ancestry** credits a base program or contributors in up to 200 characters.

Keep each value on one line. Put any explanation below the horizontal rule. The save itself should contain only game content.

## Local verification

Use Python 3.11 or later, Git, CMake and a C++23 compiler on Linux. The first run fetches and builds the pinned simulator. Set `CXX=g++-14` if your default compiler is older. Later runs reuse the executable.

Add `--json` for the measured scores, receipts and IDs of dominating entries in [the manifest](leaderboard.json). Exit 0 means at least one frontier would improve. Exit 1 means no improvement if verification completed. Fresh seeds or a concurrent submission can change the final result.

For multiple saves, run `python3 -m tools.submit DIRECTORY` to preview one branch per file. See `python3 -m tools.submit --help` before publishing.
