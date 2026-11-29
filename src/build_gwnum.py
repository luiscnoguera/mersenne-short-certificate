"""Fetch pinned official Prime95 sources and build an offline adapter (Linux x86-64)."""
import argparse, hashlib, platform, subprocess, sys, urllib.request, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SHA='bdc843a547a6f91dc67004a3efbcd99858af7db075ecd77b7188b23e5ac2ce2a'
URL='https://www.mersenne.org/download/software/v30/30.19/p95v3019b21.source.zip'
def run(cmd,cwd=None):
    print('+',' '.join(map(str,cmd)),flush=True)
    subprocess.run(list(map(str,cmd)),cwd=cwd,check=True)
def build(base,archive=None):
    if platform.system()!='Linux' or platform.machine()!='x86_64':
        raise RuntimeError('This recipe requires Linux x86-64.')
    base=Path(base).resolve(); base.mkdir(parents=True,exist_ok=True)
    arc=Path(archive).resolve() if archive else base/'p95v3019b21.source.zip'
    def valid(): return arc.is_file() and hashlib.sha256(arc.read_bytes()).hexdigest()==SHA
    if not valid() and not archive:
        try: urllib.request.urlretrieve(URL,arc)
        except Exception as e: print('Direct download failed:',e)
    if not valid() and not archive:
        run([sys.executable,'-m','pip','install','-q','gdown'])
        run([sys.executable,'-m','gdown','1VeVVZGPiy7k0txUDIkH_TBBi2Qf0HbOE','-O',arc])
    if not valid(): raise RuntimeError('Official source SHA-256 mismatch; refusing build.')
    print('Verified source:',SHA)
    src=base/'upstream'; src.mkdir(exist_ok=True)
    with zipfile.ZipFile(arc) as z: z.extractall(src)
    m=list(src.rglob('gwnum/make64'))
    if len(m)!=1: raise RuntimeError('Expected one gwnum/make64')
    gw=m[0].parent
    if not (gw/'linux64/gwnum.a').exists(): raise RuntimeError('Missing upstream prebuilt assembly archive')
    inc=[gw,gw.parent,gw.parent/'qd',Path('/usr/local/include')]
    sq=list(src.rglob('sqlite3.c'))
    if not sq: raise RuntimeError('Expected bundled SQLite amalgamation in pinned source')
    inc.append(sq[0].parent)
    for h in src.rglob('dd_real.h'): inc.extend((h.parent,h.parent.parent))
    flags=' '.join('-I'+str(x) for x in dict.fromkeys(inc))
    run(['make','-f','make64','clean'],gw)
    (gw/'gwnum.a').unlink(missing_ok=True)
    run(['make','-f','make64','-j2','CC=gcc','CPP=g++','CXX=g++',
         'CFLAGS='+flags+' -std=gnu99 -DX86_64 -O2 -fcommon',
         'CPPFLAGS='+flags+' -std=c++11 -DX86_64 -O2','gwnum.a'],gw)
    binary=base/'bench_gwnum'
    run(['gcc','-O3','-std=gnu99','-DX86_64','-no-pie','-I'+str(gw),'-I'+str(gw.parent),
         ROOT/'src/bench_gwnum.c',gw/'gwnum.a','-lgmp','-lsqlite3','-lstdc++','-lpthread','-lm','-ldl','-o',binary])
    return binary
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--build-dir',default=str(ROOT/'build'));a.add_argument('--archive');args=a.parse_args();print(build(args.build_dir,args.archive))
