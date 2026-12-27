from pathlib import Path
from collections import Counter,defaultdict
import json,csv,math
import argparse
from xml.sax.saxutils import escape, quoteattr

cli = argparse.ArgumentParser(description='按已放行全量布局输出可编辑 SVG 分项')
cli.add_argument('city_map', type=Path, help='DataV 安徽 16 市行政区划 GeoJSON')
args = cli.parse_args()
p = Path(__file__).resolve().parents[1]
pack = Path(__file__).resolve().parent / '分项资产'
pack.mkdir(exist_ok=True)
def read(path):
 with (p/path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
registry=read('02-数据集与逻辑定稿/原始资料/07-全量登记历史线索初筛.csv')
history=read('02-数据集与逻辑定稿/03-基础主表/逐寺核验底表.csv')
progress=read('02-数据集与逻辑定稿/16市历史筛查与核实进度.csv')
base=read('02-数据集与逻辑定稿/02-清洗数据/安徽16市佛教场所登记名单.csv')
features=json.loads(args.city_map.read_text(encoding='utf-8'))['features']
RC='所属城市名称'; ST='初筛状态'; HS='统计分类'
statuses=['已关联候选线索','材料有同名线索待复核','本轮材料未定位线索待查']
hstatus=['A类','待核','排除']
order=['皖北平原','江淮丘陵','皖西大别山区','沿江平原','皖南山区']
by=defaultdict(list); hb=defaultdict(list)
for r in registry:by[r[RC]].append(r)
for r in history:hb[r['city_name']].append(r)
regions={g:sorted((r[RC] for r in progress if r['地理分区']==g),key=lambda c:(-len(by[c]),c)) for g in order}
cityseq=[c for g in order for c in regions[g]]
key={c:str(i).zfill(2) for i,c in enumerate(cityseq,1)}
assert len(registry)==len(base)==len({r['登记ID'] for r in registry})==1335
assert {tuple(r[k] for k in ('登记ID','登记名称',RC,'地理分区')) for r in registry}=={tuple(r[k] for k in ('登记ID','登记名称',RC,'地理分区')) for r in base}
assert len(history)==len({r['temple_id'] for r in history})==75
assert set(cityseq)==set(by)==set(hb)=={f['properties']['name'] for f in features}
assert [sum(r[ST]==s for r in registry) for s in statuses]==[64,39,1232]
assert [sum(r[HS]==s for r in history) for s in hstatus]==[2,68,5]
for r in progress:
 c=r[RC]; counts=Counter(q[ST] for q in by[c]); assert len(by[c])==int(r['登记总条数']) and [counts[s] for s in statuses]==[int(r[k]) for k in ['已关联候选线索数','材料同名线索待复核数','本轮材料未定位线索数']]
paper=242
ink=25

def shade(n):
 return f'#{n:02x}{n:02x}{n:02x}' if n is not None else 'none'

def fmt(n):
 return f'{n:.2f}'.rstrip('0').rstrip('.')

class Vector:
 def __init__(self):
  self.items=[]

 def begin(self,kind,record_id,status):
  self.items.append(f'<g class="{kind}" data-id={quoteattr(record_id)} data-status={quoteattr(status)}>')

 def end(self):
  self.items.append('</g>')

 def element(self,kind,fill=None,outline=None,width=1,**attrs):
  attr=' '.join(f'{k}="{fmt(v)}"' for k,v in attrs.items())
  self.items.append(f'<{kind} {attr} fill="{shade(fill)}" stroke="{shade(outline)}" stroke-width="{width}"/>')

 def line(self,points,fill,width):
  (x1,y1),(x2,y2)=points
  self.element('line',outline=fill,width=width,x1=x1,y1=y1,x2=x2,y2=y2)

 def rectangle(self,box,fill,outline=None,width=1):
  x,y,x1,y1=box
  self.element('rect',fill,outline,width,x=x,y=y,width_px=x1-x+1,height=y1-y+1)
  self.items[-1]=self.items[-1].replace('width_px','width')

 def ellipse(self,box,fill=None,outline=None,width=1):
  x,y,x1,y1=box
  self.element('ellipse',fill,outline,width,cx=(x+x1)/2,cy=(y+y1)/2,rx=(x1-x)/2,ry=(y1-y)/2)

 def polygon(self,points,fill,outline=None,width=1):
  coords=' '.join(f'{fmt(x)},{fmt(y)}' for x,y in points)
  self.items.append(f'<polygon points="{coords}" fill="{shade(fill)}" stroke="{shade(outline)}" stroke-width="{width}"/>')

 def save(self,name,title,view):
  x,y,w,h=view
  opening=f'<svg xmlns="http://www.w3.org/2000/svg" role="img" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}">'
  background=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{shade(paper)}"/>'
  (pack/name).write_text('\n'.join([opening,f'<title>{escape(title)}</title>',background,*self.items,'</svg>','']),encoding='utf-8')
  self.items.clear()

d=Vector()
def t(x,y,txt,n=24,g=ink,s=False,b=False,a='lt'):
 family='Noto Serif CJK SC, Source Han Serif SC, serif' if s else 'Noto Sans CJK SC, Source Han Sans SC, sans-serif'
 anchor={'lt':'start','rt':'end','mt':'middle','mm':'middle'}[a]
 baseline='central' if a=='mm' else 'hanging'
 weight=700 if b else 400
 d.items.append(f'<text x="{fmt(x)}" y="{fmt(y)}" fill="{shade(g)}" font-family="{family}" font-size="{n}" font-weight="{weight}" text-anchor="{anchor}" dominant-baseline="{baseline}">{escape(str(txt))}</text>')

def line(a,b,g=85,w=2):d.line([a,b],fill=g,width=w)
def rule(y,a=70,b=1530,g=84,w=2):line((a,y),(b,y),g,w)
def rect(box,fill,outline=None,w=1):d.rectangle(box,fill=fill,outline=outline,width=w)
def tok(x,y,i,z=4):
 if i==0:rect((x-z,y-z,x+z,y+z),27)
 elif i==1:rect((x-z,y-z,x+z,y+z),paper,49,2)
 else:rect((x-z,y-z,x+z,y+z),132)
def ht(x,y,i,z=7):
 if i==0:d.polygon([(x,y-z-1),(x+z+1,y),(x,y+z+1),(x-z-1,y)],fill=25)
 elif i==1:d.ellipse((x-z,y-z,x+z,y+z),outline=99,width=2)
 else:
  line((x-z,y-z),(x+z,y+z),30,2);line((x-z,y+z),(x+z,y-z),30,2)
# City map uses a navigation code and the same 16 city keys as the registry lanes.
rect((69,412,635,1566),35)
t(98,444,'01  /  市域索引',22,217,b=True)
t(94,493,'从一市进入',41,245,True,True)
t(99,549,'例：地图上的 09 → 右侧安庆市，455 条。',20,218)
def polys(feat):
 geo=feat['geometry']
 return geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
points=[q for feat in features for poly in polys(feat) for ring in poly for q in ring]
x0,y0=map(min,zip(*points));x1,y1=map(max,zip(*points))
def xy(p):return (113+468*(p[0]-x0)/(x1-x0),606+588*(y1-p[1])/(y1-y0))
for feat in features:
 d.begin('city-boundary',feat['properties']['name'],'行政市界')
 for rr in polys(feat):
  d.polygon([xy(q) for q in rr[0]],fill=99,outline=184,width=1)
  for h in rr[1:]:d.polygon([xy(q) for q in h],fill=35)
 d.end()
for feat in features:
 c=feat['properties']['name']
 x,y=xy(feat['properties']['centroid'])
 # One offset avoids the overlap of the two closest city indices.
 if c=='马鞍山市':x+=11;y-=6
 if c=='芜湖市':x+=1;y+=8
 d.ellipse((x-15,y-15,x+15,y+15),fill=228,outline=35,width=1)
 t(x,y,key[c],15,29,b=True,a='mm')
t(99,1216,'地理分区登记量',23,236,b=True)
for i,g in enumerate(order):
 y=1265+48*i
 rule(y-10,98,606,95,1)
 t(101,y,g,21,227)
 t(604,y,sum(len(by[c]) for c in regions[g]),23,242,b=True,a='rt')
t(100,1530,'分区为项目市级归组。底图 DataV。',17,186)

d.save('01-市域索引.svg','安徽 16 市市域索引',(69,412,567,1155))

# Equal-sized one-record marks, magazine-style lanes on the right.
t(670,425,'02  /  1,335 条登记逐一排入',25,43,b=True)
for i,(x,short,n) in enumerate([(680,'已关联候选线索',64),(938,'同名线索待复核',39),(1204,'本轮材料未见线索',1232)]):
 tok(x,497,i,6);t(x+19,484,short,19,57);t(x+19,513,f'{n:,} 条',23,32,True,True)
rule(558,669,1530,108)
pos=586; drawn=0
for region in order:
 t(672,pos,region,19,65,b=True)
 t(1531,pos,f'{sum(len(by[c]) for c in regions[region]):,} 条',18,72,a='rt')
 pos+=31
 for c in regions[region]:
  rr=sorted(by[c],key=lambda r:(statuses.index(r[ST]),r['登记ID']))
  rows=math.ceil(len(rr)/62)
  h=max(39,rows*12+11)
  t(675,pos+4,key[c],17,77,b=True);t(714,pos+2,c,21,30,b=True)
  t(1530,pos+3,len(rr),22,29,True,True,'rt')
  for j,r in enumerate(rr):
   d.begin('registry-record',r['登记ID'],r[ST])
   tok(849+(j%62)*10,pos+14+(j//62)*12,statuses.index(r[ST]))
   d.end()
   drawn+=1
  rule(pos+h-4,674,1530,204,1)
  pos+=h
 pos+=7
assert drawn==1335 and pos<1535,pos
t(673,1531,'每格 1 条；每行最多 62 格，折行后继续读。右端为本市合计。',19,69)
d.save('02-登记单位格.svg','1,335 条佛教场所登记单位格',(667,412,868,1155))

# The historical ledger is a separate population with its own units and status language.
t(71,1631,'03  /  75 个历史核验对象',26,43,b=True)
t(73,1679,'A 类、待核、排除全部展示',39,ink,True,True)
for i,(x,label,value) in enumerate([(897,'A 类',2),(1124,'待核',68),(1358,'排除',5)]):
 ht(x,1695,i,9);t(x+26,1681,label,21,57);t(x+26,1717,value,29,28,True,True)
t(74,1740,'每枚图符对应一个工作对象。此表按寺院 ID 计数，包含未能对应登记的历史线索。',20,61)
for j,c in enumerate(cityseq):
 col=j//8; row=j%8; x=73+745*col; y=1803+45*row
 rr=sorted(hb[c],key=lambda r:(hstatus.index(r[HS]),r['temple_id']))
 t(x,y,key[c],17,76,b=True);t(x+39,y-2,c,21,28,b=True)
 for k,r in enumerate(rr):
  d.begin('history-record',r['temple_id'],r[HS])
  ht(x+199+k*25,y+11,hstatus.index(r[HS]))
  d.end()
 t(x+694,y-1,len(rr),20,38,a='rt')
 rule(y+32,x,x+694,197,1)
rule(2171,w=2)
t(73,2192,'A 类个案  淮北显通寺 · 芜湖广济寺',22,28,True,True)
t(73,2233,'登记初筛与历史核验使用不同 ID。未见线索和待核均表示本轮材料的查证状态。',19,57)
t(73,2270,'来源  国家宗教事务局查询摘录与阶段 03 初筛表 · 阶段 04 历史核验底表',18,66)
d.save('03-历史核验图符.svg','75 个历史工作对象核验结果与来源',(69,1619,1467,678))
print('已输出 16 个市界、1,335 个登记格、75 个历史核验图符')
