# Reel downloads

Finished downloads of Reel, a YouTube desktop app built on Firefox ESR. Get the newest one from [Releases](https://github.com/hardtekpt/reel-downloads/releases/latest).

Reel is a personal project. It is not made or endorsed by YouTube, Google or Mozilla. "Reel" is a working name.

## How a version is published

A version is a folder with its three packages, `SHA256SUMS.txt` and `notes.md`. Changing the number in `VERSION` on `main` publishes that folder as a release.

From 0.7.0 on, installed copies update themselves. The job signs each package with the `UPDATE_KEY` secret and writes `update-<system>.json`. Copy `CHANGELOG.md` and `update-key.txt` from the app's code with each version. The "Show the public key" job prints what belongs in `update-key.txt`.
