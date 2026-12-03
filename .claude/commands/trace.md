---
description: Trace drill — unlimited auto-graded graph (Dijkstra/Prim/Kruskal/topo/BFS), AVL, hashing, heap and sorting traces
argument-hint: "[graph|dijkstra|prim|kruskal|topo|unweighted|negative|avl|hash|heap|sort|mix] [n]"
---
Trace drill. Arguments: $ARGUMENTS (default: 5 problems; `mix` = mostly graph traces (the final's trace questions are
all Ch 9), plus one earlier-material trace; bias toward the student's weakest kinds per `study status`).

For each problem:
1. Generate it: `study graph random --kind dijkstra|unweighted|negative|prim|kruskal|topo|bfs|dfs|any`
   (or `study avl random`, `study hash random --method any`, `study heap random --kind any`, `study sort random --kind any`).
   Paste the problem text exactly and show the graph in the study browser (`study graph show ... --show` / `--show`).
   State the expected format: Dijkstra/unweighted/Prim = the known/dv/pv table after each vertex is declared known
   (textbook Figs 9.21–9.27 / 9.50–9.55); Kruskal = one table of edges in the order considered + Accepted/Rejected
   (Fig 9.58); topological sort = indegree table per dequeue + the order (Fig 9.6); hash = table after each insert;
   heap = array with index 0; partition = array after the pivot move, each swap, and the end; AVL = checked list,
   rotation, final tree.
2. The student answers (short ones in chat; tables on paper with a photo into `answers/`, or typed as
   `v:known:dv:pv` lines).
3. Grade with the engine (`study graph grade ID ...`, `study avl grade ...`, `study hash grade ...`, `study heap grade ...`,
   `study sort grade ...`). Then `... solve ID --show` and walk through the exact step they missed (which vertex had the
   smallest dv and why, which dv got lowered, which edge made a cycle, which indegree hit 0 / which probe / which child).
4. Score 0–4 (4 = every step right; final right but a wrong intermediate step = 3; method wrong = 1) and
   `study record <ID> <score> --note "..."` (the topic is inferred from the id).
End with the drill score and the most common mistake; log a weak spot if a mistake repeated.
