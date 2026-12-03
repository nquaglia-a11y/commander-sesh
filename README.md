# Commander Sesh Leaderboard (public, read-only)

Static copy of the Commander Sesh leaderboard, hosted free on GitHub Pages.
Games are added in the Claude artifact; this site shows the latest published snapshot.

## Republish after new games
1. In the Claude artifact, refresh `snapshot.json` from the database (Claude does this after each batch).
2. Copy the new `snapshot.json` (and any new `art/*.webp`, plus `leaderboard.html` if the page changed) into a source folder.
3. Run `./publish.sh <source-folder>` — it rebuilds `index.html`, copies the data and art, commits and pushes. Pages updates in about a minute.
