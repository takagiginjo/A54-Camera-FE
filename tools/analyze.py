import argparse, hashlib, pathlib, re, zipfile
p = argparse.ArgumentParser()
p.add_argument("apk", nargs="+")
a = p.parse_args()
pattern = re.compile(rb"[A-Za-z0-9_$./-]{5,200}")
keywords = ("hdr10", "dynamic_range", "jpegquality", "jpeg_quality", "sharpen", "denoise", "noise_reduction", "bitrate", "night_shot", "tone_mapping")
for name in a.apk:
    path = pathlib.Path(name)
    print(f"\n{path.name}: SHA256 {hashlib.sha256(path.read_bytes()).hexdigest()}")
    with zipfile.ZipFile(path) as z:
        for entry in z.namelist():
            if re.fullmatch(r"classes\d*\.dex", entry):
                strings = {s.decode("ascii") for s in pattern.findall(z.read(entry))}
                print(entry)
                for s in sorted(strings):
                    if any(k in s.lower() for k in keywords):
                        print(" ", s)
