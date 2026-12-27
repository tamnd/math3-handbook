---
title: Theorems A and B on a Stein manifold
---

A Stein manifold is a union of polyhedra $K_\nu$, and each of them is a closed submanifold near a box. So the last section gives both theorems near each $K_\nu$. The passage to the whole manifold is a limit. A section near $K_\nu$ need not extend to $K_{\nu + 1}$. But it can be approximated by sections that do, and then a convergent series replaces the extension.

In this section $X$ is a Stein manifold and $\mathcal{F}$ a coherent sheaf on $X$. That is, $\mathcal{F}$ is a sheaf of $\mathcal{O}_X$-modules that is coherent in each chart. We fix the sets $P_\nu \subseteq K_\nu \subseteq P_{\nu + 1}$ of @prop:stei-polyhedra.

## One polyhedron

::: lemma lem:stei-polyhedron (Theorems A and B near a polyhedron) {lean="none: rests on thm:stei-box"}
Let $K = K_\nu$, and let $F \in \mathcal{O}(X)^N$ be its map from @prop:stei-polyhedra.

1. $H^q(K, \mathcal{F}) = 0$ for $q \ge 1$.
2. Finitely many sections near $K$ generate $\mathcal{F}$ near $K$.
3. If $s_1, \dots, s_p$ generate $\mathcal{F}$ near $K$, then each section near $K$ is $\sum_i c_is_i$ near $K$ with $c_i$ holomorphic near $K$.
4. Each holomorphic function $c$ near $K$ is $g \circ F$ near $K$ with a holomorphic $g$ near $Q^N$.
:::

