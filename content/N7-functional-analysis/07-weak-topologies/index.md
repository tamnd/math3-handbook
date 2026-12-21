---
title: "Weak and weak-star topologies and the Banach-Alaoglu theorem"
---

In $\ell^2$ the unit vectors $e_1, e_2, \ldots$ have the norm $1$, and $\lVert e_n - e_m \rVert = \sqrt2$ for $n \ne m$. So no subsequence of $(e_n)$ converges. But for each fixed $y \in \ell^2$ the numbers $\langle e_n, y \rangle = y_n$ tend to $0$. @fig:wtop-opening shows them for $y = (1, \frac12, \frac13, \ldots)$. Each measurement of $e_n$ by a fixed functional tends to $0$, and only the norm stays large. This chapter turns that observation into a topology.

::: figure fig:wtop-opening {fig=n7-wtop-opening width=0.95}
Left: the first coordinates of $e_1$, $e_4$ and $e_{16}$, each a single bar of height $1$ at a later place. Right: the pairings $\langle e_n, y \rangle$ with $y_k = 1/k$, for $n = 1, \dots, 20$. They tend to $0$, while $\lVert e_n \rVert = 1$ for each $n$.
:::

A bounded sequence of $\mathbb{R}^m$ has a convergent subsequence. In an infinite-dimensional normed space this fails, since the closed unit ball is not compact. The weak topology of a normed space $X$ has fewer open sets than the norm topology, so it has more compact sets and more convergent sequences. The weak-star topology does the same on the dual $X^*$. The Banach-Alaoglu theorem proves that the closed unit ball of $X^*$ is compact for it. This compactness gives minima of convex functionals, invariant measures of maps, and the extreme points of the Krein-Milman theorem.

## Goals

After this chapter you can:

- decide whether a sequence converges weakly, with the dual spaces of Chapters 2 and 3, and see why a weakly convergent sequence need not converge in norm;
- describe the neighbourhoods of the weak topology, and show that closed convex sets are weakly closed;
- find weak-star limits of measures in the dual of $C(K)$;
- prove the Banach-Alaoglu theorem with Tychonoff's theorem, and extract weak-star convergent subsequences in the dual of a separable space;
- characterize reflexive spaces by the weak compactness of the closed unit ball, and find minima by the direct method;
- find extreme points, prove the Krein-Milman theorem, and use it to show that a space is not isometric to a dual space.

## Prerequisites

From G1 you need initial and product topologies (@def:tmap-initial, @def:spq-product), nets (@def:fil-net, @thm:fil-closure-nets) and Tychonoff's theorem (@thm:tych-tychonoff). From N3 you need that the closed unit ball of an infinite-dimensional space is not compact (@cor:nsp-compact-ball), and the Stone-Weierstrass theorem (@thm:sw-stone-weierstrass). From N6 you need the dual of $C(K)$ by signed Radon measures (@thm:rmk-dual). From Chapter 4 you need the separation theorems and the bidual (@thm:hahn-separation-strict, @cor:hahn-closed-convex, @def:hahn-bidual), and from Chapter 6 reflexive spaces (@def:refl-reflexive).

The scalars are real. The letter $K$ is a compact space in this chapter, not the operator of the string. We write $\overline{B}_X = \{ x \in X : \lVert x \rVert \le 1 \}$ for the closed unit ball of a normed space $X$.
