---
title: Summary
---

- Attaching an $n$-cell glues a disc $D^n$ to a space along a map of its boundary sphere. A sphere is one point with one cell, or two cells in each dimension (@lem:cw-attach, @lem:cw-recognize, @ex:cw-sphere-one-cell).
- A CW complex is built skeleton by skeleton, with the weak topology. Each cell has a characteristic map and an attaching map, and a subcomplex is a closed union of cells (@def:cw-complex, @def:cw-characteristic-map, @def:cw-subcomplex, @lem:cw-topology).
- $\mathbb{R}P^n$ has one cell in each dimension up to $n$, and $\mathbb{C}P^n$ one cell in each even dimension up to $2n$. A lens space of dimension $2n - 1$ has one cell in each dimension up to $2n - 1$. The unions give $S^\infty$, $\mathbb{R}P^\infty$ and $\mathbb{C}P^\infty$ (@prop:cw-projective, @prop:cw-lens).
- A compact subset of a CW complex meets finitely many cells, and a finite CW complex is compact and Hausdorff (@thm:cw-compact-finite, @prop:cw-finite-hausdorff).
- A CW pair has the homotopy extension property. So the collapse of a contractible subcomplex is a homotopy equivalence, and $S^\infty$ is contractible (@thm:cw-hep, @prop:cw-quotient-contractible, @prop:cw-s-infinity).
- The fundamental group of a connected CW complex depends only on its $2$-skeleton. It has one generator for each edge outside a maximal tree and one relation for each $2$-cell. A connected graph has the homotopy type of a bouquet of circles (@thm:cw-two-skeleton, @prop:cw-presentation, @prop:cw-graph-bouquet).
- A closed surface is a compact connected $2$-manifold. A word of a polygon gives a closed surface $X_w$ with the Euler characteristic $\chi(w) = V - E + 1$ (@def:cw-polygon-word, @prop:cw-word-surface).
- Cutting and pasting keep the surface. The twisted move turns $x A x B$ into $y y A B^{-1}$, and the word of a connected sum joins the two words (@lem:cw-cut-paste, @lem:cw-twisted, @prop:cw-sum-words).
- The Klein bottle is $\mathbb{R}P^2 \# \mathbb{R}P^2$, and $T^2 \# \mathbb{R}P^2$ is $\mathbb{R}P^2 \# \mathbb{R}P^2 \# \mathbb{R}P^2$ (@prop:cw-klein-rp2, @prop:cw-three-crosscaps).
- By Radó's theorem each closed surface has a triangulation, and pasting gives one polygon (@thm:cw-rado, @lem:cw-one-polygon).
- Cancellation, the handle move, the vertex move and the twisted move reduce each word to $S^2$, $M_g$ or $N_h$ (@lem:cw-moves, @thm:cw-classification, @alg:cw-word, @alg:cw-normal-form).
- The abelianization of $\pi_1$ shows the type and $\chi$. So two closed surfaces are homeomorphic if and only if they have the same type and Euler characteristic (@prop:cw-surface-groups, @cor:cw-distinct-surfaces).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X^n$ | the $n$-skeleton of a CW complex $X$ | @sec:cw-complexes |
| $e_\alpha$ | the open cell with the index $\alpha$ | @sec:cw-complexes |
| $\Phi_\alpha$ | the characteristic map of the cell $e_\alpha$ | @sec:cw-complexes |
| $\varphi_\alpha$ | the attaching map of the cell $e_\alpha$ | @sec:cw-complexes |
| $\mathbb{C}P^n$ | the complex projective space of the complex lines in $\mathbb{C}^{n+1}$ | @sec:cw-complexes |
| $S^\infty$ | the union of the spheres $S^n$, with the weak topology | @sec:cw-complexes |
| $\mathbb{R}P^\infty$ | the union of the real projective spaces $\mathbb{R}P^n$, with the weak topology | @sec:cw-complexes |
| $\mathbb{C}P^\infty$ | the union of the complex projective spaces $\mathbb{C}P^n$, with the weak topology | @sec:cw-complexes |
| $X_w$ | the surface of a word $w$ of a polygon | @sec:cw-surfaces |
| $X_W$ | the surface of a family $W$ of words | @sec:cw-surfaces |
| $\chi(w)$, $\chi(S)$ | the Euler characteristic of a word and of a closed surface | @sec:cw-surfaces |
| $S \# S'$ | the connected sum of two closed surfaces | @sec:cw-surfaces |
