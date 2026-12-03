"""Graph algorithm engine that follows the Weiss textbook (4th ed., Chapter 9) exactly.

Algorithms (each returns a result dict with a list of stages for text tables and --show pages):
  topo        topological sort, queue version (Fig. 9.7) + the Fig. 9.6 table
              (indegree of every vertex before each dequeue, Enqueue row, Dequeue row)
  unweighted  unweighted shortest paths, queue version (Fig. 9.18) + the Fig. 9.19 table
              (known/dv/pv after each dequeue, and the queue Q)
  dijkstra    Dijkstra (Fig. 9.31): one known/dv/pv table per vertex declared known (Figs. 9.21-9.27)
  negative    weighted shortest paths with negative edge costs (Fig. 9.32, queue based, no `known`)
  prim        Prim (Section 9.5.1): known/dv/pv tables, dv = weight of the cheapest edge to a known
              vertex (Figs. 9.52-9.57)
  kruskal     Kruskal (Section 9.5.2): the single Edge / Weight / Action table (Fig. 9.58), union/find sets
  bfs, dfs    traversal orders (BFS = Fig. 9.18 order; DFS = Fig. 9.61 recursive template)

Graph text format (comma, semicolon or newline separated):
  A>B:2   directed edge A -> B with weight 2       A-B:2   undirected edge with weight 2
  A>B     unweighted directed edge                  A-B     unweighted undirected edge
  X       a vertex on its own (isolated vertex)
Vertex names are any tokens (v1, A, 3, s, t). Vertex order = natural order (v1 < v2 < v10, A < B)
unless --vertices or the preset gives one. Adjacency lists are kept in vertex order.

Conventions where the textbook is silent (also printed with every result):
  * Adjacency lists are in vertex order. (Fig. 9.2 prints unsorted lists, but the textbook's own traces -
    Fig. 9.6 "Enqueue v3, v7", Fig. 9.19 queue contents - are exactly what sorted lists give.)
  * Dijkstra / Prim select the unknown vertex with the smallest dv; ties -> the first in vertex order.
    The textbook calls the choice arbitrary (Prim, p.416: "v2 (arbitrarily breaking a tie)" - the first
    in vertex order). In the Dijkstra example the book declares v5 before v3 (both dv 3) while the
    professor's slides do v3 first ("tied ... processed in an undefined order. Let's do v3 first.");
    the tables printed in the book (Fig. 9.25 is after BOTH) are identical either way.
    Every tie is reported in the output; graders accept any tie order.
  * dv is only changed on a strict improvement (v.dist + cvw < w.dist; Prim: cvw < w.dist), so pv is
    the FIRST vertex that offered the best value.
  * The start vertex is enqueued first; the topological-sort queue starts with the indegree-0 vertices
    in vertex order.
  * Kruskal considers edges by (weight, then endpoints in vertex order), each edge written (smaller,
    larger) - this reproduces Fig. 9.58 exactly. The table stops once |V|-1 edges are accepted.
  * pv = 0 in the tables means "no previous vertex", dv = inf (the book's infinity) means unreached.
  * Dijkstra/Prim stop when every remaining unknown vertex has dv = inf (unreachable / disconnected).
  * Negative-cost cycle: the Fig. 9.32 algorithm is stopped when a vertex is dequeued |V|+1 times
    (as the text on p.400 suggests).
  * DFS restarts at the next unvisited vertex in vertex order (textbook footnote, p.420) so every vertex
    is visited (a depth-first spanning forest). BFS only reaches vertices reachable from the start.
"""

import html
import math
import random
import re
import sys
from collections import deque

INF = math.inf

CONVENTIONS = ("Conventions: adjacency lists in vertex order; smallest dv wins, ties -> first in vertex order "
               "(any tie order is accepted); dv changes only on strict improvement; pv 0 = none.")


# ---------------------------------------------------------------- graphs

def natural_key(name):
    parts = re.split(r"(\d+)", str(name))
    key = []
    for p in parts:
        if p == "":
            continue
        key.append((0, int(p), "") if p.isdigit() else (1, 0, p.lower()))
    return tuple(key)


def fmt_w(w):
    if w is None:
        return ""
    if isinstance(w, float) and w.is_integer():
        return str(int(w))
    return str(w)


def fmt_d(d):
    return "inf" if d == INF else fmt_w(d)


class Graph:
    def __init__(self, vertices, edges, name=None, title=None, pos=None, start=None, note=""):
        """edges: list of (u, v, w, directed). w None = unweighted."""
        self.vertices = list(vertices)
        self.index = {v: i for i, v in enumerate(self.vertices)}
        self.edges = list(edges)
        self.name = name
        self.title = title or (name or "graph")
        self.pos = pos
        self.default_start = start
        self.note = note
        self.directed = any(d for _, _, _, d in self.edges)
        self.undirected_only = all(not d for _, _, _, d in self.edges)
        self.weighted = any(w is not None for _, _, w, _ in self.edges)
        self.adj = {v: [] for v in self.vertices}
        for u, v, w, d in self.edges:
            c = 1 if w is None else w
            self.adj[u].append((v, c))
            if not d:
                self.adj[v].append((u, c))
        for v in self.vertices:
            self.adj[v].sort(key=lambda t: self.index[t[0]])
        self.has_negative = any(w is not None and w < 0 for _, _, w, _ in self.edges)

    def cost(self, u, v):
        for w, c in self.adj[u]:
            if w == v:
                return c
        return None

    def edge_text(self):
        out = []
        for u, v, w, d in self.edges:
            out.append(f"{u}{'>' if d else '-'}{v}" + (f":{fmt_w(w)}" if w is not None else ""))
        isolated = [v for v in self.vertices if not any(v in (a, b) for a, b, _, _ in self.edges)]
        return ",".join(out + isolated)

    def adjacency_text(self):
        lines = []
        for v in self.vertices:
            items = ", ".join(f"{w}" + (f"({fmt_w(c)})" if self.weighted else "") for w, c in self.adj[v])
            lines.append(f"  {v:<4}: {items or '(empty)'}")
        return "\n".join(lines)

    def ekey(self, u, v):
        """Key used to highlight an edge in pictures."""
        if self.directed:
            return (u, v)
        return (u, v) if self.index[u] <= self.index[v] else (v, u)


EDGE_RE = re.compile(r"^([^\s:>,;\-]+)\s*(->|>|--|-)\s*([^\s:>,;\-]+)\s*(?::\s*(-?\d+(?:\.\d+)?))?$")


def _num(s):
    return float(s) if "." in s else int(s)


def parse(text, vertices=None, **kw):
    """Parse 'A>B:2, A-C:3, D' into a Graph. vertices: optional order (list or comma string)."""
    edges, seen, names = [], set(), []
    for tok in re.split(r"[,;\n]+", text or ""):
        tok = tok.strip()
        if not tok:
            continue
        m = EDGE_RE.match(tok)
        if m:
            u, op, v, w = m.groups()
            if u == v:
                raise ValueError(f"self-loop {tok!r} is not allowed")
            d = op in (">", "->")
            key = (u, v) if d else tuple(sorted((u, v)))
            if (key, d) in seen or (not d and ((u, v), True) in seen) or (d and (tuple(sorted((u, v))), False) in seen):
                raise ValueError(f"duplicate edge {tok!r}")
            seen.add((key, d))
            edges.append((u, v, None if w is None else _num(w), d))
            names += [u, v]
        elif re.match(r"^[^\s:>,;\-]+$", tok):
            names.append(tok)
        else:
            raise ValueError(f"cannot read {tok!r} (use A>B:2, A-B:2, A>B, A-B or a lone vertex name)")
    if isinstance(vertices, str):
        vertices = [v.strip() for v in re.split(r"[,\s]+", vertices) if v.strip()]
    order = []
    for v in (vertices or []):
        if v not in order:
            order.append(v)
    rest = sorted({n for n in names if n not in order}, key=natural_key)
    order += rest
    if not order:
        raise ValueError("empty graph")
    weighted = [w is not None for _, _, w, _ in edges]
    if any(weighted) and not all(weighted):
        # unweighted edges in a weighted graph count as weight 1
        edges = [(u, v, 1 if w is None else w, d) for u, v, w, d in edges]
    return Graph(order, edges, **kw)


# ---------------------------------------------------------------- textbook presets (verified on the figures)

_P94 = {"v1": (1, 0), "v2": (3, 0), "v3": (0, 1), "v4": (2, 1), "v5": (4, 1), "v6": (1, 2), "v7": (3, 2)}

