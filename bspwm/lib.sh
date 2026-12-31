# shellcheck shell=sh
# Shared helpers, sourced by the bspwm and polybar scripts.
run_dir=${XDG_RUNTIME_DIR:-}
if [ -z "$run_dir" ]; then
  # Never write predictable file names straight into shared /tmp
  run_dir=/tmp/bspwm-$(id -u)
  mkdir -m 700 "$run_dir" 2>/dev/null
  [ -d "$run_dir" ] && [ ! -L "$run_dir" ] && [ -O "$run_dir" ] || exit 1
fi

# Flag file that marks a desktop as floating. $1: desktop name
float_flag() { echo "$run_dir/bspwm-float-$1"; }

focused_desktop() { bspc query -D -d focused --names; }

# The bar's children inherit this identifier. Scope cleanup and IPC to the
# current X display and bspwm socket, including any surviving subscribers.
bar_session="${DISPLAY:-}|${BSPWM_SOCKET:-}"
bar_pids() {
  pgrep -u "$(id -u)" -x "$1" | while read -r pid; do
    if grep -Fzxq -- "KAAMOS_BAR_SESSION=$bar_session" "/proc/$pid/environ" 2>/dev/null; then
      printf '%s\n' "$pid"
    fi
  done
}

# First bspwm window whose class matches the regex in $1
find_window() {
  xdotool search --class "$1" 2>/dev/null |
    while read -r w; do bspc query -N -n "$w.window" 2>/dev/null; done |
    head -n1
}

# Run one instance at a time (double key presses). The lock is released
# when the script exits, even if it is killed. $1: lock name
lock() {
  exec 9>"$run_dir/bspwm-$1.lock"
  flock -w 5 9 || exit 1
}