::: proof
We use the box $B$ and the set $P'$ of @prop:stei-polyhedra. Let $Y = F(P')$, a closed submanifold of $B$, and identify $P'$ with $Y$. Near each point of $Y$ there are coordinates of $B$ in which $Y$ is given by the vanishing of some of them (@eq:hsev-flat). So each holomorphic function on $Y$ is locally the restriction of one on $B$, and $\mathcal{O}_Y$ is the restriction of $\mathcal{O}_B/\mathcal{I}_Y$ to $Y$. Let $\mathcal{G}$ be the extension of $\mathcal{F}|_{P'}$ by zero from $Y$ to $B$. That is, $\mathcal{G}(V) = \mathcal{F}(P' \cap F^{-1}(V))$, and a function $g$ on $V$ acts as the multiplication by $g \circ F$. The ideal $\mathcal{I}_Y$ is coherent by @thm:ochr-cartan. So $\mathcal{G}$ is a coherent sheaf on $B$ by @lem:ochr-quotient.

For open $V \subseteq B$ we have $H^q(V, \mathcal{G}) \cong H^q(P' \cap F^{-1}(V), \mathcal{F})$ by @prop:drvf-closed, and this fits with restrictions. The boxes $(sQ^\circ)^N$ with $s > 1$ form a base of the neighborhoods of $Q^N$. By part 3 of @prop:stei-polyhedra their inverse images in $U$ form a base of the neighborhoods of $K$. Hence $H^q(K, \mathcal{F}) \cong H^q(Q^N, \mathcal{G})$ for all $q \ge 0$. Now parts 1, 2 and 3 are the parts of @thm:stei-box for $\mathcal{G}$ and $Q^N$, with coefficients $c_i = g_i \circ F$. Part 4 is this form of part 3 for $\mathcal{F} = \mathcal{O}_X$ and the generator $1$.
:::

## A norm for sections

To speak of an approximation we need a size for sections of $\mathcal{F}$. For each $\nu$ we fix a tuple $t^{(\nu)} = (t_1, \dots, t_p)$ of sections that generate $\mathcal{F}$ near $K_\nu$. Here $p$ depends on $\nu$. For a section $s$ near $K_\nu$ let
$$ |s|_\nu = \inf \, \max_i \, \sup_{K_\nu}|c_i| , $$ {#eq:stei-norm}
where the infimum is over all representations $s = \sum_i c_it_i$ near $K_\nu$ with $c_i$ holomorphic near $K_\nu$. There is one by part 3 of @lem:stei-polyhedron. We have $|s + s'|_\nu \le |s|_\nu + |s'|_\nu$. The next lemma says all that we need about this size. We do not have to know if $|s|_\nu = 0$ gives $s = 0$ on $K_\nu$.

::: lemma lem:stei-norm (Convergence of sections) {lean="none: rests on lem:stei-polyhedron and thm:wprp-closure"}
1. For each $\nu$ there is a constant $C_\nu$ with $|s|_\nu \le C_\nu|s|_{\nu + 1}$ for all sections $s$ near $K_{\nu + 1}$.
2. Let $s_1, s_2, \dots$ be sections near $K_\nu$ with $\sum_k|s_k|_\nu < \infty$. Write $s_k = \sum_i c_{k, i}t_i$ near $K_\nu$ with $\sup_{K_\nu}|c_{k, i}| \le |s_k|_\nu + 2^{-k}$. Then the series $c_i = \sum_k c_{k, i}$ converge uniformly on $P_\nu$. The section $\sum_i c_it_i$ of $\mathcal{F}$ on $P_\nu$ does not depend on the choice of the $c_{k, i}$ and of the generators $t_i$. We call it $\sum_k s_k$.
3. Let all $s_k$ be sections near $K_{\nu + 1}$ with $\sum_k|s_k|_{\nu + 1} < \infty$. Then the restriction of the sum on $P_{\nu + 1}$ to $P_\nu$ is the sum on $P_\nu$.
:::

::: proof
*Part 1.* By part 3 of @lem:stei-polyhedron there is a matrix $A$ of holomorphic functions near $K_\nu$ with $t^{(\nu + 1)} = t^{(\nu)}A$. If $s = \sum_i c_it^{(\nu + 1)}_i$ near $K_{\nu + 1}$, then $s$ has near $K_\nu$ the coefficients $\sum_j A_{ij}c_j$ for $t^{(\nu)}$. So we can take for $C_\nu$ the largest value of $\sum_j|A_{ij}|$ on $K_\nu$ over all $i$.

*Part 2.* The series converge uniformly on $K_\nu$, since $\sum_k(|s_k|_\nu + 2^{-k})$ is finite. So the sums are holomorphic on the open set $P_\nu$. Let $\tilde t_1, \dots, \tilde t_r$ be other sections that generate $\mathcal{F}$ on an open set $V \subseteq P_\nu$, and let $s_k = \sum_j \tilde c_{k, j}\tilde t_j$ on $V$ with series $\tilde c_j = \sum_k \tilde c_{k, j}$ that converge uniformly on $V$. Let $\mathcal{R}$ be the kernel of the map
$$ \mathcal{O}^{p + r} \to \mathcal{F} , \qquad (g, \tilde g) \mapsto \sum_i g_it_i - \sum_j \tilde g_j\tilde t_j \qquad \text{on } V . $$
For each $n$ the tuple of the partial sums of all $c_i$ and $\tilde c_j$ up to $k = n$ lies in $\mathcal{R}(V)$, since both combinations are $s_1 + \dots + s_n$. By @thm:wprp-closure a locally uniform limit of tuples with germs in a submodule of $\mathcal{O}_x^{p + r}$ has its germ in this submodule. We use this in a chart at each point $x \in V$. So the tuple of the limits lies in $\mathcal{R}(V)$, that is $\sum_i c_it_i = \sum_j \tilde c_j\tilde t_j$ on $V$.

*Part 3.* This is part 2 with $V = P_\nu$ and with the restrictions of $t^{(\nu + 1)}$ and of its coefficients for $\tilde t$ and $\tilde c$.
:::

::: lemma lem:stei-density (Approximation of sections) {lean="none: rests on lem:stei-polyhedron and lem:stei-polynomials"}
Let $s$ be a section of $\mathcal{F}$ near $K_\nu$ and $\varepsilon > 0$. Then there is a section $u$ near $K_{\nu + 1}$ with $|s - u|_\nu < \varepsilon$.
:::

::: proof
The tuple $t = t^{(\nu + 1)}$ generates $\mathcal{F}$ also near the smaller set $K_\nu$. So $s = \sum_i c_it_i$ near $K_\nu$ by @lem:stei-polyhedron, and $c_i = g_i \circ F$ with $g_i$ holomorphic near $Q^N$. Here $F$ is the map of $K_\nu$, and its components are holomorphic on all of $X$. By @lem:stei-polynomials there are polynomials $h_i$ with $|h_i - g_i| \le \delta$ on $Q^N$. Then $h_i \circ F \in \mathcal{O}(X)$, and $u = \sum_i(h_i \circ F)t_i$ is a section near $K_{\nu + 1}$. Near $K_\nu$ we have $s - u = \sum_i(c_i - h_i \circ F)t_i$, and $|c_i - h_i \circ F| \le \delta$ on $K_\nu$. With $t = t^{(\nu)}A$ as in the last proof we get $|s - u|_\nu \le C_\nu\delta$. Choose $\delta$ small enough.
:::

For $X = \mathbb{C}$ and $\mathcal{F} = \mathcal{O}$ this is the approximation of holomorphic functions on a square by polynomials. The next proof extends the classical proof of the theorem of Mittag-Leffler, where one adds to each principal part a polynomial that makes the series converge.

## The whole manifold

::: theorem thm:stei-b (Cartan) {lean="none: Mathlib has neither Stein manifolds nor coherent analytic sheaves"}
Let $X$ be a Stein manifold and $\mathcal{F}$ a coherent sheaf on $X$.

1. $H^q(X, \mathcal{F}) = 0$ for all $q \ge 1$.
2. For each $x \in X$ the germs of the global sections $s \in \mathcal{F}(X)$ generate the stalk $\mathcal{F}_x$ as an $\mathcal{O}_{X, x}$-module.
:::

Part 1 is **Cartan's theorem B**, and part 2 is **Cartan's theorem A**.

::: proof
The plan has four steps.

1. The cohomology of $X$ is made of the limit and the derived limit of the cohomology of the $P_\nu$.
2. Near each $K_\nu$ the cohomology is $0$. This leaves only the derived limit of the sections $\mathcal{F}(P_\nu)$, for $q = 1$.
3. This derived limit is $0$. We correct the given sections by sections that extend further, so that a series converges.
4. Theorem A follows from Theorem B for the sheaf of sections that vanish at $x$, and from Nakayama's lemma.

*Step 1.* Let $\mathcal{F} \to \mathcal{E}$ be a resolution by flasque sheaves $\mathcal{E}^n$ on $X$. The complexes $\mathcal{E}(P_\nu)$ form a tower. Its maps are onto, since the $\mathcal{E}^n$ are flasque, and its limit is $\mathcal{E}(X)$ by the axioms of a sheaf. By @thm:drvf-flasque these complexes have the cohomology $H^q(P_\nu, \mathcal{F})$ and $H^q(X, \mathcal{F})$. So @thm:drvf-milnor gives for $q \ge 1$ the exact sequence
$$ 0 \to R^1\lim H^{q - 1}(P_\nu, \mathcal{F}) \to H^q(X, \mathcal{F}) \to \lim H^q(P_\nu, \mathcal{F}) \to 0 . $$ {#eq:stei-milnor}

*Step 2.* Let $q \ge 1$ and $\alpha \in H^q(P_{\nu + 1}, \mathcal{F})$. The set $P_{\nu + 1}$ is a neighborhood of $K_\nu$, and $H^q(K_\nu, \mathcal{F}) = 0$ by @lem:stei-polyhedron. So $\alpha$ is $0$ on some neighborhood of $K_\nu$, and hence on $P_\nu$. The map $H^q(P_{\nu + 1}, \mathcal{F}) \to H^q(P_\nu, \mathcal{F})$ is $0$. So the limit of these groups is $0$, and their derived limit is $0$ by @prop:drvf-mittag-leffler. By @eq:stei-milnor this proves $H^q(X, \mathcal{F}) = 0$ for $q \ge 2$, and $H^1(X, \mathcal{F}) = R^1\lim \mathcal{F}(P_\nu)$.

*Step 3.* By @thm:drvf-lim the derived limit is the cokernel of the map $(x_\nu) \mapsto (x_\nu - x_{\nu + 1}|_{P_\nu})$ on $\prod_\nu \mathcal{F}(P_\nu)$. So let $y_\nu \in \mathcal{F}(P_\nu)$ be given for all $\nu$. We look for $x_\nu \in \mathcal{F}(P_\nu)$ with
$$ x_\nu - x_{\nu + 1} = y_\nu \qquad \text{on } P_\nu . $$ {#eq:stei-lim-one}
The sum $y_\nu + y_{\nu + 1} + \cdots$ would be a solution, but it need not converge. The section $z_\nu = y_{\nu + 1}$ is defined near $K_\nu$, since $K_\nu \subseteq P_{\nu + 1}$. We choose sections $v_\nu$ near $K_\nu$, one after the other. Let $v_1 = 0$. If $v_\nu$ is known, @lem:stei-density for $s = v_\nu - z_\nu$ gives $v_{\nu + 1}$ near $K_{\nu + 1}$ such that
$$ e_\nu = z_\nu - v_\nu + v_{\nu + 1} \qquad \text{satisfies} \qquad |e_\nu|_\mu \le 2^{-\nu} \text{ for } \mu = 1, \dots, \nu . $$ {#eq:stei-small}
For this it is enough that $|e_\nu|_\nu$ is small, by part 1 of @lem:stei-norm. You see the sections in @fig:stei-exhaustion. Fix $\mu$. All $e_k$ with $k \ge \mu$ are sections near $K_\mu$ and $\sum_{k \ge \mu}|e_k|_\mu < \infty$. By @lem:stei-norm the sum $E_\mu = \sum_{k \ge \mu}e_k$ is a section on $P_\mu$, and $E_\mu - E_{\mu + 1} = e_\mu$ on $P_\mu$. Put
$$ x_\nu = y_\nu + v_\nu + E_\nu \in \mathcal{F}(P_\nu) . $$
On $P_\nu$ we get
$$ x_\nu - x_{\nu + 1} = y_\nu - y_{\nu + 1} + v_\nu - v_{\nu + 1} + e_\nu = y_\nu - y_{\nu + 1} + z_\nu = y_\nu . $$
So the derived limit is $0$, and $H^1(X, \mathcal{F}) = 0$.

*Step 4.* Let $x \in X$ and let $\mathfrak{m} \subseteq \mathcal{O}_X$ be the sheaf of functions that vanish at $x$. In a chart around $x$ it is generated by the coordinates, and away from $x$ it is $\mathcal{O}_X$. So $\mathfrak{m}\mathcal{F}$ is a subsheaf of $\mathcal{F}$ of finite type, and it is coherent by @cor:ochr-calculus. The quotient $\mathcal{F}/\mathfrak{m}\mathcal{F}$ has the stalk $\mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x$ at $x$ and $0$ elsewhere. So its global sections are this stalk. By part 1 the sequence
$$ \mathcal{F}(X) \to \mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x \to H^1(X, \mathfrak{m}\mathcal{F}) = 0 $$ {#eq:stei-values}
is exact. Hence finitely many global sections generate $\mathcal{F}_x$ modulo $\mathfrak{m}_x\mathcal{F}_x$. The ring $\mathcal{O}_{X, x}$ is local with the maximal ideal $\mathfrak{m}_x$, and $\mathcal{F}_x$ is finitely generated. By @cor:jrad-lift-generators these sections generate $\mathcal{F}_x$.
:::

::: figure fig:stei-exhaustion {fig=n15-stei-exhaustion width=0.95}
The correction in Step 3. The section $v_\nu - z_\nu$ is defined near $K_\nu$ only. The section $v_{\nu + 1}$ is defined near the larger set $K_{\nu + 1}$ and is close to $v_\nu - z_\nu$ on $K_\nu$. The difference $e_\nu$ is small on $K_\nu$.
:::

Theorem A is a statement about each stalk. It does not say that finitely many global sections generate all stalks at once. Near a compact set finitely many are enough, by @lem:ochr-near.

::: check chk:stei-theorem-b
1. Let $X = \mathbb{C}$ and let $\mathcal{F}$ be the ideal sheaf of the set of integers. Find one global section that generates each stalk.
2. In Step 3 suppose that all $y_\nu$ are restrictions of global sections $Y_\nu \in \mathcal{F}(X)$. Find a solution of @eq:stei-lim-one without any series.
3. Which parts of the proof use that the manifold is Stein?
:::
