"""Offline matched gwnum benchmark. Default: small tests and a large 300-step control."""
import argparse, json, math, platform, statistics, subprocess, tempfile, time
from pathlib import Path
from reference import load, parameters
from build_gwnum import SHA, ROOT

def run(binary,p,steps,c,threads,motor):
    with tempfile.TemporaryDirectory() as tmp:
        a,b=Path(tmp)/'input.hex',Path(tmp)/'output.hex';a.write_text(format(c,'x')+'\n')
        t=time.perf_counter()
        proc=subprocess.run([str(binary),str(p),str(steps),str(a),str(b),str(threads),motor],stdout=subprocess.PIPE,text=True,check=True)
        result=json.loads(proc.stdout.strip().splitlines()[-1]);result['wall_seconds']=time.perf_counter()-t
        x=int(b.read_text(),16)
        print(result,flush=True)
        return x,result

def benchmark(binary,p=756839,threads=2,full=False,repetitions=1,certificate=None,output=None):
    binary=Path(binary).resolve()
    if threads<1 or repetitions<1: raise ValueError('Positive threads/repetitions required')
    j=p//3+1;N=parameters(p,j)
    if any(p%d==0 for d in range(3,math.isqrt(p)+1,2)): raise ValueError('Benchmark expects prime exponent')
    for q in (11,31,127,521,3217):
        r,_=run(binary,q,q-2,4,threads,'gmp');s,_=run(binary,q,q-2,4,threads,'gwnum')
        if r!=s or (s==0)!=(q!=11): raise RuntimeError(f'LL control failed: {q}')
        k=q//3+1;c,_=run(binary,q,q-k,4,threads,'gwnum');s,_=run(binary,q,k-2,c,threads,'gwnum')
        if s!=r: raise RuntimeError(f'Certificate control failed: {q}')
    path=Path(certificate) if certificate else ROOT/'data'/f'certificado_M{p}.json'
    construction=None
    if path.exists():
        cp,cj,_,c,_=load(path)
        if (cp,cj)!=(p,j): raise ValueError('Wrong certificate parameters')
        c=int(c)
    else:
        c,construction=run(binary,p,p-j,4,threads,'gwnum')
        path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps({'p':p,'j':j,'c_hex':format(c,'x')}))
    k=min(300,j-2)
    a,m1=run(binary,p,k,c,threads,'gmp');b,m2=run(binary,p,k,c,threads,'gwnum')
    if a!=b: raise RuntimeError('Exact control mismatch')
    print('Full residues agree after',k,'steps')
    report={'p':p,'j':j,'threads':threads,'source_sha256':SHA,'platform':platform.platform(),'construction':construction,'control':[m1,m2],'trials':[]}
    if full:
        for i in range(repetitions):
            cases=[('LL',p-2,4),('certificate',j-2,c)]
            if i%2: cases.reverse()
            row={}
            for name,steps,seed in cases:
                r,m=run(binary,p,steps,seed,threads,'gwnum')
                if r!=0: raise RuntimeError(f'{name}: nonzero final residue; investigate')
                row[name]=m
            if row['LL']['fftlen']!=row['certificate']['fftlen']: raise RuntimeError('Unmatched FFT length')
            report['trials'].append(row)
        ll=statistics.median(r['LL']['seconds'] for r in report['trials']);v=statistics.median(r['certificate']['seconds'] for r in report['trials'])
        report.update(speedup=ll/v,time_saving_percent=100*(1-v/ll),squaring_saving_percent=100*(1-(j-2)/(p-2)))
        print(f'LL={ll:.6f}s certificate={v:.6f}s speedup={ll/v:.6f}x saving={100*(1-v/ll):.6f}%')
    dest=Path(output) if output else ROOT/'build'/f'benchmark_M{p}.json'
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--binary',default=str(ROOT/'build/bench_gwnum'));a.add_argument('--p',type=int,default=756839);a.add_argument('--threads',type=int,default=2);a.add_argument('--full',action='store_true');a.add_argument('--repetitions',type=int,default=1);a.add_argument('--certificate');a.add_argument('--output');x=a.parse_args();benchmark(x.binary,x.p,x.threads,x.full,x.repetitions,x.certificate,x.output)
