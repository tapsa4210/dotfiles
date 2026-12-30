# Void maintenance and recovery

Run these commands as your desktop user. The four scripts live in `~/.config/scripts`. Zsh provides aliases on Void.

## Upgrade the maintenance tools

From the repository root, run `python3 install-tools.py check`, then `python3 install-tools.py apply`. The installer recognizes the original Void alias line and the 1.5 alias pair. It also repairs missing owner execute bits. Open a fresh terminal after applying changes. Desktop files are installed separately as described in [the installation guide](install.md).

Use `python3 install-tools.py undo` to restore the previous files and permissions. Undo checks the resolved destinations, contents and modes before editing anything. If it reports a conflict, review your local changes first. Interrupted operations keep a recovery copy under `${XDG_STATE_HOME:-$HOME/.local/state}/kaamos/maintenance-1.5.1`. Retry undo after resolving any conflicts. Older `maintenance-1.5` backups lack destination records and are left untouched for manual recovery.

## Before changing anything

Run `health --full` for service and package checks. Both health modes print runit status and wait up to five seconds for services to reach their requested state. Intentionally stopped services can be healthy. Review the printed kernel taint value separately. Run `snapshot` and keep a copy off the laptop. The ZIP is **private and unencrypted**. Scripts can contain credentials. Never commit it.

Extract the ZIP into an empty directory, run `sha256sum --strict -c SHA256SUMS` there and read the recovery notes. Check skipped paths and symlink records before merging. Names containing control characters are reported in `notes.txt` and skipped. Restore the history from `home/.local/state/kaamos/wallpapers` to `${XDG_STATE_HOME:-$HOME/.local/state}/kaamos/wallpapers`. Back up personal files, app data, custom wallpaper images, boot images and source trees separately.

## Choose an update

```sh
update --dry-run
update --skip-spotify --skip-vesktop   # XBPS only
```

A plain `update` (also `up`) attempts all three stages. Ordinary failures, including a refused Git fast-forward, leave the remaining stages enabled and produce a nonzero final result. A concurrent run exits with status 75.

1. With a checkout in `~/void-packages`, the Spotify stage pulls fast-forward only, updates the bootstrap and builds Spotify. XBPS needs the local nonfree repository configured to pick up that build. Review the checkout before trusting its packages.
2. The system stage runs `sudo xbps-install -Su`.
3. The Vesktop stage can install Vesktop even on a fresh machine. It builds upstream source with Git, Node.js and pnpm under your user account. Existing installations require GNU mv with `--exchange` and filesystem support. Close Vesktop first. Use `update --rollback-vesktop` to exchange the current installation with its saved predecessor.

Use `--skip-system`, `--skip-spotify` and `--skip-vesktop` to select stages. The updater does not merge dotfiles or rebuild a custom kernel.

Vesktop upgrades keep `vesktop.previous` intact until the new installation is active. If saving the displaced installation fails, the updater tries to swap it back. If that also fails, keep the reported `.vesktop-build.*` directory. Inspect `src/dist/linux-unpacked/.version` inside it alongside the active and previous installations before retrying. An uncatchable interruption, such as a power loss, can also leave a build directory behind.

## Cleanup

`cleanup` previews cache changes. XBPS can print “Removed” in preview mode. `cleanup --apply` cleans obsolete XBPS cache entries and prunes the pnpm store when available. Orphans are reported for manual review. Keep any packages you need for offline recovery.

## Offline checks

From the repository root run the following as a regular user with Bash, Python 3, Zsh, Git, jq, unzip, flock, procps and recent GNU coreutils. The fixtures use temporary home directories, local Git repositories and simulated package, service and desktop commands.

```sh
tests/toolkit
tests/desktop
tests/update --require-exchange
```

Use `tests/update --portable` on a system without `mv --exchange`. CI runs both modes and requires the rollback tests to pass.
