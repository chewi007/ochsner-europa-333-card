# HACS default catalog submission

Official instructions: https://www.hacs.xyz/docs/publish/include/ .

- Ensure public repository, description, topics, enabled issues, recognized MIT license, README screenshots and hacs.json.
- Run both workflows; HACS validation must pass without ignores. Publish a full GitHub release after successful checks and attach europa-333-control.js.
- Verify v0.9.0 installation/update in HA. Fork https://github.com/hacs/default using your personal account; create a new branch from master. Edit `plugin`, add `"chewi007/ochsner-europa-333-card"` alphabetically with valid JSON commas. Open a PR against hacs/default master, allow maintainer edits, complete its template truthfully. Hassfest is for integrations, not dashboard cards.
- Inclusion is subject to HACS review; it may take months. Do not claim default catalog listing until merged.
