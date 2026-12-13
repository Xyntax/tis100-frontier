# Maintain the leaderboard

Work on a clean branch and review generated changes before merging. Run `sh tools/build.sh`, `python3 -m unittest discover` and `python3 -m tools.manage render`. Rendering should leave the tracked pages unchanged after generation.

## Imports

The daily Frontier workflow checks the upstream campaign tree. Use its sync dispatch for an immediate check or run `python3 -m tools.manage sync` locally. Only new or changed saves are tested. Source removals leave accepted scores intact. The initial import retained only the qualifying frontier. Later displaced saves are archived.

## Challenges and upgrades

- For an accepted failing seed, run `python3 -m tools.manage regression PUZZLE SEED`. Review reclassification of that puzzle, including archived entries.
- For a disqualification, run `python3 -m tools.manage disqualify ID "Reason and issue URL"`. Check the restored scores and archive.
- For a simulator upgrade, update `simulator.sha` to a reviewed full commit and run `python3 -m tools.manage reverify`. Submit the pin, receipts and all frontier changes in one migration commit through a maintainer PR.

## GitHub setup

Enable Actions and the accepted label. The Frontier workflow serializes changes to main. Its read-only job uses trusted code from main and runs the simulator in a networkless container with only the executable and save mounted. The publishing job checks the base commit, PR metadata, file and head again. A failed push or stale base requires a fresh run. Reopen or edit the PR to retry.

Keep force pushes and deletion disabled on main and allow the workflow to push canonical commits. The public repository requires an active Actions event policy for `.github/workflows/frontier.yml` allowing `pull_request_target`, `schedule` and `workflow_dispatch`. Never check out a contributor branch in a privileged job.
