import sys, pypdfium2 as pdfium
src, dst, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
d = pdfium.PdfDocument(src); o = pdfium.PdfDocument.new(); o.import_pages(d, list(range(a-1, b))); o.save(dst)
