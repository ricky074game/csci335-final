---
description: AVL trace drill — unlimited auto-graded insert/delete trace problems
argument-hint: "[n] [single|double|none|remove|any]"
---
AVL trace drill. Arguments: $ARGUMENTS (default: 5 problems, mostly `any`, include at least one `double` and
one `remove` if n ≥ 4).

For each problem:
1. `study avl random --kind <kind>`, paste the problem text and notation, and show the tree in the study
   browser with `study avl show "<notation>" --title "Insert X" --hl X:target` (no ASCII art in chat).
2. The student answers in the exam format: where the node goes, nodes checked in order, node rebalanced +
   rotation type, final tree (notation or indented drawing).
3. Convert their tree to notation and run `study avl grade <ID> --checked ... --rotate ... --tree "..."`.
   Show what was wrong; if wrong, run `study avl solve <ID>` and `study avl steps "<notation>" insert|remove X`
   (picture page) and walk through the step they missed
   (which node was lowest-imbalanced, which case and why, how k1/k2/k3 and subtrees A–D move).
4. Score 0–4 (4 = all three parts right; checked-list order wrong but tree right = 3; wrong rotation = 1)
   and `study record <ID> <score> --note "..."`.
End with the drill score and the most common mistake.
