"""Windows hotkeys. Register the replacement before releasing the old key."""
import ctypes,ctypes.wintypes as wt,threading
USER=ctypes.WinDLL('user32',use_last_error=True)
DEFAULT='Ctrl+Alt+S'
MOD={'Ctrl':2,'Alt':1,'Shift':4,'Win':8}
KEYS={chr(i):i for i in (*range(48,58),*range(65,91))}
KEYS.update({f'F{i}':111+i for i in range(1,25) if i!=12})
KEYS.update({f'Num{i}':96+i for i in range(10)})
KEYS.update(Space=32,PageUp=33,PageDown=34,End=35,Home=36,Left=37,Up=38,Right=39,Down=40,Insert=45,Delete=46,PrintScreen=44,Pause=19)
def parse(value):
    parts=[s.strip().lower() for s in value.split('+')]
    names={k.lower():k for k in (*MOD,*KEYS)}
    names.update(control='Ctrl',windows='Win',prtsc='PrintScreen')
    parts=[names.get(s) for s in parts]
    mods=parts[:-1];key=parts[-1]
    if key not in KEYS or not all(k in MOD for k in mods) or len(set(mods))!=len(mods):raise ValueError('invalid')
    if not mods and not (key in ('PrintScreen','Pause') or key.startswith('F') and len(key)>1):raise ValueError('modifier required')
    return '+'.join([k for k in MOD if k in mods]+[key]),sum(MOD[k] for k in mods),KEYS[key]

def record(event):
    key=next((k for k,code in KEYS.items() if code==event.keycode),None)
    if not key:return ''
    down=ctypes.windll.user32.GetAsyncKeyState
    mods=[k for k,v in [('Ctrl',17),('Alt',18),('Shift',16),('Win',91)] if down(v)&32768 or (k=='Win' and down(92)&32768)]
    return '+'.join(mods+[key])

class Binding:
    def __init__(self,events):
        self.events=events
        self.active=None
    def change(self,value,path=None):
        name,mask,code=parse(value)
        previous=self.active
        if previous and previous[0]==name:
            if path:path.write_text(name,'utf8')
            return name
        ready=threading.Event();result=[];error=[]
        user=USER
        def listen():
            msg=wt.MSG()
            user.PeekMessageW(ctypes.byref(msg),None,0,0,0)
            if not user.RegisterHotKey(None,51,mask|0x4000,code):
                error.append(ctypes.get_last_error());ready.set();return
            result.append(ctypes.windll.kernel32.GetCurrentThreadId());ready.set()
            try:
                while user.GetMessageW(ctypes.byref(msg),None,0,0)>0:
                    if msg.message==0x312:self.events.put(('start',None))
            finally:user.UnregisterHotKey(None,51)
        thread=threading.Thread(target=listen,daemon=True)
        thread.start();ready.wait()
        if not result:raise RuntimeError(name+' · '+str(error[0])+' · '+ctypes.FormatError(error[0]).strip())
        try:
            if path:path.write_text(name,'utf8')
        except OSError:
            user.PostThreadMessageW(result[0],0x12,0,0);raise
        self.close()
        self.active=(name,result[0],thread)
        return name
    def close(self):
        if self.active:
            _,tid,thread=self.active
            USER.PostThreadMessageW(tid,0x12,0,0)
            thread.join(.3);self.active=None

