from PIL import Image,ImageDraw,ImageFont,ImageChops,ImageOps
import zipfile,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=str(root/'site/final-cards')+'/'
z=zipfile.ZipFile(root/'site/archives'/'Family.zip','w')
navy='#102941';cream='#FFE2AC';white='#FFFFFF';grey='#526679'
money=lambda n:f'{n:,}'.replace(',',' ')+' руб.'
preview=Image.new('RGB',(810,480))
for i,(id,room,m,corp,f,num,year,p) in enumerate([(487530,1,'29,28',15,2,17,'IV кв. 2028',7722600),(487518,1,'33,34',15,1,5,'IV кв. 2028',7926251),(487537,2,'50,02',15,3,24,'IV кв. 2028',14536988)]):
 down=math.ceil(p*.201);pay=round((p-down)*.005/(1-1.005**-360))
 inst=i==2
 if inst:down=round(p*.2);pay=40000
 print(id,down,pay,p-down-20*pay)
 im=Image.new('RGB',(1080,1920),navy)
 bg=ImageOps.fit(Image.open(root/'assets/bg.webp').convert('RGB'),(1080,600))
 mask=Image.new('L',bg.size);md=ImageDraw.Draw(mask)
 for y in range(600):md.line((0,y,1080,y),fill=int(100+145*min(1,abs(y-150)/400)))
 im.paste(Image.new('RGB',bg.size,navy),(0,0));im.paste(bg,(0,0),ImageOps.invert(mask))
 d=ImageDraw.Draw(im)
 def t(x,y,s,size,col=white,w='Regular',anchor='lm',maxw=960):
  while True:
   ft=ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-'+w+'.ttf',size)
   if d.textlength(s,ft)<=maxw:break
   size-=1
  d.text((x,y),s,font=ft,fill=col,anchor=anchor)
 d.rounded_rectangle((64,152,672,219),33,navy)
 t(92,184,'САНКТ-ПЕТЕРБУРГ   /   МОСКОВСКИЙ Р-Н',27,white,'Bold')
 t(66,320,'ЖК «ПЛЮС Пулковский»',41,cream,'Semibold')
 t(62,404,('Однокомнатная' if room==1 else 'Двухкомнатная')+'  ·  '+m+' м²',70,white,'Bold')
 d.rounded_rectangle((50,486,1030,1330),48,white)
 t(99,544,f'Квартира №{num}   /   Корпус {corp}',33,navy,'Bold')
 t(973,544,f'{f} этаж из 5',32,grey,'Semibold','rm')
 pl=Image.open(root/'assets'/(str(id)+'.svg.png')).convert('RGBA')
 flat=Image.new('RGB',pl.size,'white');flat.paste(pl,mask=pl.getchannel('A'))
 flat=flat.crop(ImageChops.difference(flat,Image.new('RGB',flat.size,'white')).getbbox());flat.thumbnail((900,585),Image.Resampling.LANCZOS)
 im.paste(flat,((1080-flat.width)//2,891-flat.height//2))
 d.line((99,1210,980,1210),'#ced5db',2)
 t(99,1264,'С отделкой',37,navy,'Semibold')
 t(979,1264,'Сдача  ·  '+year,36,navy,'Semibold','rm')
 for x,l,v in [(72,'Цена для примера' if inst else 'Цена квартиры',p),(568,'Первый взнос  ·  20%' if inst else 'Первый взнос  ·  20,1%',down)]:
  t(x,1385,l,32,'#CAD9E5');t(x,1444,money(v),49,white,'Bold')
 d.rounded_rectangle((50,1510,1030,1650),38,cream)
 t(93,1556,'Рассрочка 0%¹' if inst else 'Семейная ипотека',33,navy,'Bold')
 t(93,1607,'До сентября 2028' if inst else '6% годовых  ·  30 лет',30,navy,'Semibold')
 t(987,1578,'≈ '+money(pay)+' / мес.',58,navy,'Bold','rm',495)
 if inst:
  t(540,1691,'После 20 платежей останется '+money(p-down-20*pay),36,cream,'Bold','mm')
  t(540,1741,'Внести до сентября 2028 года одним платежом.',30,white,'Semibold','mm')
  t(540,1790,'¹ Пример без скидки. Цену и ставку 0% уточните в ПСК.',27,'#BDD0DF','Regular','mm')
 else:
  t(540,1695,'Можно подать заявку с одним ребёнком до 7 лет',34,cream,'Bold','mm')
  t(540,1745,'Пример без страховки. Ставку и кредит одобряет банк.',28,white,'Regular','mm')
  t(540,1790,'ПСК  ·  17.12.2026  ·  Цену и наличие уточняйте у застройщика',26,'#BDD0DF','Regular','mm')
 name=f'Family-{id}.jpg';im.save(out+name,quality=96,subsampling=0);z.write(out+name,name)
 preview.paste(im.resize((270,480)),(270*i,0))
preview.save(root/'previews'/'family.jpg',quality=95);z.close()
