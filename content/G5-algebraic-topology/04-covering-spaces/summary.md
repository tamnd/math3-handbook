---
title: Summary
---

- A covering map is a map over which each point has an evenly covered open neighbourhood. Over a connected base, all fibers have the same number of points (@def:covr-covering, @lem:covr-sheets-constant).
- Lifts from a connected space that agree at one point agree everywhere. Paths and homotopies lift (@prop:covr-unique-lift, @thm:covr-homotopy-lifting, @cor:covr-path-homotopy).
- The group $\pi_1(X, x_0)$ acts on the fiber from the right, $p_*$ is injective onto the stabilizer $H$ of $\tilde{x}_0$, and the number of sheets is the index of $H$. Other points of the fiber give the conjugates of $H$ (@prop:covr-injective, @prop:covr-sheets, @lem:covr-conjugate).
- A map $f$ from a path-connected and locally path-connected space lifts exactly when $f_* \pi_1(Y) \subseteq p_* \pi_1(\tilde{X})$. So each map $\mathbb{R}P^2 \to S^1$ is nullhomotopic, and two covering spaces are isomorphic exactly when their subgroups are conjugate (@thm:covr-lifting-criterion, @prop:covr-rp2-circle, @prop:covr-isomorphic).
- The deck group is $N(H) / H$, and the covering space is normal exactly when $H$ is normal (@thm:covr-deck-group).
- For a covering space action of $G$ on a simply connected, locally path-connected space $Y$, the group of $Y / G$ is $G$. This gives $\pi_1(\mathbb{R}P^n) = \mathbb{Z}/2$ for $n \ge 2$, the group of the Klein bottle, and $\pi_1(L(m, r)) = \mathbb{Z}/m$ (@thm:covr-orbit, @cor:covr-rpn, @ex:covr-klein, @prop:covr-lens).
- A path-connected, locally path-connected and semilocally simply connected space has a universal cover, made of the classes of paths from $x_0$. Its connected covering spaces correspond to the conjugacy classes of subgroups of $\pi_1$, with the order reversed (@thm:covr-universal, @thm:covr-classification).
- The covering spaces of a bouquet of circles are the Schreier graphs, and the finite ones are given by tuples of permutations. So each subgroup of a free group is free, of rank $n (k - 1) + 1$ for index $n$ in $F_k$ (@prop:covr-schreier, @cor:covr-permutations, @cor:covr-nielsen-schreier).
- Folding decides membership and finite index for finitely generated subgroups of a free group, and Hall's recursion counts the subgroups of index $n$ (@prop:covr-folding, @prop:covr-hall-count).
- The braid group is the group of the space of $n$ points in the plane, and it maps onto $S_n$ with the pure braid group as kernel (@prop:covr-braids).
- The unit quaternions cover $SO(3)$ twice, so $\pi_1(SO(3)) = \mathbb{Z}/2$, which explains the belt trick (Section 4.7).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tilde{X}$ | a covering space of $X$ | @sec:covr-lifting |
| $p^{-1}(x)$ | the fiber of $p$ over the point $x$ | @sec:covr-lifting |
| $\tilde{f}$ | a lift of a map $f$ through a covering map | @sec:covr-lifting |
| $\tilde{x} \cdot [f]$ | the end of the lift from $\tilde{x}$ of a loop $f$ | @sec:covr-lifting |
| $H$ | the subgroup $p_* \pi_1(\tilde{X}, \tilde{x}_0)$ of a covering space | @sec:covr-lifting |
| $\operatorname{Deck}(\tilde{X})$ | the deck group of a covering space | @sec:covr-deck |
| $N(H)$ | the normalizer of $H$ in $\pi_1(X, x_0)$ | @sec:covr-deck |
| $L(m, r)$ | the lens space, the orbit space of $S^3$ by $\mathbb{Z}/m$ | @sec:covr-deck |
| $W$ | the Hawaiian earring | @sec:covr-classification |
| $X_H$ | the covering space that belongs to a subgroup $H$ | @sec:covr-classification |
| $X_k$ | the bouquet of $k$ circles | @sec:covr-graphs |
| $\Sigma_H$ | the Schreier graph of a subgroup $H$ of a free group | @sec:covr-graphs |
| $\mathrm{Conf}_n$, $\mathrm{UConf}_n$ | the spaces of ordered and of unordered $n$-tuples of distinct points in the plane | @sec:covr-graphs |
| $B_n$, $P_n$ | the braid group and the pure braid group on $n$ strands | @sec:covr-graphs |
