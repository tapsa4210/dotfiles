# shellcheck shell=sh
# Shared helpers, sourced by the bspwm and polybar scripts.
run_dir=${XDG_RUNTIME_DIR:-/tmp}

# Flag file that marks a desktop as floating. $1: desktop name
float_flag() { echo "$run_dir/bspwm-float-$1"; }

focused_desktop() { bspc query -D -d focused --names; }

# First bspwm window whose class matches the regex in $1
find_window() {
  xdotool search --class "$1" 2>/dev/null |
    while read -r w; do bspc query -N -n "$w.window" 2>/dev/null; done |
    head -n1
}
