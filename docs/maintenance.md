# Void maintenance and recovery

Run these as your desktop user. The four scripts live in `~/.config/scripts`. Zsh provides aliases on Void. To upgrade just the tools on a previous Kaamos installation with the original Void alias line, run `python3 install-tools.py check`, then `python3 install-tools.py apply`. Open a fresh terminal. Use `python3 install-tools.py undo` to restore saved files. Undo stops if it detects edited content.

## Before changing anything

Run `health --full` for service and package checks. Review the printed kernel taint value separately. Run `snapshot` and keep a copy off the laptop. The ZIP is **private and unencrypted**. Scripts can contain credentials. Never commit it.

Extract the ZIP into an empty directory, run `sha256sum -c SHA256SUMS` there and read the recovery notes. Check skipped paths and symlink records before merging. Back up personal files, app data, custom wallpapers, boot images and source trees separately.

## Choose an update

```sh
update --dry-run
update --skip-spotify --skip-vesktop   # XBPS only
```

A plain `update` (also `up`) attempts all three stages. Failed stages produce a nonzero result. A concurrent run exits with status 75.

1. With a checkout in `~/void-packages`, the Spotify stage pulls fast-forward only, updates the bootstrap and builds Spotify. XBPS needs the local nonfree repository configured to pick up that build. Review the checkout before trusting its packages.
2. The system stage runs `sudo xbps-install -Su`.
3. The Vesktop stage can install Vesktop even on a fresh machine. It builds upstream source with Git, Node.js and pnpm under your user account. Existing installations require GNU mv with `--exchange` and filesystem support. Close Vesktop first. Use `update --rollback-vesktop` to exchange the current installation with its saved predecessor.

Use `--skip-system`, `--skip-spotify` and `--skip-vesktop` to select stages. The updater does not merge dotfiles or rebuild a custom kernel.

## Cleanup

`cleanup` previews cache changes. XBPS can print “Removed” in preview mode. `cleanup --apply` cleans obsolete XBPS cache entries and prunes the pnpm store when available. Orphans are reported for manual review. Keep any packages you need for offline recovery.

## Offline checks

From the repository root run `tests/update` and `tests/toolkit` as a regular user with Bash, Python 3, Zsh, unzip and recent GNU coreutils. The fixtures use temporary home directories and stub external update commands.
