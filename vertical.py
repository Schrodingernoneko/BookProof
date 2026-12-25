"""Right-to-left vertical composition for horizontal Chinese originals."""
import re
import pymupdf as pdf
from interface import convert
from pathlib import Path
import os
SOURCE='横版简中'
TARGET='竖版繁中'
def native(page):
    if page.rotation:return []
    lines=[]
    for block in page.get_text('dict',flags=0,sort=True)['blocks']:
        for line in block.get('lines',[]):
            t=''.join(s['text'] for s in line['spans']).strip()
            if t:lines.append((t,line['bbox']))
    return lines if sum(len(re.findall('[一-鿿]',s)) for s,_ in lines)>=5 else []
def scaled(page,lines,size):
    w,h=size
    return [[t,[round(v*(h/page.rect.height if j%2 else w/page.rect.width)) for j,v in enumerate(box)]] for t,box in lines]
def columns(text,width,height):
    forms=str.maketrans('（）「」『』《》【】…—：！？','︵︶﹁﹂﹃﹄︽︾︻︼︙︱︰！？')
    for half in range(39,11,-1):
        size=half/2;step=size*1.54;cap=int((height-24)/(size*1.09))
        cols=[]
        for para in text.splitlines():
            para=para.strip().translate(forms)
            if not para:continue
            col='　　' if len(para)>12 else ''
            for ch in para:
                if len(col)>=cap:
                    last=col[-1] if ch in '。，！？；：、﹂﹄︾︶' or col[-1] in '﹁﹃︽︵' else ''
                    cols.append(col[:-1] if last else col);col=last
                col+=ch
            if col:cols.append(col)
        if len(cols)*step<=width-22:return size,step,cols
    raise ValueError('竖排内容过长，请分拆原书页')
def draw(page,left,top,width,height,text,font):
    size,step,cols=columns(text,width,height)
    ink=(.12,.16,.18)
    area=pdf.Rect(left,top,left+width,top+height)
    page.draw_rect(area,color=ink,width=.8)
    page.draw_rect(area+(3,3,-3,-3),color=ink,width=.35)
    for j in range(1,int((width-22)/step)):
        page.draw_line((left+width-11-j*step,top+4),(left+width-11-j*step,top+height-4),color=(.84,.79,.69),width=.4)
    for j,col in enumerate(cols):
        x=left+width-11-step*(j+.5)
        for i,ch in enumerate(col):
            if ch.isspace():continue
            y=top+11+size*(.93+1.09*i)
            punct=ch in '。，、' and i>0
            page.insert_text((x-size*(.21 if punct else .49),y-size*(.56 if punct else 0)),ch,fontname=font,fontsize=size,color=ink)
def preview(text):
    from PIL import Image
    with pdf.open() as doc:
        page=doc.new_page(width=446,height=564)
        font=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts/simsun.ttc'
        if font.exists():page.insert_font(fontname='Song',fontfile=str(font))
        draw(page,14,12,418,540,text,'Song' if font.exists() else 'china-t')
        pix=page.get_pixmap()
        return Image.frombytes('RGB',(pix.width,pix.height),pix.samples)

