# Bronze layer

Bronze is evidence. Fetch script writes source snapshots.
Manifest records file, bytes, SHA256. Pipeline reads bronze,
never edits it. If a source changes, hash and row counts change
before any headline changes. That is the control.