PRESETS = {
    "fig9.1": {
        "title": "Figure 9.1 - a directed graph (7 vertices, 12 edges; adjacency lists Fig. 9.2)",
        "text": "1>2,1>3,1>4,2>4,2>5,3>6,4>3,4>6,4>7,5>4,5>7,7>6",
        "pos": {k[1:]: v for k, v in _P94.items()}, "start": "1"},
    "fig9.4": {
        "title": "Figure 9.4 - acyclic graph used for topological sort (Fig. 9.6 table)",
        "text": "v1>v2,v1>v3,v1>v4,v2>v4,v2>v5,v3>v6,v4>v3,v4>v6,v4>v7,v5>v4,v5>v7,v7>v6",
        "pos": _P94, "start": "v1", "aliases": ["topo"]},
    "fig9.10": {
        "title": "Figure 9.10 - unweighted directed graph G (unweighted shortest paths from v3, Fig. 9.19)",
        "text": "v1>v2,v1>v4,v2>v4,v2>v5,v3>v1,v3>v6,v4>v3,v4>v5,v4>v6,v4>v7,v5>v7,v7>v6",
        "pos": _P94, "start": "v3", "aliases": ["unweighted", "bfs"]},
    "fig9.20": {
        "title": "Figure 9.20 (= Fig. 9.8) - weighted directed graph G (Dijkstra from v1, Figs. 9.21-9.27)",
        "text": "v1>v2:2,v1>v4:1,v2>v4:3,v2>v5:10,v3>v1:4,v3>v6:5,v4>v3:2,v4>v5:2,v4>v6:8,v4>v7:4,"
                "v5>v7:6,v7>v6:1",
        "pos": _P94, "start": "v1", "aliases": ["fig9.8", "dijkstra"]},
    "fig9.9": {
        "title": "Figure 9.9 - graph with a negative-cost cycle (v5,v4,v2,v5 costs -6)",
        "text": "v1>v2:2,v1>v4:1,v2>v5:-10,v3>v1:4,v3>v6:2,v4>v2:3,v4>v3:5,v4>v6:6,v4>v7:2,v5>v4:1,"
                "v5>v7:6,v7>v6:1",
        "pos": _P94, "start": "v1", "aliases": ["negcycle"]},
    "fig9.50": {
        "title": "Figure 9.50 - undirected graph G for Prim (Figs. 9.52-9.57) and Kruskal (Fig. 9.58)",
        "text": "v1-v2:2,v1-v3:4,v1-v4:1,v2-v4:3,v2-v5:10,v3-v4:2,v3-v6:5,v4-v5:7,v4-v6:8,v4-v7:4,"
                "v5-v7:6,v6-v7:1",
        "pos": _P94, "start": "v1", "aliases": ["mst", "prim", "kruskal"]},
    "fig9.62": {
        "title": "Figure 9.62 - undirected graph for depth-first search (Fig. 9.63: A, B, C, D, E)",
        "text": "A-B,A-D,A-E,B-C,B-D,C-D,C-E",
        "pos": {"A": (2, 0), "B": (0, 1), "D": (2, 1), "E": (4, 1), "C": (2, 2)}, "start": "A",
        "aliases": ["dfs"]},
    "ex9.1": {
        "title": "Figure 9.81 - graph for Exercise 9.1 (topological sort) and 9.11",
        "text": "s>A:1,s>D:4,s>G:6,A>B:2,A>E:2,B>C:2,C>t:4,D>A:3,D>E:3,E>C:2,E>F:3,E>I:3,F>C:1,F>t:3,"
                "G>D:2,G>E:1,G>H:6,H>E:2,H>I:6,I>F:1,I>t:4",
        "order": ["s", "A", "B", "C", "D", "E", "F", "G", "H", "I", "t"],
        "pos": {"s": (0, 1), "A": (1, 0), "B": (3, 0), "C": (5, 0), "D": (2, 1), "E": (4, 1), "F": (5.6, 1),
                "t": (7, 1), "G": (1, 2), "H": (3, 2), "I": (5, 2)},
        "start": "s", "aliases": ["fig9.81"]},
    "ex9.5": {
        "title": "Figure 9.82 - graph for Exercise 9.5 (a: Dijkstra from A, b: unweighted from B)",
        "text": "A>B:5,A>C:3,B>C:2,B>E:3,B>G:1,C>D:7,C>E:7,D>A:2,D>F:6,E>D:2,E>F:1,G>E:1",
        "pos": {"A": (0, 1), "B": (1, 0), "G": (3, 0), "C": (2, 1), "E": (4, 1), "D": (1, 2), "F": (3, 2)},
        "start": "A", "aliases": ["fig9.82"]},
    "ex9.15": {
        "title": "Figure 9.84 - graph for Exercise 9.15 (minimum spanning tree: Prim and Kruskal)",
        "text": "A-B:3,A-D:4,A-E:4,B-C:10,B-E:2,B-F:3,C-F:6,C-G:1,D-E:5,D-H:6,E-F:11,E-H:2,E-I:1,F-G:2,"
                "F-I:3,F-J:11,G-J:8,H-I:4,I-J:7",
        "pos": {"A": (1, 0), "B": (3, 0), "C": (5, 0), "D": (0, 1), "E": (2, 1), "F": (4, 1), "G": (6, 1),
                "H": (1, 2), "I": (3, 2), "J": (5, 2)},
        "start": "A", "aliases": ["fig9.84"]},
    "ex9.7a": {
        "title": "Exercise 9.7a example (not a textbook figure): Dijkstra is wrong with a negative edge",
        "text": "A>B:1,A>C:2,C>B:-2",
        "pos": {"A": (0, 1), "C": (1, 0), "B": (2, 1)}, "start": "A",
        "note": "Dijkstra declares B known with dv 1, but A->C->B costs 0. The Fig. 9.32 algorithm finds 0."},
}

ALIASES = {}
for _k, _p in PRESETS.items():
    for _a in _p.get("aliases", []):
        ALIASES[_a] = _k


def preset(name):
    key = ALIASES.get(name.lower(), name.lower())
    p = PRESETS.get(key)
    if p is None:
        return None
    return parse(p["text"], p.get("order"), name=key, title=p["title"], pos=p.get("pos"),
                 start=p.get("start"), note=p.get("note", ""))


def load(spec, vertices=None):
    """A preset name or a graph in text format."""
    if not spec:
        raise ValueError("give a preset name (study graph presets) or a graph like 'A>B:2,B>C:1'")
    g = preset(spec.strip())
    if g is not None:
        if vertices:
            g = parse(g.edge_text(), vertices, name=g.name, title=g.title, pos=g.pos, start=g.default_start,
                      note=g.note)
        return g
    g = parse(spec, vertices)
    if not g.edges:
        raise ValueError(f"{spec!r} is not a preset and has no edges (see: study graph presets; "
                         f"edges look like A>B:2 or A-B:2)")
    return g


def presets_text():
    lines = ["Textbook graphs (Weiss 4th ed., Ch. 9) - use the name wherever a graph is expected:", ""]
    for k, p in PRESETS.items():
        al = p.get("aliases", [])
        lines.append(f"  {k:<9} {p['title']}")
        lines.append(f"  {'':<9} start {p.get('start')}" + (f"; aliases: {', '.join(al)}" if al else ""))
    lines.append("")
    lines.append("Graph text: A>B:2 (directed), A-B:2 (undirected), drop :w for unweighted. --vertices fixes the order.")
    return "\n".join(lines)


# ---------------------------------------------------------------- algorithms

def _need(g, v, what="start vertex"):
    if v not in g.index:
        raise ValueError(f"{what} {v!r} is not a vertex (vertices: {', '.join(g.vertices)})")


def _table(g, dist, path, known=None):
    rows = {}
    for v in g.vertices:
        rows[v] = (None if known is None else known[v], dist[v], path[v])
    return rows


def topo_sort(g):
    if g.undirected_only and g.edges:
        raise ValueError("topological sort needs a directed graph (use A>B edges)")
    indeg = {v: 0 for v in g.vertices}
    for v in g.vertices:
        for w, _ in g.adj[v]:
            indeg[w] += 1
    q = deque(v for v in g.vertices if indeg[v] == 0)
    pending = list(q)
    order, cols, stages = [], [], []
    stages.append({"label": "Start: indegrees computed, indegree-0 vertices enqueued", "current": None,
                   "known": set(), "queue": list(q), "indeg": dict(indeg), "note": ""})
    while q:
        snap = dict(indeg)
        v = q.popleft()
        order.append(v)
        enq = []
        for w, _ in g.adj[v]:
            indeg[w] -= 1
            if indeg[w] == 0:
                q.append(w)
                enq.append(w)
        cols.append({"indeg": snap, "enqueue": pending, "dequeue": v})
        dec = ", ".join(f"{w}->{indeg[w]}" for w, _ in g.adj[v])
        stages.append({"label": f"Dequeue #{len(order)}: {v} (topNum {len(order)})", "current": v,
                       "known": set(order), "queue": list(q), "indeg": dict(indeg),
                       "note": (f"decrement indegrees of {dec}" if dec else f"{v} has no outgoing edges")
                       + (f"; enqueue {', '.join(enq)}" if enq else "")})
        pending = enq
    problems = []
    if len(order) < len(g.vertices):
        left = [v for v in g.vertices if v not in order]
        problems.append(f"CYCLE: the queue emptied after {len(order)} of {len(g.vertices)} vertices "
                        f"(CycleFoundException). Never dequeued: {', '.join(left)}")
    return {"kind": "topo", "graph": g, "order": order, "columns": cols, "stages": stages, "problems": problems,
            "ties": []}


def unweighted(g, s):
    _need(g, s)
    dist = {v: INF for v in g.vertices}
    path = {v: None for v in g.vertices}
    known = {v: False for v in g.vertices}
    dist[s] = 0
    q = deque([s])
    stages = [{"label": "Initial State", "rows": _table(g, dist, path, known), "queue": [s], "current": None,
               "note": f"{s}.dist = 0; enqueue {s}"}]
    order = []
    while q:
        v = q.popleft()
        order.append(v)
        known[v] = True
        ups = []
        for w, _ in g.adj[v]:
            if dist[w] == INF:
                dist[w] = dist[v] + 1
                path[w] = v
                q.append(w)
                ups.append(f"{w}: dv={fmt_d(dist[w])}, pv={v}, enqueue")
        stages.append({"label": f"{v} Dequeued", "rows": _table(g, dist, path, known), "queue": list(q),
                       "current": v, "note": "; ".join(ups) or "no vertex with dist INFINITY adjacent"})
    problems = []
    unreached = [v for v in g.vertices if dist[v] == INF]
    if unreached:
        problems.append(f"not reachable from {s} (dv stays inf): {', '.join(unreached)}")
    return {"kind": "unweighted", "graph": g, "start": s, "stages": stages, "order": order,
            "dist": dist, "path": path, "problems": problems, "ties": []}


def _greedy(g, s, prim=False, choices=None):
    """Dijkstra (prim=False) or Prim (prim=True), textbook table version.
    choices: list of tie choices (index into the tied list, in vertex order) for enumerating tie orders."""
    _need(g, s)
    choices = choices or []
    dist = {v: INF for v in g.vertices}
    path = {v: None for v in g.vertices}
    known = {v: False for v in g.vertices}
    dist[s] = 0
    stages = [{"label": "Initial configuration", "rows": _table(g, dist, path, known), "current": None,
               "note": f"{s}.dist = 0"}]
    order, ties, tie_counts = [], [], []
    while True:
        cand = [v for v in g.vertices if not known[v] and dist[v] < INF]
        if not cand:
            break
        m = min(dist[v] for v in cand)
        tied = [v for v in cand if dist[v] == m]
        if len(tied) > 1:
            k = len(tie_counts)
            pick = choices[k] if k < len(choices) else 0
            tie_counts.append(len(tied))
            v = tied[pick]
            ties.append(f"tie: {', '.join(tied)} {'both' if len(tied) == 2 else 'all'} have dv {fmt_d(m)} "
                        f"-> chose {v} (first in vertex order; any choice is accepted)")
        else:
            v = tied[0]
        known[v] = True
        order.append(v)
        ups = []
        for w, c in g.adj[v]:
            if known[w]:
                continue
            new = c if prim else dist[v] + c
            if new < dist[w]:
                ups.append(f"{w}: dv {fmt_d(dist[w])} -> {fmt_d(new)}, pv {path[w] or 0} -> {v}")
                dist[w] = new
                path[w] = v
            else:
                ups.append(f"{w}: {('cost ' + fmt_w(c)) if prim else (fmt_d(dist[v]) + '+' + fmt_w(c) + '=' + fmt_d(new))}"
                           f" is not < {fmt_d(dist[w])}, unchanged")
        stages.append({"label": f"After {v} is declared known", "rows": _table(g, dist, path, known),
                       "current": v, "note": "; ".join(ups) or "no unknown adjacent vertices"})
    left = [v for v in g.vertices if not known[v]]
    return {"dist": dist, "path": path, "order": order, "stages": stages, "ties": ties,
            "tie_counts": tie_counts, "left": left}


