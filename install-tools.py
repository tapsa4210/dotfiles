#!/usr/bin/env python3
"""Install or undo the four user commands with conflict checks."""
import sys,os,fcntl,subprocess,tempfile,shutil
from pathlib import Path
if os.geteuid()==0 or sys.argv[1:] not in (['check'],['apply'],['undo']):
    sys.exit('Run as your user: python3 install-tools.py check|apply|undo')
action=sys.argv[1]
home=Path.home()
os.umask(0o077)
lock=os.open(home,os.O_RDONLY)
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
state=Path(os.environ.get('XDG_STATE_HOME') or home/'.local/state')/'kaamos/maintenance-1.5'
source=Path(__file__).resolve().parent/'scripts'
scripts=home/'.config/scripts'
rc=(home/'.zshrc').resolve(strict=True)
key='  alias up=~/.config/scripts/update update=~/.config/scripts/update'
block=key+'\n  alias cleanup=~/.config/scripts/cleanup snapshot=~/.config/scripts/snapshot health=~/.config/scripts/health'
items=[]
for name in ['snapshot','update','cleanup','health','zshrc']:
    target=rc if name=='zshrc' else scripts/name
    if target.is_symlink() or (target.exists() and not target.is_file()):
        sys.exit('Check nonregular target '+str(target))
    old=target.read_bytes() if target.exists() else None
    if action=='undo':
        if not state.is_dir(): sys.exit('No saved installation')
        if not (state/(name+'.new')).exists(): continue
        if old!=(state/(name+'.new')).read_bytes():sys.exit('Local edits found: '+str(target))
        new=(state/name).read_bytes() if (state/name).exists() else None
    elif name=='zshrc':
        text=old.decode()
        if block in text:continue
        if text.splitlines().count(key)!=1:sys.exit('Unexpected Void alias block in ~/.zshrc')
        new=text.replace(key,block).encode()
    else:
        new=(source/name).read_bytes()
    if old==new:continue
    if new is not None:
        if name=='snapshot':compile(new,'snapshot','exec')
        else:subprocess.run(['zsh' if name=='zshrc' else 'bash','-n'],input=new,check=True)
    print(('Remove ' if new is None else 'Replace ' if old is not None else 'Create ')+str(target))
    items.append((name,target,old,new,target.stat().st_mode&0o777 if old is not None else 0o755))
if not items:print('Already installed.');sys.exit()
if action=='check':sys.exit()
if action=='apply':
    if state.exists():sys.exit('Backup already present. Check local changes first.')
    scripts.mkdir(exist_ok=True,parents=True)
    state.mkdir(parents=True)
    for name,t,old,new,mode in items:
        if old is not None:
            (state/name).write_bytes(old)
            (state/name).chmod(mode)
        (state/(name+'.new')).write_bytes(new)
def write(t,data,mode):
    if data is None:t.unlink();return
    with tempfile.NamedTemporaryFile(dir=t.parent,delete=False) as f:
        p=Path(f.name)
        f.write(data)
    try:
        p.chmod(mode)
        p.replace(t)
    finally:p.unlink(missing_ok=True)
done=[]
try:
    for name,t,old,new,mode in items:
        if (t.read_bytes() if t.exists() else None)!=old:sys.exit('Concurrent edit '+str(t))
        permissions=mode if name=='zshrc' else 0o755
        if action=='undo' and new is not None: permissions=(state/name).stat().st_mode&0o777
        write(t,new,permissions)
        done.append((t,old,mode))
except BaseException:
    for args in reversed(done):write(*args)
    if action=='apply':shutil.rmtree(state)
    raise
if action=='undo':shutil.rmtree(state)
print('Open a fresh terminal to use the current aliases.')
