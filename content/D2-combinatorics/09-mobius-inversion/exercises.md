---
title: Exercises
---

::: exercise exr:mob-hasse-small {level=1}
1. Draw the Hasse diagrams of $D_{30}$ and $B_3$, and give an isomorphism between them.
2. List the intervals $[s, t]$ of $D_{12}$ with exactly 4 elements, and say which of them are chains.
3. Find all the antichains of $D_{12}$ with 2 elements.
:::

::: exercise exr:mob-mu-small {level=1 lean=true}
1. Compute $\mu(\hat{0}, t)$ for each $t$ in the poset with $\hat{0}$, two atoms $a, b$, two elements $c, d$ that each cover both $a$ and $b$, and $\hat{1}$ above $c$ and $d$.
2. Compute $\mu(\hat{0}, \hat{1})$ for the poset made of $\hat{0}$, a chain $a < b$, an element $c$, and $\hat{1}$, where $a$ and $c$ cover $\hat{0}$ and $\hat{1}$ covers $b$ and $c$.
3. Check both answers with @thm:mob-hall.
:::

::: exercise exr:mob-d36 {level=1}
1. Find the number of elements of each rank in $D_{36}$.
2. Compute $\mu(1, d)$ for the 9 divisors $d$ of 36, once by @eq:mob-recursion and once by @thm:mob-divisor, and check that the values add up to 0.
3. Show that the interval $[2, 36]$ is isomorphic to $D_{18}$, and find $\mu(2, 36)$.
:::

::: exercise exr:mob-pi4 {level=1 compute=true}
1. Check that $\Pi_4$ has $1, 6, 7, 1$ elements of ranks $0, 1, 2, 3$.
2. Check the values of $\mu(\hat{0}, \sigma)$ in @fig:mob-opening with @eq:mob-partition-mu, and check that the values of each rank add up to $(-1)^{4-k} c(4, k)$.
3. Run `Partitions` and `Mobius` of `examples/D2/poset` for $n = 5$ and $n = 6$, and compare $\mu(\hat{0}, \hat{1})$ with @thm:mob-partition-lattice.
:::

::: exercise exr:mob-mirsky {level=2}
Let $P$ be a finite poset in which the longest chain has $k$ elements. For $t \in P$ let $h(t)$ be the number of elements of the longest chain whose largest element is $t$.

1. Show that if $s < t$, then $h(s) < h(t)$.
2. Deduce that the sets $\{t : h(t) = j\}$, for $j = 1, \dots, k$, are $k$ antichains that cover $P$, and that $P$ cannot be covered by fewer antichains.
3. Show that a poset with $mn + 1$ elements has a chain with $m + 1$ elements or an antichain with $n + 1$ elements.
:::

::: exercise exr:mob-chains-product {level=2}
1. Find $\mu((i, j), (i', j'))$ in $C_a \times C_b$ for all $(i, j) \le (i', j')$.
2. Show that the maximal chains of $C_a \times C_b$ are the lattice paths from $(0, 0)$ to $(a, b)$, and count them.
3. Count the maximal chains of $D_n$ for $n = p_1^{a_1} \cdots p_r^{a_r}$.
:::

::: exercise exr:mob-ie-exactly {level=2}
Let $A_1, \dots, A_n$ be subsets of a finite set $U$, and let $S_j$ be the sum of $\lvert A_J \rvert$ over the $J \subseteq [n]$ of size $j$.

1. Use the formula for $f(J)$ in the proof of @prop:mob-inclusion-exclusion to show that the number of elements of $U$ in exactly $k$ of the sets is $\sum_{j \ge k} (-1)^{j-k} \binom{j}{k} S_j$.
2. Find the number of permutations of $[5]$ with exactly 2 fixed points in this way.
:::

