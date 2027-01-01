---
title: Where the dimensions differ
---

Outside separable metric spaces the three dimensions can differ. This section states some known results without proof and names the papers where we have them.

## Metric spaces

For metric spaces that are not separable, Katětov and Morita proved independently that $\operatorname{Ind} X = \dim X$ [@katetov1952; @morita1954]. This book does not give their proofs.

The small inductive dimension can be smaller. Roy constructed a metric space $X$ with $\operatorname{ind} X = 0$ and $\operatorname{Ind} X = 1$ [@roy1968]. By the theorem of Katětov and Morita, also $\dim X = 1$. So @thm:indd-coincidence needs separability. For Roy's space the route already fails in dimension 0: part 3 of @prop:indd-zero, which gives $\operatorname{Ind} X \le 0$ from $\operatorname{ind} X \le 0$, uses the Lindelöf property.

## Normal and compact spaces

For normal spaces, Dowker gave an example with $\operatorname{ind} X = 0$ and $\operatorname{Ind} X = 1$ [@dowker1955]. So @prop:indd-ind-le-ind can be strict for normal spaces.

Compact Hausdorff spaces are normal, but they do not behave like compact metric spaces either. Lokucievskii constructed a compact Hausdorff space that is the union of two closed subspaces of a smaller dimension, so the sum theorem fails there for $\operatorname{ind}$ and $\operatorname{Ind}$. Filippov constructed compact Hausdorff spaces with $\operatorname{ind} X \ne \operatorname{Ind} X$. We name these results in words only, since we have not opened the papers.

The Sorgenfrey plane of @ex:indd-sorgenfrey-plane is not normal at all. It has $\operatorname{ind} = 0$, and $\operatorname{Ind}$ and $\dim$ are not defined for it in this book.

## A table

| Space | $\operatorname{ind}$ | $\operatorname{Ind}$ | $\dim$ | Source |
|---|---|---|---|---|
| separable metric | $n$ | $n$ | $n$ | @thm:indd-coincidence |
| Erdős space $E$ | $1$ | $1$ | $1$ | @prop:indd-erdos |
| Roy's space | $0$ | $1$ | $1$ | [@roy1968] |
| Dowker's space | $0$ | $1$ |  | [@dowker1955] |
| Sorgenfrey plane | $0$ | not defined | not defined | @ex:indd-sorgenfrey-plane |

An empty cell is a value that we do not state.

::: check chk:indd-differ
1. Why can Roy's space not be separable?
2. Which result of this chapter shows that a normal space with $\operatorname{Ind} X = 0$ has $\operatorname{ind} X = 0$?
:::
