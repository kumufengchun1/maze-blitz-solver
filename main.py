import os


def solve(g, s, e, W):
    # g: bytearray, 0 = open, 3 = wall; 1 = visited from S, 2 = visited from E
    g[s] = 1
    g[e] = 2
    fa = [s]
    fb = [e]
    da = db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            mark = 1
            other = 2
            cur = fa
            d = da
        else:
            mark = 2
            other = 1
            cur = fb
            d = db
        nxt = []
        ap = nxt.append
        for p in cur:
            n = p + 1
            v = g[n]
            if v == 0:
                g[n] = mark
                ap(n)
            elif v == other:
                return da + db + 1
            n = p - 1
            v = g[n]
            if v == 0:
                g[n] = mark
                ap(n)
            elif v == other:
                return da + db + 1
            n = p + W
            v = g[n]
            if v == 0:
                g[n] = mark
                ap(n)
            elif v == other:
                return da + db + 1
            n = p - W
            v = g[n]
            if v == 0:
                g[n] = mark
                ap(n)
            elif v == other:
                return da + db + 1
        if mark == 1:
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
