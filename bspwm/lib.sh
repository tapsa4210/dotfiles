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

# The laptop stops charging at 97%, so this level and up is shown as 100%
full_at=96

# Real battery level $1 as the percentage shown to the user
shown_level() {
  s=$((($1 * 100 + full_at / 2) / full_at))
  [ "$s" -gt 100 ] && s=100
  echo "$s"
}
