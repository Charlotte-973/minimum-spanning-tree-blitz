import os

def main():
    inp = os.listdir("/input")[0]
    with open("/input/" + inp, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        ans = 0
    else:
        # Pack each edge into one int: (w << 32) | (u << 16) | v.
        # n <= 50000 < 2**16, so u and v fit in 16 bits each and the sort
        # order of the packed ints is exactly the order by weight.
        # Sorting ints beats sorting (w, u, v) tuples, and building the
        # packed list via zip over strided slices keeps the build in C
        # for the slicing/iteration part.
        edges = [(w << 32) | (u << 16) | v
                 for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            w = e >> 32
            u = (e >> 16) & 0xFFFF
            v = e & 0xFFFF
            # find root of u, path halving
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            # find root of v, path halving
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                if sz[u] < sz[v]:
                    u, v = v, u
                par[v] = u
                sz[u] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs("/output", exist_ok=True)
    out = inp[:-3] + ".out" if inp.endswith(".in") else inp + ".out"
    with open("/output/" + out, "wb") as f:
        f.write(str(ans).encode())

main()
