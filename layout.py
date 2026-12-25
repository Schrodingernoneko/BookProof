"""Page-local layout and source-preserving regions."""
from pathlib import Path
import tempfile,xml.etree.ElementTree as ET
import engine as bt
import dialogue as dlg

MANGA='现代日漫'
STYLE='现代日本漫画对白。按气泡顺序翻译，保留分行、语气、敬称、拟声词与停顿，口语自然简洁，不使用近代文言，不臆造说话者、画面或情节，不添加解说。'
def media(xml):
    p=ET.parse(xml).find('.//PAGE')
    w,h=int(p.get('WIDTH')),int(p.get('HEIGHT'))
    result=[]
    for e in p.iter('BLOCK'):
        kind=e.get('TYPE')
        if kind not in ('表組','図版','表','図','写真','グラフ'):continue
        x,y,a,b=[int(e.get(k)) for k in ('X','Y','WIDTH','HEIGHT')]
        if kind not in ('表組','表') and a*b<w*h*.015:continue
        result.append([max(0,(x-18)/w),max(0,(y-18)/h),min(1,(x+a+18)/w),min(1,(y+b+18)/h)])
    return result
def inside(box,size,regions):
    x,y,r,b=box;w,h=size
    return any(l<=(x+r)/(2*w)<=u and t<=(y+b)/(2*h)<=v for l,t,u,v in regions)
def panels(img,mode):
    w,h=img.size
    if mode==1 or (mode==0 and w/h<1.14):return [(0,0,w,h)]
    return [(w//2,0,w,h),(0,0,w//2,h)]
def manga(img,mode,home,dialog=True):
    lines=[];starts=[];regions=panels(img,mode)
    with tempfile.TemporaryDirectory() as temp:
        src=Path(temp)/'in';out=Path(temp)/'out';src.mkdir();out.mkdir()
        prepared=[]
        for i,box in enumerate(regions):
            part=img.crop(box)
            pic,k=dlg.enlarged(part) if dialog else (part,1)
            prepared.append((pic,k));pic.save(src/f'side{i}.png')
        bt.ocr(home,src,out)
        for i,box in enumerate(regions):
            p=ET.parse(out/f'side{i}.xml').find('.//PAGE')
            if dialog:
                pic,k=prepared[i]
                for group in dlg.groups(p,pic,k,box[0]):
                    starts.append(len(lines));lines.extend(group)
                continue
            owners={e:k for k,g in enumerate(p.iter('TEXTBLOCK')) for e in g.iter('LINE')}
            last=None
            for el in sorted(p.iter('LINE'),key=lambda e:int(e.get('ORDER',0))):
                s=el.get('STRING','').strip()
                if not s:continue
                x,y,w,h=[int(el.get(k)) for k in ('X','Y','WIDTH','HEIGHT')]
                x+=box[0]
                group=owners.get(el,id(el))
                if group!=last:starts.append(len(lines))
                last=group;lines.append([s,[x,y,x+w,y+h]])
    return lines,starts,len(regions)

import re
from bisect import bisect_right
NUM='0-9０-９一二三四五六七八九十百千萬万〇零壹貳參拾'
BOUNDARY=re.compile(rf'第\s*[{NUM}]+\s*[條条項项款章節节編编篇部]|[（(][{NUM}]+[）)]')
def spans(text,starts,limit=700):
    """Choose boundaries without dropping delimiters or normalizing indices."""
    if not text:return
    marks={m.end():1 for m in re.finditer(r'[、，,；;：:]',text)}
    for m in re.finditer(r'[。！？!?]+[」』”）]*|[」』]|(?<=\w)\.(?=\s)',text):
        marks[m.end()]=3
    for i in starts:
        marks[i]=4
        if i<len(text) and text[i] in '「『“':marks[i]=5
    for m in BOUNDARY.finditer(text):marks[m.start()]=6
    a=0
    while len(text)-a>limit:
        end=a+limit
        opts=[p for p in marks if a+min(400,limit//2+50)<=p<=end]
        if not opts:opts=[p for p in marks if a+limit//3<p<=end and marks[p]>=3]
        b=max(opts,key=lambda p:(marks[p],p)) if opts else end
        yield a,b
        a=b
    yield a,len(text)

def chunks(d,current,auto,limit=700):
    buf=[];offsets=[];starts=[];pos=0
    for i in range(len(d['lines'])):
        if pos and i in d.get('paragraphs',[]):
            buf.append('\n\n');pos+=2;starts.append(pos)
        offsets.append(pos)
        s=current(d,i,auto);buf.append(s);pos+=len(s)
    text=''.join(buf)
    parts=[]
    for a,b in spans(text,starts,limit):
        if text[a:b].strip():
            parts.append([text[a:b],[[d['n'],bisect_right(offsets,a)-1,bisect_right(offsets,b-1)-1]]])
    return parts
