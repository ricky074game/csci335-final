# CSCI 335 Final Exam — Claude Code study coach

A [Claude Code](https://claude.com/claude-code)–powered exam coach for **CSCI 33500 Software Analysis & Design 3
(Hunter College, Prof. Tojeira)**, **Final Exam: Thursday Dec 17, 2026, 1:45–3:45 PM** (120 minutes, closed book).

Claude reads `CLAUDE.md` and becomes your tutor. It teaches from the study guides, quizzes you, grades you the way the
professor does, generates unlimited auto-graded traces, and tracks your progress in `progress/progress.json`.

The final is **cumulative**. About half is the new material, **graph algorithms (Ch 9) and greedy/dynamic programming
(Ch 10.1, 10.3, 10.3.1)**. The rest is everything from Exams 1 and 2 except move semantics and class design. The
professor's question list:
- 2–3 analysis/design questions and 2–3 coding questions (at least one of each from Ch 9–10 and one from earlier),
- 1–2 **trace** questions on Ch 9–10 (Dijkstra / Prim / Kruskal / topological sort tables),
- complexity questions on any data structure or algorithm, and short-answer questions on anything.

> The professor warned that algorithm variants from AI tools are graded wrong. Every trace here comes from engines that
> implement the **textbook** algorithms exactly. The graph engine reproduces the textbook's own tables (Figs 9.6,
> 9.19–9.27, 9.50–9.58); the hashing, heap, sorting and AVL engines were checked against the HW answers and the
> textbook figures.

## Get started (5 minutes)

```bash
git clone https://github.com/ricky074game/csci335-final.git
cd csci335-final
claude
/setup
```

`/setup` asks your name, how much time you have, what you find hard and how you learn best, then:
- imports **your** Brightspace downloads (point it at the zips; it keeps the final-exam files and converts them to text),
- optionally extracts the in-scope chapters from your copy of the textbook PDF (stays on your machine),
- installs the locked-down **study browser** (pictures of every trace, the notes, the course docs),
- sets up **focus mode** if you want it (closes browsers, chat, social, games and streaming apps during a session),
- optionally creates **your own private GitHub repo** for your progress, so it syncs between computers. This
  template becomes `upstream`, so you can still pull new questions later.

Requirements: Python 3.8+ (no packages needed for the core), Claude Code. Optional: `gh` (GitHub CLI), a C++ compiler
(lets Claude compile-check your code answers), Tk on Linux (`sudo apt install python3-tk`) for the exam editor.

## Daily use

```
/start 60        sync, dashboard, plan a 60-minute session
...
/save            log the session and push your progress
```

| Command | What it does |
|---|---|
| `/setup [name]` | First-time setup (above) |
| `/start [min]` | Sync, dashboard, plan for the session |
| `/learn <topic>` | Interactive lesson with check questions |
| `/quiz [topic] [type] [n]` | Spaced-repetition practice (default 5 mixed) |
| `/trace [graph\|dijkstra\|prim\|kruskal\|topo\|avl\|hash\|heap\|sort\|mix] [n]` | Unlimited auto-graded traces |
| `/design [n]` | "Design a solution and analyze it" drill (with coding, about half the final) |
| `/avl [n]` | AVL insert/delete trace drill |
| `/drill` | Your weak spots + questions you got wrong |
| `/mock [mock-1]` | Full timed 120-minute, 100-point final mock, graded |
| `/cram` | Night-before / exam-morning rapid review |
| `/status` | Dashboard + what to do next |
| `/save` | End session, commit + push progress |

Topics: Ch 9–10: `paths` `graphs` `mst` `dp` `npc` · cumulative: `analysis` `coding` `trees` `hashing` `heaps` `sorting`.

You can also just talk to it: "explain why Dijkstra breaks with negative edges", "give me a harder Prim table",
"I have 20 minutes".

**Writing code / long answers:** for coding and design questions Claude opens the built-in **exam editor**. The
question is on top, your answer goes below, and there's a countdown. It has no autocomplete, and Exam mode turns off
even the helpers. **Submit** (Ctrl+Enter) sends it to Claude for grading. Mocks open in a window with one question
per page. You can also write on paper and drop a photo into `answers/`.

## Homework solutions

`homework/hw8/` (graphs: topological sort, Dijkstra tables, negative edges, Prim + Kruskal tables, Floyd-Warshall vs
Johnson) and `homework/hw9/` (DP: Pascal's triangle, perfect squares, count square submatrices, min cost tickets, and
why "minimum time to reach last room" needs Dijkstra instead of DP) have worked answers and tested C++. Try them
yourself first.

## The trace engines (usable without Claude)

```bash
python tools/study.py graph presets                     # textbook figure graphs (Fig 9.20 Dijkstra, Fig 9.48 MST, HW8 graphs...)
python tools/study.py graph random --kind dijkstra      # then: graph solve <id>   (kinds: topo bfs dfs unweighted dijkstra negative prim kruskal)
python tools/study.py avl insert 3,2,1,4,5,6,7
python tools/study.py hash run 4371,1323,6173,4199,4344,9679,1989 --size 10 --method double
python tools/study.py heap build 10,12,1,14,6,5,8,15,3,9,7,4,11,13,2
python tools/study.py sort partition 11,2,3,9,10,8,4,12,1,13,5,14 --pivot 3
```
Add `--show` to any of them for a step-by-step picture page.

## Layout

```
CLAUDE.md                tutor instructions (the "brain")
.claude/commands/        slash commands
tools/study.py           tracker + CLI;  graph.py, avl.py, hashing.py, heap.py, sorting.py = textbook-exact trace engines
tools/studysetup.py      what /setup runs (material import, textbook split, browser install, allowlist)
tools/editor.py, mockui.py   exam editor + mock window      tools/focus.py   focus mode
notes/                   study guides (00-cheatsheet.md = exam-morning sheet; 09-13 = Ch 9-10; 14-19 = Exam 1 topics)
bank/                    question bank: prompts, model answers, rubrics
mocks/                   full 120-minute final mocks (+ the old Exam 2 mocks for review)
homework/                HW8 and HW9 worked solutions
progress/progress.json   your progress (created on first use; synced through YOUR repo)
material/                the professor's files, imported by /setup (not in this repo)
```

The course files and the textbook are not included in this repo for copyright reasons. Everyone imports their own.
This is an unofficial study aid and is not affiliated with Hunter College or the professor.
