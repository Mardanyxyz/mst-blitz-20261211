import os

def main():
    inp = os.listdir('/input')[0]
    with open('/input/' + inp, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        ans = 0
    else:
        # Triples (w, u, v): zip over strided slices is C-level, faster than
        # a comprehension. Self-loops are skipped in the main loop instead.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()
        # parent[x] < 0 at a root: -parent[x] is the tree size. One list
        # instead of parent + size.
        parent = [-1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            # find(u) with path halving, inlined
            while parent[u] >= 0:
                p = parent[u]
                parent[u] = parent[p] if parent[p] >= 0 else p
                u = p
            ru = u
            # find(v) with path halving, inlined
            while parent[v] >= 0:
                p = parent[v]
                parent[v] = parent[p] if parent[p] >= 0 else p
                v = p
            rv = v
            if ru != rv:
                # union by size: more negative = bigger tree
                if parent[ru] > parent[rv]:
                    ru, rv = rv, ru
                parent[ru] += parent[rv]
                parent[rv] = ru
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs('/output', exist_ok=True)
    out = inp[:-3] + '.out' if inp.endswith('.in') else inp + '.out'
    with open('/output/' + out, 'w') as f:
        f.write(str(ans))
        f.write('\n')

main()
