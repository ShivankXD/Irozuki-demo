import sys, pypdfium2 as pdfium
src, idx, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
img = pdfium.PdfDocument(src)[idx-1].render(scale=1.6).to_pil().convert('RGB')
img.save(out)
print(out, img.size)
