"""Shortest Path Blitz: exact single-source shortest path answers.

Reads the only file in /input (<id>.in): N M Q, then M directed
edges u v w, then Q queries s t. Writes one answer per query to
/output/<id>.out, -1 when unreachable. Queries are grouped by
source and each group is answered with one Dijkstra run that stops
as soon as every target in the group is settled.
"""
import os  # standard library only
from heapq import heappush, heappop


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        if u != v:
            adj[u].append((v, w))
    answers = [0] * q
    by_source = {}
    for qi in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        if s == t:
            answers[qi] = 0
        else:
            by_source.setdefault(s, []).append((t, qi))
    INF = None
    for s, targets in by_source.items():
        want = {}
        for t, qi in targets:
            want.setdefault(t, []).append(qi)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(want)
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in want:
                for qi in want.pop(u):
                    answers[qi] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if dv is None or nd < dv:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t, qis in want.items():
            for qi in qis:
                answers[qi] = -1
    return "\n".join(map(str, answers)) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(solve(data))
    else:
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
