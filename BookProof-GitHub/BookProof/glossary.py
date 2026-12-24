"""Separate glossary and protection lists. Examples are not active rules."""
from pathlib import Path
import csv,io
def migrate(cfg):
    pairs=[];words=cfg.get('protected','').splitlines()
    for raw in cfg.get('terms','').splitlines():
        a,_,b=raw.partition('=')
        if not a.strip():continue
        if b.strip():pairs.append(a.strip()+'='+b.strip())
        else:words.append(a.strip())
    return dict(cfg,terms='\n'.join(pairs),protected='\n'.join(dict.fromkeys(words)))
def entries(text,kind):
    result={}
    for i,line in enumerate(text.splitlines(),1):
        if not line.strip():continue
        a,sep,b=line.partition('=')
        a=a.strip();b=b.strip()
        if not a or (kind=='terms' and not b) or (kind=='protected' and sep):raise ValueError(f'第 {i} 行：'+('原词=译名' if kind=='terms' else '保护词每行一个'))
        if a in result and b!=result[a]:raise ValueError('译名冲突：'+a)
        result[a]=b
    return result
def load(path,kind,existing=''):
    raw=Path(path).read_bytes()
    if raw.startswith((b'\xff\xfe',b'\xfe\xff')):s=raw.decode('utf16')
    else:
        try:s=raw.decode('utf-8-sig')
        except UnicodeError:s=raw.decode('gb18030')
    data=entries(existing,kind)
    try:sep=csv.Sniffer().sniff(s[:4096],delimiters=',;\t').delimiter
    except csv.Error:sep=','
    found=0;first=True
    for i,row in enumerate(csv.reader(io.StringIO(s),delimiter=sep,strict=True),1):
        cells=[x.strip() for x in row]
        if not any(cells):continue
        if first and cells[0].casefold() in ('原词','原文','原語','原詞','源词','source','term','word','保护词','保護詞','protected','protected word'):
            first=False;continue
        first=False
        if kind=='terms' and len(cells)==1 and '=' in cells[0]:cells=cells[0].split('=',1)
        if kind=='protected' and len(cells)==2 and not cells[1]:cells.pop()
        if len(cells)!=(2 if kind=='terms' else 1) or not all(cells) or '=' in cells[0] or any('\n' in x or '\r' in x for x in cells):raise ValueError(f'CSV 第 {i} 行不匹配：术语两列，保护词一列')
        a=cells[0];b=cells[1] if len(cells)>1 else ''
        if a in data and data[a]!=b:raise ValueError('译名冲突：'+a)
        data[a]=b;found+=1
    if not found:raise ValueError('CSV 无数据')
    return '\n'.join(a+'='+b if b else a for a,b in data.items())
def dump(path,kind,text):
    data=entries(text,kind)
    if any(x.startswith(('=','+','-','@')) for pair in data.items() for x in pair):raise ValueError('为防止电子表格执行公式，请移除开头的 = + - @')
    with Path(path).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['原词','译名'] if kind=='terms' else ['保护词'])
        for a,b in data.items():w.writerow([a,b] if b else [a])

