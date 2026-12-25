"""Whole-page Tesseract OCR with coordinates in original preview pixels."""
from pathlib import Path
import re,subprocess,shutil,os
import pymupdf as fitz

LANG={'竖排繁中':'chi_tra_vert','横排繁中':'chi_tra','横版简中':'chi_sim'}

class Reader:
    def __init__(self,source):
        self.lang=LANG.get(source)

    def page(self,page,size):
        exe=shutil.which('tesseract') or str(Path(os.environ.get('ProgramFiles',r'C:\Program Files'))/'Tesseract-OCR/tesseract.exe')
        pix=page.get_pixmap(dpi=250,colorspace=fitz.csGRAY,alpha=False)
        mode='5' if self.lang.endswith('_vert') else '3'
        try:
            data=subprocess.run([exe,'stdin','stdout','-l',self.lang,'--psm',mode,'tsv'],
                input=pix.tobytes('png'),capture_output=True,check=True,timeout=180,creationflags=0x08000000).stdout.decode('utf8')
        except (OSError,subprocess.SubprocessError) as exc:
            raise RuntimeError(f'Tesseract {self.lang} 识别失败，请检查语言包或切换 NDL：{exc}') from exc
        sx,sy=size[0]/pix.width,size[1]/pix.height
        lines=[];words=[];box=None
        def flush():
            if words and box:
                text=re.sub(r'(?<=[㐀-鿿，。！？、]) | (?=[㐀-鿿，。！？、])','', ' '.join(words))
                lines.append([text,box])
            words.clear()
        for row in data.splitlines():
            parts=row.split('\t',11)
            if len(parts)<12:continue
            if parts[0]=='4':
                flush()
                x,y,w,h=map(int,parts[6:10])
                box=[round(x*sx),round(y*sy),round((x+w)*sx),round((y+h)*sy)]
            elif parts[0]=='5' and parts[11].strip():words.append(parts[11].strip())
        flush()
        return 'Tesseract '+self.lang,lines
