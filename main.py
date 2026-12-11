import os
from heapq import heappush, heappop

INF = 1 << 62


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    it = list(map(int, data.split()))
    n, m, q = it[0], it[1], it[2]

    adj = [[] for _ in range(n)]
    end = 3 + 3 * m
    # Self-loops are kept: with w >= 0 they can never relax (nd >= dist[u]).
    for u, v, w in zip(it[3:end:3], it[4:end:3], it[5:end:3]):
        adj[u].append((v, w))
    max_w = max(it[5:end:3], default=0)

    # Group queries by source, deduplicating repeated (s, t) pairs.
    # sources[s] = {t: [answer indices]}
    sources = {}
    ans = ["-1"] * q
    for qi, (s, t) in enumerate(zip(it[end::2], it[end + 1::2])):
        if s == t:
            ans[qi] = "0"
        else:
            d = sources.get(s)
            if d is None:
                sources[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

    dist = [INF] * n
    small_w = max_w <= 64
    # Fresh dist list per source is cheaper when there are few sources;
    # with many sources over small reaches, resetting only touched nodes wins.
    fresh = len(sources) * n <= 500000

    for s, targets in sources.items():
        remaining = len(targets)
        if fresh:
            dist = [INF] * n
            touched = None
        else:
            touched = [s]
        dist[s] = 0
        if small_w:
            # Dial's algorithm with buckets keyed by distance; a heap holds
            # only the distinct distances currently present, so heap work is
            # per distinct distance, not per relaxation. Exact for any
            # non-negative integer weights; chosen when weights are tiny
            # (many ties), where distinct distances are few.
            buckets = {0: [s]}
            heap = [0]
            while heap and remaining:
                d = heappop(heap)
                bucket = buckets.pop(d, None)
                if bucket is None:
                    continue
                j = 0
                while j < len(bucket):
                    u = bucket[j]
                    j += 1
                    if dist[u] != d:
                        continue
                    if u in targets:
                        remaining -= 1
                        if not remaining:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            if touched is not None and dist[v] == INF:
                                touched.append(v)
                            dist[v] = nd
                            b = buckets.get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                heappush(heap, nd)
                            else:
                                b.append(v)
        else:
            heap = [(0, s)]
            push = heappush
            pop = heappop
            while heap and remaining:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if u in targets:
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if touched is not None and dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd, v))

        for t, idxs in targets.items():
            dt = dist[t]
            if dt != INF:
                txt = str(dt)
                for qi in idxs:
                    ans[qi] = txt
        if touched is not None:
            for v in touched:
                dist[v] = INF

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write("\n".join(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
