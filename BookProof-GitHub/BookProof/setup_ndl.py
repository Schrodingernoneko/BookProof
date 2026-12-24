"""Install the unmodified upstream runtime locally, never in the source archive."""
from pathlib import Path
import hashlib,json,shutil,tempfile,urllib.request,zipfile
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'.build'
DEST=BASE/'ndl-2.0'
NAME='ndlocr_lite_v2.0.0_windows.zip'
SHA='8feb2db7b7d117925b333c07310df6c2ee03f2fe20a652cf26298b2bbf07c442'
def install():
    if (DEST/'windows/app/src/ocr.pyc').is_file():return
    BASE.mkdir(exist_ok=True)
    print('Setting up NDLOCR-Lite 2.0 (National Diet Library, Japan). See THIRD_PARTY.md.')
    with tempfile.TemporaryDirectory(dir=BASE) as tmp:
        tmp=Path(tmp)
        archive=next((p/NAME for p in (ROOT,Path.home()/'Downloads') if (p/NAME).is_file()),None)
        if not archive:
            print('Downloading official release (~287 MB)...')
            with urllib.request.urlopen('https://api.github.com/repos/ndl-lab/ndlocr-lite/releases',timeout=30) as r:
                urls=[a['browser_download_url'] for rel in json.load(r) for a in rel['assets'] if a['name']==NAME]
            if not urls:raise RuntimeError('Missing official asset: '+NAME)
            archive=tmp/NAME
            with urllib.request.urlopen(urls[0],timeout=120) as r,archive.open('wb') as f:shutil.copyfileobj(r,f)
        with archive.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=SHA:raise RuntimeError('Unexpected SHA256: '+str(archive))
        with zipfile.ZipFile(archive) as z:z.extractall(tmp/'runtime')
        if not (tmp/'runtime/windows/app/src/ocr.pyc').is_file():raise RuntimeError('Unexpected NDL layout')
        (tmp/'runtime').rename(DEST)
if __name__=='__main__':install()
