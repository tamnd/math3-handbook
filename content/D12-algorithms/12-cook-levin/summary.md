---
title: Summary
---

- CNF-SAT asks whether a formula in conjunctive normal form has a satisfying assignment. It is in NP, and backtracking with unit propagation decides it, in exponential time in the worst case (@def:ckl-cnf-sat, @prop:ckl-sat-in-np, @alg:ckl-dpll).
- The tableau of a run lists its configurations row by row. Windows of three cells and the cell below them fix each row from the one above (@def:ckl-tableau, @def:ckl-window, @lem:ckl-windows).
- The Cook-Levin theorem: CNF-SAT is NP-complete. The formula of the proof has a variable for each cell and symbol of the tableau, and $O(T^2)$ clauses for the cells, the start, the moves and the acceptance (@thm:ckl-cook-levin).
- Long clauses split into chains with new variables, so 3-SAT is NP-complete. 2-SAT is in linear time (@def:ckl-three-sat, @thm:ckl-three-sat, @prop:ckl-two-sat).
- A gadget is a piece of an instance for a variable or a clause. A triangle for each clause and edges between opposite literals reduce 3-SAT to independent set, and so to clique and vertex cover (@prop:ckl-independent-set, @cor:ckl-clique-cover).
- The palette, the pairs of literals and the "or" gadgets reduce 3-SAT to 3-COLOURING. Two colours are easy, and three or more are NP-complete (@lem:ckl-or-gadget, @thm:ckl-colouring).
- Rows for the variables and detours for the clauses reduce 3-SAT to the directed Hamiltonian cycle. Splitting nodes into three removes the directions, and the travelling salesman problem follows (@lem:ckl-detour, @thm:ckl-hamiltonian, @prop:ckl-undirected, @cor:ckl-tsp).
- Digits in base 10 reduce 3-SAT to subset sum, and then to knapsack and partition. The numbers are exponential, so this does not contradict the pseudo-polynomial table (@thm:ckl-subset-sum, @cor:ckl-knapsack-partition).
- Karp's 21 problems and the catalogue of Garey and Johnson are the usual sources of reductions. An NP-hard problem calls for exponential exact algorithms, special cases, approximation or heuristics, and random 3-SAT is hardest near the ratio 4.27.
- In Lean, a CNF formula is a list of clauses, satisfiability of small formulas is checked by `decide`, and Mathlib states independent sets and colourings of graphs.