def _all_outcomes(g, s, prim, limit=3000):
    """All (final table, known order) pairs reachable with some tie-breaking order."""
    outs = set()
    stack = [[]]
    runs = 0
    while stack and runs < limit:
        pref = stack.pop()
        r = _greedy(g, s, prim, pref)
        runs += 1
        tc = r["tie_counts"]
        for i in range(len(pref), len(tc)):
            for c in range(1, tc[i]):
                stack.append(pref + [0] * (i - len(pref)) + [c])
        outs.add((tuple((v, r["dist"][v], r["path"][v]) for v in g.vertices), tuple(r["order"])))
    return outs


def dijkstra(g, s):
    r = _greedy(g, s, prim=False)
    problems = []
    if g.has_negative:
        problems.append("WARNING: negative edge cost - Dijkstra's algorithm is NOT correct here (Exercise 9.7a); "
                        "use the Fig. 9.32 algorithm (study graph negative).")
    if r["left"]:
        problems.append(f"not reachable from {s} (dv stays inf, never declared known): {', '.join(r['left'])}")
    r.update({"kind": "dijkstra", "graph": g, "start": s, "problems": problems})
    return r


def prim(g, s=None):
    if not g.undirected_only:
        raise ValueError("Prim's algorithm needs an undirected graph (use A-B:w edges)")
    s = s or g.default_start or g.vertices[0]
    r = _greedy(g, s, prim=True)
    problems = []
    if r["left"]:
        problems.append(f"DISCONNECTED: no edge reaches {', '.join(r['left'])} - no spanning tree exists "
                        f"(tree shown spans only the component of {s})")
    tree = [(r["path"][v], v, r["dist"][v]) for v in r["order"] if r["path"][v] is not None]
    r.update({"kind": "prim", "graph": g, "start": s, "problems": problems, "tree": tree,
              "total": sum(w for _, _, w in tree)})
    return r


def negative(g, s):
    _need(g, s)
    n = len(g.vertices)
    dist = {v: INF for v in g.vertices}
    path = {v: None for v in g.vertices}
    dist[s] = 0
    q = deque([s])
    inq = {s}
    cnt = {v: 0 for v in g.vertices}
    stages = [{"label": "Initial", "rows": _table(g, dist, path), "queue": [s], "current": None,
               "note": f"{s}.dist = 0; enqueue {s}"}]
    problems = []
    while q:
        v = q.popleft()
        inq.discard(v)
        cnt[v] += 1
        if cnt[v] > n:
            problems.append(f"NEGATIVE-COST CYCLE: {v} was dequeued |V|+1 = {n + 1} times - stopped "
                            f"(shortest paths are undefined).")
            break
        ups = []
        for w, c in g.adj[v]:
            if dist[v] + c < dist[w]:
                old = dist[w]
                dist[w] = dist[v] + c
                path[w] = v
                txt = f"{w}: {fmt_d(dist[v])}+({fmt_w(c)}) = {fmt_d(dist[w])} < {fmt_d(old)}, pv={v}"
                if w not in inq:
                    q.append(w)
                    inq.add(w)
                    txt += ", enqueue"
                else:
                    txt += " (already in queue)"
                ups.append(txt)
        stages.append({"label": f"Dequeue {v} (time {cnt[v]})", "rows": _table(g, dist, path), "queue": list(q),
                       "current": v, "note": "; ".join(ups) or "no improvements"})
        if len(stages) > 400:
            problems.append("stopped after 400 dequeues")
            break
    unreached = [v for v in g.vertices if dist[v] == INF]
    if unreached and not problems:
        problems.append(f"not reachable from {s}: {', '.join(unreached)}")
    return {"kind": "negative", "graph": g, "start": s, "stages": stages, "dist": dist, "path": path,
            "problems": problems, "ties": [], "counts": cnt}


class DisjSets:
    """Union/find on vertex names (union by size, path compression) - conceptually Chapter 8."""

    def __init__(self, items):
        self.p = {x: x for x in items}
        self.size = {x: 1 for x in items}

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.p[b] = a
        self.size[a] += self.size[b]


def _sets_text(g, ds):
    groups = {}
    for v in g.vertices:
        groups.setdefault(ds.find(v), []).append(v)
    return " ".join("{" + ",".join(m) + "}" for m in sorted(groups.values(), key=lambda m: g.index[m[0]]))


def kruskal_order(g):
    es = []
    for u, v, w, _ in g.edges:
        a, b = (u, v) if g.index[u] < g.index[v] else (v, u)
        es.append((a, b, 1 if w is None else w))
    es.sort(key=lambda e: (e[2], g.index[e[0]], g.index[e[1]]))
    return es


def kruskal(g):
    if not g.undirected_only:
        raise ValueError("Kruskal's algorithm needs an undirected graph (use A-B:w edges)")
    n = len(g.vertices)
    ds = DisjSets(g.vertices)
    rows, accepted = [], []
    stages = [{"label": "Start: every vertex is its own tree", "accepted": [], "current": None, "rejected": [],
               "note": _sets_text(g, ds)}]
    rejected = []
    for a, b, w in kruskal_order(g):
        if len(accepted) == n - 1:
            break
        if ds.find(a) != ds.find(b):
            ds.union(a, b)
            accepted.append((a, b, w))
            act = "Accepted"
        else:
            rejected.append((a, b, w))
            act = "Rejected"
        rows.append((a, b, w, act, _sets_text(g, ds)))
        stages.append({"label": f"({a}, {b}) weight {fmt_w(w)}: {act}", "accepted": list(accepted),
                       "rejected": list(rejected), "current": (a, b),
                       "note": ("cycle - same set" if act == "Rejected" else "different sets -> union") +
                       f"; sets: {_sets_text(g, ds)}"})
    problems = []
    if len(accepted) < n - 1:
        problems.append(f"DISCONNECTED: only {len(accepted)} of |V|-1 = {n - 1} edges could be accepted - "
                        f"result is a spanning forest: {_sets_text(g, ds)}")
    return {"kind": "kruskal", "graph": g, "rows": rows, "accepted": accepted, "stages": stages,
            "total": sum(w for _, _, w in accepted), "problems": problems, "ties": _kruskal_ties(g)}


def _kruskal_ties(g):
    out = []
    es = kruskal_order(g)
    i = 0
    while i < len(es):
        j = i
        while j < len(es) and es[j][2] == es[i][2]:
            j += 1
        if j - i > 1:
            out.append(f"weight {fmt_w(es[i][2])}: " + ", ".join(f"({a}, {b})" for a, b, _ in es[i:j]))
        i = j
    return ["equal-weight edges (listed in vertex order; any order among them is allowed): " + "; ".join(out)] \
        if out else []


def bfs(g, s):
    r = unweighted(g, s)
    tree = [(r["path"][v], v) for v in r["order"] if r["path"][v] is not None]
    r.update({"kind": "bfs", "tree": tree})
    return r


def dfs(g, s):
    _need(g, s)
    visited = {v: False for v in g.vertices}
    order, tree, log, stages, nontree = [], [], [], [], []
    disc, fin = {}, {}
    clock = [0]

    def rec(v, depth, parent):
        visited[v] = True
        clock[0] += 1
        disc[v] = clock[0]
        order.append(v)
        log.append("  " * depth + f"dfs({v}): mark {v} visited")
        stages.append({"label": f"Visit {v}", "current": v, "known": set(order), "tree": list(tree),
                       "note": f"dfs({v}) called" + (f" from dfs({parent})" if parent else "")})
        for w, _ in g.adj[v]:
            if not visited[w]:
                tree.append((v, w))
                rec(w, depth + 1, v)
            else:
                if not g.directed:
                    # undirected: every edge is seen twice; the edge back to the parent is the tree edge
                    if w != parent and (w, v) not in nontree and (v, w) not in tree and (w, v) not in tree:
                        nontree.append((v, w))
                    log.append("  " * (depth + 1) + f"{w} already visited")
                else:
                    if w not in fin:
                        kind = "back"
                    elif disc[w] > disc[v]:
                        kind = "forward"
                    else:
                        kind = "cross"
                    nontree.append((v, w, kind))
                    log.append("  " * (depth + 1) + f"{w} already visited ({kind} edge {v}->{w})")
        clock[0] += 1
        fin[v] = clock[0]
        log.append("  " * depth + f"return from dfs({v})")

    roots = [s]
    rec(s, 0, None)
    for v in g.vertices:
        if not visited[v]:
            roots.append(v)
            log.append(f"restart: {v} is the next unvisited vertex")
            rec(v, 0, None)
    problems = []
    if len(roots) > 1:
        problems.append(f"not everything is reachable from {s}: DFS restarted at {', '.join(roots[1:])} "
                        f"(depth-first spanning forest with {len(roots)} trees)")
    return {"kind": "dfs", "graph": g, "start": s, "order": order, "tree": tree, "nontree": nontree,
            "log": log, "stages": stages, "roots": roots, "problems": problems, "ties": []}


def run(kind, g, start=None):
    s = start or g.default_start or g.vertices[0]
    if kind == "topo":
        return topo_sort(g)
    if kind == "unweighted":
        return unweighted(g, s)
    if kind == "dijkstra":
        return dijkstra(g, s)
    if kind == "negative":
        return negative(g, s)
    if kind == "prim":
        return prim(g, start or g.default_start or g.vertices[0])
    if kind == "kruskal":
        return kruskal(g)
    if kind == "bfs":
        return bfs(g, s)
    if kind == "dfs":
        return dfs(g, s)
    raise ValueError(f"unknown algorithm {kind}")


def path_text(path, v, start):
    seq = []
    x = v
    while x is not None and len(seq) <= len(path):
        seq.append(x)
        x = path[x]
    return " to ".join(reversed(seq))


