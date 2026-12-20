---
title: Summary
---

- A homomorphism to an abelian group cannot tell $a b$ from $b a$, so the group of the figure eight needs a new tool (@sec:svk-examples).
- The free product of groups is the group of reduced words, and it is their coproduct (@prop:svk-reduced-words, @thm:svk-free-product-universal, @alg:svk-reduce). The amalgamated product is its quotient by the relations $i_1(h) = i_2(h)$, with a presentation from those of the factors (@prop:svk-amalgam-presentation).
- $\mathbb{Z}/2 \ast \mathbb{Z}/2$ is the infinite dihedral group, and $\langle x, y \mid x^2 = y^3 \rangle$ maps onto $\mathbb{Z}/2 \ast \mathbb{Z}/3$ and onto $S_3$ (@ex:svk-infinite-dihedral, @ex:svk-amalgam-23).
- Take a cover by open path-connected sets with path-connected double intersections. The groups of the pieces generate the group of the union, and with path-connected triple intersections the only relations come from the intersections (@thm:svk-van-kampen).
- The group of a wedge is the free product of the groups, so $\pi_1(S^1 \vee S^1) = F_2$ and $a b \neq b a$ (@prop:svk-wedge, @ex:svk-figure-eight).
- The group of a connected graph is free on the edges outside a maximal tree, of rank $E - V + 1$ for a finite graph (@lem:svk-maximal-tree, @thm:svk-graph-free, @cor:svk-graph-rank).
- Attaching a disc along a loop kills its class, cells of dimension $3$ or more change nothing, and every group is the group of a space of dimension $2$ (@thm:svk-attach-cell, @prop:svk-higher-cells, @thm:svk-every-group).
- A polygon whose vertices form one class has the group with the letters as generators and the word as the one relation (@lem:svk-polygon). This gives the groups of the torus, $\mathbb{R}P^2$, the Klein bottle and the surfaces $M_g$ and $N_h$, and the square $a b a b$ needs care (@prop:svk-surfaces).
- The abelianization of a presented group comes from the Smith form of the exponent matrix, and it tells the surfaces apart (@lem:svk-abelianize, @alg:svk-abelianize, @cor:svk-abelianization-distinguishes).
- The complement of a round circle has the group $\mathbb{Z}$, and that of the trefoil has the group $\langle x, y \mid x^2 = y^3 \rangle$, which is not abelian, so the trefoil is knotted (@prop:svk-circle-complement, @prop:svk-trefoil).
- The theorem says that $\pi_1$ turns these pushouts of spaces into pushouts of groups; with groupoids it also covers intersections that are not connected, as the last section of the chapter shows.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F(S)$, $F_n$ | the free group on a set $S$, and on $n$ letters | @sec:svk-examples |
| $G \ast H$ | the free product of two groups | @sec:svk-free-product |
| $\iota_\alpha$ | the inclusion of $G_\alpha$ in the free product | @sec:svk-free-product |
| $D_\infty$ | the infinite dihedral group | @sec:svk-free-product |
| $G_1 \ast_H G_2$ | the amalgamated free product of two groups over $H$ | @sec:svk-free-product |
| $\Phi$ | the homomorphism from the free product of the $\pi_1(U_\alpha)$ to $\pi_1(X)$ | @sec:svk-theorem |
| $\gamma_e$ | the loop of a graph through an edge $e$ outside a maximal tree | @sec:svk-graphs |
| $\varphi_w$ | the loop of a word $w$ in a bouquet of circles | @sec:svk-cells |
| $[a, b]$ | the commutator $a b a^{-1} b^{-1}$ | @sec:svk-surfaces |
| $M_g$ | the closed orientable surface of genus $g$, of the word $[a_1, b_1] \cdots [a_g, b_g]$ | @sec:svk-surfaces |
| $N_h$ | the closed nonorientable surface of genus $h$, of the word $a_1^2 \cdots a_h^2$ | @sec:svk-surfaces |
| $e_s(r)$ | the exponent sum of the letter $s$ in the word $r$ | @sec:svk-surfaces |
