"""Speech-region layout; independent of the book translation UI."""
import json,re,statistics
from PIL import Image

STYLE='日本现代漫画对白。先通读各气泡，结合上下文理解谁在说话和句子承接，再译成自然口语。敬语要体现人物关系，不逐词直译。保留停顿、拟声和语气，不重复注音，不添加角色名或解说。'
STYLES=('常规','近代白话','现代日漫')

def enlarged(img):
    factor=max(1,min(3,round(1650/img.width),int(3600/max(img.size))))
    return img.resize((img.width*factor,img.height*factor),Image.Resampling.LANCZOS) if factor>1 else img,factor

def groups(page,img,scale=1,offset=0):
    boxes=[]
    for el in page.iter('LINE'):
        text=el.get('STRING','').strip()
        if not text:continue
        x,y,w,h=[int(el.get(k)) for k in ('X','Y','WIDTH','HEIGHT')]
        if min(w,h)>0:boxes.append((text,x,y,x+w,y+h,w,h,float(el.get('CONF',1))))
    if not boxes:return []
    unit=statistics.median(min(b[5],b[6]) for b in boxes)
    gray=img.convert('L')
    def ruby(a):
        # Small auxiliary columns adjacent to larger vertical type.
        s,x,y,r,b,w,h,c=a
        if w>.68*unit or w>=h:return False
        return any(q[5]>1.45*w and q[6]>q[5] and -.45*unit<=x-q[3]<.85*unit and
                   min(b,q[4])-max(y,q[2])>.6*h for q in boxes)
    boxes=[a for a in boxes if not ruby(a)]
    def separate(a,b):
        l,r=sorted((a,b),key=lambda q:q[1])
        y=max(l[2],r[2]);end=min(l[4],r[4])
        if r[1]<=l[3] or end<=y:return False
        gap=gray.crop((l[3],y,r[1],end))
        return any(v<128 for v in gap.resize((gap.width,1),Image.Resampling.BOX).getdata())
    def near(a,b):
        if (a[6]>=a[5])!=(b[6]>=b[5]):return False
        u=max(unit,min(a[5],a[6]),min(b[5],b[6]))
        if a[6]>=a[5]:
            overlap=min(a[4],b[4])-max(a[2],b[2])
            gap=max(a[1],b[1])-min(a[3],b[3])
            return (gap<1.6*u and overlap>=.27*min(a[6],b[6]) and not separate(a,b)) or (gap<-.55*u and -u*.7<overlap<=0)
        return max(a[2],b[2])-min(a[4],b[4])<1.25*u and min(a[3],b[3])-max(a[1],b[1])>.2*min(a[5],b[5])
    clusters=[]
    for a in boxes:
        hits=[g for g in clusters if any(near(a,b) for b in g)]
        group=[a]
        for g in hits:clusters.remove(g);group+=g
        clusters.append(group)
    def top(g):return min(b[2] for b in g)
    def right(g):return max(b[3] for b in g)
    ordered=[]
    while clusters:
        first=min(clusters,key=top)
        boundary=top(first)+max(2.8*unit,.5*(max(a[4] for a in first)-top(first)))
        band=[g for g in clusters if top(g)<boundary]
        for g in sorted(band,key=right,reverse=True):
            clusters.remove(g)
            vert=sum(a[6]>=a[5] for a in g)>=len(g)/2
            g.sort(key=lambda a:(-round(a[1]/unit),a[2]) if vert else (a[2],a[1]))
            ordered.append([[s,[round(x/scale)+offset,round(y/scale),round(r/scale)+offset,round(b/scale)]] for s,x,y,r,b,*_ in g])
    return ordered

def regions(d,current,auto):
    starts=d.get('bubbles',[]) or [0]
    result=[]
    for first,end in zip(starts,starts[1:]+[len(d['lines'])]):
        text=''.join(current(d,i,auto) for i in range(first,end)).strip()
        if text:result.append([text,[[d['n'],first,end-1]]])
    return result

def translate(texts,call):
    # Keep the whole scene for context. Reject results that lose a balloon.
    result=[]
    start=0
    while start<len(texts):
        end=start+1
        size=len(texts[start])
        while end<min(len(texts),start+24) and size+len(texts[end])<=700:
            size+=len(texts[end]);end+=1
        part=texts[start:end]
        start=end
        data={str(i+1):s for i,s in enumerate(part)}
        sys=STYLE+' 每个编号是一处发言，不是一个字或一列。返回同键 JSON 对象，每个值为整句译文，同一长句分属相邻气泡时，前一气泡用逗号或留白承接下一气泡，避免句号截断；不合并编号，不输出其他内容。'
        try:
            raw=call(sys,json.dumps(data,ensure_ascii=False))
            values=json.loads(re.sub(r'^```(?:json)?\s*|\s*```$','',raw.strip(),flags=re.I))
            if not isinstance(values,dict) or set(values)!=set(data) or not all(isinstance(v,str) and v.strip() for v in values.values()):raise ValueError('气泡数不一致')
            result.extend(values[k].strip() for k in data)
        except (ValueError,TypeError):
            for i,t in enumerate(part):
                ctx=' / '.join(part[max(0,i-1):i+2])
                result.append(call(STYLE+' 只译当前气泡，直接输出译文。以下相邻对白仅供理解，不要翻译：'+ctx,t))
    return result


