---
title: Examples
---

The tools of this chapter give upper bounds for many spaces. Lower bounds need more: a cover that no refinement can thin, or a map into a sphere that does not extend.

## Polyhedra and graphs

A polyhedron whose simplices have at most $n + 1$ vertices has dimension at most $n$ (@lem:covd-polyhedron). The proof cut the polyhedron into closed simplices, put each simplex into a cube, and used the product and sum theorems. If some simplex has $n + 1$ vertices, the polyhedron contains a copy of an $n$-simplex. The chapter on Euclidean spaces shows that this copy, and so the polyhedron, has dimension exactly $n$.

A finite graph with at least one edge is a polyhedron of dimension $1$: its edges are arcs that meet only at their ends. It contains an arc, homeomorphic to $[0, 1]$, so its dimension is $1$ by @ex:covd-interval and @prop:covd-closed. An infinite graph in which each vertex lies on finitely many edges also has dimension $1$, by the locally finite sum theorem (@exr:covd-graph).

## The Sorgenfrey line

The Sorgenfrey line $\mathbb{R}_{\ell}$ has dimension $0$. Section 4.6 proved this with the refinements by disjoint half-open intervals and Dowker's theorem, and @exr:covd-sorgenfrey proves it from the definition. The line $\mathbb{R}$ has dimension $1$, and its topology is coarser. So a finer topology can lower the dimension.

The square $\mathbb{R}_{\ell}^2$ is not normal (@prop:sax-sorgenfrey-plane), so $\dim$ in the sense of @def:covd-dim says nothing about it. This is one reason to study $\dim$ for normal and paracompact spaces separately from the product question.

## Unions and Stone-Čech compactifications

A normal space that is a union of finitely many closed sets of dimension at most $n$ has dimension at most $n$ (@thm:covd-countable-sum). For open sets the same holds when the open sets are normal (@exr:covd-open-union). The space $\mathbb{R} \setminus \mathbb{Q}$ has dimension $0$, as does $\mathbb{Q}$ (@exr:covd-rationals), while their union $\mathbb{R}$ has dimension $1$. So the union of two sets of dimension $0$ can have dimension $1$ when the sets are not closed.

By @prop:covd-beta, $\dim \beta \mathbb{N} = 0$ and $\dim \beta \mathbb{R} = 1$. These are compact spaces that are not metrizable, and the chapter on Euclidean spaces does not reach them.

## A table

| Space | dim | Where |
|---|---|---|
| A nonempty finite $T_1$ space | $0$ | @exr:covd-finite |
| A nonempty discrete space | $0$ | @exr:covd-discrete |
| The Cantor set | $0$ | @ex:covd-cantor |
| $\mathbb{Q}$ and $\mathbb{R} \setminus \mathbb{Q}$ | $0$ | @exr:covd-rationals |
| The Sorgenfrey line | $0$ | Section 4.6, @exr:covd-sorgenfrey |
| $[0, 1]$ and $\mathbb{R}$ | $1$ | @ex:covd-interval, @ex:covd-line |
| The circle $S^1$ | $1$ | @exr:covd-circle |
| A graph with an edge | $1$ | @exr:covd-graph |
| $\beta \mathbb{N}$, $\beta \mathbb{R}$ | $0$, $1$ | @ex:covd-beta-n |
| $[0, 1]^m$ | at most $m$ | @cor:covd-cube |
| A polyhedron, simplices with at most $n + 1$ vertices | at most $n$ | @lem:covd-polyhedron |

The two rows with "at most" become equalities in the chapter on Euclidean spaces.

::: check chk:covd-examples
1. Give a space of dimension $0$ whose underlying set is $\mathbb{R}$, and one of dimension $1$.
2. Why can the countable sum theorem not prove $\dim \mathbb{R} \le 0$ from $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$?
:::
