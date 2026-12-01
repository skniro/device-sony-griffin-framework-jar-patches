import zipfile
src = r"E:\j9110\StyleCover\artifacts\framework_patched_v2.jar"
out = r"E:\j9110\StyleCover\artifacts\framework_patched_v3.jar"
repl_path = r"E:\j9110\work\tmp\classes2_v3.dex"
newdex = open(repl_path, "rb").read()
with zipfile.ZipFile(src) as zin, zipfile.ZipFile(out, "w") as zout:
    for info in zin.infolist():
        data = newdex if info.filename == "classes2.dex" else zin.read(info.filename)
        zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
        zi.compress_type = info.compress_type
        zi.external_attr = info.external_attr
        zi.create_system = info.create_system
        zout.writestr(zi, data)
print("wrote", out)
with zipfile.ZipFile(out) as z:
    for i in z.infolist():
        if i.filename.startswith("classes"):
            print(" ", i.filename, "stored" if i.compress_type == 0 else "deflated", i.file_size)
