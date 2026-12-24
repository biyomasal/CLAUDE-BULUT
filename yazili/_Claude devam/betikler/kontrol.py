"""python kontrol.py <sınıf> <YAZILI klasörü>: işaretlenecek sözler PDF'de var mı, cevaplar kutusuna sığıyor mu?"""
import sys; SIN=int(sys.argv[1]); KOK=sys.argv[2]
import importlib; I=importlib.import_module(f'icerik{SIN}'); from ortak import *
import os; from PIL import Image,ImageDraw
hata=0
for i,q in enumerate(I.SORULAR):
    pg=sayfa(KOK,SIN,q['pdf']); K=q['kirp']; print(i,q['kod'],q['soru'],q['tip'],'ölçek %.2f'%min(1440/(K[2]-K[0]),900/(K[3]-K[1])),'no kapat:',len(numaralar(pg,K)))
    for m in q['sari']+q['kok']:
        r=pg.search_for(m,clip=pymupdf.Rect(K))
        if len(r)!=1: print('   ???',repr(m),len(r)); hata+=1
    for k,m,b in q.get('cevap',[]):
        a=[]
        for arg in (('ElYazisi.ttf',),('ComicRelief-Regular.ttf','ComicRelief-Bold.ttf',1.3)):
            try: a.append(yerlesim(k,m,b,*arg)[0])
            except SystemExit: a.append(0); hata+=1
        print('   ',b,a, '  KÜÇÜK' if min(a)<b-2.5 else '')
print(len(I.SORULAR),sum(q['tip']=='soru' for q in I.SORULAR),'hata',hata)
