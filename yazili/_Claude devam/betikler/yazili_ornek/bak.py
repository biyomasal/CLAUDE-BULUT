import sys,glob,pymupdf as f
from PIL import Image
s=sys.argv[1]
for p in sorted(glob.glob(f'cikti/{s}/*.pdf')):
    d=f.open(p); n=len(d); k=p[-5]; W=560; m=Image.new('RGB',(W*4,((n+3)//4)*800),'gray')
    for i,g in enumerate(d): x=g.get_pixmap(matrix=f.Matrix((W-8)/g.rect.width,(W-8)/g.rect.width)); m.paste(Image.frombytes('RGB',(x.width,x.height),x.samples),((i%4)*W,(i//4)*800))
    m.save(f'../g/o{s}_{k}.png'); c=next(i for i,g in enumerate(d) if 'ÖĞRENME ÇIKTILARI VE' in g.get_text()); print(s,'senaryo',k,'sayfa',n,'soru sayfası',c)