# ---------------------------------------------------------------- text output

def _cell(v):
    return "0" if v is None else str(v)


def _kdp_text(g, stages, with_known=True, with_queue=False, per_row=4):
    """Side-by-side known/dv/pv tables (Fig. 9.19 layout), per_row stages per block."""
    vw = max(4, max(len(v) for v in g.vertices) + 1)
    cols = ["known", "dv", "pv"] if with_known else ["dv", "pv"]
    pw = max([4] + [len(v) + 1 for v in g.vertices])
    dw = max([4] + [len(fmt_d(st["rows"][v][1])) + 1 for st in stages for v in g.vertices])
    widths = {"known": 6, "dv": dw, "pv": pw}
    block = sum(widths[c] for c in cols) + 2
    out = []
    for i in range(0, len(stages), per_row):
        chunk = stages[i:i + per_row]
        bw = max(block, max(len(st["label"]) + 2 for st in chunk))
        line1 = " " * vw + "".join(f"{st['label']:<{bw}}" for st in chunk)
        line2 = f"{'v':<{vw}}" + "".join(
            ("".join(f"{c:<{widths[c]}}" for c in cols)).ljust(bw) for _ in chunk)
        out += [line1.rstrip(), line2.rstrip()]
        for v in g.vertices:
            cells = []
            for st in chunk:
                k, d, p = st["rows"][v]
                vals = {"known": "T" if k else "F", "dv": fmt_d(d), "pv": _cell(p)}
                cells.append(("".join(f"{vals[c]:<{widths[c]}}" for c in cols)).ljust(bw))
            out.append((f"{v:<{vw}}" + "".join(cells)).rstrip())
        if with_queue:
            out.append((f"{'Q:':<{vw}}" + "".join(
                f"{(', '.join(st['queue']) if st['queue'] else 'empty'):<{bw}}" for st in chunk)).rstrip())
        out.append("")
    return "\n".join(out).rstrip()


def topo_table_text(r):
    g, cols = r["graph"], r["columns"]
    if not cols:
        return "(nothing dequeued)"
    vw = max(9, max(len(v) for v in g.vertices) + 2)
    cw = max([4] + [len(", ".join(c["enqueue"])) + 2 for c in cols] + [len(c["dequeue"]) + 2 for c in cols])
    out = [" " * vw + "Indegree Before Dequeue #",
           f"{'Vertex':<{vw}}" + "".join(f"{i + 1:<{cw}}" for i in range(len(cols)))]
    for v in g.vertices:
        out.append(f"{v:<{vw}}" + "".join(f"{c['indeg'][v]:<{cw}}" for c in cols))
    out.append(f"{'Enqueue':<{vw}}" + "".join(f"{', '.join(c['enqueue']) or '-':<{cw}}" for c in cols))
    out.append(f"{'Dequeue':<{vw}}" + "".join(f"{c['dequeue']:<{cw}}" for c in cols))
    return "\n".join(x.rstrip() for x in out)


def kruskal_table_text(r, sets=True):
    w1 = max([6] + [len(f"({a}, {b})") + 3 for a, b, _, _, _ in r["rows"]])
    out = [f"{'Edge':<{w1}}{'Weight':<9}{'Action':<11}" + ("(forest after - not part of the book table)" if sets else "")]
    for a, b, w, act, st in r["rows"]:
        out.append(f"{'(' + a + ', ' + b + ')':<{w1}}{fmt_w(w):<9}{act:<11}" + (st if sets else ""))
    return "\n".join(x.rstrip() for x in out)


def result_text(r):
    g = r["graph"]
    k = r["kind"]
    out = []
    if k == "topo":
        out.append(f"Topological sort (queue version, Fig. 9.7) of {g.title}\n")
        out.append(topo_table_text(r))
        out.append(f"\ntopological order: {', '.join(r['order'])}")
    elif k == "unweighted":
        out.append(f"Unweighted shortest paths from {r['start']} (Fig. 9.18; tables as in Fig. 9.19) - {g.title}\n")
        out.append(_kdp_text(g, r["stages"], True, True))
        out.append("\nwhat happened:")
        out += [f"  {st['label']}: {st['note']}" for st in r["stages"][1:]]
        out.append("\n" + _paths_text(r))
    elif k == "bfs":
        out.append(f"Breadth-first search from {r['start']} (queue; vertices are marked when enqueued) - {g.title}\n")
        out += [f"  {st['label']:<14} Q: {', '.join(st['queue']) or 'empty'}" for st in r["stages"]]
        out.append(f"\nBFS order (dequeue order): {', '.join(r['order'])}")
        out.append("BFS tree edges: " + ", ".join(f"({a}, {b})" for a, b in r["tree"]))
    elif k == "dfs":
        out.append(f"Depth-first search (Fig. 9.61, recursive) from {r['start']} - {g.title}\n")
        out += r["log"]
        out.append(f"\nDFS order (preorder = order marked visited): {', '.join(r['order'])}")
        out.append("tree edges: " + ", ".join(f"({a}, {b})" for a, b in r["tree"]))
        if g.directed:
            if r["nontree"]:
                out.append("other edges: " + ", ".join(f"{a}->{b} {kd}" for a, b, kd in r["nontree"]))
        else:
            out.append("back edges (dashed in Fig. 9.63): " + (", ".join(f"({a}, {b})" for a, b in r["nontree"])
                                                              or "none"))
    elif k in ("dijkstra", "prim"):
        name = "Dijkstra's algorithm (Fig. 9.31)" if k == "dijkstra" else \
            "Prim's algorithm (9.5.1; dv = cheapest edge to a known vertex)"
        out.append(f"{name} from {r['start']} - {g.title}\n")
        out.append(_kdp_text(g, r["stages"], True, False))
        out.append("\nwhat happened:")
        out += [f"  {st['label']}: {st['note']}" for st in r["stages"][1:]]
        out.append(f"\norder declared known: {', '.join(r['order'])}")
        if k == "dijkstra":
            out.append("\n" + _paths_text(r))
        else:
            out.append("MST edges (v, pv) in the order added: " +
                       ", ".join(f"({v}, {p})" for p, v, _ in r["tree"]))
            out.append(f"total cost: {fmt_w(r['total'])}")
    elif k == "negative":
        out.append(f"Shortest paths with negative edge costs (Fig. 9.32, queue based) from {r['start']} - "
                   f"{g.title}\n")
        for st in r["stages"]:
            out.append(f"  {st['label']:<22} Q after: {', '.join(st['queue']) or 'empty':<16} {st['note']}")
        out.append("\nfinal table:")
        out.append(_kdp_text(g, [dict(r["stages"][-1], label="final")], False, False))
        if not any("NEGATIVE" in p for p in r["problems"]):
            out.append("\n" + _paths_text(r))
    elif k == "kruskal":
        out.append(f"Kruskal's algorithm (9.5.2, table as in Fig. 9.58) - {g.title}\n")
        out.append(kruskal_table_text(r))
        out.append("\nMST edges: " + ", ".join(f"({a}, {b})" for a, b, _ in r["accepted"]) +
                   f"\ntotal cost: {fmt_w(r['total'])}")
    for t in r.get("ties", []):
        out.append(f"NOTE {t}")
    for p in r.get("problems", []):
        out.append(f"!! {p}")
    if g.note:
        out.append(f"note: {g.note}")
    conv = {"topo": "Conventions: adjacency lists in vertex order; initial queue in vertex order.",
            "kruskal": "Conventions: edges by weight, ties by endpoints in vertex order (Fig. 9.58); "
                       "table stops after |V|-1 accepted.",
            "unweighted": "Conventions: adjacency lists in vertex order; pv 0 = none."}.get(k, CONVENTIONS)
    if k in ("dijkstra", "prim", "unweighted", "kruskal", "topo"):
        out.append(f"({conv})")
    return "\n".join(out)


def _paths_text(r):
    g = r["graph"]
    lines = ["shortest paths (printPath, Fig. 9.30):"]
    for v in g.vertices:
        if r["dist"][v] == INF:
            lines.append(f"  {v}: unreachable")
        else:
            lines.append(f"  {v}: {path_text(r['path'], v, r['start'])}   (cost {fmt_d(r['dist'][v])})")
    return "\n".join(lines)


def describe_graph(g):
    kind = "directed" if g.directed else "undirected"
    if g.directed and not g.undirected_only and any(not d for _, _, _, d in g.edges):
        kind = "mixed (A-B edges go both ways)"
    lines = [g.title, f"{len(g.vertices)} vertices, {len(g.edges)} edges, {kind}, "
             f"{'weighted' if g.weighted else 'unweighted'}",
             f"vertices (in order): {', '.join(g.vertices)}",
             f"edges: {g.edge_text()}", "adjacency lists (vertex order):", g.adjacency_text()]
    if g.default_start:
        lines.append(f"default start: {g.default_start}")
    if g.note:
        lines.append(f"note: {g.note}")
    return "\n".join(lines)


# ---------------------------------------------------------------- pictures (SVG) and step pages

U = 100          # pixels per layout unit
R = 17           # vertex radius
M = 40           # margin
GREEN, ORANGE, BLUE, RED = "#2da44e", "#bf8700", "#0969da", "#cf222e"


def _layered(g):
    """Layer = longest path from a source (only for DAGs); None if there is a cycle."""
    r = topo_sort(g) if g.directed and g.undirected_only is False else None
    if r is None or r["problems"]:
        return None
    layer = {v: 0 for v in g.vertices}
    for v in r["order"]:
        for w, _ in g.adj[v]:
            layer[w] = max(layer[w], layer[v] + 1)
    cols = {}
    for v in g.vertices:
        cols.setdefault(layer[v], []).append(v)
    pos = {}
    tall = max(len(c) for c in cols.values())
    for x, vs in cols.items():
        off = (tall - len(vs)) / 2
        for i, v in enumerate(vs):
            pos[v] = (x * 1.5, (i + off) * 1.1)
    return pos


def layout(g):
    if g.pos and all(v in g.pos for v in g.vertices):
        return dict(g.pos)
    lay = _layered(g) if g.directed else None
    if lay:
        return lay
    n = len(g.vertices)
    rad = max(1.4, n / 3.6)
    pos = {}
    for i, v in enumerate(g.vertices):
        a = -math.pi / 2 + 2 * math.pi * i / n
        pos[v] = (rad + rad * math.cos(a), rad + rad * math.sin(a))
    return pos


