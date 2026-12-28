"""Where everything stands. Sizes and heights come from what the Blender scripts printed."""
import json,os,sys
W,D=16,14
o=[]
SAY={}
H=json.load(open('source/heights.json'))
def p(id,model,x,y,rot=4,name=None,seat=None,say=None):
    if not os.path.exists(f'assets/{model}.glb'):return
    w,d,h=H[model];e=dict(id=id,kind='model',model=model,x=x,y=y,rot=rot,name=name,width=w,depth=d,height=h,solid=True)
    if seat:e['seatHeight']=seat
    if say:e['trigger']=dict(when='interact',say=say)
    o.append(e)
o.append(dict(id='start',kind='spawn',x=0,y=10,rot=2,name='Entrance'))
p('fruit','fruit',8,4,name='Fruit mountain',say='Ripe tonight: oranges, apples, plums and moonmelons.')
p('gondola-a','gondola-a',2,2,name='Aisle A',say='Aisle A: cereal, soup and jam.')
p('gondola-b','gondola-b',2,5,name='Aisle B',say='Aisle B: lemonade, honey and pickles.')
p('greens','greens',0,1,2,name='Vegetable stand',say='Pulled from the ground this morning.')
p('trolleys','trolleys',0,6,name='Row of trolleys')
p('bakery','bakery',11,2,name='Bakery counter',say='Still warm! One melon bun, coming up.')
p('till-1','till-1',3,9,name='Checkout 1',say='Beep! Beep! Thank you, come again.')
p('till-2','till-2',3,12,name='Checkout 2',say='Beep! This one is on the house.')
p('freezer','freezer',8,9,name='Ice cream freezer',say='Brrr. Melon, lemon or blackberry?')
p('flowers','flowers',12,11,name='Flower stand',say='A bunch of peonies for somebody nice.')
p('bench','bench',13,5,name='Café bench',seat=.62)
p('table-1','table',13,7,name='Café table'); p('table-2','table',15,7,name='Café table')
for i,(x,y) in enumerate(((12,7),(14,7),(13,8),(15,8))):p(f'stool-{i+1}','stool',x,y,name='Melon stool',seat=.72)
p('gumball','gumball',15,11,name='Gumball machine',say='Clunk... a green one!')
for i,(x,y,r) in enumerate(((7,12,4),(10,12,2))):p(f'cart-{i+1}','cart',x,y,r,name='Trolley to sit in',seat=.62)
for i,(x,y) in enumerate(((0,0),(10,0),(0,13),(15,13))):p(f'tree-{i+1}','tree',x,y,name='Lemon tree')
json.dump(dict(format='loaded-studio/1',title='Moonmelon Market',slug='moonmelon-market',description='A late-night supermarket with a mountain of fruit, glowing fridges, warm bread and a trolley you can sit in.',mode='room',seconds=90,points=25,palette='honey',surface='checker',skyline=not os.path.exists('assets/room.glb'),**({'shell':'room'} if os.path.exists('assets/room.glb') else {}),rows=['0'*W]*D,people=['lioness','rook'],objects=o,category='room'),open('world.json','w'),indent=2,ensure_ascii=False)
