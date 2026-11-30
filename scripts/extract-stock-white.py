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

def material(nm):
    s=nm.lower()
    if 'soft' in s or 'sole' in s or 'tire' in s or 'tyre' in s: return 'TPU'  # beak, soles, (roller tires)
    # load-bearing / impact-prone -> PETG (tougher, less brittle, more heat-resistant)
    if any(w in s for w in ('leg','hip','ankle','foot')): return 'PETG'
    return 'PLA'
def color(nm):
    s=nm.lower()
    if 'noenoeil' in s or 'eye' in s: return 'Black'
    if 'soft' in s: return 'Orange'    # the beak (jaw_soft + soft_mouth_top)
    if 'tire' in s or 'tyre' in s: return 'Black'  # roller tires (optional)
    if 'sole' in s: return 'White'     # soles — ask Jacco (grippy black is common)
    return 'White'
def write_stl(path,V,T):
    with open(path,'wb') as f:
        f.write(b'\0'*80); f.write(struct.pack('<I',len(T)))
        for a,b,c in T:
            f.write(struct.pack('<3f',0,0,0))
            for i in (a,b,c):
                x,y,z=V[i]; f.write(struct.pack('<3f',x,y,z))
            f.write(b'\0\0')

os.system('rm -rf '+OUT)
used={}; rows=[]
for K,name in names.items():
    if K not in obj_meshes: continue
    eng=strip_cjk_name(name) if name not in ('','1') else ''
    if not eng: eng='part_%s'%K
    mat=material(eng); col=color(eng)
    V=[];T=[];off=0
    for v,t in obj_meshes[K]:
        V+=v; T+=[(a+off,b+off,c+off) for a,b,c in t]; off+=len(v)
    d=os.path.join(OUT,mat,col); os.makedirs(d,exist_ok=True)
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
