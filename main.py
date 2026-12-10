import os


def solve(g, s, e, W):
    # ga: walls + cells seen from S; gb: walls + cells seen from E (nonzero = blocked).
    ga = g
    gb = bytearray(g)
    ga[s] = 1
    gb[e] = 1
    fa = [s]
    fb = [e]
    da = db = 0
    # a meeting at levels (da, db) implies a real path of length da+db+1 >= Manhattan(S, E),
    # so the meeting check can be skipped while da+db+1 is below that bound.
    rs, cs = divmod(s, W)
    re_, ce = divmod(e, W)
    man = abs(rs - re_) + abs(cs - ce)
    while fa and fb:
        if len(fa) <= len(fb):
            cur = fa
            gm = ga
            go = gb
        else:
            cur = fb
            gm = gb
            go = ga
        nxt = []
        ap = nxt.append
        for p in cur:
            n = p + 1
            if not gm[n]:
                gm[n] = 1
                ap(n)
            n = p - 1
            if not gm[n]:
                gm[n] = 1
                ap(n)
            n = p + W
            if not gm[n]:
                gm[n] = 1
                ap(n)
            n = p - W
            if not gm[n]:
                gm[n] = 1
                ap(n)
        # new level cells are open, so nonzero in the other grid means that side saw it
        if da + db + 1 >= man and any(map(go.__getitem__, nxt)):
            return da + db + 1
        if cur is fa:
            fa = nxt
            da += 1
        else:
            fb = nxt
            db += 1
    return -1


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read().split()
    tbl = bytearray(range(256))
    tbl[ord('#')] = 3
    tbl[ord('.')] = 0
    tbl[ord('S')] = 0
    tbl[ord('E')] = 0
    tbl = bytes(tbl)
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(data[pos])
        c = int(data[pos + 1])
        pos += 2
        rows = data[pos:pos + r]
        pos += r
        W = c + 2
        raw = b'#' * (W + 1) + b'##'.join(rows) + b'#' * (W + 1)
        s = raw.find(b'S')
        e = raw.find(b'E')
        if s < 0 or e < 0:
            out.append('-1')
            continue
        g = bytearray(raw.translate(tbl))
        out.append(str(solve(g, s, e, W)))
    base = name[:-3] if name.endswith('.in') else os.path.splitext(name)[0]
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + base + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


main()
