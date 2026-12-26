"""生成建筑、植物、场地和标识图集。请从根目录运行 rebuild.py。"""
from PIL import Image,ImageDraw,ImageFont
import numpy as np
import os,random
from pathlib import Path
from math import sin,cos,pi,sqrt,atan2
from collections import defaultdict
from functools import lru_cache
BUILD = Path(__file__).resolve().parents[1] / 'build'
BUILD.mkdir(exist_ok=True)
random.seed(71)
rand=random.uniform
choice=random.choice
atlas=Image.new('RGBA',(4096,4096))
ax=ay=ah=0
def pack(im):
    global ax,ay,ah
    w,h=im.size
    if ax+w+8>4096:
        ax=0
        ay+=ah+8
        ah=0
    assert ay+h+8<4096
    atlas.paste(im,(ax+3,ay+3))
    u,v=(ax+3.5)/4096,(ay+3.5)/4096
    ax+=w+8
    ah=max(h,ah)
    return (u,v,u+(w-1)/4096,v+(h-1)/4096)
def font(sz=90,name='simkai.ttf'):
    # 优先使用原工程字体。其他平台可将所需字体放在 CAMPUS_FONT_DIR。
    directory = Path(os.environ.get('CAMPUS_FONT_DIR', Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'))
    for path in (directory / name, directory / 'NotoSansCJK-Regular.ttc',
                 Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'),
                 Path('/System/Library/Fonts/PingFang.ttc')):
        if path.is_file():
            return ImageFont.truetype(str(path), sz)
    raise FileNotFoundError(f'缺少字体 {name}，请检查 CAMPUS_FONT_DIR 或使用 NotoSansCJK-Regular.ttc。')
def label(s,vert=False,style='STXINGKA.TTF',size=114):
    f=font(size,style)
    w,h=(size+10,(size+12)*len(s)) if vert else (round(f.getlength(s))+18,size+18)
    im=Image.new('RGBA',(w,h))
    d=ImageDraw.Draw(im)
    if vert:
        for i,t in enumerate(s):
            d.text((w/2,(i+.5)*(size+12)),t,anchor='mm',font=f,fill='white',stroke_width=1)
    else:d.text((w/2,h/2),s,anchor='mm',font=f,fill='white',stroke_width=1)
    return pack(im)
def seal():
    im=Image.new('RGBA',(512,512))
    d=ImageDraw.Draw(im)
    for j,c in [(0,'#fbf3d9'),(6,'#82142d'),(10,'#fff5e1'),(54,'#a51537'),(63,'#fff9d9'),(66,'#a51537')]:
        d.ellipse((j,j,511-j,511-j),fill=c)
    d.text((256,246),'启臻',font=font(178,'STXINGKA.TTF'),anchor='mm',fill='#fff5de')
    for i,t in enumerate('南宫市启臻高级中学'):
        a=(i-4)*.282
        d.text((256+221*sin(a),256-221*cos(a)),t,anchor='mm',font=font(31),fill='#811131')
    d.text((256,468),'Q I Z H E N',font=font(24,'arialbd.ttf'),anchor='mm',fill='#841232')
    return pack(im)
logo=seal()
def ticket():
    w,h=2048,685
    im=Image.new('RGBA',(w,h),'#eff5ff')
    d=ImageDraw.Draw(im)
    for y in range(h):
        a=y/h
        d.line((0,y,w,y),fill=(int(246-48*a),int(246-20*a),255))
    navy='#192646'
    red='#b4254a'
    for i in range(17):
        for j in range(6):
            x,y=102+i*128,56+j*116
            d.ellipse((x-34,y-34,x+34,y+34),outline='#c2daef',width=2)
            d.text((x,y),'臻',anchor='mm',font=font(45),fill='#c2daef')
    def txt(x,y,s,size,c=navy,face='msyhbd.ttc'):
        d.text((x,y),s,font=font(size,face),anchor='lm',fill=c)
    d.rectangle((0,566,w,h),fill='#89c9f2')
    d.ellipse((69,50,149,130),fill='#1b6593')
    d.ellipse((75,56,143,124),outline='white',width=3)
    d.text((109,89),'臻',anchor='mm',font=font(43,'msyhbd.ttc'),fill='white')
    txt(164,91,'G 2 0 2 4',65,red)
    txt(1402,92,'检票口  985 / 211',51,red)
    txt(64,213,'河北南宫中学',88)
    txt(665,220,'站',45)
    txt(72,290,'H E B E I  N A N G O N G  Z H O N G X U E',28)
    txt(962,174,'G2024',62)
    d.polygon([(878,222),(1199,222),(1175,202),(1306,240),(878,240)],fill=navy)
    txt(1345,188,'理想大学',107)
    txt(1799,207,'双一流站',46,red)
    txt(1378,292,'L I  X I A N G   D A  X U E',32)
    txt(76,392,'2024年06月07日  9:00 开',55)
    txt(85,496,'￥梦想无价     限乘当年当次车',39)
    txt(823,485,'以梦为马  不负韶华',73,red,'STXINGKA.TTF')
    txt(1550,404,'金 榜 题 名',56,red)
    txt(1564,497,'一 等 座',55)
    txt(565,618,'全 国 人 民  祝 你 们  旅 途 愉 快',47)
    return pack(im)
ticketuv=ticket()
def clock():
    im=Image.new('RGBA',(384,384),'#142638')
    d=ImageDraw.Draw(im)
    d.ellipse((8,8,376,376),outline='#ffdfa3',width=8)
    for i in range(60):
        a=i*pi/30
        def point(r):return 192+sin(a)*r,192-cos(a)*r
        d.line((point(167),point(140 if i%5==0 else 160)),fill='ivory',width=5 if i%5==0 else 2)
        if i%5==0:d.text(point(117),str(i//5 or 12),anchor='mm',font=font(30,'arialbd.ttf'),fill='ivory')
    d.line((point(0),(120,222)),width=12,fill='ivory')
    d.line((point(0),(290,91)),width=8,fill='ivory')
    return pack(im)
clockuv=clock()
def foliage():
    im=Image.new('RGBA',(512,512))
    d=ImageDraw.Draw(im)
    for j in range(230):
        a=rand(0,2*pi)
        r=sqrt(rand(0,1))*215
        x,y=256+cos(a)*r,256+sin(a)*r
        shade=int(rand(110,190)+y*.09)
        for i in range(24):
            b=rand(0,pi*2)
            xx,yy=x+rand(0,38)*cos(b),y+rand(0,38)*sin(b)
            dx,dy=cos(b)*rand(4,11),sin(b)*rand(4,11)
            k=int(min(255,shade+rand(-25,45)))
            d.polygon([(xx+dx,yy+dy),(xx-dy*.54,yy+dx*.54),(xx-dx,yy-dy),(xx+dy*.54,yy-dx*.54)],fill=(k,k,k,255))
    return pack(im)
leaf=foliage()
white='f6e9d2'
brick='b7543e'
dark='343742'
gold='ffcf75'
glass='526785'
cream='e6ceb1'
red='aa2031'
parts=defaultdict(list)
group='校园'
@lru_cache(None)
def rgb(c):return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def quad(a,b,c,d,color,kind=0,uv=(0,0,1,1)):
    u,v,U,V=uv
    parts[group].append((a,b,c,d,rgb(color),kind,((u,V),(U,V),(U,v),(u,v))))
def face(x,y,z,w,h,uv,col='ffffff',kind=9,ang=0):
    dx,dy=w/2*cos(ang),w/2*sin(ang)
    quad((x-dx,y-dy,z-h/2),(x+dx,y+dy,z-h/2),(x+dx,y+dy,z+h/2),(x-dx,y-dy,z+h/2),col,kind,uv)
def box(x,y,z,w,d,h,col,k=0):
    a,b=x-w/2,x+w/2
    c,e=y-d/2,y+d/2
    t=z+h
    quad((a,c,t),(b,c,t),(b,e,t),(a,e,t),col,k)
    if h<=0:return
    quad((a,e,z),(b,e,z),(b,c,z),(a,c,z),col,k)
    for p,q,r,s in [(a,c,b,c),(b,c,b,e),(b,e,a,e),(a,e,a,c)]:
        quad((p,q,z),(r,s,z),(r,s,t),(p,q,t),col,k)
def post(x,y,z,r,h,col,k=0,N=12,top=None):
    R=r if top is None else top
    for i in range(N):
        a=i*2*pi/N
        b=(i+1)*2*pi/N
        v=(x+R*cos(a),y+R*sin(a),z+h)
        u=(x+R*cos(b),y+R*sin(b),z+h)
        quad((x+r*cos(a),y+r*sin(a),z),(x+r*cos(b),y+r*sin(b),z),u,v,col,k)
        if top is None:quad(v,u,(x,y,z+h),(x,y,z+h),col,k)
def beam(a,b,r,col,k=0):
    x,y,z=a
    X,Y,Z=b
    l=atan2(Y-y,X-x)
    if x==X and y==Y:l=0
    dx,dy=sin(l)*r,cos(l)*r
    quad((x-dx,y+dy,z),(x+dx,y-dy,z),(X+dx,Y-dy,Z),(X-dx,Y+dy,Z),col,k)
    quad((x,y,z-r),(x,y,z+r),(X,Y,Z+r),(X,Y,Z-r),col,k)
def line(x,y,X,Y,w=.10,z=.027,col='fff3d6'):
    a=atan2(Y-y,X-x)
    dx,dy=sin(a)*w/2,-cos(a)*w/2
    quad((x+dx,y+dy,z),(X+dx,Y+dy,z),(X-dx,Y-dy,z),(x-dx,y-dy,z),col)
def arc(x,y,r,a=0,b=2*pi,width=.1,z=.03,col=white,N=80):
    for i in range(N):
        t=a+(b-a)*i/N
        u=a+(b-a)*(i+1)/N
        line(x+r*cos(t),y+r*sin(t),x+r*cos(u),y+r*sin(u),width,z,col)
def pane(x,y,z,w,h,side=0,lit=False):
    c=choice(['445469','677b91','354858','556577','718699'])
    if lit and rand(0,1)<.23:c='fed18d'
    k=7 if c=='fed18d' else 2
    if side:
        def panel(off,lo,W,H,color,t):
            X=x+side*off
            quad((X,y-side*W/2,lo),(X,y+side*W/2,lo),(X,y+side*W/2,lo+H),(X,y-side*W/2,lo+H),color,t)
    else:
        def panel(off,lo,W,H,color,t):
            face(x,y-off,lo+H/2,W,H,(0,0,1,1),color,t)
    panel(.028,z-.09,w+.18,h+.18,cream,0)
    panel(.05,z,w,h,c,k)
    panel(.065,z+h*.74,w,.055,white,0)
    for i in range(1,max(2,round(w/1.22))):
        offset=w*(i/max(2,round(w/1.22))-.5)
        if side:
            X=x+side*.073
            quad((X,y+offset-.03,z),(X,y+offset+.03,z),(X,y+offset+.03,z+h),(X,y+offset-.03,z+h),cream)
        else:face(x+offset,y-.073,z+h/2,.06,h,(0,0,1,1),white,0)
def roof(x,y,w,d,h):
    box(x,y,h,w+.36,d+.36,.24,cream)
    box(x,y,h+.25,w-.46,d-.46,.05,'696871',5)
    for s in [-1,1]:
        box(x,y+s*d/2,h+.24,w,.22,.52,cream)
        box(x+s*w/2,y,h+.24,.23,d,.52,cream)
    box(x-w*.29,y+2,h+.3,w*.19,6,2.5,brick,1)
    box(x-w*.29,y+2,h+2.8,w*.19+.4,6.4,.2,white)
    for j in range(2):
        for i in range(int(w/4)):
            X,Y=x+w*.01+i*1.7,y-4+j*3.6
            quad((X,Y,h+.52),(X+1.6,Y,h+.52),(X+1.6,Y+2.7,h+1.52),(X,Y+2.7,h+1.52),'325277',2)
            box(X+.8,Y+2.7,h+.31,1.6,.13,1.22,'b6c1bd')
def stairs(x,y,w):
    for i in range(4):box(x,y-1.4+i*.4,0,w,3-i*.8,.17*(i+1),'b1a79a')
def ac(x,y,z):
    box(x,y-.31,z,1.03,.56,.63,'d9d1c0')
    face(x-.18,y-.607,z+.32,.52,.48,(0,0,1,1),'767776',0)
    for j in range(4):box(x-.18,y-.617,z+.14+.11*j,.52,.02,.027,white)
group='诚意楼 · 启臻校区'
box(0,86,0,94,21,19.8,brick,1)
box(0,86,19.8,20,21,3.5,brick,1)
for col in range(-6,7):
    x=col*7.1
    levels=6 if abs(col)<2 else 5
    for i in range(levels):
        z=i*3.8
        pane(x,75.5,z+.96,6.32,1.97,lit=True)
        box(x,75.15,z+.7,7.1,.68,.22,cream)
        box(x,75.16,z+3.06,7.1,.65,.15,'e9c9a1')
        if abs(col)>2 and (i+col)%2==0:ac(x+2.46,75.12,z+.04)
    box(x-3.53,75.21,0,.39,.79,19.8,brick,1)
    box(x,75.36,18.96,7,.38,.23,cream)
    if abs(col)>1:
        box(x,75.4,19.8,7,.33,1.2,brick,1)
        box(x-3.5,75.4,19.8,.27,.42,1.66,white)
        box(x,75.4,21.45,7.2,.42,.16,cream)
for side in [-1,1]:
    for j in range(5):
        for i in range(5):pane(47*side,78+j*4,1+i*3.8,2,1.9,side)
    roof(side*28.5,86,37,21,19.8)
roof(0,86,20,21,23.3)
for x in [-18,-16.65,-13.4,-12,-10.7,-7.3,7.3,10.7,12,13.4,16.65,18]:
    box(x,74.15,0,.58,1.65,15.55,white)
for x in [-6,-2,2,6]:box(x,74.15,11.5,.5,1.65,4,white)
for z in [3.6,7.4,11.2,15]:
    for s in [-1,1]:box(s*12.8,74.14,z,10.9,1.7,.68,white)
box(0,74.1,15,36.6,1.82,1,white)
box(0,74.1,11.2,36.6,1.82,.61,white)
box(0,73,4.17,15,5,.42,'7a655a')
box(0,70.45,4,14.8,.24,1,'291e25')
face(0,70.27,4.5,12,.89,label('以梦为马  不负韶华',size=68),'ff4836',11)
for x in [-5.6,-2.8,0,2.8,5.6]:pane(x,75.25,.63,2.6,3.3)
stairs(0,72.1,15)
for x in [-6.6,6.6]:box(x,71,.55,.55,.55,3.7,cream)
for x,t in zip([-4,0,4],'诚意楼'):face(x,73.13,15.72,1.65,1.62,label(t),red,11)
for x,t in zip([-22,-15,15,22],'启臻校区'):
    for off in [-1.25,1.25]:box(x+off,75.4,21.43,.08,.08,2.15,dark)
    face(x,75.12,24.07,4.55,4.7,label(t,size=210),'b71632',11)
for i in range(10):
    a,b=i*pi/20,(i+1)*pi/20
    post(0,79,23.6+3.6*sin(a),3.65*cos(a),3.6*(sin(b)-sin(a)),'918c87',6,24,3.65*cos(b))
face(0,74.82,25.65,4.45,4.45,logo,'ffffff',11)
group='校门 · 钟塔'
box(0,0,0,16,1.3,2.6,'212129',6)
box(0,0,0,16.4,1.62,.33,'413940')
box(0,0,2.6,16.1,1.46,.12,'38363d')
face(0,-.675,1.65,14.55,1.52,label('南宫市启臻高级中学',size=146),'ffda85',11)
face(0,-.681,.72,13.3,.37,label('N A N G O N G     Q I Z H E N     H I G H     S C H O O L',style='arial.ttf',size=43),'ffdfae',11)
box(-29,.3,0,4.2,4.2,17.6,brick,1)
box(-29,-1.83,0,.27,.19,17.6,'813732')
box(-29,.3,17.6,4.3,4.3,.21,cream)
face(-29,-1.95,14.87,3.28,3.28,clockuv,'ffffff',11)
face(-31.15,.3,14.87,3.28,3.28,clockuv,'ffffff',11,-pi/2)
face(-26.85,.3,14.87,3.28,3.28,clockuv,'ffffff',11,pi/2)
for s in [-1,1]:
    X=s*49

    box(s*27,0,0,4,6,3.65,'84523f',1)
    pane(s*27,-3,1.2,3.6,2.2)
    box(s*27,0,3.65,5.2,7,.51,cream)
    for i in range(15):
        x=s*(8+i*.84)
        beam((x,.04,.16),(x+s*.84,.04,1.96),.07,'a4a7ad')
        beam((x,.04,1.96),(x+s*.84,.04,.16),.07,'b4b9bc')
        box(x,0,.08,.086,.14,2.01,'535158')
    box(s*20.6,0,0,.65,.68,2.26,dark)
    for i in range(12):box(s*(8+i*1.4),-1.1-i*.27,0,.11,.11,1.07,dark)
for i in range(-6,7):
    for j in range(8):
        a=-pi/2+j*pi/8
        b=a+pi/8
        post(i*2.64,-6,.49+.48*sin(a),.48*cos(a),.48*(sin(b)-sin(a)),'c6bcb3',0,10,.48*cos(b))
group='广场 · G2024 高考车票'

box(0,43,.11,15,.32,5.02,'89b6da')
face(0,42.81,2.626,15,5.02,ticketuv,'ffffff',11)
for x in [-6,6]:
    box(x,43,0,.18,.25,4.83,dark)
    beam((x,43,3.2),(x,44.94,0),.094,dark)
box(0,65,0,4.5,2.6,.61,'b3aca2')
box(0,65,.61,3.75,2,.5,red)
post(0,65,1.11,.097,16.9,'dadbd6',6)
flag_image=Image.new('RGBA',(600,400),'#ec1725')
brush=ImageDraw.Draw(flag_image)
for x,y,r in [(100,100,60),(200,40,20),(240,80,20),(240,140,20),(200,180,20)]:
    angle=atan2(100-y,100-x) if r==20 else -pi/2
    pts=[]
    for i in range(10):
        dist=r if i%2==0 else r*.382
        pts.append((x+dist*cos(angle+pi*i/5),y+dist*sin(angle+pi*i/5)))
    brush.polygon(pts,fill='#ffdf26')
u0,v0,u1,v1=pack(flag_image)
for i in range(32):
    def flag(t,z):return (3.56*t,65+sin(t*9)*.31,17.73+z+.22*sin(t*6)-.3*t)
    a,b=i/32,(i+1)/32
    quad(flag(a,-2.37),flag(b,-2.37),flag(b,0),flag(a,0),'ffffff',13,(u0+(u1-u0)*a,v0,u0+(u1-u0)*b,v1))
def building(name,x,y,w,d,n,style=0,motto=''):
    global group
    group=name
    h=3.6*n+.65
    f=y-d/2
    box(x,y,0,w,d,h,choice(['b15342','b34d39','a94c39','bd533c']),1)
    roof(x,y,w,d,h)
    span=w-8
    bays=round(span/4)
    pitch=span/bays
    for i in range(n):
        if style==1 or (style==0 and i==n-1):box(x+2.4,f-.05,3.6*i,w-5,.14,3.58,white)
        for j in range(bays):
            X=x-w/2+5+(j+.5)*pitch
            pane(X,f-.17,1+i*3.6,pitch*(.62 if style!=2 else .52),1.98,lit=True)
            face(X,y+d/2+.07,2+i*3.6,pitch*.73,2,(0,0,1,1),'49667a',2,pi)
            if style==2 or (i+j)%4==1:
                box(X,f-.45,i*3.6+.16,1.5,.8,.13,cream)
                box(X,f-.44,i*3.6+.29,1,.51,.58,'d9ccc2')
                face(X-.15,f-.708,i*3.6+.58,.53,.47,(0,0,1,1),'696872',0)
            if i==0:
                box(X-pitch*.48,f-.3,0,.46,.69,h-3 if style==0 else h,cream if style==0 else brick,1 if style else 0)
        for side in [-1,1]:
            for j in range(3):
                if x==-71 and side<0:continue
                if side<0 and i>0 and j==0:continue
                pane(x+side*w/2,y+(j-1)*d*.29,1+i*3.6,d*.21,1.79,side)
    box(x-w/2+2.6,f-.83,0,5.5,2.2,h,brick,1)
    box(x-w/2+2.6,f-.83,h,5.75,2.45,.26,white)
    if motto:
        X=x-w/2+2.6
        box(X,f-2,h-11,4.27,.18,9.2,cream)
        box(X,f-2.12,h-10.78,3.92,.1,8.76,'6bb8c9')
        face(X,f-2.2,h-6.44,2.49,8.35,label(motto,True,'simkai.ttf'),'f7f5df',11)
    if '·' in name and motto:
        for step in [-.435,-.15,.15,.435]:
            box(x-w/2-.22,y+d*step,0,.47,.58,h,cream)
        for j in range(1,n):
            pane(x-w/2,y-d*.29,1+j*3.6,d*.19,1.79,-1)
            for s in [-.29,0,.29]:
                box(x-w/2-.41,y+d*s,.09+3.6*j,.86,1.62,.13,white)
                box(x-w/2-.41,y+d*s,.22+3.6*j,.51,1,.63,'cdc5b4')
    if '·' not in name and x!=-71:
        face(x-w/2-.13,y-d*.35,h-6.72,1.95,7.8,label(name,True),gold,11,-pi/2)
    box(x-w/2-.79,y-d*.35,3.51,2.16,6,.44,cream)
    pane(x-w/2-.1,y-d*.35,.59,4.5,2.9,-1)
    box(x-w/2-.92,y-d*.35,0,2.2,5.6,.52,'b7afa8')
building('东南 · 教学楼',81,29,43,19,5,0,'百年树人')
building('东侧 · 教学楼',81,75,43,19,5,0,'诲人不倦')
building('西侧 · 教学楼',-84,84,41,19,5,0,'学而不厌')
building('弘志楼',81,128,46,20,5,1,'止于至善')
building('东侧 · 公寓',82,172,54,21,6,2)
building('格致楼',6,136,63,21,5)
building('沁园',-71,136,63,21,6,1)
building('北区 · 西楼',-71,183,63,21,6,2)
building('北区 · 东楼',6,183,63,21,6,2)
for x,name in [(-17,'闻香厅'),(23,'知味厅')]:
    group=name
    box(x,235,0,40,45,9.6,brick,1)
    roof(x,235,40,45,9.6)
    for i in range(2):
        for j in range(-4,5):pane(x+4.3*j,212.44,.69+4.48*i,3.46,3,lit=True)
    for off in [-9,0,9]:box(x+off,209,0,.85,.86,9.62,cream)
    for z in [4.4,9.18]:
        box(x,210.65,z,19,4.65,.63,cream)
    box(x,208.53,9.2,19.45,.73,1.72,cream)
    for j in range(10):box(x-8.1+j*1.8,208.65,5,.07,.07,1.06,white)
    for i in range(4):box(x,208.65,5.2+i*.26,18.3,.07,.06,white)
    face(x,208.1,10.04,9.33,1.52,label('  '.join(name)),'966734',11)
    box(x,208.31,4,19,.18,.91,white)
    face(x,208.16,4.43,17.4,.82,label('让千千万万个学生吃得放心  吃得安全  吃得更有价值',size=56),red)
    stairs(x,208,21)
group='西侧 · 体育馆与球场'
def hall(x,y,w,d):
    box(x,y,0,w,d,8,brick,1)
    for j in range(12):
        def pt(i,s):return (x+w/2*cos(pi*i/12),y+d/2*s,8+3.6*sin(pi*i/12))
        quad(pt(j,1),pt(j,-1),pt(j+1,-1),pt(j+1,1),'4898c3',6)
        for s in [-1,1]:quad(pt(j,s),pt(j+1,s),(x,y+s*d/2,8),(x,y+s*d/2,8),'4683a3')
        beam(pt(j,-1),pt(j,1),.09,'9bcad4')
    for i in range(10):
        for side in [-1,1]:pane(x+side*w/2,y+(i-4.5)*d/10,3.1,2.4,3.4,side)
hall(-211,34,34,64)

box(-161,50,.011,74,46,.014,'bb694f')
for x in [-177,-146]:
    for y in [41,59]:
        box(x,y,.026,28,15,0,'458879')
        for a in [-1,1]:
            line(x-14,y+a*7.35,x+14,y+a*7.35,.11,.04)
            line(x+a*14,y-7.35,x+a*14,y+7.35,.11,.04)
            box(x+14.6*a,y,0,.2,.21,3.7,dark)
            box(x+13.4*a,y,2.91,.13,2,1.16,white)
            box(x+14*a,y,3.2,1.26,.18,.19,dark)
            arc(x+13*a,y,.31,width=.065,z=3.12,col=red,N=16)
            arc(x+13*a,y,6,-pi/2+pi*(a>0),pi/2+pi*(a>0),z=.047,N=30)
        arc(x,y,1.8,z=.044,N=24)
        line(x,y-7.4,x,y+7.4,.09,.046)
group='西操场 · 跑道与看台'
cx=-158
for i,r in enumerate([44,35.5]):
    c=['b74939','659555'][i]
    box(cx,157,.034+i*.003,r*2,85,0,c,0 if not i else 4)
    for s in [-1,1]:
        Y=157+s*42.5
        for j in range(80):
            a=j*pi/80
            b=(j+1)*pi/80
            z=.034+i*.003
            quad((cx+r*cos(a),Y+s*r*sin(a),z),(cx+r*cos(b),Y+s*r*sin(b),z),(cx,Y,z),(cx,Y,z),c,0 if not i else 4)
for i in range(8):
    r=35.5+1.2*i
    for s in [-1,1]:
        arc(cx,157+s*42.5,r,0,pi*s,.134,.085,'fff2d5',72)
        line(cx+s*r,114.5,cx+s*r,199.5,.134,.085)
for j in range(11):box(cx,107+j*10,.048,63,10,0,'709d59' if j%2 else '78a059',4)
for s in [-1,1]:
    line(cx+31*s,102,cx+31*s,212,.13,.065)
    line(cx-31,157+s*55,cx+31,157+s*55,.13,.065)
    line(cx-20,157+s*39,cx+20,157+s*39,.13,.065)
    for t in [-1,1]:
        line(cx+t*20,157+s*39,cx+t*20,157+s*55,.13,.065)
        box(cx+3.68*t,157+s*55,0,.15,.15,2.5,white)
    box(cx,157+s*55,2.49,7.5,.16,.16,white)
arc(cx,157,9,z=.065)
line(cx-31,157,cx+31,157,.13,.065)
line(-202,122,-193.5,122,.17,.07)
group='操场 · 看台和主席台'
for side in [-1,1]:
    for j,color in enumerate(['267560','b43b40','3775ac']):
        y=157+side*(20+j*14)
        for i in range(15):
            x=-203.22-i*.715
            height=.39*(i+1)
            box(x,y,0,.718,13.97,height,color)
            box(x+.33,y,height,.054,13.99,.026,'c3ad90')
            if j==1:
                for step in [0,1]:
                    box(x+step*.355,y,height-.39, .36,1.23,.41-.19*step,'d09478')
    box(-214,157+side*34,0,.54,42,7.49,'efd6a5')
    box(-213.9,157+side*34,7.49,.73,42,.18,cream)
    for j,ch in enumerate('发展体育运动' if side<0 else '增强人民体质'):
        Y=157+side*34+(j-2.5)*6.34
        face(-213.68,Y,6.72,1.82,1.55,label(ch),red,11,pi/2)
box(-208.15,157,0,10.32,26,1.24,'e3bf8a')
box(-208.15,157,1.24,10.32,26,.08,'ad755f')
for j in range(6):
    box(-201.39-j*.31,157,.045,.32,23.68,.197*(j+1),'f3d4a4')
box(-213.46,157,1.27,.91,26,6.15,'f2cc8c')
box(-213.05,157,5.74,.23,26,.78,'a4312a')
for s in [-1,1]:
    y=157+s*11.4
    box(-211.53,y,1.29,3.2,3.24,3.2,'dfc08e')
    box(-209.9,y,2.39,.06,2.15,1.57,'303843',2)
    box(-211.53,y,4.44,3.57,3.62,.22,'775951')
    for x in [-212.6,-203.21]:
        post(x,y,1.26,.128,6.83,'ebe3d1',6)
box(-208.1,157,7.82,13.15,27.14,.36,'4085aa',6)
box(-201.52,157,7.07,.19,27.24,1.17,'f4f1e3')
for s in [-1,1]:box(-208.09,157+s*13.59,7.08,13.28,.19,1.15,white)
for i in range(42):
    box(-208.12,144.1+i*.63,8.18,13.01,.041,.061,'95bfd5')
    if i%4==0:box(-207.78,144.1+i*.63,7.53,12.33,.11,.31,'b4b7ae')
for i in range(3):box(-190.64,157,.062+i*.29,4.13-i*.52,6.54-i*.67,.29,'93918a')
for y in [154.4,159.6]:
    for i in range(5):box(-192.3+i*.82,y,.9,.05,.05,1.08,'b2b7ba')
    for i in range(4):box(-190.64,y,1.19+i*.235,3.42,.05,.054,'b2b7ba')
post(-190.64,157,.9,.104,16.34,'e6e0cf',6)
for i in range(24):
    def corner(f,h):return (-190.64+sin(f*8)*.19,157+f*2.88,17.16-.24*f+.09*sin(f*8)+h)
    a,b=i/24,(i+1)/24
    quad(corner(a,-1.92),corner(b,-1.92),corner(b,0),corner(a,0),'ffffff',13,(u0+(u1-u0)*a,v0,u0+(u1-u0)*b,v1))
for i in range(136):
    box(-193.95,115+i*.62,.048,.23,.56,.02,'653938')
for i in range(5):
    x=-201.43+i*1.2
    box(x,112,.061,.93,3,0,'b74c40')
for x in [-188,-134]:
    for y in [77,235]:
        post(x,y,0,.12,15,'c4c7c0',6,8,.068)
        box(x,y,15,2.45,.4,.9,'676765')
        for j in range(4):box(x-.91+j*.61,y+(.21 if y==77 else -.21),15.12,.49,.14,.63,'ffdb95',7)

group='校园 · 道路与绿地'
box(-45,135,-.59,380,278,.54,'729051',4)
box(-45,120,-1.12,20000,20000,.46,'647451',4)
box(0,45,-.045,96,72,.062,'cf9b85',3)
for i in range(-6,7):line(i*7.8,10,i*7.8,74,.16,.038,'ebceb0')
for i in range(9):line(-48,11+i*7.8,48,11+i*7.8,.16,.038,'ebceb0')
for y in [9,105,157,202,262]:
    box(0,y,-.042,232,10,.05,'64626a',5)
    line(-115,y,115,y,.15,.022)
for x in [-110,-53,53,111,-33]:
    lo=101 if x==-33 else 7
    box(x,(lo+265)/2,-.044,9.6,265-lo,.05,'605f67',5)
    line(x,lo,x,264,.15,.023)
box(0,1,-.02,84,17,.03,'c4b3a2',3)
box(-50,-33,-.71,440,24,.67,'a09891',3)
box(-50,-21,-.34,440,.43,.46,'ccc4b8')
box(-50,-13,-.4,440,15.85,.39,'50535e',5)
for x in range(-239,148,9):line(x,-10,x+4,-10,.15,.046)
for s in [-1,1]:line(-252,-13+s*.16,150,-13+s*.16,.08,.024,'eab461')
for x in [-239,140]:box(x,138,-.38,16,314,.39,'545769',5)
box(-48,279,-.43,392,13,.43,'676577',5)
for x in [-225,121]:box(x,135,-.2,.52,275,2.61,'997059',1)
box(-49,270,0,343,.38,2.28,brick,1)

for y in range(12,268,24):
    box(126,y,-.2,10,23.9,8.6,'b48b76',1)
    box(126,y,8.4,10.6,24,.5,'948481')
    for j in range(6):pane(121,y-10+j*4,4,2.72,2.23,-1)
for x,y,w,h in [(-81,42,45,50),(81,51,40,14),(-84,66,42,8)]:
    for s in [-1,1]:
        box(x+w*.5*s,y,0,.45,h,.42,cream)
        box(x,y+h*.5*s,0,w,.45,.42,cream)
    box(x,y,.015,2.6,h,0,'b4987d',3)
    box(x,y,.016,w,2.6,0,'b4987d',3)
for x,y in [(-104,99),(-47,99),(47,111),(-104,163)]:
    box(x,y,0,1.05,1.05,2.49,'ddd3b7')
    face(x,y-.54,1.31,.54,1.76,label('知学路',True),red)
    face(x+.54,y,1.31,.54,1.76,label('达远路',True),red,9,pi/2)
group='路灯'
lamps=[]
def lamp(x,y):
    box(x,y,0,.4,.4,.63,dark)
    post(x,y,.62,.105,3.82,dark,0,6,.069)
    box(x,y,4.4,.6,.6,.12,dark)
    box(x,y,4.52,.44,.44,.72,'ffcc77',7)
    box(x,y,5.24,.65,.65,.15,dark)
    lamps.append((x,y,4.86))
for s in [-1,1]:
    for y in range(14,73,14):lamp(s*46.3,y)
    for x in range(-115,115,19):lamp(x,105+s*4.75)
    for y in range(82,236,22):lamp(-110+s*4.45,y)
    for x in [-35,-17,17,35]:lamp(x,10 if s<0 else 71)
group='绿化 · 林荫道'
def tree(x,y,h,narrow=False):
    r=h*(.136 if narrow else .337)
    post(x,y,0,h*.021,h*.71,'664e40',0,6,h*.009)
    color=choice(['68933b','94ac46','749b40','4b843c','769643','578244'])
    for i in range(6):
        a=i*2.4+rand(-.4,.4)
        R=rand(.35,.79)*r
        if i==5:R=0
        X,Y=x+cos(a)*R,y+sin(a)*R
        Z=h*(.39+i*.100 if narrow else .59+i*.067)
        beam((x,y,h*.36),(X,Y,Z),h*.013,'674f3f')
        for j in range(3):
            b=j*pi/3+a
            w=rand(.68,1.1)*r
            dx,dy=cos(b)*w,sin(b)*w
            dz=h*(.24 if narrow else .214)
            ox,oy=-sin(b)*w*.54,cos(b)*w*.54
            quad((X-dx-ox,Y-dy-oy,Z-dz),(X+dx-ox,Y+dy-oy,Z-dz),(X+dx+ox,Y+dy+oy,Z+dz),(X-dx+ox,Y-dy+oy,Z+dz),color,10,leaf)
        quad((X-r,Y-r,Z-.38),(X+r,Y-r,Z+.41),(X+r,Y+r,Z+.53),(X-r,Y+r,Z-.26),color,10,leaf)
def hedge(x,y,w,d):
    box(x,y,-.04,w+.23,d+.23,.24,'c3b9ad')
    box(x,y,.18,w,d,.81,'436631',4)
    for i in range(int(max(w,d)/.63)):
        X=x-w/2+i*.63 if w>d else x
        Y=y if w>d else y-d/2+i*.63
        face(X,Y,.81,1.71,rand(.9,1.29),leaf,choice(['6b9738','689146']),10,rand(-1.5,1.5))
for s in [-1,1]:
    for x in range(-114,117,7):
        if min(abs(x-X) for X in [-110,-53,-33,53,111])>4:tree(x,105+s*6.43,rand(11,15))
    for x,w in [(-80,43),(-43,9),(10,72),(82,43)]:hedge(x,105+s*5.6,w,1.21)
    for y in range(17,72,11):tree(44*s,y,rand(4.1,5.3))
    for x in [14,23,32,41]:tree(x*s,70,rand(4.2,5.66))
    for y in range(19,250,6):
        if min(abs(y-i) for i in [105,157,202])>5:tree(-110+6.35*s,y,rand(12,18),True)
for x in [-101,-93,-70,-62,103,-218]:
    for y in range(17,69 if x<0 and x>-210 else 245,8):tree(x,y,rand(9,15),True)
for y in [15,62,119,149,195,256]:
    for x in range(-102,107,9):
        if (y>100 or abs(x)>57) and abs(x+33)>5:tree(x,y,rand(5,9))
for i in range(41):tree(rand(-103,-64),rand(16,61),rand(2,5))
for y in [18,63]:hedge(-82,y,38,1.6)
for s in [-1,1]:
    hedge(46*s,43,1,49)
    hedge(s*29,69,31,1)
for x in range(-210,-120,5):tree(x,249,rand(13,19),True)
for y in range(15,267,11):tree(116,y,rand(7,11))
group='周边 · 远景'
for i in range(170):
    x,y=choice([(rand(-600,600),rand(340,570)),(rand(251,455),rand(-220,400)),(rand(-550,-310),rand(-240,390)),(rand(-560,366),rand(-370,-136))])
    h=rand(14,60)
    box(x,y,-1,31,18,h,choice(['b2a59f','ccaf97','a8a5a2','907774']),12)
    box(x,y,h-1,32,19,.77,cream)
    box(x,y,h,11,12,2.4,'958984')
group='周边 · 街区与树带'
for x in range(-290,231,27):
    for y in (305,331,-83,-111):
        if rand(0,1)<.18:continue
        h=rand(6,18)
        box(x,y,-.75,25,15,h,choice(['927e78','b9a59a','847576']),12)
        box(x,y,h-.75,25.6,15.4,.5,'716d74')
for x in [-252,158]:
    for y in range(10,321,21):
        h=rand(7,13)
        box(x,y,-.75,15,20,h,'ab8b7d',12)
        box(x,y,h-.75,15.6,20,.5,'81767b')
for i in range(4300):
    x,y=choice([(rand(-382,280),rand(287,378)),(rand(-334,-246),rand(-100,309)),(rand(149,235),rand(-110,315)),(rand(-264,213),rand(-123,-26))])
    if -70<x<65 and y<0 and y>-72:continue
    h=rand(6,17)
    c=choice(['4f733d','597439','70903e','536e4a'])
    for a in [0,1.57]:
        face(x,y,h*.41,h*1.03,h,leaf,c,10,a)
for i in range(45):
    x=-226+i*8
    tree(x,267,rand(9,15))
for i in range(23):
    tree(-223,80+i*7.13,rand(10,17))
for y in [110,158,203]:
    for x in [-39,-27]:
        if y<200:tree(x,y+3,7)
for x in [-104,-54,54,105]:
    for y in [30,55,79,129,177,227]:
        if x in (-54,54):continue
        tree(x,y,rand(7,12))

group='南门 · 铁艺围栏'
def perimeter(start,end):
    sections=round((end-start)/4.4)
    pitch=(end-start)/sections
    for i in range(sections+1):
        x=start+i*pitch
        box(x,0,0,.35,.44,2.64,'b0a184')
        box(x,0,2.64,.45,.56,.10,cream)
        if i==sections:break
        box(x+pitch/2,0,0,pitch,.39,.60,'907657',1)
        box(x+pitch/2,0,.6,pitch,.46,.10,'c2b69a')
        for z in [.76,2.25,2.47]:box(x+pitch/2,0,z,pitch,.085,.057,'707477',6)
        for j in range(1,23):
            X=x+pitch*j/23
            box(X,0,.68,.038,.044,1.82,'5d6665',6)
        for j in range(1,10):
            z=.73+j*.16
            box(x+pitch/2,0,z,pitch,.022,.021,'838689',6)
perimeter(-224,-30)
perimeter(30,120)
for x in [-32,32]:
    box(x,-.13,0,1.24,1.2,3.61,brick,1)
    box(x,-.13,3.61,1.42,1.43,.24,cream)
for x in [-89,77]:
    for i in range(5):
        box(x+i*8,2.1,0,6.9,.87,.78,'536835',4)
group='广场 · 鱼池'
def ring(x,y,r0,r1,z0,z1,color,k=0,count=128):
    for i in range(count):
        a=i*2*pi/count
        b=(i+1)*2*pi/count
        quad((x+r0*cos(a),y+r0*sin(a),z0),(x+r0*cos(b),y+r0*sin(b),z0),(x+r1*cos(b),y+r1*sin(b),z1),(x+r1*cos(a),y+r1*sin(a),z1),color,k)
ring(0,53,7.64,7.64,0,.71,'94382f',1)
ring(0,53,7.64,7.8,.71,.77,'a88f7c')
ring(0,53,7.8,7.8,.77,.91,'cab6a5')
ring(0,53,7.8,7.21,.91,.91,'efd7b4')
ring(0,53,7.21,7.21,.91,.23,'93acaa')
for i in range(68):
    a=i*pi/34
    line(7.21*cos(a),53+7.21*sin(a),7.8*cos(a),53+7.8*sin(a),.024,.914,'856858')
    beam((7.65*cos(a),53+7.65*sin(a),.01),(7.65*cos(a),53+7.65*sin(a),.75),.012,'c38967')
post(0,53,.08,7.215,.55,'307d76',8,128)
for j in range(4):
    ring(0,53,7.203,7.203,.66+j*.061,.67+j*.061,'c8d9ce')
for i in range(10):
    a=2*pi*i/10
    for j in range(8):
        r=6.98-.18*(j%3)
        post(r*cos(a+j*.03),53+r*sin(a+j*.03),.641+.004*(j%3),.124+.038*(j%4),.013,choice(['4e8b45','78a348','a3bb56']),0,11)
def carp(x,y,scale,angle,variant):
    def pt(x0,y0,z):
        return (x+scale*(cos(angle)*x0-sin(angle)*y0),y+scale*(sin(angle)*x0+cos(angle)*y0),.652+scale*z)
    skin=['fa6127','f2c04b','eee5c9','ed6a23'][variant]
    for i in range(12):
        def point(j,a):
            f=j/12
            r=.105*(sin(f*pi)**.66)*(.49+f)
            return pt(f*.78-.35,r*cos(a),r*.56*sin(a)+.047)
        for j in range(8):
            a,b=j*pi/4,(j+1)*pi/4
            color=skin
            if variant in [2,3] and (i-1)**2%17<6:color='e94723' if variant==2 else 'fee2bd'
            quad(point(i,a),point(i,b),point(i+1,b),point(i+1,a),color,14)
    for s in [-1,1]:
        quad(pt(-.26,0,.049),pt(-.53,.12*s,.043),pt(-.465,0,.049),pt(-.37,0,.057),skin,14)
        quad(pt(.19,.065*s,.06),pt(.01,.17*s,.054),pt(.067,.074*s,.051),pt(.15,.04*s,.06),'f5b45e',14)
for i in range(23):
    count,r,idx=(5,1.94,i) if i<5 else (8,3.67,i-5) if i<13 else (10,5.38,i-13)
    a=2*pi*idx/count+r*.45+.16*sin(7.86*i)
    r+=.44*cos(5.51*i)
    carp(r*cos(a),53+r*sin(a),.64+(i*1.17)%.55,a+1.6+sin(i*5)*.42,i%4)
group='诚意楼 · 背面窗带'
def rear_window(x,y,z,w,h,lit=False):
    face(x,y+.027,z,w+.18,h+.18,(0,0,1,1),cream,0,pi)
    face(x,y+.053,z,w,h,(0,0,1,1),'ffca78' if lit else '526b81',7 if lit else 2,pi)
    box(x,y+.12,z-h*.5-.09,w+.36,.32,.12,'eee2cd')
    face(x,y+.087,z+.48,w,.066,(0,0,1,1),white,0,pi)
    for j in range(1,round(w/.94)):
        face(x-w/2+j*w/round(w/.94),y+.088,z,.062,h,(0,0,1,1),white,0,pi)
for i in range(-6,7):
    x=i*7.1
    for j in range(6 if abs(i)<2 else 5):
        rear_window(x,96.5,1.92+3.8*j,6.16,2.12,(i+3*j)%6==2)
        if (i+j)%3==0:
            box(x+2.36,96.83,3.8*j+.16,1.04,.48,.61,'d6ccc0')
    box(x-3.47,96.69,0,.36,.48,19.7,'a24b37',1)
for x,y,w,d,h in [(-84,84,41,19,5),(81,75,43,19,5),(-71,136,63,21,6),(-71,183,63,21,6),(6,136,63,21,5),(6,183,63,21,6)]:
    group='楼群 · 窗框与楼顶设备'
    for j in range(h):
        for i in range(round((w-8)/4)):
            X=x-w/2+5+(i+.5)*(w-8)/round((w-8)/4)
            rear_window(X,y+d/2+.1,2+j*3.6,2.98,1.94,(i+j)%7==2)
    for dx in [0,3.1,6.2]:
        z=h*3.6+.99
        post(x+dx,y+6.7,z,1.19,2.1,'a4a6a5',6,20)
        for J in range(5):post(x+dx,y+6.7,z+.26+.37*J,1.214,.055,'d3d0c8',6,20)
for y,text in [(183,'启臻'),(136,'校区')]:
    group='操场东侧 · '+text
    box(-103.54,y,1.9,.44,21,20.62,'efddbf')
    for j in range(6):
        pane(-103.8,y,1.24+j*3.6,20.65,1.82,-1)
    for s,ch in zip([-1,1],text):
        box(-102,y-6.5*s,22.75,.36,3.9,.29,dark)
        for sign in [-1,1]:box(-102,y-6.5*s+sign*1.3,22.94,.084,.096,2.01,dark)
        face(-102.3,y-6.5*s,25.08,4.3,4.4,label(ch,size=165),'bf2334',11,-pi/2)
for y in [70,105,157,202]:
    for i in range(9):
        box(-114+i,y-5,.072,.53,2.9,0,'f1e4cf')
        box(-115,y-4+i,.074,2.9,.52,0,'f1e4cf')
box(-119,70,.064,13,9,0,'dbcaac',3)
group='北区 · 蓝顶餐厅'
hall(-74,235,32,48)
for j in range(7):pane(-74+(j-3)*4.37,211,4.91,3.63,1.98,lit=True)
for j in [-3,-2,2,3]:pane(-74+j*4.37,211,1,3.54,2.12)
for j in [-1,0,1]:pane(-74+j*3.64,210.9,.62,3.55,3.06)
for j in [-5.9,-1.98,1.98,5.9]:box(-74+j,208.37,.38,.38,.38,3.56,cream)
box(-74,209.55,3.87,14.5,4,.43,'4799ba',6)
box(-74,207.48,3.46,14.52,.27,.86,cream)
face(-74,207.29,3.91,4.1,.78,label('餐  厅'),'aa222b',11)
stairs(-74,209.3,14.43)
box(-74,208.56,.034,34,8,0,'bda994',3)
for j in range(9):box(-89.6+j*3.9,210.79,0,.21,.3,8.14,cream)
group='西南角 · 乒乓球区'
box(-158,14,-.038,70,25.95,.12,'cdbb9d',3)
def table(x,y):
    box(x,y,.79,2.74,1.525,.065,'22506b')
    box(x,y,.755,2.68,1.48,.05,'813a2e')
    for s in [-1,1]:
        box(x+1.348*s,y,.858,.023,1.514,.006,white)
        box(x,y+.746*s,.859,2.73,.022,.006,white)
        box(x,y+.823*s,.8,.035,.037,.23,'a63726')
        for side in [-1,1]:
            for j in range(8):
                def foot(u):
                    return (x+side*(1.06-.74*u**1.57-.18*u),y+.582*s,.086+.72*(1-(1-u)**2))
                beam(foot(j/8),foot((j+1)/8),.045,'a82523',6)
        box(x,y+s*.58,.465,1.47,.052,.049,'9d2424')
    box(x,y,.856,2.71,.012,.006,white)
    for j in range(7):box(x,y,.875+j*.02,.012,1.66,.007,'253140')
    box(x,y,1.017,.023,1.72,.017,white)
for j in range(10):
    table(-188+j*6.6,8.9)
    table(-188+j*6.6,19.7)
for y in [3.25,24.85]:
    for j in range(13):
        x=-191+j*5.37
        box(x,y,.085,1.84,1.8,.018,'887358')
        tree(x,y,rand(10.7,14.6),True)
        post(x,y,.1,.32,4.57,'d2cabc',0,10,.251)
        for q in range(5):post(x,y,.4+q*.72,.321-.009*q,.04,'988877',0,10)
for x in range(-187,-121,8):
    box(x,26.9,.1,5.7,.95,.74,'547731',4)

atlas.save(BUILD / 'atlas.png')
print('atlas',ay+ah)
meshes={}
for name,faces in parts.items():
    a,b,c,d,colors,kinds,uv=zip(*faces)
    p=np.array([a,b,c,d],np.float32).transpose(1,0,2)
    norm=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
    norm/=np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),1e-7)
    attr=np.column_stack((norm,colors,kinds)).astype('f')
    mesh=np.concatenate((p,np.repeat(attr[:,None,:],4,axis=1),np.array(uv,'f')),axis=2)
    meshes[name]=mesh
print('quads',sum(len(m) for m in meshes.values()),flush=True)
np.savez(BUILD / 'geometry.npz', _lights=np.asarray(lamps), **meshes)
