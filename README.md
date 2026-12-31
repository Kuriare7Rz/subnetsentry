# SubnetSentry

Some subnets have emissions and no working API. Some have a repo nobody has touched in months. Finding that out today means opening a dozen tabs per subnet.

SubnetSentry scores all 147 subnets from live public data and puts the weakest first. One command, or open the dashboard.

## Run it

```
python3 sentry.py          # weakest 25, strongest 10
python3 sentry.py --json   # every subnet, machine readable
```

No keys. No installs. Python 3 standard library only.

Dashboard: https://kuriare7rz.github.io/subnetsentry/

## What the score counts

Active lifecycle (25). Integration readiness (20). Official API surfaces (15). Docs, source repo, website, contact (5 each). Registry gaps (10, minus 2 per gap). Repo pushed in the last 30 days (10). Unreachable repo costs 10.

Every flag prints next to the score, so a subnet owner can see the exact fix. "No docs, no official API, repo quiet 140d" is a to-do list, not a verdict.

## Data

Read-only registry at api.metagraph.sh, fetched live on every run. Scores move when the subnet does. Nothing is cached in this repo.

## Who pays for this later

Subnet owners who want a weekly flag report before validators notice. API users who need a health filter before routing calls to a subnet. The free CLI stays free.

## Built for

2026 Bittensor Global Hackathon, Track 2: Tools and Infrastructure. New code, written during the hackathon window.
