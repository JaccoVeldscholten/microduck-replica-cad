import struct,sys,os,glob
BEDW,BEDD,GAP,MARGIN=230,250,6,8
def read_stl(p):
    f=open(p,'rb');f.read(80);n=struct.unpack('<I',f.read(4))[0]
    V=[];T=[]
    for _ in range(n):
        f.read(12);tri=[]
        for _ in range(3):
            x,y,z=struct.unpack('<3f',f.read(12));tri.append((x,y,z))
        f.read(2)
        o=len(V);V+=tri;T.append((o,o+1,o+2))
    return V,T
def bbox(V):
    xs=[p[0] for p in V];ys=[p[1] for p in V]
    return min(xs),max(xs),min(ys),max(ys)
def write_stl(p,V,T):
    with open(p,'wb') as f:
        f.write(b'\0'*80);f.write(struct.pack('<I',len(T)))
        for a,b,c in T:
            f.write(struct.pack('<3f',0,0,0))
            for i in (a,b,c):
                x,y,z=V[i];f.write(struct.pack('<3f',x,y,z))
            f.write(b'\0\0')

files=sys.argv[2:]
out=sys.argv[1]
parts=[]
for fp in files:
    V,T=read_stl(fp);x0,x1,y0,y1=bbox(V)
    parts.append({'name':os.path.basename(fp),'V':V,'T':T,'w':x1-x0,'d':y1-y0,'x0':x0,'y0':y0})
# shelf pack, tallest(deepest) first
parts.sort(key=lambda p:-p['d'])
cx=MARGIN;cy=MARGIN;rowd=0
beds=[[]]
for p in parts:
    if cx+p['w']>BEDW-MARGIN:          # new row
        cx=MARGIN;cy+=rowd+GAP;rowd=0
    if cy+p['d']>BEDD-MARGIN:          # new bed
        beds.append([]);cx=MARGIN;cy=MARGIN;rowd=0
    # translate so its min corner sits at (cx,cy)
    dx=cx-p['x0'];dy=cy-p['y0']
    beds[-1].append((p,dx,dy))
    cx+=p['w']+GAP;rowd=max(rowd,p['d'])
# write each bed, centred on origin
for bi,bed in enumerate(beds,1):
    allV=[];allT=[];names=[]
    for p,dx,dy in bed:
        off=len(allV)
        allV+=[(x+dx,y+dy,z) for (x,y,z) in p['V']]
        allT+=[(a+off,b+off,c+off) for a,b,c in p['T']]
        names.append(p['name'].replace('.stl',''))
    xs=[v[0] for v in allV];ys=[v[1] for v in allV]
    cxx=(min(xs)+max(xs))/2;cyy=(min(ys)+max(ys))/2
    allV=[(x-cxx,y-cyy,z) for (x,y,z) in allV]
    w=round(max(xs)-min(xs),1);d=round(max(ys)-min(ys),1)
    fn=f'{out}_{bi}.stl' if len(beds)>1 else f'{out}.stl'
    write_stl(fn,allV,allT)
    print(f'{fn}: {len(bed)} parts, footprint {w}x{d} mm, fits={w<=BEDW and d<=BEDD}')
    print('   ',', '.join(names))
