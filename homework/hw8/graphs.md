# HW8 exercise graphs (Weiss 4e, Ch 9 exercises)

Read from the figures in the PDF (book p.437-439 = PDF p.456-458), each edge checked twice at 400 dpi
and against the edge-weight labels in the text extraction. Format: `A>B:2` = directed edge A→B of
cost 2; `A-B:2` = undirected edge of cost 2. Vertex order (used for tie-breaking) is given for each.

## Figure 9.81 (Exercises 9.1, 9.11) — directed, 11 vertices, 21 edges
Vertex order: s, A, B, C, D, E, F, G, H, I, t

```
s>A:1, s>D:4, s>G:6, A>B:2, A>E:2, B>C:2, C>t:4, D>A:3, D>E:3, E>C:2, E>F:3, E>I:3, F>C:1, F>t:3, G>D:2, G>E:1, G>H:6, H>E:2, H>I:6, I>F:1, I>t:4
```

## Figure 9.82 (Exercise 9.5) — directed, 7 vertices, 12 edges
Vertex order: A, B, C, D, E, F, G

```
A>B:5, A>C:3, B>C:2, B>E:3, B>G:1, C>D:7, C>E:7, D>A:2, D>F:6, E>D:2, E>F:1, G>E:1
```

## Figure 9.84 (Exercise 9.15) — undirected, 10 vertices, 19 edges
Vertex order: A, B, C, D, E, F, G, H, I, J

```
A-B:3, A-D:4, A-E:4, B-C:10, B-E:2, B-F:3, C-F:6, C-G:1, D-E:5, D-H:6, E-F:11, E-H:2, E-I:1, F-G:2, F-I:3, F-J:11, G-J:8, H-I:4, I-J:7
```

## 9.7a counterexample (not a textbook figure; made up for the answer) — directed, 4 vertices
Vertex order: A, B, C, D

```
A>B:2, A>C:4, B>D:1, C>B:-3
```
