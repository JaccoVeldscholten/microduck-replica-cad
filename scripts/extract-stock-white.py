import sys,os,re,struct,glob
import xml.etree.ElementTree as ET
WORK,OUT=sys.argv[1],os.path.expanduser(sys.argv[2])
CORE='{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
PROD='{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}'

CJK_MAP={'合体轮胎':'combined_tire','滑轮支架':'roller_support'}
def strip_cjk_name(nm):
    nm=re.sub(r'\.(stl|stp|step)$','',nm,flags=re.I)
    nm=re.sub(r'^\d+-?','',nm)            # drop leading numeric code "99-","1013"
    for cjk,en in CJK_MAP.items():
        if cjk in nm: return en
    nm=re.sub(r'-(FT|F)$','',nm)           # drop Feetech suffix
    nm=re.sub(r'(ankle_right)[^_]*1$',r'\1',nm)  # '1013ankle_right脚踝右1' -> ankle_right
    eng=re.sub(r'[一-鿿]+','',nm)
    eng=re.sub(r'[_\-]{2,}','_',eng).strip(' _-')
    return eng

# ---- 1) model_settings: top-level object id -> name (prefer source_file) ----
names={}
ms=ET.parse(os.path.join(WORK,'Metadata/model_settings.config')).getroot()
for o in ms.iter('object'):
    k=o.get('id'); nm=''; src=''
    for m in o.findall('metadata'):
        if m.get('key')=='name': nm=m.get('value') or ''
    for p in o.findall('part'):
        for m in p.findall('metadata'):
            if m.get('key')=='source_file' and m.get('value'): src=m.get('value'); break
        if src: break
    names[k]=src or nm   # source_file is the real part name

# ---- 2) mesh resources: parse every object_*.model, id -> (V,T) ----
def read_meshes(path):
    r=ET.parse(path).getroot(); res={}
    for obj in r.iter(CORE+'object'):
        mid=obj.get('id'); mesh=obj.find(CORE+'mesh')
        if mesh is None: continue
        vs=mesh.find(CORE+'vertices'); ts=mesh.find(CORE+'triangles')
        if vs is None or ts is None: continue
        V=[(float(v.get('x')),float(v.get('y')),float(v.get('z'))) for v in vs]
        T=[(int(t.get('v1')),int(t.get('v2')),int(t.get('v3'))) for t in ts]
        res[mid]=(V,T)
    return res
mesh_by_file={}   # path(relative like /3D/Objects/object_11.model) -> {id:(V,T)}
for mp in glob.glob(os.path.join(WORK,'3D/Objects/object_*.model')):
    rel='/3D/Objects/'+os.path.basename(mp)
    mesh_by_file[rel]=read_meshes(mp)

# ---- 3) 3dmodel.model: top-level object K -> component mesh files/ids ----
root=ET.parse(os.path.join(WORK,'3D/3dmodel.model')).getroot()
obj_meshes={}  # K -> list of (V,T)
for obj in root.iter(CORE+'object'):
    K=obj.get('id'); got=[]
    mesh=obj.find(CORE+'mesh')
    if mesh is not None:
        vs=mesh.find(CORE+'vertices'); ts=mesh.find(CORE+'triangles')
        if vs is not None and ts is not None:
            V=[(float(v.get('x')),float(v.get('y')),float(v.get('z'))) for v in vs]
            T=[(int(t.get('v1')),int(t.get('v2')),int(t.get('v3'))) for t in ts]
            got.append((V,T))
    comps=obj.find(CORE+'components')
    if comps is not None:
        for c in comps.findall(CORE+'component'):
            path=c.get(PROD+'path'); cid=c.get('objectid')
            if path and path in mesh_by_file and cid in mesh_by_file[path]:
                got.append(mesh_by_file[path][cid])
            else:
                # search any file for that id
                for f,d in mesh_by_file.items():
                    if cid in d: got.append(d[cid]); break
    if got: obj_meshes[K]=got

# build transforms: top-level object id -> 12-float 3MF matrix (plate orientation)
build_tf={}
_b=root.find(CORE+'build')
if _b is not None:
    for _it in _b.findall(CORE+'item'):
        _tf=_it.get('transform')
        if _tf: build_tf[_it.get('objectid')]=[float(x) for x in _tf.split()]
