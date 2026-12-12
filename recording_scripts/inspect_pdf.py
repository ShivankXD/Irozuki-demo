import sys, pypdfium2 as pdfium, numpy as np
for p in sys.argv[1:]:
    d = pdfium.PdfDocument(p); n = len(d)
    out=[]
    for i in sorted(set([0, 1, n//2, n-1])):
        pg = d[i]; w,h = pg.get_size()
        a = np.asarray(pg.render(scale=0.4).to_pil().convert('RGB')).astype(int)
        sat = (a.max(2)-a.min(2)).mean()
        out.append(f"p{i+1}:{int(w)}x{int(h)} sat={sat:.1f}")
    print(p.split('/')[-1], n, 'pages |', ' '.join(out))
