import json
W,D=16,14
o=[]
def p(id,kind,x,y,rot=4,name=None,**k): o.append(dict(id=id,kind=kind,x=x,y=y,rot=rot,name=name or id.replace('-',' ').capitalize(),**k))
p('start','spawn',0,10,2,'Spawn')
for r,y in enumerate((3,6)):
    for i in range(4): p(f'shelf-{r}-{i}','shelves',2+i,y)
p('fruit','table',8,5); p('bakery','bar',11,2); p('till-1','bar',3,9); p('till-2','bar',3,12)
p('bench','booth',12,5); p('stool-1','stool',11,7); p('stool-2','stool',13,7); p('stool-3','stool',15,7)
for i,(x,y) in enumerate(((0,0),(15,0),(0,13),(15,13))): p(f'palm-{i}','palm',x,y)
json.dump(dict(format='loaded-studio/1',title='Moonmelon Market',slug='moonmelon-market',description='A late-night supermarket with a mountain of fruit, glowing fridges, warm bread and a trolley you can sit in.',mode='room',seconds=90,points=25,palette='honey',surface='checker',skyline=True,rows=['0'*W]*D,objects=o,category='room'),open('world.json','w'),indent=2)
