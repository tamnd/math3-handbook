---
title: "Quasi-isometries and the Švarc-Milnor lemma"
---

Look at the points of $\mathbb{Z}^2$ from farther and farther away. From near you see single points with gaps between them. From far away the gaps are too small to see, and the picture is a full square (@fig:qiso-opening). A word metric behaves in the same way: a new generating set changes the small distances, but the shape at large distances stays. This chapter makes this precise.

::: figure fig:qiso-opening {fig=g17-qiso-opening width=1.0}
The points of $\mathbb{Z}^2$ in the squares $[-3, 3]^2$, $[-9, 9]^2$ and $[-27, 27]^2$, drawn with one size of the square and one size of the dots.
:::

A quasi-isometry keeps distances up to a factor and an error. The main theorem says that a group is quasi-isometric to each space on which it acts well.

## Goals

After this chapter you can:

- show with explicit constants that a map is a quasi-isometry, or that it is not;
- check the hypotheses of the Švarc-Milnor lemma, and use it for the fundamental group of a compact space;
- construct the octagons that tile the hyperbolic plane, and the surface group that moves them;
- prove that two groups are not quasi-isometric, by a property that quasi-isometries keep;
- compute the asymptotic cone of $\mathbb{Z}^n$.

## Prerequisites

From Chapter 1 you need word metrics (@def:wmet-word-metric), geodesic spaces (@def:wmet-geodesic-space), commensurable groups (@def:wmet-commensurable) and Dehn functions (@def:wmet-dehn-function). From A3 you need Cayley graphs and presentations (@def:cos-cayley-graph, @def:pres-presentation), and from G5 covering spaces (@def:covr-covering, @thm:covr-deck-group) and surface groups (@prop:svk-surfaces). Section 2.4 uses the hyperbolic plane of G3 (@def:ccs-hyperbolic-plane), and Section 2.7 ultrafilters (@def:club-ultrafilter).

All metric spaces in this chapter are not empty. $B(x, r)$ is the closed ball of radius $r$ around $x$. A finitely generated group $G$ has a word metric $d(g, h) = |g^{-1}h|$. The Cayley graph $\operatorname{Cay}(G, S)$ has edges of length $1$, and $G$ acts on it from the left by isometries.
