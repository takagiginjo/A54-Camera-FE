import pathlib, re, sys, json
root = pathlib.Path(sys.argv[1])
rx = re.compile(r'hdr10|hdr10p|dynamic.range|jpeg.?quality|videoencodingbitrate|high.bitrate|sharpen|noise.?reduction', re.I)
results = []
for p in sorted(root.rglob('*.smali')):
    s = p.read_text(errors='replace')
    for m in re.finditer(r'^\.method\s+([^\n]+)\n(.*?)^\.end method', s, re.M|re.S):
        hits = sorted(set(x.group(0) for x in rx.finditer(m.group(0))))
        if not hits: continue
        body = m.group(2)
        results.append(dict(file=str(p.relative_to(root)), method=m.group(1), hits=hits, branches=len(re.findall(r'^\s*if-',body,re.M)), returns=re.findall(r'^\s*(return[-\w]*)(?:\s|$)',body,re.M), calls=re.findall(r'^\s*invoke-\S+\s+\{[^}]*\},\s*(\S+)',body,re.M)))
print(json.dumps(results,indent=2))
