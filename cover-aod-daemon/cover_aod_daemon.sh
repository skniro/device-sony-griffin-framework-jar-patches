#!/system/bin/sh
# J9110 A14 Style Cover bridge
# 1) Event-driven mirror: CoverApp2 screen_off_status -> Settings.Global lid_behavior
# 2) Wake the screen on kernel "double tap" events while dozing / asleep
# No periodic polling: inotifyd handles pref changes, dmesg -w blocks otherwise.

PREFDIR=/data/user_de/0/com.sonymobile.coverapp2/shared_prefs

/system/bin/sh /system/bin/cover_pref_sync.sh
inotifyd /system/bin/cover_pref_sync.sh "$PREFDIR:mnd" &

startup_uptime=$(cut -d. -f1 /proc/uptime 2>/dev/null)
[ -z "$startup_uptime" ] && startup_uptime=0
last=0

dmesg -w 2>/dev/null | while read -r line; do
  case "$line" in
    *"double tap"*)
      ts=${line#\[}
      ts=${ts%%\]*}
      ts=${ts%%.*}
      ts=$(echo "$ts" | tr -d ' ')
      case "$ts" in
        ''|*[!0-9]*) ts=$startup_uptime ;;
      esac
      if [ "$ts" -lt "$((startup_uptime - 2))" ]; then
        continue
      fi
      now=$(date +%s)
      if [ $((now - last)) -ge 2 ]; then
        last=$now
        state=$(dumpsys power 2>/dev/null | grep -o 'mWakefulness=[A-Za-z]*')
        case "$state" in
          *Dozing*|*Asleep*) input keyevent KEYCODE_WAKEUP ;;
        esac
      fi
      ;;
  esac
done
