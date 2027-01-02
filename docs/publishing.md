# How a version is published

[Back to the overview](../README.md) · For maintainers

A version is a folder with its three packages, `SHA256SUMS.txt` and `notes.md`. Changing the number in `VERSION` on `main` publishes that folder as a release.

From 0.7.0 on, installed copies update themselves. The job signs each package with the `UPDATE_KEY` secret and writes `update-<system>.json`. Copy `CHANGELOG.md` and `update-key.txt` from the app's code with each version. The "Show the public key" job prints what belongs in `update-key.txt`.

When a version changes what people see, update the [user guide](user-guide.md) and its pictures too.
