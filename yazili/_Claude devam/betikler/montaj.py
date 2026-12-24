import sys,glob,re
from PIL import Image
for g in sys.argv[1].split(','):
    f=sorted(glob.glob(f'r{g}/*.PNG'),key=lambda p:int(re.findall(r'(\d+)\.PNG',p)[0]))
    for k in range(0,len(f),12):
        m=Image.new('RGB',(1980,1500),(60,60,60))
        for i,p in enumerate(f[k:k+12]): m.paste(Image.open(p).convert('RGB').resize((655,369)),(i%3*661,i//3*375))
        m.save(f'q{g}_{k//12}.png')
    print(g,len(f))