def svg(g, known=(), current=None, queue=(), tree=(), hot=(), bad=(), dashed=(), labels=None, pos=None):
    """tree/hot/bad/dashed: iterables of (u, v) edges. labels: {v: small text under the vertex}."""
    pos = pos or layout(g)
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    minx, miny = min(xs), min(ys)
    P = {v: (M + (x - minx) * U, M + (y - miny) * U) for v, (x, y) in pos.items()}
    W = int(M * 2 + (max(xs) - minx) * U) + 20
    H = int(M * 2 + (max(ys) - miny) * U) + 10

    def keyset(es):
        return {g.ekey(a, b) for a, b in es}

    tree, hot, bad, dashed = keyset(tree), keyset(hot), keyset(bad), keyset(dashed)
    pairs = {(u, v) for u, v, _, d in g.edges if d}
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' "
           f"font-family='sans-serif'>",
           "<defs>"]
    for name, col in (("n", "currentColor"), ("t", GREEN), ("h", ORANGE), ("b", RED)):
        out.append(f"<marker id='ga-{name}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' "
                   f"orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='{col}'/></marker>")
    out.append("</defs>")
    for u, v, w, d in g.edges:
        (x1, y1), (x2, y2) = P[u], P[v]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        off = 5 if d and (v, u) in pairs else 0
        sx, sy = x1 + ux * R + nx * off, y1 + uy * R + ny * off
        ex, ey = x2 - ux * (R + 2) + nx * off, y2 - uy * (R + 2) + ny * off
        k = g.ekey(u, v)
        col, width, mk, dash = "currentColor", 1.2, "n", ""
        if k in tree:
            col, width, mk = GREEN, 3.2, "t"
        if k in hot:
            col, width, mk = ORANGE, 3.2, "h"
        if k in bad:
            col, width, mk, dash = RED, 2, "b", " stroke-dasharray='6 4'"
        if k in dashed and k not in tree and k not in hot and k not in bad:
            dash = " stroke-dasharray='5 4'"
            col, mk = BLUE, "n"
        marker = f" marker-end='url(#ga-{mk})'" if d else ""
        out.append(f"<line x1='{sx:.1f}' y1='{sy:.1f}' x2='{ex:.1f}' y2='{ey:.1f}' stroke='{col}' "
                   f"stroke-width='{width}'{dash}{marker}/>")
        if w is not None:
            side = 1 if off == 0 else 2.2
            lx, ly = (sx + ex) / 2 + nx * 11 * side, (sy + ey) / 2 + ny * 11 * side
            out.append(f"<text x='{lx:.1f}' y='{ly + 4:.1f}' text-anchor='middle' font-size='13' fill='currentColor' "
                       f"style='paint-order:stroke;stroke:var(--bg);stroke-width:4px'>{html.escape(fmt_w(w))}</text>")
    known = set(known)
    queue = set(queue)
    for v in g.vertices:
        x, y = P[v]
        fill, tcol, sw = "var(--bg)", "currentColor", 1.4
        if v in queue:
            fill = "#0969da33"
        if v in known:
            fill = "#2da44e40"
        if v == current:
            fill, tcol, sw = ORANGE, "#fff", 2.5
        star = "*" if v in known and labels is not None else ""
        out.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{R}' fill='{fill}' stroke='currentColor' stroke-width='{sw}'/>")
        out.append(f"<text x='{x:.1f}' y='{y + 5:.1f}' text-anchor='middle' font-size='14' fill='{tcol}' "
                   f"font-style='italic'>{html.escape(v)}{star}</text>")
        if labels and v in labels and labels[v] != "":
            out.append(f"<text x='{x + R * 0.8:.1f}' y='{y + R + 12:.1f}' font-size='12' fill='{BLUE}' "
                       f"style='paint-order:stroke;stroke:var(--bg);stroke-width:3px'>{html.escape(str(labels[v]))}</text>")
    out.append("</svg>")
    return "".join(out)


def _kdp_html(g, rows, prev=None, with_known=True):
    head = "<tr><th>v</th>" + ("<th>known</th>" if with_known else "") + "<th>d<sub>v</sub></th><th>p<sub>v</sub></th></tr>"
    body = []
    for v in g.vertices:
        k, d, p = rows[v]
        cells = []
        vals = ([("T" if k else "F", 0)] if with_known else []) + [(fmt_d(d).replace("inf", "&infin;"), 1),
                                                                    (html.escape(_cell(p)), 2)]
        for txt, i in vals:   # i = position in the (known, dv, pv) row tuple
            changed = prev is not None and prev[v][i] != rows[v][i]
            style = " style='background:#2da44e33;font-weight:bold'" if changed else ""
            cells.append(f"<td{style}>{txt}</td>")
        body.append(f"<tr><td><i>{html.escape(v)}</i></td>{''.join(cells)}</tr>")
    return f"<table>{head}{''.join(body)}</table>"


def _overview_html(g, stages, with_known=True, with_queue=False):
    """All tables side by side, like Fig. 9.19."""
    sub = (["known"] if with_known else []) + ["d<sub>v</sub>", "p<sub>v</sub>"]
    head1 = "<tr><th></th>" + "".join(f"<th colspan='{len(sub)}'>{html.escape(st['label'])}</th>" for st in stages) + "</tr>"
    head2 = "<tr><th>v</th>" + "".join("".join(f"<th>{s}</th>" for s in sub) for _ in stages) + "</tr>"
    rows = []
    for v in g.vertices:
        cells = []
        for st in stages:
            k, d, p = st["rows"][v]
            if with_known:
                cells.append(f"<td>{'T' if k else 'F'}</td>")
            cells.append(f"<td>{fmt_d(d).replace('inf', '&infin;')}</td><td>{html.escape(_cell(p))}</td>")
        rows.append(f"<tr><td><i>{html.escape(v)}</i></td>{''.join(cells)}</tr>")
    if with_queue:
        rows.append("<tr><td>Q:</td>" + "".join(
            f"<td colspan='{len(sub)}'>{html.escape(', '.join(st['queue']) or 'empty')}</td>" for st in stages) + "</tr>")
    return f"<table style='font-size:.9em'>{head1}{head2}{''.join(rows)}</table>"


LEGEND = ("<p class='muted'>Orange vertex = the one being processed now; green = known / dequeued / in the tree; "
          "blue = in the queue. Thick green edges = path / tree edges (p<sub>v</sub>); orange edge = being "
          "considered; red dashed = rejected; small blue numbers = d<sub>v</sub>. Changed table cells are bold.</p>")


def result_html(r):
    g = r["graph"]
    k = r["kind"]
    pos = layout(g)
    titles = {"topo": "Topological sort (Fig. 9.7)", "unweighted": "Unweighted shortest paths (Fig. 9.18)",
              "bfs": "Breadth-first search", "dfs": "Depth-first search (Fig. 9.61)",
              "dijkstra": "Dijkstra's algorithm (Fig. 9.31)", "negative": "Negative edge costs (Fig. 9.32)",
              "prim": "Prim's algorithm (9.5.1)", "kruskal": "Kruskal's algorithm (9.5.2)"}
    out = [f"<h1>{titles[k]}" + (f" from {html.escape(str(r['start']))}" if r.get("start") else "") + "</h1>",
           f"<p>{html.escape(g.title)}</p>", LEGEND]
    for p in r.get("problems", []):
        out.append(f"<p style='color:{RED}'><b>{html.escape(p)}</b></p>")
    for t in r.get("ties", []):
        out.append(f"<p class='muted'>Note: {html.escape(t)}</p>")
    if k == "topo":
        out.append("<h2>The table (Fig. 9.6 format)</h2><pre>" + html.escape(topo_table_text(r)) + "</pre>")
        out.append(f"<p><b>Topological order:</b> {html.escape(', '.join(r['order']))}</p>")
        for st in r["stages"]:
            lab = {v: f"in {st['indeg'][v]}" for v in g.vertices}
            out.append(f"<h2>{html.escape(st['label'])}</h2><p class='muted'>{html.escape(st['note'])} "
                       f"&nbsp; Queue: {html.escape(', '.join(st['queue']) or 'empty')}</p>")
            out.append("<div class='pic'>" + svg(g, st["known"], st["current"], st["queue"], labels=lab, pos=pos)
                       + "</div>")
    elif k in ("unweighted", "bfs", "dijkstra", "prim", "negative"):
        with_known = k != "negative"
        with_q = k in ("unweighted", "bfs", "negative")
        if k != "negative" or len(r["stages"]) <= 12:
            out.append("<h2>All tables</h2>" + _overview_html(g, r["stages"], with_known, with_q))
        prev = None
        for st in r["stages"]:
            rows = st["rows"]
            known = {v for v in g.vertices if rows[v][0]} if with_known else set()
            tree = [(rows[v][2], v) for v in g.vertices if rows[v][2] is not None and (rows[v][0] or not with_known)]
            cand = [(rows[v][2], v) for v in g.vertices if rows[v][2] is not None and with_known and not rows[v][0]]
            lab = {v: fmt_d(rows[v][1]).replace("inf", "∞") for v in g.vertices}
            q = st.get("queue") or []
            out.append(f"<h2>{html.escape(st['label'])}</h2><p class='muted'>{html.escape(st['note'])}"
                       + (f" &nbsp; Q: {html.escape(', '.join(q) or 'empty')}" if with_q else "") + "</p>")
            out.append("<div style='display:flex;gap:18px;flex-wrap:wrap;align-items:flex-start'>"
                       f"<div class='pic'>{svg(g, known, st['current'], q, tree=tree, dashed=cand, labels=lab, pos=pos)}</div>"
                       f"<div>{_kdp_html(g, rows, prev, with_known)}</div></div>")
            prev = rows
        if k in ("unweighted", "dijkstra", "negative", "bfs") and not any("NEGATIVE" in p for p in r["problems"]):
            out.append("<h2>Paths</h2><pre>" + html.escape(_paths_text(r)) + "</pre>")
        if k == "prim":
            out.append(f"<p><b>MST edges:</b> {html.escape(', '.join(f'({v}, {p})' for p, v, _ in r['tree']))}; "
                       f"total cost {fmt_w(r['total'])}</p>")
    elif k == "dfs":
        out.append(f"<p><b>DFS order:</b> {html.escape(', '.join(r['order']))}</p><pre>"
                   + html.escape("\n".join(r["log"])) + "</pre>")
        for st in r["stages"]:
            out.append(f"<h2>{html.escape(st['label'])}</h2><p class='muted'>{html.escape(st['note'])}</p>")
            out.append("<div class='pic'>" + svg(g, st["known"], st["current"], tree=st["tree"], pos=pos) + "</div>")
        bad = [(a, b) for a, b, *_ in r["nontree"]]
        out.append("<h2>Depth-first spanning tree (back edges dashed)</h2><div class='pic'>"
                   + svg(g, set(r["order"]), None, tree=r["tree"], dashed=bad, pos=pos) + "</div>")
    elif k == "kruskal":
        out.append("<h2>The table (Fig. 9.58 format)</h2><pre>" + html.escape(kruskal_table_text(r)) + "</pre>")
        out.append(f"<p><b>Total cost:</b> {fmt_w(r['total'])}</p>")
        for st in r["stages"]:
            cur = [st["current"]] if st["current"] else []
            is_bad = st["label"].endswith("Rejected")
            touched = {x for e in st["accepted"] for x in e[:2]}
            out.append(f"<h2>{html.escape(st['label'])}</h2><p class='muted'>{html.escape(st['note'])}</p>")
            out.append("<div class='pic'>" + svg(g, touched, None, tree=[e[:2] for e in st["accepted"]],
                                                   hot=[] if is_bad else cur, bad=cur if is_bad else [],
                                                   pos=pos) + "</div>")
    if g.note:
        out.append(f"<p class='muted'>{html.escape(g.note)}</p>")
    out.append(f"<p class='muted'>{html.escape(CONVENTIONS)}</p>")
    return "\n".join(out)


