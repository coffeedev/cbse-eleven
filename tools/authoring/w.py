import json, io, contextlib, sys
OUT = 'C:/Code/github/cbse-eleven/src/cs/'
def run(code, inp=None):
    buf = io.StringIO()
    g = {}
    if inp is not None:
        it = iter(inp); g['input'] = lambda p='': next(it)
    with contextlib.redirect_stdout(buf): exec(code, g)
    return buf.getvalue().rstrip('\n')
def C(code): return "```\n" + code.strip('\n') + "\n```"
def chk(code, exp):
    got = run(code.strip('\n'))
    assert got == exp, f"\nCODE:\n{code}\nGOT:\n{got!r}\nEXP:\n{exp!r}"
    return exp
def err(code, etype):
    try: run(code.strip('\n'))
    except etype: return etype.__name__
    except SyntaxError as e:
        if etype is SyntaxError: return 'SyntaxError'
        raise
    raise AssertionError(f'no {etype.__name__} in\n{code}')
def mcq(q, o, a, x): assert len(set(o)) == 4; return {"k":"mcq","q":q,"o":o,"a":a,"x":x}
def omcq(q, code, o, x):
    """output MCQ: the correct option is the actual output"""
    got = run(code.strip('\n'))
    assert got in o, f"\nCODE:\n{code}\nGOT {got!r} not in {o}"
    assert len(set(o)) == 4
    return {"k":"mcq","q":q + "\n" + C(code),"o":o,"a":o.index(got),"x":x}
def ar(A, R, a, x): return {"k":"ar","A":A,"R":R,"a":a,"x":x}
def vsa(q, a, x, kw=None): return {"k":"vsa","q":q,"a":a,"x":x,"kw":kw or [a]}
def w(m, q, pts, sol=None):
    d = {"k":"w","m":m,"q":q,"pts":pts}
    if sol: d["sol"] = sol
    return d
def cb(q, pts): return {"k":"w","m":4,"cb":True,"q":q,"pts":pts}
def save(n, name, notes, qs):
    s = '{"n":%d,"name":%s,"notes":[\n' % (n, json.dumps(name, ensure_ascii=False))
    s += ',\n'.join(json.dumps(x, ensure_ascii=False) for x in notes) + '\n],"qs":[\n'
    s += ',\n'.join(json.dumps(x, ensure_ascii=False) for x in qs) + '\n]}\n'
    io.open(OUT + '%02d.json' % n, 'w', encoding='utf-8', newline='\n').write(s)
    from collections import Counter
    print(n, name, len(qs), dict(Counter((q['k'], q.get('m'), q.get('cb')) for q in qs)))
