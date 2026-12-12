import sys, pypdfium2 as pdfium
from PIL import Image
a=pdfium.PdfDocument(sys.argv[1])[int(sys.argv[3])].render(scale=0.8).to_pil().convert('RGB')
b=pdfium.PdfDocument(sys.argv[2])[int(sys.argv[3])].render(scale=0.8).to_pil().convert('RGB').resize(a.size)
c=Image.new('RGB',(a.width*2,a.height)); c.paste(a,(0,0)); c.paste(b,(a.width,0)); c.save(sys.argv[4])
