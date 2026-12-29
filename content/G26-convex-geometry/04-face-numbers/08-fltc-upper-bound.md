---
title: The upper bound theorem
---

## Facets of a simple polytope

The cube has $h = (1, 3, 3, 1)$, and each of its $6$ facets is a square with $h = (1, 2, 1)$. Add the h-vectors of the facets: the sums are $6$, $12$ and $6$. These are $1 \cdot 3 + 3 \cdot 1$, $2 \cdot 3 + 2 \cdot 3$ and $3 \cdot 1 + 1 \cdot 3$, that is, $(k + 1) h_{k+1} + (d - k) h_k$ for $k = 0, 1, 2$. The next lemma proves this rule for all simple polytopes, and it gives an upper bound for the h-vector.

In this section $P \subseteq \mathbb{R}^d$ is a simple polytope of dimension $d \ge 2$ with $n$ facets $F_j$ and one row $\langle a_j, x \rangle \le b_j$ for each. Each facet $F$ is simple: by @lem:fltc-simple-vertex, part 2, the faces of dimension $d - 2$ in $F$ at a vertex $v$ are the sets $P_{\{j, j'\}}$ with $F = P_{\{j\}}$ and $j' \in I(v)$, $j' \ne j$, and there are $d - 1$ of them. A general linear function for $P$ is general for $F$, since the edges of $F$ are edges of $P$ (@lem:fltc-faces-of-face). In $\operatorname{aff} F$ it is an affine function, and a constant does not change which edges go down.

::: lemma lem:fltc-facet-h (h-vectors of facets) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a simple polytope of dimension $d \ge 2$, and $0 \le k \le d - 1$.

1. For each facet $F$, $h_k(F) \le h_k(P)$.
2. $\sum_F h_k(F) = (k + 1) h_{k+1}(P) + (d - k) h_k(P)$, where the sum is over all facets $F$.
:::

::: proof
For part 2, fix a general linear function $\ell$, and use it for $P$ and its facets (@thm:fltc-h-vector). Let $v$ be a vertex with $\delta(v) = i$. By @lem:fltc-simple-vertex, $v$ lies in the $d$ facets $P_{\{j\}}$, $j \in I(v)$, and $P_{\{j\}}$ contains each edge at $v$ except $E_j$. So in $d - i$ of these facets $v$ has $i$ edges down, and in $i$ of them it has $i - 1$. Count the pairs $(v, F)$ with $v \in F$ and $k$ edges of $F$ down at $v$. The vertices with $\delta(v) = k + 1$ give $(k + 1) h_{k+1}$ pairs, and those with $\delta(v) = k$ give $(d - k) h_k$.

For part 1, let $F = P_{\{1\}}$. By @lem:fltc-low-face there is a general linear function for which each vertex of $F$ is lower than each vertex outside $F$. At a vertex $v$ of $F$ the one edge $E_1$ that is not in $F$ goes to a vertex outside $F$, so it goes up. So $v$ has as many edges down in $P$ as in $F$. Hence $h_k(F)$ counts some of the vertices that $h_k(P)$ counts.
:::

There are $n$ facets, so part 1 and part 2 give $(k + 1) h_{k+1} + (d - k) h_k \le n h_k$, that is,
$$ h_{k+1}(P) \le \frac{n - d + k}{k + 1} \, h_k(P), \qquad 0 \le k \le d - 1. $$
With $h_0 = 1$, induction on $k$ gives $h_k(P) \le \binom{n - d - 1 + k}{k}$, since $\binom{n - d + k}{k + 1} = \frac{n - d + k}{k + 1} \binom{n - d - 1 + k}{k}$. For the polar of $C(7, 4)$, with $n = 7$ facets, the bounds are $h_1 \le 3$ and $h_2 \le 6$, and $h = (1, 3, 6, 3, 1)$ meets both.

## Pulling a vertex

A general polytope need not be simplicial. The next lemma moves its vertices one at a time and gets a simplicial polytope with as many vertices and at least as many faces of each dimension. Let $P \subseteq \mathbb{R}^d$ be a polytope of dimension $d \ge 1$ with $0 \in \operatorname{int} P$ and one row $\langle a_j, x \rangle \le 1$ for each facet $F_j$. Let $v$ be a vertex. For $F_j \not\ni v$ we have $\langle a_j, v \rangle < 1$, so there is an $\varepsilon > 0$ with $(1 + \varepsilon) \langle a_j, v \rangle < 1$ for all these $j$. Put $v' = (1 + \varepsilon) v$ and $P' = \operatorname{conv}(P \cup \{v'\})$. We say that $P'$ comes from $P$ by *pulling* $v$. A vertex $u$ of a polytope $R$ has the property $\Pi(u)$ if each proper face of $R$ that contains $u$ is $\operatorname{conv}(H \cup \{u\})$ for a face $H$ of $R$ with $u \notin \operatorname{aff} H$.

::: lemma lem:fltc-pulling (Pulling a vertex) {lean="none: Mathlib has no faces of polytopes"}
Let $P'$ come from $P$ by pulling the vertex $v$ as above.

1. The faces of $P'$ are the faces of $P$ that miss $v$, the point $\{v'\}$, $P'$, and the sets $\operatorname{conv}(H \cup \{v'\})$ below. Here $H \not\ni v$ is a nonempty face of $P$ that lies with $v$ in a proper face of $P$. The set $\operatorname{conv}(H \cup \{v'\})$ has dimension $\dim H + 1$.
2. $f_0(P') = f_0(P)$ and $f_k(P') \ge f_k(P)$ for all $k$.
3. $\Pi(v')$ holds in $P'$. If $u \ne v$ is a vertex of $P$ with $\Pi(u)$ in $P$, then $\Pi(u)$ holds in $P'$.
:::

::: proof
Plan:

1. Find $F(P', w)$ from $h_P(w)$ and $\langle v', w \rangle$, as for @lem:fltc-stacking.
2. Map the faces of $P$ one-to-one to faces of $P'$ of the same dimension.
3. Check $\Pi$ on the list of part 1.

As in the proof of @lem:fltc-stacking, $F(P', w)$ is $F(P, w)$, $\{v'\}$ or $\operatorname{conv}(F(P, w) \cup \{v'\})$ when $h_P(w)$ is larger than, smaller than or equal to $\langle v', w \rangle$, and $F(P', 0) = P'$. Let $w \ne 0$ and $H = F(P, w)$.

In the first case $v \notin H$. Indeed $v$ lies in the open segment from $0$ to $v'$, so a face of $P'$ that contains $v$ contains $v' \notin P$, as for $y$ in the proof of @lem:fltc-stacking. In the third case put $c = h_P(w) = \langle v', w \rangle > 0$. Then $\langle w, v \rangle = c/(1 + \varepsilon) < c$, so $v \notin H$. Take $x \in \operatorname{relint} H$, so that $I(x) = I(H)$ (@prop:pltp-faces, part 2). By @lem:pltp-normal-cone, $w = \sum_{j \in I(H)} \mu_j a_j$ with $\mu_j \ge 0$, not all $0$. Then $c = \langle w, x \rangle = \sum_j \mu_j$, and $\sum_j \mu_j (\langle a_j, v' \rangle - 1) = 0$. A term with $v \in F_j$ is $\mu_j \varepsilon$, and a term with $v \notin F_j$ is $\mu_j ((1 + \varepsilon) \langle a_j, v \rangle - 1)$. The terms with $\mu_j > 0$ are not $0$ and their sum is $0$, so one of them is positive, and its facet $F_j \supseteq H$ contains $v$.

Conversely, let $H \ne \varnothing$ be a proper face of $P$ with $v \notin H$, and $w = \sum_{j \in I(H)} \mu_j a_j$ with all $\mu_j > 0$. Then $F(P, w) = H$ and $h_P(w) = \sum_j \mu_j$, as in the proof of @lem:fltc-stacking, and
$$ h_P(w) - \langle v', w \rangle = \sum_{j \in I(H), \, v \notin F_j} \mu_j \bigl(1 - (1 + \varepsilon) \langle a_j, v \rangle\bigr) - \varepsilon \sum_{j \in I(H), \, v \in F_j} \mu_j . $$
The first sum has a term, since $v \notin H = P_{I(H)}$. Small $\mu_j$ in the second sum give the first case. If $H$ and $v$ lie in a proper face, then a facet $F_j$ contains both by @thm:pltp-facets, part 3, and the second sum has a term. Then a choice of these $\mu_j$ gives the third case. For $w = \sum_{j \in I(v)} a_j$ we get the second case. Finally $v' \notin \operatorname{aff} H$, since $\langle a_j, v' \rangle < 1$ for a $j \in I(H)$ with $v \notin F_j$. This proves part 1.

For part 2, the vertices of $P'$ are $v'$ and the vertices of $P$ other than $v$. Send a face $G \not\ni v$ to $G$, send $\{v\}$ to $\{v'\}$, and send $P$ to $P'$. Let $G \ni v$ be a proper face of dimension $k \ge 1$. Some facet $H$ of $G$ misses $v$. Indeed, if all facets of $G$ contain $v$, then @thm:pltp-facets, part 1, for $G$ shows that $v + t(x - v) \in G$ for all $x \in G$ and $t \ge 1$, and $G$ is not bounded, since it has a point $x \ne v$. Send $G$ to $\operatorname{conv}(H \cup \{v'\})$, of dimension $k$. The face $H$ is the hull of the vertices of this pyramid other than $v'$. Each face $G'$ of $P$ that contains $H$ and $v$ contains $G$: $G \cap G'$ is a face of $G$ (@lem:fltc-faces-of-face) that contains $H$ and $v \notin H$. By @prop:pltp-faces, part 3, $H$ has a smaller dimension than this face, and then the face is not proper in $G$, so it is $G$. So $G$ is the least face that contains $H$ and $v$, and the map is one-to-one.

For part 3, $\Pi(v')$ holds by part 1, with $H = \varnothing$ for $\{v'\}$. Let $u \ne v$ have $\Pi(u)$ in $P$, and let $G'$ be a proper face of $P'$ with $u \in G'$. If $G'$ is a face of $P$, then $G' = \operatorname{conv}(H_1 \cup \{u\})$ as in $P$, with $v \notin H_1 \subseteq G'$, and $H_1$ is a face of $P'$. Otherwise $G' = \operatorname{conv}(H \cup \{v'\})$, and $u \in H$ since $u \ne v'$ is a vertex of $G'$. Then $H = \operatorname{conv}(H_1 \cup \{u\})$ with $u \notin \operatorname{aff} H_1$, and $G' = \operatorname{conv}(H_2 \cup \{u\})$ with $H_2 = \operatorname{conv}(H_1 \cup \{v'\})$, or $H_2 = \{v'\}$ if $H_1 = \varnothing$. By part 1, $H_2$ is a face of $P'$. Its dimension is $\dim G' - 1$, so $u \notin \operatorname{aff} H_2$.
:::

Pull each vertex of $P$ once. Each new polytope contains $P$, so $0$ stays inside. At the end each vertex $u$ has $\Pi(u)$. Then each proper face $G$ is a simplex, by induction on $\dim G$: $G = \operatorname{conv}(H \cup \{u\})$ for a vertex $u$ of $G$, where $H$ is a simplex and $u \notin \operatorname{aff} H$. For the cube this gives $(8, 12, 6) \to (8, 18, 12)$, and for the $4$-cube $(16, 32, 24, 8) \to (16, 64, 96, 48)$.

## The theorem

For the **upper bound theorem** let $e = \lfloor d/2 \rfloor$, and for $n \ge d + 1$ put $H_i = \binom{n - d - 1 + i}{i}$ for $i \le e$ and $H_i = H_{d-i} = \binom{n - i - 1}{d - i}$ for $i > e$.

::: theorem thm:fltc-upper-bound (Upper bound theorem) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 2$ with $n$ vertices. Then $f_k(P) \le f_k(C(n, d))$ for $0 \le k \le d - 1$, and
$$ f_{j-1}(C(n, d)) = \sum_{i=0}^{j} \binom{d - i}{j - i} H_i, \qquad 1 \le j \le d. $$
:::

::: proof
Plan:

1. Reduce to a simplicial polytope $Q$ with $n$ vertices by pulling.
2. Bound $h_i(Q)$ by $H_i$ with @lem:fltc-facet-h and symmetry.
3. Show that $h_i(C(n, d)) = H_i$.

Translate $P$ so that $0 \in \operatorname{int} P$, and pull all its vertices. By @lem:fltc-pulling this gives a simplicial polytope $Q$ with $n$ vertices and $f_k(P) \le f_k(Q)$. The polar $Q^\circ$ is simple with $n$ facets (@prop:pltp-simple-simplicial), and $h(Q) = h(Q^\circ)$. So $h_i(Q) \le \binom{n - d - 1 + i}{i}$ for all $i$. For $i > e$ use $h_i = h_{d-i}$ (@thm:fltc-dehn-sommerville) and the bound for $d - i \le e$. So $h_i(Q) \le H_i$ for all $i$. By @sec:fltc-h-vector, $f_{j-1}(Q) = \sum_{i \le j} \binom{d - i}{j - i} h_i(Q)$, and the coefficients are not negative. So $f_{j-1}(Q) \le \sum_{i \le j} \binom{d - i}{j - i} H_i$.

$C(n, d)$ is simplicial (@thm:fltc-gale), so it remains to show $h_i(C(n, d)) = H_i$ for $i \le e$; symmetry gives the rest. In the formula of @sec:fltc-h-vector,
$$ \sum_{i=0}^{d} h_i x^i = \sum_{j=0}^{d} f_{j-1} x^j (1 - x)^{d - j}, $$
after $x$ is replaced by $1/x$ and both sides are multiplied by $x^d$. Write $A \equiv B$ if the polynomials $A$ and $B$ have the same coefficients of $x^0, \dots, x^e$. By @prop:fltc-neighborly, $f_{j-1} = \binom{n}{j}$ for $j \le e$, and the terms with $j > e$ are $\equiv 0$. So with $m = n - d \ge 1$ and @thm:binomial-theorem,
$$ (1 - x)^m \sum_i h_i x^i \equiv \sum_{j \le e} \binom{n}{j} x^j (1 - x)^{n - j} \equiv \sum_{j=0}^{n} \binom{n}{j} x^j (1 - x)^{n - j} = 1 . $$
Let $T_m = \sum_{i \le e} \binom{m - 1 + i}{i} x^i$. Then $(1 - x) T_1 \equiv 1$, and $(1 - x) T_{m+1} \equiv T_m$ by Pascal's rule (@def:binomial-coefficient). So $(1 - x)^m T_m \equiv 1$ by induction on $m$. If $(1 - x)^m D \equiv 0$ and $D \not\equiv 0$, the lowest coefficient of $D$ below $x^{e+1}$ survives, which is false. So $\sum_i h_i x^i \equiv T_m$, that is, $h_i = \binom{n - d - 1 + i}{i} = H_i$ for $i \le e$.
:::

For $C(8, 4)$ we get $H = (1, 4, 10, 4, 1)$, $f_3 = 20$ and $f_2 = 4 + 3 \cdot 4 + 2 \cdot 10 + 4 = 40$. For $j = d$ the formula gives the number of facets $\sum_i H_i$.

## The g-theorem

Let $g_0 = 1$ and $g_i = h_i - h_{i-1}$ for $1 \le i \le e$. For integers $k, m \ge 1$ there is exactly one way to write $m = \binom{a_k}{k} + \binom{a_{k-1}}{k-1} + \dots + \binom{a_i}{i}$ with $a_k > a_{k-1} > \dots > a_i \ge i \ge 1$. Put $\partial^k(m) = \binom{a_k - 1}{k - 1} + \dots + \binom{a_i - 1}{i - 1}$ and $\partial^k(0) = 0$. A sequence $(m_0, m_1, \dots)$ of nonnegative integers is an *M-sequence* if $m_0 = 1$ and $\partial^k(m_k) \le m_{k-1}$ for all $k \ge 2$. For $C(7, 4)$, $g = (1, 2, 3)$, and $3 = \binom{3}{2}$ gives $\partial^2(3) = \binom{2}{1} = 2 \le g_1$.

::: theorem thm:fltc-g-theorem (The g-theorem) {lean="none: the theorem is stated here and not proved"}
A vector $h = (h_0, \dots, h_d)$ of nonnegative integers is the h-vector of a simplicial polytope of dimension $d$ if and only if $h_i = h_{d-i}$ for all $i$ and $(g_0, \dots, g_e)$, followed by zeros, is an M-sequence.
:::

We do not prove the **g-theorem** here. It is Theorem 17.3.7 of [@billerabjorner2017], with the definitions in the glossaries of Sections 17.1 and 17.2 there. The source says that McMullen conjectured it and that Billera and Lee, and Stanley, proved it. It also says that in 2017 it was not known whether the condition on $g$ holds for all triangulated spheres. The preprint [@adiprasito2018] of Adiprasito, from 2018, claims a full description of the face numbers of simplicial rational homology spheres, and so the g-theorem for them. We opened its version 4 of 2 July 2019. The preprint [@papadakispetrotou2020] of Papadakis and Petrotou, from 2020, proves a property of the face rings of all simplicial spheres over fields of characteristic $2$. From it they get a second proof of the condition on $g$ for simplicial spheres. We opened its version 1 of 17 December 2020.

::: check chk:fltc-upper-bound

1. A simple polytope of dimension $4$ has $8$ facets. What does @lem:fltc-facet-h give for $h_1$ and $h_2$?
2. What is the largest number of edges of a polytope of dimension $4$ with $9$ vertices?
3. Find $g$ for $h = (1, 4, 10, 4, 1)$, and check the condition for $k = 2$.
:::
