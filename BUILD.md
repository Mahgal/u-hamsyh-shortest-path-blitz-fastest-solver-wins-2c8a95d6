# BUILD — Shortest Path Blitz: Fastest Solver Wins

- Official API rechecked 2026-12-10: free entry (entryFeesUsd 0.00), status open.
- Kit RULES.txt / competition.yaml read: main.py, Python 3.13, standard library only, /input/<id>.in to /output/<id>.out.
- Method: Dijkstra per distinct query source, early stop once every target for that source is settled; adjacency as parallel lists, heapq frontier.
- Local sample verified twice, byte-identical output; deterministic, no network.
- README carries the three make.fun badges for Mahgal/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.
- Entry validation rechecked locally before submission (two runs, byte-identical).
