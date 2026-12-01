#!/system/bin/sh
# Sync CoverApp2's screen_off_status preference to Settings.Global lid_behavior
PREF=/data/user_de/0/com.sonymobile.coverapp2/shared_prefs/com.sonymobile.coverapp2_preferences.xml

v=$(awk -F'"' '/screen_off_status/ {print $4; exit}' "$PREF" 2>/dev/null)
[ -z "$v" ] && v=true
if [ "$v" = "true" ]; then want=1; else want=0; fi
cur=$(settings get global lid_behavior 2>/dev/null)
if [ "$cur" != "$want" ]; then
  settings put global lid_behavior "$want"
fi