::: exercise exr:mob-totient {level=2 lean=true}
1. Compute $\varphi(360)$ with @prop:mob-totient-sum.
2. Show that $\sum_{d \mid n} \mu(d)^2 = 2^r$, where $r$ is the number of prime factors of $n$.
3. Let $g(n) = \sum_{d \mid n} \mu(d) \, \varphi(d)$. Show that $g(p^a) = 2 - p$ for $a \ge 1$, and that $g(mn) = g(m) g(n)$ when $\gcd(m, n) = 1$.
:::

::: lean exr:mob-totient
:::

::: exercise exr:mob-lyndon-six {level=2 compute=true}
1. List the 9 binary Lyndon words of length 6.
2. Find the Lyndon factorization of $0110100110010110$ by @alg:mob-duval.
3. Run `LyndonWords` of `examples/D2/poset` for $k = 3$ and $n \le 8$, and compare the counts with @eq:mob-lyndon.
:::

::: exercise exr:mob-zeta-chains {level=2}
Let $P$ be a locally finite poset, and let $\eta = \zeta - \delta$.

1. Show that $2 \delta - \zeta$ is invertible in $I(P)$, and that $(2 \delta - \zeta)^{-1}(s, t)$ is the number of all chains from $s$ to $t$, of any length.
2. In $B_n$, show that the number of chains from $\varnothing$ to $[n]$ is the Fubini number of Chapter 8.
3. In the chain $C_n$, find the number of chains from $0$ to $n$ in two ways.
:::

::: exercise exr:mob-partition-egf {level=3}
Let $m_n = \mu(\hat{0}, \hat{1})$ in $\Pi_n$, and let $M(x) = \sum_{n \ge 1} m_n x^n/n!$.

1. Show that $\mu(\hat{0}, \sigma) = \prod_{B \in \sigma} m_{\lvert B \rvert}$, without @thm:mob-partition-lattice.
2. Use @eq:mob-recursion and @thm:lbl-exponential-formula to show that $\exp M(x) = 1 + x$.
3. Deduce @thm:mob-partition-lattice again.
:::

::: exercise exr:mob-subspace-recursion {level=3}
Let $m_k = \mu(\{\mathbf{0}\}, \mathbb{F}_p^k)$.

1. Show that $\sum_{j=0}^{k} \binom{k}{j}_p m_j = 0$ for $k \ge 1$, with $m_0 = 1$.
2. Put $x = -1$ in @eq:qan-q-binomial to show that $m_j = (-1)^j p^{\binom{j}{2}}$ satisfies these equations.
3. Deduce @thm:mob-subspace by induction on $k$, and find the sum of $\mu(\{\mathbf{0}\}, W)$ over the planes $W$ of $\mathbb{F}_2^4$.
:::

::: exercise exr:mob-hall-fubini {level=3}
1. Count the chains from $\hat{0}$ to $\hat{1}$ in $\Pi_4$ by their length, and check @eq:mob-hall.
2. Prove $\sum_{i} (-1)^i \, i! \, S(k, i) = (-1)^k$ with the exponential generating function of the ordered set partitions, counted by their number of blocks.
3. A poset has $\hat{0}$, $\hat{1}$ and $m$ elements between them, none of them comparable. Find $\mu(\hat{0}, \hat{1})$ by @eq:mob-hall.
:::

::: exercise exr:mob-forests {level=3 compute=true}
A forest is a graph with no cycle. The numbers of forests on $[n]$ are $1, 2, 7, 38$ for $n = 1, 2, 3, 4$.

1. Explain why the argument of @prop:mob-connected-graphs gives the number of trees on $[n]$ as the sum of $\mu(\tau, \hat{1})$ times the product of the forest numbers of the blocks of $\tau$.
2. Compute the number of trees on $[4]$ in this way, and compare with Cayley's formula.
3. Run `ConnectedByInversion` of `examples/D2/poset` for $n \le 6$, and change it to count trees from the forest numbers $1, 2, 7, 38, 291, 2932$.
:::

::: exercise exr:mob-weisner {level=4 source=weisner1935}
L. Weisner studied the inversion of sums over a lattice in 1935. Let $L$ be a finite lattice.

