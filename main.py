"""Resolve a single hypothetical byte range against a known representation length without network access."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x


def rows(x, limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def ident(s):
    require(isinstance(s,str) and bool(re.fullmatch(r'[A-Za-z0-9_.:-]{1,128}',s)), 'invalid identifier')
    return s


def integer(x, low=0, high=10**12):
    require(type(x) is int and low<=x<=high, 'invalid integer')
    return x


def unique_pairs(pairs):
    d={}
    for k,v in pairs:
        require(k not in d, 'duplicate JSON key')
        d[k]=v
    return d


def reject_constant(value):
    raise ValueError('nonfinite JSON constant')


def parse_json(text):
    return json.loads(text, object_pairs_hook=unique_pairs, parse_constant=reject_constant)

def analyze(p):
    fields(p,'length range'); n=integer(p['length']); s=p['range']; require(isinstance(s,str) and len(s)<=64); m=re.fullmatch(r'bytes=([0-9]{1,13})?-([0-9]{1,13})?',s); require(m is not None and any(m.groups())); a,b=m.groups(); a=int(a) if a is not None else None; b=int(b) if b is not None else None
    if a is not None and b is not None: require(a<=b,'reversed range')
    if n==0 or (a is not None and a>=n) or (a is None and b==0): return {'satisfiable':False,'length':0,'start':None,'end':None}
    start=max(0,n-b) if a is None else a; end=n-1 if a is None or b is None else min(b,n-1)
    return {'satisfiable':True,'length':end-start+1,'start':start,'end':end}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(parse_json(data)),indent=2,allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()
