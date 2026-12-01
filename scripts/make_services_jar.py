import zipfile, sys

src = "/mnt/e/j9110/work/tmp/services_orig.jar"
out = "/mnt/e/j9110/work/tmp/services_patched_lid.jar"
newdex = "/mnt/e/j9110/work/tmp/services_classes2_new.dex"

zin = zipfile.ZipFile(src)
zout = zipfile.ZipFile(out, "w")
for item in zin.infolist():
    if item.filename == "classes2.dex":
        continue
    data = zin.read(item.filename)
    zi = zipfile.ZipInfo(item.filename, date_time=item.date_time)
    zi.compress_type = item.compress_type
    zi.external_attr = item.external_attr
    zi.internal_attr = item.internal_attr
    zi.create_system = item.create_system
    zout.writestr(zi, data)
zi = zipfile.ZipInfo("classes2.dex", date_time=(2026, 11, 18, 0, 0, 0))
zi.compress_type = zipfile.ZIP_STORED
zi.external_attr = 0o644 << 16
zout.writestr(zi, open(newdex, "rb").read())
zout.close()
print("wrote", out)
print("entries:", len(zipfile.ZipFile(out).namelist()))
