---
title: Isotopy in the plane
---

We draw curves, and boxes at any height. What does such a drawing mean before anyone cuts it into strips? Joyal and Street answered this question in 1991. The volume does not depend on their theorem, because each of its pictures stands for a list of layers.

::: definition def:strd-progressive (Progressive plane graph)
Let $y_0 < y_1$ be real numbers. A **progressive plane graph** in the strip $\mathbb{R} \times [y_0, y_1]$ consists of finitely many points inside the strip, called *nodes*, and finitely many curves, called *edges*, such that

1. each edge has the form $\{ (x(y), y) : y \in J \}$ for a continuous function $x$ on a closed interval $J \subseteq [y_0, y_1]$ of positive length;
2. each end of an edge is a node or lies on one of the lines $y = y_0$ and $y = y_1$;
3. two edges meet only in nodes that are ends of both, and no edge has a node in its interior.
:::

By condition 1 each strand goes down all the time. At a node the edges that come from above have an order from left to right, and so do the edges that go down.

A *labelling* of the graph by a signature $\Sigma$ puts a letter on each edge and a box on each node. The letters of the edges that come to a node from above must form the source of its box, and those that go down its target. The letters on the upper line form the source $p$ of the graph, and those on the lower line its target $q$. A *deformation* is a family of labelled progressive graphs in the strip, one for each $t \in [0, 1]$, in which the nodes and the edges move continuously and the labels stay. @fig:strd-isotopy shows one.

::: figure fig:strd-isotopy {fig=f14-strd-isotopy width=0.95}
Left and middle: a progressive plane graph before and after a deformation. The box $g$ moves above the box $f$, and all strands go down all the time. Right: this strand goes down, turns up, and goes down again. The graph is not progressive.
:::

::: theorem thm:strd-joyal-street (Joyal and Street 1991)
Let $\mathcal{C}$ be a strict monoidal category with an assignment $X$ of $\Sigma$. Each progressive plane graph with a labelling by $\Sigma$ has a value $p(X) \to q(X)$ in $\mathcal{C}$. Cut the graph by horizontal lines into strips, so that each strip is a row of boxes and strands side by side. Then the value is the composite of the values of the strips, for each such cut. The value does not change under a deformation.
:::

We do not prove this [@joyalstreet1991]. The idea has three steps.

- *Cut.* A horizontal line at a height without nodes meets each edge at most once, by condition 1, and we read a word on it. Take finitely many such lines, so that each strip is a row of boxes and strands side by side. The value of a strip is the tensor product of its parts.
- *Compare two cuts.* Take the lines of both cuts together. It is enough to see that one more line does not change the value, and this is the interchange law for one strip.
- *Deform.* After a small deformation the lines of the cut still miss all nodes and meet the same edges in the same order. So the value stays. The interval $[0, 1]$ is compact, so finitely many small deformations are enough.

In @thm:strd-value a diagram has layers from the start. Here the value depends only on the curves. A deformation can change the heights of two boxes, but it cannot push a box through a strand. A box can come to the other side of a strand only around an end of the strand, as $g$ does in @ex:strd-cup.

The right graph in @fig:strd-isotopy has no value here. A strand that turns back needs two new boxes and equations for them, as in @sec:strd-functors and Chapter 6.
