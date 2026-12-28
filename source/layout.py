"""Where everything stands. Sizes and heights come from what the Blender scripts printed."""
import json,os,sys
W,D=18,16
o=[]
SAY={}
H=json.load(open('source/heights.json'))
def p(id,model,x,y,rot=4,name=None,seat=None,say=None):
    if not os.path.exists(f'assets/{model}.glb'):return
    w,d,h=H[model];e=dict(id=id,kind='model',model=model,x=x,y=y,rot=rot,name=name,width=w,depth=d,height=h,solid=True)
    if seat:e['seatHeight']=seat
    if say:e['trigger']=dict(when='interact',say=say)
    o.append(e)
o.append(dict(id='start',kind='spawn',x=0,y=13,rot=2,name='Entrance'))
p('greens','greens',0,1,2,name='Vegetables',say='Fresh today: tomatoes, carrots, lettuce and corn.')
p('fruitstand','fruitstand',2,1,2,name='Fruit',say='Crisp apples and sweet oranges.')
A={'gondola-a':('Aisle 1','Aisle 1: cereal, tins and jam.'),'gondola-b':('Aisle 2','Aisle 2: drinks, sauces and oil.'),'gondola-c':('Aisle 3','Aisle 3: household, pet food and paper.')}
for i,(y,m) in enumerate(((3,'gondola-a'),(6,'gondola-b'),(8,'gondola-c'))):
    p(f'{m}-1',m,4,y,name=A[m][0],say=A[m][1]);p(f'{m}-2',m,8,y,name=A[m][0],say=A[m][1])
p('trolleys','trolleys',0,7,name='Trolleys')
p('bakery','bakery',13,2,name='Bakery counter',say='Fresh out of the oven!')
p('freezer-1','freezer',14,5,name='Frozen food',say='Brrr. Ice cream or peas?');p('freezer-2','freezer',14,6,name='Frozen food',say='Brrr. Ice cream or peas?')
for i,x in enumerate((4,7,10)):p(f'till-{i+1}',f'till-{i+1}',x,11,2,name=f'Checkout {i+1}',say='Beep! Beep! Thank you, come again.')
p('bench','bench',14,9,name='Café bench',seat=.62)
p('table-1','table',14,11,name='Café table');p('table-2','table',16,11,name='Café table')
for i,(x,y) in enumerate(((13,11),(15,11),(14,12),(16,12))):p(f'stool-{i+1}','stool',x,y,name='Stool',seat=.72)
p('flowers','flowers',1,15,name='Flowers',say='A bunch for somebody nice.')
p('gumball','gumball',12,15,name='Gumball machine',say='Clunk... a green one!')
p('cart-1','cart',2,11,2,name='Trolley to sit in',seat=.62);p('cart-2','cart',12,8,4,name='Trolley to sit in',seat=.62)
p('tree-1','tree',17,0,name='Plant');p('tree-2','tree',17,15,name='Plant')
json.dump(dict(format='loaded-studio/1',title='Supermarket',slug='supermarket',description='A real supermarket: numbered aisles, chillers, fresh fruit, a bakery, frozen food, three checkouts, and trolleys you can sit in.',mode='room',seconds=90,points=25,palette='honey',surface='checker',skyline=not os.path.exists('assets/room.glb'),**({'shell':'room'} if os.path.exists('assets/room.glb') else {}),rows=['0'*W]*D,people=['lioness','rook','sola'],objects=o,category='room'),open('world.json','w'),indent=2,ensure_ascii=False)
