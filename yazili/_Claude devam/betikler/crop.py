import fitz,sys
from PIL import Image
S=sys.argv[1]; A,B,C='2023-2024','2024-2025','2026-2027'
P={'canlilar':(9,A,1,2,8,155,171,407,269),'ciftlik':(9,C,1,1,4,77,143,445,269),'organ':(9,A,1,1,5,128,182,442,368),
'petri1':(10,C,1,1,1,50,268,476,396),'petri2':(10,C,1,1,1,100,470,410,566),'elodea':(10,C,1,1,2,68,144,456,297),'kart':(10,C,1,1,3,58,96,457,325),
'isik':(12,A,2,1,6,86,189,498,352),'fare':(12,A,2,1,8,154,458,429,556),'hayvan':(10,A,2,2,16,94,452,466,577),'kirec':(12,A,2,1,20,85,182,494,292),
'seftali':(11,C,1,1,2,72,150,495,429),'bitki5':(11,C,1,1,4,54,80,512,501),'went':(11,C,1,1,5,55,220,511,489),'beyin':(11,A,1,1,4,88,190,484,303),
'noron':(11,A,1,1,10,210,170,368,365),'refleksbeyin':(11,B,1,1,3,133,208,340,356),'mercek':(11,B,1,1,5,186,443,314,550),'yay':(11,A,1,2,11,124,402,460,553),'iskelet':(11,A,1,2,12,222,408,347,620)}
I=[]
for k,(c,y,d,z,p,*r) in P.items():
    pg=fitz.open(f'{c}/Biyoloji {c} - {y} - {d}. Dönem {z}. Yazılı.pdf')[p-1]
    x=pg.get_pixmap(dpi=260,clip=fitz.Rect(*[v*72/68 for v in r])+(pg.rect.x0,pg.rect.y0,pg.rect.x0,pg.rect.y0)); x.save(f'{S}/ppt/{k}.png')
    im=Image.frombytes('RGB',(x.width,x.height),x.samples); im.thumbnail((400,300)); I.append(im)
m=Image.new('RGB',(2000,1200),(90,90,90))
for n,i in enumerate(I): m.paste(i,(n%5*400,n//5*300))
m.save(S+'/ppt/crops.png')
