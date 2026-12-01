import sys, re

SVC = "/mnt/e/j9110/work/tmp/svc_smali"
PMS = SVC + "/com/android/server/power/PowerManagerService.smali"
PWM = SVC + "/com/android/server/policy/PhoneWindowManager.smali"

# 1) isSleepStateByLid -> always false
s = open(PMS).read()
start = s.index(".method public final isSleepStateByLid()Z")
end = s.index(".end method", start) + len(".end method")
new = """.method public final isSleepStateByLid()Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method"""
s = s[:start] + new + s[end:]
open(PMS, "w").write(s)
print("PMS patched: isSleepStateByLid -> false")

# 2) applyLidSwitchState: pass flags=0 (allow doze/AOD) instead of 1 (NO_DOZE)
s = open(PWM).read()
old = """    const/4 v0, 0x3

    invoke-virtual {p0, v2, v3, v0, v1}, Lcom/android/server/policy/PhoneWindowManager;->sleepDefaultDisplay(JII)V"""
new = """    const/4 v0, 0x3

    const/4 v1, 0x0

    invoke-virtual {p0, v2, v3, v0, v1}, Lcom/android/server/policy/PhoneWindowManager;->sleepDefaultDisplay(JII)V"""
n = s.count(old)
if n != 1:
    print("ERROR: pattern count =", n)
    sys.exit(1)
s = s.replace(old, new)
open(PWM, "w").write(s)
print("PWM patched: lid sleep flags 1 -> 0")