1. Let $a \ne \hat{0}$. Prove that $\sum_{x : x \vee a = \hat{1}} \mu(\hat{0}, x) = 0$.
2. Turn the order round to show that $\sum_{x : x \wedge a = \hat{0}} \mu(x, \hat{1}) = 0$ when $a \ne \hat{1}$.
3. In $\Pi_n$ take $a = [n - 1] \, \{n\}$ in the second form. Show that $\mu(\hat{0}, \hat{1}) = -(n - 1) \, \mu_{\Pi_{n-1}}(\hat{0}, \hat{1})$, and deduce @thm:mob-partition-lattice.
:::

::: exercise exr:mob-hall-generators {level=4 source=hall1936}
P. Hall counted the tuples of elements that generate a finite group by Möbius inversion over its subgroups. Here is the case of a vector space. Let $V = \mathbb{F}_p^k$ and $s \ge 1$.

1. Let $f(W)$ be the number of tuples $(\mathbf{v}_1, \dots, \mathbf{v}_s)$ of vectors of $V$ whose span is $W$. Show that $\sum_{Z \subseteq W} f(Z) = p^{s \dim W}$.
2. Deduce that $f(V) = \sum_{j=0}^{k} (-1)^{k-j} p^{\binom{k-j}{2}} \binom{k}{j}_p \, p^{sj}$.
3. Show directly that $f(V) = (p^s - 1)(p^s - p) \cdots (p^s - p^{k-1})$, and check the two formulas for $p = 2$, $k = 2$ and $s = 3$.
4. Replace the subspaces by the divisors of $n$ to show that the number of $k \in [n]$ with $\gcd(k, n) = 1$ is $\sum_{d \mid n} \mu(n/d) \, d$.
:::

::: exercise exr:mob-rota-chromatic {level=4 source=rota1964}
G.-C. Rota used the Möbius function to write the chromatic polynomial of a graph. Let $G$ be a graph on $[n]$. A proper colouring of $G$ with $x$ colours is a map $h : [n] \to [x]$ that gives the two ends of each edge different colours, and the [chromatic polynomial]{.idx} $P_G(x)$ counts these maps. The bond lattice $L_G$ of $G$ is the set of the partitions $\sigma \in \Pi_n$ whose blocks each span a connected subgraph of $G$, ordered by refinement.

1. For a map $h : [n] \to [x]$, let $\kappa(h)$ be the partition into the components of the graph of the edges $uv$ of $G$ with $h(u) = h(v)$. Show that $\kappa(h) \in L_G$, and that $\kappa(h) \ge \sigma$ exactly when $h$ is constant on the blocks of $\sigma$.
2. Prove that $P_G(x)$ is $\sum_{\sigma \in L_G} \mu_{L_G}(\hat{0}, \sigma) \, x^{\lvert \sigma \rvert}$.
3. Find $L_G$ and its Möbius function for the path with the edges $\{1, 2\}$ and $\{2, 3\}$, and check the formula against $x (x - 1)^2$.
:::

::: exercise exr:mob-crapo {level=4 source=crapo1966}
In a finite lattice, $y$ is a complement of $a$ if $a \wedge y = \hat{0}$ and $a \vee y = \hat{1}$. H. Crapo proved in 1966 that for each $a$,
$$ \mu(\hat{0}, \hat{1}) = \sum \mu(\hat{0}, y) \, \zeta(y, z) \, \mu(z, \hat{1}) , $$
over the pairs $(y, z)$ of complements of $a$.

1. Check the formula in $B_3$ with $a = \{1\}$.
2. Deduce that $\mu(\hat{0}, \hat{1}) = 0$ if some element has no complement.
3. Show that in $D_n$ the element $p$ has no complement when $p^2 \mid n$, and compare with @thm:mob-divisor.
4. Show that in $\Pi_3$ each element has a complement, and check the formula with $a = \{1, 2\} \{3\}$.
:::
