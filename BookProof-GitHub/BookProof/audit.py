"""Review-only suggestions and translation alignment; never edits the PDF."""
import re,unicodedata
from difflib import SequenceMatcher

def retain(d,win,a,b,reason):
    if a==b:return
    left,text,right,coords=win
    row=dict(old=a,new=b,reason=reason,marks=[])
    places=[]
    if a:
        p=text.find(a)
        if p>=0 and p==text.rfind(a):
            places=[p]
        elif p<0 and a in left+text+right and (left+text+right).count(a)==1:
            places=[(left+text+right).index(a)-len(left)]
    if places:
        start=places[0]
        x=0
        while x<min(len(a),len(b)) and a[x]==b[x]:x+=1
        end=len(a)
        while end>x and len(a)-end<len(b)-x and a[end-1]==b[len(b)-1-(len(a)-end)]:end-=1
        if x==end:x=max(0,x-1);end=x+1
        for k in range(max(0,start+x),min(len(coords),start+end)):
            _,i,j=coords[k]
            if row['marks'] and row['marks'][-1][0]==i:row['marks'][-1][2]=j+1
            else:row['marks'].append([i,j,j+1])
        if 0<=start and start+len(a)<=len(coords):
            _,i,j=coords[start]
            if coords[start+len(a)-1][1]==i and str(i) not in d['edits']:
                row['anchor']=[i,j,j+len(a)]
    if coords:row['region']=[coords[0][1],coords[-1][1]]
    rows=d.setdefault('review_only',[])
    if row not in rows:rows.append(row)

def marks(d,i,proposals):
    if str(i) in d['edits']:return []
    return [(x,y) for x,y,*_ in proposals(d,i)]+[(x,y) for r in d.get('review_only',[]) for j,x,y in r['marks'] if j==i]

def detail(d,i=None):
    for r in d.get('review_only',[]):
        if i is None or any(m[0]==i for m in r['marks']):
            yield f"{r['old']} → {r['new'] or '∅'} ({r['reason']})"

ARTICLE=re.compile(r'第\s*([〇零一二三四五六七八九十百千萬万壹貳參拾兩两\d]+)\s*[条條]|(?:Article|Art\.)\s*(\d+)\b',re.I)
def number(m):
    s=unicodedata.normalize('NFKC',m.group(1) or m.group(2)).translate(str.maketrans('〇零一二三四五六七八九壹貳參兩两拾萬','0012345678912322十万'))
    total=unit=0;buf=''
    for c in s:
        if c.isdecimal():buf+=c
        elif c=='万':total+=(unit+int(buf or 0))*10000;unit=0;buf=''
        else:unit+=int(buf or 1)*{'十':10,'百':100,'千':1000}[c];buf=''
    return total+unit+int(buf or 0)
def articles(s):
    return [(number(m),m.start(),m.end()) for m in ARTICLE.finditer(s) if len(m.group(0))<45]
def mismatch(src,tgt):
    return [i[0] for i in articles(src)]!=[i[0] for i in articles(tgt)]
def highlights(d,j,src,tgt,proposals,translated):
    seg=d.get('segments') or []
    lo,hi=(seg[j][1][0][1:] if translated and j<len(seg) else (0,len(d['lines'])-1))
    A=articles(src);B=articles(tgt)
    ranges=set()
    def section(k):
        return (B[k][1],B[k+1][1] if k+1<len(B) else len(tgt))
    if translated:
        for op,a,b,c,e in SequenceMatcher(None,[v[0] for v in A],[v[0] for v in B],autojunk=False).get_opcodes():
            if op=='equal':continue
            for k in range(c,e):ranges.add(section(k))
            if c==e:ranges.add(section(max(0,c-1)) if B else (0,len(tgt)))
    for i in range(lo,hi+1):
        hits=marks(d,i,proposals)
        if not hits:continue
        raw=d['lines'][i][0]
        for x,y in hits:
            pos=-1
            for radius in (14,7,3,0):
                p=max(0,x-radius);q=min(len(raw),y+radius)
                needle=raw[p:x]
                tail=raw[y:q]
                pat=re.escape(needle)+'.'*(y-x)+re.escape(tail)
                matches=list(re.finditer(pat,src,re.S))
                if len(matches)==1:pos=matches[0].start()+x-p;break
            if not translated and pos>=0 and len(tgt)==len(src):
                ranges.add((pos,pos+y-x));continue
            prev=[v for v in A if v[1]<=pos]
            ids=[k for k,v in enumerate(B) if prev and v[0]==prev[-1][0]]
            if len(ids)==1:ranges.add(section(ids[0]));continue
            if pos>=0 and src.count('\n\n')==tgt.count('\n\n'):
                parts=tgt.split('\n\n');k=src[:pos].count('\n\n')
                start=sum(len(v)+2 for v in parts[:k])
                ranges.add((start,start+len(parts[k])))
            else:ranges.add((0,len(tgt)))
    for r in d.get('review_only',[]):
        if not r['marks'] and 'region' in r and r['region'][0]<=hi and lo<=r['region'][1]:
            ranges.add((0,len(tgt)))
    return sorted(ranges)
