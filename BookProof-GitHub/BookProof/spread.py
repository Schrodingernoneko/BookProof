"""One source scan per spread, no overflow onto a different page."""
import re,os
from pathlib import Path
import pymupdf as pdf

def clean(t):
    return re.sub(r'(?m)^〔\d+页 [^〕\n]+〕[ \t]*\r?\n?', '', t).strip()

def layout(text,width,height,face,latin):
    for half in range(36,11,-1):
        fs=half/2
        lines=[];y=fs
        for para in text.splitlines():
            if not para.strip():continue
            indent=0 if latin or len(para)<16 else fs*1.5
            used=indent;line=''
            for token in re.findall(r"[a-zA-Z0-9’'-]+|.",para.strip()):
                tw=face.text_length(token,fontsize=fs)
                for word in ([token] if tw<=width-indent else token):
                    w=face.text_length(word,fontsize=fs)
                    if used+w>width and line:
                        if word in '，。？！；：、”」』）' and len(line)>1:
                            line,tail=line[:-1],line[-1]
                        else:tail=''
                        lines.append((indent,y,line));y+=fs*1.52
                        line=tail;indent=0;used=face.text_length(tail,fontsize=fs)
                    if not line and word.isspace():continue
                    line+=word;used+=w
            if line:lines.append((indent,y,line));y+=fs*1.91
        if not lines or lines[-1][1]+fs*.35<=height:return fs,lines
    raise ValueError('译文过长，6pt 仍无法排入一页；请先校订译文。')

def compose(src,dst,rows,title,only=False):
    src,dst=Path(src),Path(dst)
    if src.resolve()==dst.resolve() or (dst.exists() and src.samefile(dst)):raise ValueError('不可覆盖原书')
    if not rows:raise ValueError('无可排印正文')
    ink=(.115,.154,.161);red=(.56,.203,.142);gray=(.33,.37,.37)
    fonts=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
    song=fonts/'simsun.ttc'
    face=pdf.Font(fontfile=str(song)) if song.exists() else pdf.Font('china-s')
    english=pdf.Font('tiro');japanese=pdf.Font('japan')
    with pdf.open(src) as doc,pdf.open() as result:
        for rec in rows:
            n=rec['n'];original=doc[n-1];rect=original.rect
            body=clean(rec['text']);lang=rec.get('lang','中文')
            dx=500 if only else 0
            page=result.new_page(width=1000-dx,height=690)
            page.draw_rect(page.rect,color=None,fill=(.997,.992,.975))
            if not only:
                page.draw_rect(pdf.Rect(0,0,500,690),color=None,fill=(.921,.913,.878))
                if original.get_contents():page.show_pdf_page(pdf.Rect(12,13,488,677),doc,n-1)
                page.draw_line((499.6,0),(499.6,690),color=(.77,.76,.71),width=.6)
            if song.exists():page.insert_font(fontname='Song',fontfile=str(song))
            name='Song' if song.exists() else 'china-s'
            page.insert_text((540-dx,47),title[:30],fontname=name,fontsize=11,color=gray)
            page.draw_line((540-dx,61),(960-dx,61),color=(.75,.73,.67),width=.55)
            page.draw_line((540-dx,61),(570-dx,61),color=red,width=1.6)
            page.insert_text((933-dx,653),str(n).zfill(2),fontname='tiro',fontsize=12,color=gray)
            crops=[pdf.Rect(x*rect.width,y*rect.height,r*rect.width,b*rect.height) for x,y,r,b in rec.get('media',[])]
            width,height=418,540
            if crops:
                tall=len(crops)==1 and crops[0].height>crops[0].width*1.7
                if not body:area=pdf.Rect(540-dx,80,960-dx,620)
                elif tall:width=257;area=pdf.Rect(813-dx,82,960-dx,620)
                else:height=328;area=pdf.Rect(540-dx,425,960-dx,620)
                for k,crop in enumerate(crops):
                    step=area.width/len(crops)
                    target=pdf.Rect(area.x0+k*step,area.y0,area.x0+(k+1)*step-3,area.y1)
                    pix=original.get_pixmap(clip=crop,matrix=pdf.Matrix(3,3),alpha=False)
                    page.insert_image(target,stream=pix.tobytes('png'))
            if rec.get('vertical'):
                import vertical
                vertical.draw(page,540-dx,80,width,height,body,name)
                continue
            latin=lang=='英文' and body.isascii()
            font,fn=(english,'tiro') if latin else ((japanese,'japan') if lang=='日文' else (face,name))
            try:fs,lines=layout(body,width,height,font,lang=='英文')
            except ValueError as exc:raise ValueError(f'PDF {n} · {exc}') from exc
            for x,y,t in lines:page.insert_text((540-dx+x,80+y),t,fontname=fn,fontsize=fs,color=ink)
        result.set_metadata({'title':title,'creator':'BookProof · 书校'})
        result.subset_fonts()
        result.save(dst,garbage=4,deflate=True)

