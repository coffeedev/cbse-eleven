import sys; sys.path.insert(0, '../cs')
import w as W
from w import mcq, ar, vsa
W.OUT = 'C:/Code/github/cbse-eleven/src/eng/'
def t(tag, m, q, pts): return {"k":"w","m":m,"t":tag,"q":q,"pts":pts}
def g(q, o, a, x): d = mcq(q, o, a, x); d["t"] = "gram"; return d
save = W.save
import random as _r
def g(q, o, a, x):
    o = list(o); right = o[a]; _r.Random(q).shuffle(o)
    d = mcq(q, o, o.index(right), x); d["t"] = "gram"; return d
