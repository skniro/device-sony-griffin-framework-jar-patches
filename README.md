# device-sony-griffin-framework-jar-patches

Unified smali patches, repackaging scripts, and Style Cover AOD daemon for system framework & Sony JARs on `device-sony-griffin` Android 14 port (`64.2.A.2.265` baseline).

## Contents

- `patches/framework/`
  - `classes_griffin.patch` — `IPackageManager` 4-arg default compatibility method (fixes `CoverApp2` crash in `system_server`), `IActivityTaskManager`, etc.
  - `classes2_griffin.patch` — `AudioManager` (Dolby/360 Upmix/`somc_audio_current_mode` cross-process sync for `AudioModeProvider`), `AudioEffect`, `AmbientDisplayConfiguration`.
  - `classes3_griffin.patch` — `Build.isBuildConsistent()` & `PowerManager` fixes.
  - `IPackageManager_patched.smali` — Standalone reference smali for the 4-arg `setComponentEnabledSetting` default method.
- `patches/services/`
  - `classes2_griffin.patch` — `PowerManagerService.isSleepStateByLid() -> false`, `PhoneWindowManager.applyLidSwitchState()` (flags `1 -> 0` allowing AOD/doze on cover close), `ShutdownThread`.
- `patches/sony-jars/`
  - `misctasdklibrary.patch` — `jp.co.sony.mc.misctasdklibrary.jar` MiscTA HIDL compatibility for `ServiceMenu`.
  - `simlock_info.patch` — `com.sonymobile.simlock.info.jar` SimLock HIDL compatibility.
  - `camera_addon_impl.patch` — `com.sonymobile.camera.addon_impl.jar` addon return target → `PhotoProActivity`.
- `cover-aod-daemon/` — `cover_aod_daemon.sh`, `cover_aod_daemon.rc`, `cover_pref_sync.sh` (inotify + double-tap wake bridge for Style Cover AOD).
- `scripts/` — Smali patching and JAR repacking scripts.

> Proprietary `.jar` and `.dex` files are excluded via `.gitignore`. Extract baseline JARs from XQ-CT72 `64.2.A.2.265` (or merge `64.2.A.2.272`), decompile via `baksmali`, apply patches, recompile with `smali`, and store `classes*.dex` uncompressed (`ZIP_STORED`) inside the JARs.