def graph_html(g, title=None, start=None):
    return (f"<h1>{html.escape(title or g.title)}</h1><div class='pic'>{svg(g, current=start)}</div>"
            f"<pre>{html.escape(describe_graph(g))}</pre>")


# ---------------------------------------------------------------- random problems

KINDS = ("topo", "bfs", "dfs", "unweighted", "dijkstra", "negative", "prim", "kruskal")


def _names(rng, n):
    if rng.random() < 0.5:
        return [chr(ord("A") + i) for i in range(n)]
    return [f"v{i + 1}" for i in range(n)]


def _edge_str(u, v, w, d):
    return f"{u}{'>' if d else '-'}{v}" + (f":{w}" if w is not None else "")


def _has_neg_cycle(g):
    dist = {v: 0 for v in g.vertices}
    for _ in range(len(g.vertices)):
        ch = False
        for u in g.vertices:
            for w, c in g.adj[u]:
                if dist[u] + c < dist[w]:
                    dist[w] = dist[u] + c
                    ch = True
        if not ch:
            return False
    return True


def random_problem(kind, seed):
    if kind not in KINDS:
        raise ValueError(f"unknown kind {kind}")
    rng = random.Random(f"graph-{kind}-{seed}")
    for _ in range(200):
        n = rng.randint(5, 8)
        names = _names(rng, n)
        edges = {}
        if kind == "topo":
            perm = rng.sample(names, n)
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < (0.55 if j == i + 1 else 0.3):
                        edges[(perm[i], perm[j])] = None
            directed, weighted, start = True, False, None
        else:
            directed = kind in ("unweighted", "dijkstra", "negative") or (kind in ("bfs", "dfs") and rng.random() < 0.5)
            weighted = kind in ("dijkstra", "negative", "prim", "kruskal")
            start = rng.choice(names) if kind not in ("prim", "kruskal") else (names[0] if kind == "prim" else None)
            root = start or names[0]
            others = [v for v in names if v != root]
            rng.shuffle(others)
            seen = [root]
            for v in others:                       # random spanning tree out of the start vertex
                u = rng.choice(seen)
                edges[(u, v)] = rng.randint(1, 9) if weighted else None
                seen.append(v)
            extra = rng.randint(n // 2, n + 1) if kind not in ("bfs", "dfs") else rng.randint(1, n // 2 + 1)
            tries = 0
            while extra > 0 and tries < 200:
                tries += 1
                u, v = rng.sample(names, 2)
                if (u, v) in edges or (v, u) in edges:
                    continue
                edges[(u, v)] = rng.randint(1, 9) if weighted else None
                extra -= 1
            if kind == "negative":
                ks = rng.sample(list(edges), rng.randint(1, 2))
                for kk in ks:
                    edges[kk] = -rng.randint(1, 5)
        text = ",".join(_edge_str(u, v, w, directed) for (u, v), w in edges.items())
        g = parse(text)
        if kind == "topo" and len(g.edges) < n:
            continue
        if kind == "negative" and _has_neg_cycle(g):
            continue
        if kind in ("prim", "kruskal") and len({w for _, _, w, _ in g.edges}) < 3:
            continue
        # sort the edge list so the prompt reads naturally
        es = [(u, v, w, d) if d or g.index[u] < g.index[v] else (v, u, w, d) for u, v, w, d in g.edges]
        es.sort(key=lambda e: (g.index[e[0]], g.index[e[1]]))
        text = ",".join(_edge_str(u, v, fmt_w(w) if w is not None else None, d) for u, v, w, d in es)
        return {"kind": kind, "seed": seed, "graph": text, "start": start}
    raise RuntimeError("could not generate a graph")


def problem_graph(p):
    g = parse(p["graph"])
    g.title = f"generated {p['kind']} problem (seed {p['seed']})"
    g.default_start = p.get("start")
    return g


ANSWER_FORMAT = {
    "topo": '--order "A,B,C,..."',
    "bfs": '--order "A,B,C,..."',
    "dfs": '--order "A,B,C,..."',
    "unweighted": '--table "A:0:-,B:1:A,..."  (v:dv:pv, pv - or 0 = none, dv inf = unreachable)',
    "dijkstra": '--table "A:0:-,B:2:A,..."  and/or  --order "A,C,B,..." (order declared known)',
    "negative": '--table "A:0:-,B:-2:C,..."',
    "prim": '--table "A:0:-,B:3:A,..." and/or --order (order declared known) and/or --edges "A-B,B-E,..." (in order added)',
    "kruskal": '--edges "C-G,E-I,..."  (accepted edges, in the order accepted)',
}


def describe(p):
    g = problem_graph(p)
    k = p["kind"]
    kind = "directed" if g.directed else "undirected"
    head = (f"Graph ({kind}, {'weighted' if g.weighted else 'unweighted'}; "
            + ("X>Y is an edge from X to Y" if g.directed else "X-Y is an undirected edge")
            + (", :w its weight" if g.weighted else "") + "):\n  " + p["graph"].replace(",", ", ")
            + f"\nAdjacency lists are in vertex order ({', '.join(g.vertices)}).\n")
    s = p.get("start")
    q = {
        "topo": "Find a topological ordering with the queue algorithm (Fig. 9.7). Show the Fig. 9.6 table: the "
                "indegree of every vertex before each dequeue, and the Enqueue and Dequeue rows.",
        "bfs": f"Do a breadth-first search starting at {s}. List the vertices in the order they are visited "
               f"(dequeued).",
        "dfs": f"Do a depth-first search (Fig. 9.61) starting at {s}. List the vertices in the order they are "
               f"marked visited (restart at the next unvisited vertex in order if needed), and the tree edges.",
        "unweighted": f"Find the unweighted shortest paths from {s} with the queue algorithm (Fig. 9.18). Show "
                      f"the known / dv / pv table and the queue after each dequeue (Fig. 9.19).",
        "dijkstra": f"Run Dijkstra's algorithm from {s}. Show the known / dv / pv table after each vertex is "
                    f"declared known (as in Figs. 9.21-9.27), then give the shortest path to every vertex.",
        "negative": f"Some edges are negative. Run the queue-based algorithm for negative edge costs (Fig. 9.32) "
                    f"from {s}. Show the queue and dv / pv after each dequeue, and the final table.",
        "prim": f"Find a minimum spanning tree with Prim's algorithm starting at {s}. Show the known / dv / pv "
                f"table after each vertex is declared known (as on pp. 415-417), the tree edges and total cost.",
        "kruskal": "Find a minimum spanning tree with Kruskal's algorithm. Show the single Edge / Weight / Action "
                   "table (as on p. 417) and the total cost.",
    }[k]
    return head + q + f"\n(grade with: {ANSWER_FORMAT[k]})"


def solve_problem(p):
    g = problem_graph(p)
    return run(p["kind"], g, p.get("start"))


# ---------------------------------------------------------------- grading

def _split(s):
    return [x.strip() for x in re.split(r"[,\s;]+", s or "") if x.strip()]


def parse_table(g, text):
    """'v1:0:-,v2:2:v1' -> {v: (dist, pv)}"""
    out = {}
    for item in re.split(r"[,;\s]+", text or ""):
        item = item.strip()
        if not item:
            continue
        parts = item.split(":")
        if len(parts) != 3:
            raise ValueError(f"bad table entry {item!r} (want v:dv:pv)")
        v, d, p = parts
        if v not in g.index:
            raise ValueError(f"unknown vertex {v!r} in {item!r}")
        dl = d.strip().lower()
        dist = INF if dl in ("inf", "infinity", "∞", "oo") else _num(dl)
        pl = p.strip()
        pv = None if pl.lower() in ("-", "", "none", "null", "nil") or (pl == "0" and "0" not in g.index) else pl
        if pv is not None and pv not in g.index:
            raise ValueError(f"unknown vertex {pv!r} in {item!r}")
        out[v] = (dist, pv)
    return out


def parse_edges(g, text):
    out = []
    for item in re.split(r"[,;\s]+", text or ""):
        item = item.strip().strip("()")
        if not item:
            continue
        m = re.match(r"^([^\s:>\-]+)\s*(?:-|>|/)\s*([^\s:>\-]+)$", item)
        if not m or m.group(1) not in g.index or m.group(2) not in g.index:
            raise ValueError(f"bad edge {item!r} (want A-B)")
        out.append(g.ekey(m.group(1), m.group(2)))
    return out


def _valid_topo(g, order):
    if sorted(order) != sorted(g.vertices):
        return False
    pos = {v: i for i, v in enumerate(order)}
    return all(pos[u] < pos[w] for u in g.vertices for w, _ in g.adj[u])


def _replay(g, order, s, kind):
    """Is `order` what BFS/DFS gives for SOME ordering of the adjacency lists? (sort lists by position)"""
    if len(order) != len(set(order)) or any(v not in g.index for v in order) or not order or order[0] != s:
        return False
    pos = {v: i for i, v in enumerate(order)}
    big = len(order) + 1
    h = Graph(g.vertices, g.edges)
    for v in h.vertices:
        h.adj[v].sort(key=lambda t: pos.get(t[0], big))
    r = bfs(h, s) if kind == "bfs" else dfs(h, s)
    return r["order"] == order


def _table_diff(g, exp, got):
    lines = []
    for v in g.vertices:
        e = (exp[v][0], exp[v][1])
        gv = got.get(v)
        if gv is None:
            lines.append(f"  {v}: missing (expected dv {fmt_d(e[0])}, pv {_cell(e[1])})")
        elif gv != e:
            lines.append(f"  {v}: expected dv {fmt_d(e[0])}, pv {_cell(e[1])}; got dv {fmt_d(gv[0])}, pv {_cell(gv[1])}")
    return lines


def grade(p, order=None, table=None, edges=None):
    """Returns (all_ok, text)."""
    g = problem_graph(p)
    k = p["kind"]
    r = solve_problem(p)
    lines, ok_all = [], True

    def put(ok, what, detail=""):
        nonlocal ok_all
        ok_all = ok_all and ok
        lines.append(f"{'OK   ' if ok else 'WRONG'} {what}" + (f": {detail}" if detail else ""))

    if order is not None:
        given = _split(order)
        exp = r["order"]
        if given == exp:
            put(True, "order")
        elif k == "topo" and _valid_topo(g, given):
            put(True, "order is a valid topological ordering",
                f"(the Fig. 9.7 queue algorithm with lists in vertex order gives {', '.join(exp)})")
        elif k in ("bfs", "dfs") and _replay(g, given, p["start"], k):
            put(True, f"order is a valid {k.upper()} order for some adjacency-list order",
                f"(with lists in vertex order it is {', '.join(exp)})")
        elif k in ("dijkstra", "prim") and tuple(given) in {o for _, o in _all_outcomes(g, r["start"], k == "prim")}:
            put(True, "order declared known (valid with a different tie-break)",
                f"engine (first in vertex order): {', '.join(exp)}")
        elif k in ("dijkstra", "prim", "topo", "bfs", "dfs"):
            put(False, "order", f"expected {', '.join(exp)}, got {', '.join(given)}")
        else:
            lines.append(f"(--order is not graded for {k})")
    if table is not None:
        if k not in ("unweighted", "dijkstra", "negative", "prim"):
            lines.append(f"(--table is not graded for {k})")
        else:
            got = parse_table(g, table)
            exp = {v: (r["dist"][v], r["path"][v]) for v in g.vertices}
            if got == exp:
                put(True, "final table")
            else:
                alt = False
                if k in ("dijkstra", "prim"):
                    outs = _all_outcomes(g, r["start"], k == "prim")
                    alt = any(all(got.get(v) == (d, pv) for v, d, pv in t) for t, _ in outs)
                elif k in ("unweighted", "negative"):
                    alt = all(v in got and got[v][0] == exp[v][0] for v in g.vertices) and all(
                        (got[v][1] is None) == (exp[v][1] is None) and
                        (got[v][1] is None or (g.cost(got[v][1], v) is not None and
                                               got[got[v][1]][0] + (1 if k == "unweighted" else g.cost(got[v][1], v))
                                               == got[v][0]))
                        for v in g.vertices)
                if alt:
                    put(True, "final table (valid with a different tie-break / adjacency order)",
                        "engine: " + ",".join(f"{v}:{fmt_d(exp[v][0])}:{exp[v][1] or '-'}" for v in g.vertices))
                else:
                    put(False, "final table")
                    lines += _table_diff(g, {v: exp[v] for v in g.vertices}, got)
    if edges is not None:
        given = parse_edges(g, edges)
        if k == "kruskal":
            exp = [g.ekey(a, b) for a, b, _ in r["accepted"]]
            if given == exp:
                put(True, "accepted edges in order")
            else:
                ws = [g.cost(a, b) for a, b in given]
                ds = DisjSets(g.vertices)
                acyclic = True
                for a, b in given:
                    if ds.find(a) == ds.find(b):
                        acyclic = False
                        break
                    ds.union(a, b)
                okset = (len(given) == len(exp) and acyclic and None not in ws and sum(ws) == r["total"])
                if okset and ws == sorted(ws):
                    put(True, "accepted edges (valid Kruskal order with a different tie order)",
                        "engine: " + ", ".join(f"({a}, {b})" for a, b in exp))
                elif okset:
                    put(False, "edges form a minimum spanning tree but NOT in Kruskal order (weights must be "
                               "non-decreasing)", "engine: " + ", ".join(f"({a}, {b})" for a, b in exp))
                else:
                    put(False, "accepted edges", "expected " + ", ".join(f"({a}, {b})" for a, b in exp))
        elif k == "prim":
            exp = [g.ekey(pv, v) for pv, v, _ in r["tree"]]
            if given == exp:
                put(True, "tree edges in the order added")
            else:
                outs = _all_outcomes(g, r["start"], True)
                alts = set()
                for t, o in outs:
                    pvs = {v: pv for v, _, pv in t}
                    alts.add(tuple(g.ekey(pvs[v], v) for v in o if pvs[v] is not None))
                if tuple(given) in alts:
                    put(True, "tree edges (valid with a different tie-break)",
                        "engine: " + ", ".join(f"({a}, {b})" for a, b in exp))
                elif sorted(given) in [sorted(a) for a in alts]:
                    put(False, "right tree edges, wrong order (Prim adds them in the order vertices become known)",
                        "expected " + ", ".join(f"({a}, {b})" for a, b in exp))
                else:
                    put(False, "tree edges", "expected " + ", ".join(f"({a}, {b})" for a, b in exp))
        else:
            lines.append(f"(--edges is not graded for {k})")
    if not lines:
        lines.append(f"nothing to grade - give {ANSWER_FORMAT[k]}")
        ok_all = False
    return ok_all, "\n".join(lines)


# ---------------------------------------------------------------- self-test

def _rows_str(stage, g):
    out = []
    for v in g.vertices:
        k, d, p = stage["rows"][v]
        out.append(("" if k is None else ("T " if k else "F ")) + f"{fmt_d(d)} {_cell(p)}")
    return out


def _fig(spec):
    """'F inf 0|T 0 0|...' -> list"""
    return [x.strip() for x in spec.split("|")]


def selftest():
    fails = []

    def check(name, cond, detail=""):
        print(f"{'ok  ' if cond else 'FAIL'} {name}" + ("" if cond else f"  {detail}"))
        if not cond:
            fails.append(name)

    # ---- Fig 9.4 / 9.6 topological sort
    g = preset("fig9.4")
    r = topo_sort(g)
    check("Fig 9.4 topological order v1,v2,v5,v4,v3,v7,v6", r["order"] == "v1 v2 v5 v4 v3 v7 v6".split(),
          r["order"])
    want = {"v1": "0000000", "v2": "1000000", "v3": "2111000", "v4": "3210000", "v5": "1100000",
            "v6": "3333210", "v7": "2221000"}
    got = {v: "".join(str(c["indeg"][v]) for c in r["columns"]) for v in g.vertices}
    check("Fig 9.6 indegree table", got == want, got)
    check("Fig 9.6 Enqueue row", [",".join(c["enqueue"]) for c in r["columns"]] ==
          ["v1", "v2", "v5", "v4", "v3,v7", "", "v6"], [c["enqueue"] for c in r["columns"]])
    check("Fig 9.6 Dequeue row", [c["dequeue"] for c in r["columns"]] == "v1 v2 v5 v4 v3 v7 v6".split())
    check("Fig 9.2 adjacency list of 4 = {3,6,7} (book prints 6, 7, 3)",
          [w for w, _ in preset("fig9.1").adj["4"]] == ["3", "6", "7"])
    cyc = topo_sort(parse("A>B,B>C,C>A,C>D"))
    check("topo sort reports a cycle", cyc["problems"] and "CYCLE" in cyc["problems"][0])

    # ---- Fig 9.19 unweighted from v3
    g = preset("fig9.10")
    r = unweighted(g, "v3")
    fig919 = [
        ("F inf 0|F inf 0|F 0 0|F inf 0|F inf 0|F inf 0|F inf 0", "v3"),
        ("F 1 v3|F inf 0|T 0 0|F inf 0|F inf 0|F 1 v3|F inf 0", "v1,v6"),
        ("T 1 v3|F 2 v1|T 0 0|F 2 v1|F inf 0|F 1 v3|F inf 0", "v6,v2,v4"),
        ("T 1 v3|F 2 v1|T 0 0|F 2 v1|F inf 0|T 1 v3|F inf 0", "v2,v4"),
        ("T 1 v3|T 2 v1|T 0 0|F 2 v1|F 3 v2|T 1 v3|F inf 0", "v4,v5"),
        ("T 1 v3|T 2 v1|T 0 0|T 2 v1|F 3 v2|T 1 v3|F 3 v4", "v5,v7"),
        ("T 1 v3|T 2 v1|T 0 0|T 2 v1|T 3 v2|T 1 v3|F 3 v4", "v7"),
        ("T 1 v3|T 2 v1|T 0 0|T 2 v1|T 3 v2|T 1 v3|T 3 v4", ""),
    ]
    labels = ["Initial State"] + [f"{v} Dequeued" for v in "v3 v1 v6 v2 v4 v5 v7".split()]
    good = len(r["stages"]) == 8 and all(
        _rows_str(st, g) == _fig(t) and ",".join(st["queue"]) == q and st["label"] == lab
        for st, (t, q), lab in zip(r["stages"], fig919, labels))
    check("Fig 9.19 all 8 unweighted tables + Q row", good)

    # ---- Dijkstra Figs 9.21-9.27
    g = preset("fig9.20")
    r = dijkstra(g, "v1")
    figs = {
        0: "F 0 0|F inf 0|F inf 0|F inf 0|F inf 0|F inf 0|F inf 0",       # 9.21
        1: "T 0 0|F 2 v1|F inf 0|F 1 v1|F inf 0|F inf 0|F inf 0",         # 9.22
        2: "T 0 0|F 2 v1|F 3 v4|T 1 v1|F 3 v4|F 9 v4|F 5 v4",             # 9.23
        3: "T 0 0|T 2 v1|F 3 v4|T 1 v1|F 3 v4|F 9 v4|F 5 v4",             # 9.24
        5: "T 0 0|T 2 v1|T 3 v4|T 1 v1|T 3 v4|F 8 v3|F 5 v4",             # 9.25 (after v5 and v3)
        6: "T 0 0|T 2 v1|T 3 v4|T 1 v1|T 3 v4|F 6 v7|T 5 v4",             # 9.26
        7: "T 0 0|T 2 v1|T 3 v4|T 1 v1|T 3 v4|T 6 v7|T 5 v4",             # 9.27
    }
    for i, (idx, t) in enumerate(figs.items()):
        fig = ["9.21", "9.22", "9.23", "9.24", "9.25", "9.26", "9.27"][i]
        check(f"Dijkstra Fig {fig}", _rows_str(r["stages"][idx], g) == _fig(t), _rows_str(r["stages"][idx], g))
    check("Dijkstra order v1,v4,v2,{v3,v5},v7,v6", r["order"][:3] == ["v1", "v4", "v2"] and
          set(r["order"][3:5]) == {"v3", "v5"} and r["order"][5:] == ["v7", "v6"], r["order"])
    check("Dijkstra tie v3/v5 reported", any("v3, v5" in t for t in r["ties"]), r["ties"])
    check("printPath v6 = v1 to v4 to v7 to v6", path_text(r["path"], "v6", "v1") == "v1 to v4 to v7 to v6")
    outs = _all_outcomes(g, "v1", False)
    check("textbook order v1,v4,v2,v5,v3,v7,v6 is an accepted tie order",
          ("v1", "v4", "v2", "v5", "v3", "v7", "v6") in {o for _, o in outs})

    # ---- Prim Figs 9.52-9.57
    g = preset("fig9.50")
    r = prim(g, "v1")
    figs = {
        0: ("9.52", "F 0 0|F inf 0|F inf 0|F inf 0|F inf 0|F inf 0|F inf 0"),
        1: ("9.53", "T 0 0|F 2 v1|F 4 v1|F 1 v1|F inf 0|F inf 0|F inf 0"),
        2: ("9.54", "T 0 0|F 2 v1|F 2 v4|T 1 v1|F 7 v4|F 8 v4|F 4 v4"),
        4: ("9.55", "T 0 0|T 2 v1|T 2 v4|T 1 v1|F 7 v4|F 5 v3|F 4 v4"),
        5: ("9.56", "T 0 0|T 2 v1|T 2 v4|T 1 v1|F 6 v7|F 1 v7|T 4 v4"),
        7: ("9.57", "T 0 0|T 2 v1|T 2 v4|T 1 v1|T 6 v7|T 1 v7|T 4 v4"),
    }
    for idx, (fig, t) in figs.items():
        check(f"Prim Fig {fig}", _rows_str(r["stages"][idx], g) == _fig(t), _rows_str(r["stages"][idx], g))
    check("Prim order v1,v4,v2,v3,v7,v6,v5 (v2 before v3 = the book's tie choice)",
          r["order"] == "v1 v4 v2 v3 v7 v6 v5".split(), r["order"])
    check("Prim total cost 16", r["total"] == 16)

    # ---- Kruskal Fig 9.58
    r = kruskal(g)
    fig958 = [("v1", "v4", 1, "Accepted"), ("v6", "v7", 1, "Accepted"), ("v1", "v2", 2, "Accepted"),
              ("v3", "v4", 2, "Accepted"), ("v2", "v4", 3, "Rejected"), ("v1", "v3", 4, "Rejected"),
              ("v4", "v7", 4, "Accepted"), ("v3", "v6", 5, "Rejected"), ("v5", "v7", 6, "Accepted")]
    check("Kruskal Fig 9.58 table (rows, order, actions; stops after |V|-1 accepted)",
          [row[:4] for row in r["rows"]] == fig958, [row[:4] for row in r["rows"]])
    check("Kruskal total 16", r["total"] == 16)
    check("Kruskal reports a disconnected graph", kruskal(parse("A-B:1,C-D:2"))["problems"])
    check("Prim reports a disconnected graph", prim(parse("A-B:1,C-D:2"), "A")["problems"])

    # ---- DFS Fig 9.62/9.63
    g = preset("fig9.62")
    r = dfs(g, "A")
    check("DFS Fig 9.63 order A,B,C,D,E", r["order"] == list("ABCDE"), r["order"])
    check("DFS tree edges A-B, B-C, C-D, C-E", r["tree"] == [("A", "B"), ("B", "C"), ("C", "D"), ("C", "E")],
          r["tree"])
    check("DFS back edges (D,A), (D,B), (E,A)", sorted(r["nontree"]) == [("D", "A"), ("D", "B"), ("E", "A")],
          r["nontree"])

    # ---- negative edges
    r = negative(preset("fig9.9"), "v1")
    check("Fig 9.9 negative-cost cycle detected", any("NEGATIVE-COST CYCLE" in p for p in r["problems"]))
    g = preset("ex9.7a")
    check("Ex 9.7a: Dijkstra gets B wrong (1)", dijkstra(g, "A")["dist"]["B"] == 1)
    rn = negative(g, "A")
    check("Ex 9.7a: Fig 9.32 algorithm gets B = 0 via C", rn["dist"]["B"] == 0 and rn["path"]["B"] == "C")
    rn = negative(preset("fig9.20"), "v1")
    check("Fig 9.32 algorithm = Dijkstra distances on Fig 9.20",
          rn["dist"] == dijkstra(preset("fig9.20"), "v1")["dist"])

    # ---- HW8 exercises
    g = preset("ex9.1")
    r = topo_sort(g)
    check("Ex 9.1 topological order s,G,D,H,A,B,E,I,F,C,t", r["order"] == "s G D H A B E I F C t".split(),
          r["order"])
    check("Ex 9.1 order is valid", _valid_topo(g, r["order"]))
    g = preset("ex9.5")
    r = dijkstra(g, "A")
    fin = {v: (fmt_d(r["dist"][v]), _cell(r["path"][v])) for v in g.vertices}
    want = {"A": ("0", "0"), "B": ("5", "A"), "C": ("3", "A"), "D": ("9", "E"), "E": ("7", "G"),
            "F": ("8", "E"), "G": ("6", "B")}
    check("Ex 9.5a Dijkstra from A final table", fin == want, fin)
    check("Ex 9.5a order A,C,B,G,E,F,D", r["order"] == list("ACBGEFD"), r["order"])
    r = unweighted(g, "B")
    fin = {v: (fmt_d(r["dist"][v]), _cell(r["path"][v])) for v in g.vertices}
    want = {"A": ("3", "D"), "B": ("0", "0"), "C": ("1", "B"), "D": ("2", "C"), "E": ("1", "B"),
            "F": ("2", "E"), "G": ("1", "B")}
    check("Ex 9.5b unweighted from B final table", fin == want, fin)
    g = preset("ex9.15")
    r = prim(g, "A")
    check("Ex 9.15a Prim order A,B,E,I,H,F,G,C,D,J", r["order"] == list("ABEIHFGCDJ"), r["order"])
    check("Ex 9.15a Prim total 25", r["total"] == 25, r["total"])
    rk = kruskal(g)
    check("Ex 9.15a Kruskal total 25", rk["total"] == 25)
    check("Ex 9.15a Kruskal accepted C-G,E-I,B-E,E-H,F-G,A-B,B-F,A-D,I-J",
          [(a + b) for a, b, _ in rk["accepted"]] == "CG EI BE EH FG AB BF AD IJ".split(),
          [(a + b) for a, b, _ in rk["accepted"]])
    check("Prim and Kruskal give the same tree on Ex 9.15",
          sorted(g.ekey(p, v) for p, v, _ in r["tree"]) == sorted(g.ekey(a, b) for a, b, _ in rk["accepted"]))

    # ---- parser
    gg = parse("v10>v2:3, v2>v1:-1, v1-v3", "")
    check("natural vertex order v1 < v2 < v3 < v10", gg.vertices == ["v1", "v2", "v3", "v10"], gg.vertices)
    check("negative weight parsed", gg.cost("v2", "v1") == -1)
    check("--vertices fixes order", parse("A>B,B>C", "C,B,A").vertices == ["C", "B", "A"])
    check("isolated vertex", parse("A>B,Z").vertices == ["A", "B", "Z"])

    # ---- generators + graders round trip
    for kind in KINDS:
        for seed in range(25):
            p = random_problem(kind, seed)
            r = solve_problem(p)
            if kind in ("topo", "bfs", "dfs"):
                ok, _ = grade(p, order=",".join(r["order"]))
            elif kind == "kruskal":
                ok, _ = grade(p, edges=",".join(f"{a}-{b}" for a, b, _ in r["accepted"]))
            else:
                ok, _ = grade(p, table=",".join(f"{v}:{fmt_d(r['dist'][v])}:{r['path'][v] or '-'}"
                                                for v in r["graph"].vertices))
            if not ok or r["problems"]:
                check(f"generator {kind} seed {seed}", False, r["problems"])
                break
        else:
            check(f"generator + grader round trip: {kind} (25 seeds)", True)
    p = {"kind": "dijkstra", "seed": 0, "graph": preset("fig9.20").edge_text(), "start": "v1"}
    ok, _ = grade(p, order="v1,v4,v2,v5,v3,v7,v6")
    check("grader accepts the book's v5-before-v3 order", ok)
    ok, _ = grade(p, table="v1:0:-,v2:2:v1,v3:3:v4,v4:1:v1,v5:3:v4,v6:6:v7,v7:5:v4")
    check("grader accepts Fig 9.27 final table", ok)
    ok, _ = grade(p, table="v1:0:-,v2:2:v1,v3:3:v4,v4:1:v1,v5:3:v4,v6:6:v4,v7:5:v4")
    check("grader rejects a wrong pv", not ok)
    p = {"kind": "kruskal", "seed": 0, "graph": preset("fig9.50").edge_text(), "start": None}
    ok, _ = grade(p, edges="v6-v7,v1-v4,v3-v4,v1-v2,v4-v7,v5-v7")
    check("grader accepts a different equal-weight Kruskal order", ok)
    ok, _ = grade(p, edges="v1-v2,v1-v4,v6-v7,v3-v4,v4-v7,v5-v7")
    check("grader rejects a non-Kruskal order", not ok)

    print(f"\n{'ALL PASSED' if not fails else str(len(fails)) + ' FAILED'}")
    return not fails


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    print(__doc__)
    print("Run through study.py:  python3 tools/study.py graph -h     |  self-test: python3 tools/graph.py --selftest")
