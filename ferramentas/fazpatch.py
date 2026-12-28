"""Patch binário simples (ops C = copia do original, D = dados novos), como no Faery-PTBR.
ops_de(a, b) -> [('C', off_orig, len) | ('D', off_novo, len)]"""
import sys

def ops_de(a, b, minimo=64, passo=1024):
    """indexa o original em blocos alinhados (a cada `passo` bytes) e ressincroniza por consulta ao índice"""
    idx = {}
    for p in range(0, len(a) - minimo, passo):
        idx.setdefault(a[p:p+minimo], p)
    ops = []; i = j = 0
    mv_a, mv_b = memoryview(a), memoryview(b)
    def iguais(i, j):
        hi = min(len(b) - i, len(a) - j); n = 0; step = 1 << 16
        while n < hi:
            m = min(step, hi - n)
            if mv_b[i+n:i+n+m] == mv_a[j+n:j+n+m]: n += m; continue
            l, h = 0, m
            while l < h:
                c = (l + h + 1) // 2
                if mv_b[i+n:i+n+c] == mv_a[j+n:j+n+c]: l = c
                else: h = c - 1
            return n + l
        return n
    def volta(off, t):
        while off > i and t > 0 and b[off-1] == a[t-1]: off -= 1; t -= 1
        return off, t
    while i < len(b):
        k = iguais(i, j) if j < len(a) else 0
        if k >= minimo:
            ops.append(('C', j, k)); i += k; j += k; continue
        achou = None
        off = i
        while off < len(b) - minimo:
            t = idx.get(b[off:off+minimo])
            if t is not None: achou = volta(off, t); break
            off += 1
        if not achou: ops.append(('D', i, len(b) - i)); break
        off, t = achou
        if off > i: ops.append(('D', i, off - i))
        i, j = off, t
    return ops

def confere(a, ops, b):
    """reaplica as ops sem montar o arquivo inteiro na memória e compara com b"""
    pos = 0
    for t, o, l in ops:
        if t == 'C' and a[o:o+l] != b[pos:pos+l]: return False
        if t == 'D' and o != pos: return False
        pos += l
    return pos == len(b)

if __name__ == '__main__':
    a = open(sys.argv[1], 'rb').read(); b = open(sys.argv[2], 'rb').read()
    ops = ops_de(a, b); assert confere(a, ops, b)
    print(len(ops), 'ops; dados', sum(l for t, o, l in ops if t == 'D'))