def apply_tf(V,m):
    return [(m[0]*x+m[3]*y+m[6]*z+m[9],
             m[1]*x+m[4]*y+m[7]*z+m[10],
             m[2]*x+m[5]*y+m[8]*z+m[11]) for (x,y,z) in V]
def zheight(V): zs=[p[2] for p in V]; return max(zs)-min(zs)
def normalize(V):  # drop to bed (minZ->0), centre XY on origin
    xs=[p[0] for p in V]; ys=[p[1] for p in V]; zs=[p[2] for p in V]
    cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2; mz=min(zs)
    return [(x-cx,y-cy,z-mz) for (x,y,z) in V]

def material(nm):
    s=nm.lower()
    # TPU accents: eye, beak (soft parts), soles
    # combined_tire: designer says TPU (README 2026-11-19)
    if any(w in s for w in ('noenoeil','eye','soft','sole','tire','tyre')): return 'TPU'
    return 'PETG'
def color(nm):
    s=nm.lower()
    # TPU accents in stock colours (adjustable)
    if 'noenoeil' in s or 'eye' in s: return 'Orange'   # Jacco 2026-12-01: TPU orange
    if 'sole' in s: return 'Yellow'
    if 'soft' in s: return 'Red'
    if 'tire' in s or 'tyre' in s: return 'Black'
    # PETG: thigh shells stay white
    if 'upper_leg' in s: return 'White'
    # PETG black = servo / mechanical brackets (black in the stock build)
    if any(w in s for w in ('motor_support','neck_pitch','hip','ankle','yaw',
                            'rigidity','bearing','roller_support','banana',
                            'power_support','tire','tyre','leg')):
        return 'Black'
    # PETG white = outer shells / body / head / neck covers / face / jaw / feet / trunk
    return 'White'
def write_stl(path,V,T):
    with open(path,'wb') as f:
        f.write(b'\0'*80); f.write(struct.pack('<I',len(T)))
        for a,b,c in T:
            f.write(struct.pack('<3f',0,0,0))
            for i in (a,b,c):
                x,y,z=V[i]; f.write(struct.pack('<3f',x,y,z))
            f.write(b'\0\0')

import shutil
for _d in ('PETG','TPU','_optioneel_rolschaats'): shutil.rmtree(os.path.join(OUT,_d),ignore_errors=True)
used={}; rows=[]
for K,name in names.items():
    if K not in obj_meshes: continue
    eng=strip_cjk_name(name) if name not in ('','1') else ''
    if not eng: eng='part_%s'%K
    mat=material(eng); col=color(eng)
    V=[];T=[];off=0
    for v,t in obj_meshes[K]:
        V+=v; T+=[(a+off,b+off,c+off) for a,b,c in t]; off+=len(v)
    # ALWAYS the designer's print orientation from the 3MF plate (never the raw CAD pose:
    # 'flattest' put parts on an edge/upside down -> floating parts). Supports are required
    # (designer: tree supports, 30deg threshold) -> slice with support=True.
    if K in build_tf:
        m=build_tf[K]; V=apply_tf(V,m)
        det=m[0]*(m[4]*m[8]-m[5]*m[7])-m[3]*(m[1]*m[8]-m[2]*m[7])+m[6]*(m[1]*m[5]-m[2]*m[4])
        if det<0: T=[(a,c,b) for a,b,c in T]
    V=normalize(V)
    sub=OUT
    if eng in ('combined_tire','roller_support'):      # rolschaats-variant, optioneel
        sub=os.path.join(OUT,'_optioneel_rolschaats')
    d=os.path.join(sub,mat,col); os.makedirs(d,exist_ok=True)
    key=(mat,col,eng); used[key]=used.get(key,0)+1
    fn=eng if used[key]==1 else '%s_%d'%(eng,used[key])
    write_stl(os.path.join(d,fn+'.stl'),V,T)
    rows.append((int(K),fn,mat,col,len(T)))
# ensure PETG folder exists
os.makedirs(os.path.join(OUT,'PETG','White'),exist_ok=True)
print('%-4s %-34s %-4s %-6s tris'%('id','file','mat','color'))
for K,fn,mat,col,tri in sorted(rows):
    print('%-4d %-34s %-4s %-6s %d'%(K,fn+'.stl',mat,col,tri))
print('\nTOTAL parts:',len(rows))
