"""Reads the real height of every model, so that nothing is stretched."""
import json,struct,glob,os
T={'fruit':(3,3),'gondola-a':(4,1),'gondola-b':(4,1),'gondola-c':(4,1),'fruitstand':(4,1),'till-3':(3,1),'greens':(4,1),'till-1':(3,1),'till-2':(3,1),'bakery':(4,1),'freezer':(3,1),'bench':(3,1),'trolleys':(1,3),'flowers':(2,1)};H={}
for f in glob.glob('assets/*.glb'):
    n=os.path.basename(f)[:-4]
    if n=='room':continue
    d=open(f,'rb').read();j=json.loads(d[20:20+struct.unpack('<I',d[12:16])[0]]);A=[j['accessors'][p['attributes']['POSITION']] for m in j['meshes'] for p in m['primitives']]
    lo=[min(a['min'][i] for a in A) for i in range(3)];hi=[max(a['max'][i] for a in A) for i in range(3)];w,dp=T.get(n,(1,1));print(n,[round(b-a,2) for a,b in zip(lo,hi)],len(d)//1024,'KB')
    H[n]=[w,dp,round((hi[1]-lo[1])/.81650,3)]
json.dump(H,open('source/heights.json','w'))
