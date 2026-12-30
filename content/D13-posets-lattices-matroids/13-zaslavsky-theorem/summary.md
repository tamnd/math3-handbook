---
title: Summary
---

- Three lines in general position make $7$ regions, and $1$ is bounded; three lines through one point make $6$, and none is bounded. The values $\chi(-1)$ and $\chi(1)$ give these numbers up to sign (@sec:zsl-opening).
- Two points off the hyperplanes lie in the same region if no hyperplane meets the segment between them, that is, if they have the same sign vector (@def:zsl-region). Regions are open and convex (@prop:zsl-convex). A region is relatively bounded if each $f_H$ is bounded on it (@def:zsl-bounded), and this means bounded in the essential form (@prop:zsl-essential).
- Adding one hyperplane adds the regions of the restriction, and the relatively bounded regions follow the same rule when the rank does not drop (@lem:zsl-recursion). So $R(\mathcal{A}) = (-1)^n \chi(\mathcal{A}, -1)$ and $B(\mathcal{A}) = (-1)^{\operatorname{rank} \mathcal{A}} \chi(\mathcal{A}, 1)$. This is Zaslavsky's theorem (@thm:zsl-zaslavsky).
- In general position, $R = \sum_{i \le n} \binom{m}{i}$ and, for $m \ge 1$, $B = \binom{m-1}{n}$ (@cor:zsl-general-position). The braid, Shi, Catalan, Linial and semiorder arrangements in $\mathbb{R}^3$ have $6$, $16$, $30$, $7$ and $19$ regions (@sec:zsl-counting).
- The regions of a graphical arrangement are the acyclic orientations of the graph, so their number is $(-1)^n P(G, -1)$ (@prop:zsl-orientations). The regions of the braid arrangement are the $n!$ orders, and its walls are the swaps of Chapter 2 (@sec:zsl-orientations).
- The faces of dimension $k$ are the regions of the arrangements in the flats of dimension $k$ (@def:zsl-face). Their number is $f_k = \sum_{\dim x = k} \sum_{y \ge x} \lvert \mu(x, y) \rvert$ (@thm:zsl-faces), and $\sum_k (-1)^k f_k = (-1)^n$ (@cor:zsl-euler).
- The beta invariant $\beta(M) = (-1)^{r-1} \chi'(M, 1)$ obeys deletion and contraction, vanishes on direct sums, and is positive exactly for connected matroids without loops on a nonempty set (@def:zsl-beta, @thm:zsl-beta). When one hyperplane of a central arrangement goes to infinity, $\beta(M)$ regions are relatively bounded, for each choice of the hyperplane (@cor:zsl-infinity).
- Pollak's round parking shows that there are $(n + 1)^{n-1}$ parking functions of length $n$ (@def:zsl-parking, @thm:zsl-parking). This is also the number of regions of $\mathcal{S}_n$ and of trees on $n + 1$ vertices. The labelling of Pak and Stanley is a bijection from the regions onto the parking functions (@thm:zsl-pak-stanley).
- Over $\mathbb{C}$, the complement of a central arrangement has the Poincaré polynomial $\sum_X \mu(X) (-t)^{r(X)}$, by Orlik and Solomon (@thm:zsl-orlik-solomon). Its value at $1$ is the number of regions of the real arrangement with the same equations (@sec:zsl-outlook).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f_H$ | the function $f_H(x) = a_H \cdot x - b_H$ of the chosen equation of a hyperplane $H$ | @sec:zsl-regions |
| $\bigcup \mathcal{A}$ | the union of the hyperplanes of an arrangement $\mathcal{A}$ | @sec:zsl-regions |
| $\sigma(x)$ | the sign vector of a point $x$ off the hyperplanes, with the entries $\sigma_H(x)$ | @sec:zsl-regions |
| $R(\mathcal{A})$ | the number of regions of a real arrangement $\mathcal{A}$ | @sec:zsl-regions |
| $B(\mathcal{A})$ | the number of relatively bounded regions of a real arrangement $\mathcal{A}$ | @sec:zsl-regions |
| $o_C$ | the acyclic orientation of a graph $G$ given by a region $C$ of $\mathcal{A}_G$ | @sec:zsl-orientations |
| $C_w$ | the region of the braid arrangement where $x_{w(1)} < \dots < x_{w(n)}$, for a permutation $w$ | @sec:zsl-orientations |
| $\varphi_x$ | an affine bijection from $\mathbb{R}^{\dim x}$ onto a flat $x$ | @sec:zsl-faces |
| $\mathcal{A}^x$ | the arrangement in $\mathbb{R}^{\dim x}$ of the hyperplanes $\varphi_x^{-1}(K \cap x)$ | @sec:zsl-faces |
| $x(z)$ | the intersection of the hyperplanes that contain a point $z$ | @sec:zsl-faces |
| $f_k(\mathcal{A})$ | the number of faces of dimension $k$ of an arrangement $\mathcal{A}$ | @sec:zsl-faces |
| $\beta(M)$ | the beta invariant of a matroid $M$ | @sec:zsl-beta |
| $S(N)$ | the sum $\sum_A (-1)^{\lvert A \rvert} r_N(A)$ over the subsets of the ground set of a matroid $N$ | @sec:zsl-beta |
| $\theta$ | the affine bijection from $\mathbb{R}^{n-1}$ onto the hyperplane parallel to $H$ through a point $p$ | @sec:zsl-beta |
| $c_K$ | the vector $(a_K \cdot w_1, \dots, a_K \cdot w_{n-1})$ for a basis $w_1, \dots, w_{n-1}$ of $H$ | @sec:zsl-beta |
| $K^{\theta}$ | the hyperplane $\theta^{-1}(K)$ of $\mathbb{R}^{n-1}$ | @sec:zsl-beta |
| $\mathcal{D}_H$ | the arrangement in $\mathbb{R}^{n-1}$ of the hyperplanes $K^{\theta}$ with $K \neq H$ | @sec:zsl-beta |
| $\Phi$ | the linear bijection $(y, s) \mapsto s p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$ from $\mathbb{R}^n$ onto $\mathbb{R}^n$ | @sec:zsl-beta |
| $\mathrm{PF}_n$ | the set of the parking functions of length $n$ | @sec:zsl-shi |
| $e(w)$ | the place that stays empty after the round parking of a sequence $w$ | @sec:zsl-shi |
| $w + k$ | the sequence of the numbers $w_i + k$, taken modulo $n + 1$ in $\{1, \dots, n + 1\}$ | @sec:zsl-shi |
| $R_0$ | the region of $\mathcal{S}_n$ where $x_1 > x_2 > \dots > x_n > x_1 - 1$ | @sec:zsl-shi |
| $\lambda(R)$ | the label of Pak and Stanley of a region $R$ of $\mathcal{S}_n$ | @sec:zsl-shi |
| $M_{\mathcal{A}}$ | the complement in $\mathbb{C}^{\ell}$ of a central complex arrangement $\mathcal{A}$ | @sec:zsl-outlook |
| $b_i(M_{\mathcal{A}})$ | the Betti numbers of $M_{\mathcal{A}}$ | @sec:zsl-outlook |
| $\pi(\mathcal{A}, t)$ | the Poincaré polynomial $\sum_i b_i(M_{\mathcal{A}}) t^i$ of $M_{\mathcal{A}}$ | @sec:zsl-outlook |
| $\mathcal{A}_{\mathbb{R}}$ | the real arrangement with the same equations as a complex arrangement $\mathcal{A}$ | @sec:zsl-outlook |
