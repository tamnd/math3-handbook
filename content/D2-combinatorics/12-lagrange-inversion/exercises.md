---
title: Exercises
---

::: exercise exr:lgi-motzkin-iteration {level=1}
Let $T = x(1 + T^2)$.

1. Find the coefficients of $T$ up to $x^7$ by the iteration @eq:lgi-iteration.
2. Find them again by @eq:lgi-lagrange, and show that $[x^{2m+1}] \, T = C_m$ and $[x^{2m}] \, T = 0$.
3. Which plane trees does $T$ count?
:::

::: exercise exr:lgi-fuss-small {level=1}
1. Compute $C^{(3)}_n$ for $n \le 5$ and $C^{(4)}_n$ for $n \le 4$ by @def:lgi-fuss-catalan.
2. Draw the 3 ternary trees with 2 internal nodes, and the 4 trees with $m = 4$ and 2 internal nodes.
3. Check that $C^{(2)}_n = C_n$ and that $C^{(1)}_n = 1$. Which trees does the case $m = 1$ count?
:::

::: exercise exr:lgi-rooted-small {level=1}
1. Draw the 9 rooted labelled trees on $\{1, 2, 3\}$, and check $3^{3-1} = 9$.
2. Of the 64 rooted labelled trees on $[4]$, how many have the root 1? How many have a root with three children?
3. Find the first four coefficients of $T = x e^T$ by @eq:lgi-iteration, and compare with $n^{n-1}/n!$.
:::

::: exercise exr:lgi-inverses {level=1 compute=true}
Find the first four nonzero coefficients of the compositional inverse of each series, by @thm:lgi-lagrange-inversion with $\phi(w) = w/F(w)$.

1. $F(w) = \sin w$.
2. $F(w) = \log(1 + w)$. Check the result against $e^x - 1$.
3. $F(w) = w e^{-w^2}$.
:::

::: exercise exr:lgi-powers {level=2}
Let $P$ be the series of the plane trees, $P = x/(1 - P)$.

1. Find $[x^n] \, P^k$ by @eq:lgi-powers, and check it against the coefficients of $P^2$ up to $x^5$.
2. Prove that $P - P^2 = x$, so that $P = (1 - \sqrt{1 - 4x})/2$, and find $[x^n] \, P^k$ for $k = 2$ again from $P^2 = P - x$.
3. A Dyck path of length $2n$ returns to height 0 at some of its steps. Match the paths with exactly $k$ returns with the sequences of $k$ plane trees, and find their number.
:::

::: exercise exr:lgi-leaves {level=2}
1. Use @thm:lgi-lagrange-inversion with $\phi(w) = u + w/(1 - w)$ to count the plane trees with $n$ nodes and $j$ leaves, where $u$ marks a leaf.
2. Show that the count is $\frac{1}{n} \binom{n}{j} \binom{n - 2}{j - 1}$ for $n \ge 2$, and that it equals $N(n - 1, j)$ of @def:smb-narayana.
3. Find the same count from @eq:lgi-degrees by summing over the degree sequences, for $n = 5$.
:::

::: exercise exr:lgi-forests-count {level=2 compute=true}
1. List the forests on $\{1, 2, 3\}$ whose roots are exactly 1 and 2, and check $k n^{n-k-1}$ of @thm:lgi-forests.
2. Prove that the number of all rooted forests on $[n]$ is $(n + 1)^{n-1}$, by adding a new vertex $0$ joined to all roots.
3. Find the same number from the series $e^{T(x)}$ by @eq:lgi-burmann.
:::

::: exercise exr:lgi-abel-small {level=2}
1. Check @eq:lgi-abel by hand for $n = 1$ and $n = 2$.
2. Put $a = 1$ and $b = 0$ in @eq:lgi-abel, and read both sides as counts of functions, for $n = 3$.
3. Derive the second Abel identity $\sum_k \binom{n}{k} (k + a)^{k-1}(n - k + b)^{n-k-1} = \frac{a + b}{ab}(n + a + b)^{n-1}$ from the product $e^{aT} e^{bT} = e^{(a+b)T}$.
:::

::: exercise exr:lgi-degree-counts {level=2}
1. How many plane trees with 10 nodes have 3 nodes with two children, 3 nodes with one child and 4 leaves?
2. How many labelled trees on $[8]$ have the degrees $3, 3, 2, 2, 1, 1, 1, 1$ in this order?
3. How many labelled trees on $[n]$ are paths? Check your answer against @eq:lgi-labelled-degrees by summing over the vertices of degree 1.
:::

::: exercise exr:lgi-schroeder {level=2 compute=true}
Consider the plane trees in which each node has no child or at least two children.

1. Show by @prop:lgi-lukasiewicz that the number of such trees with $j \ge 2$ leaves and $i$ other nodes is $\frac{1}{i + j} \binom{i + j}{i} \binom{j - 2}{i - 1}$.
2. Compute the number of such trees with $j$ leaves for $j \le 6$. They are the little Schröder numbers $1, 1, 3, 11, 45, 197$.
:::

::: exercise exr:lgi-cycle-lemma-proof {level=3}
Prove @thm:lgi-lagrange-powers with the cycle lemma and without @thm:lgi-plane-trees-degrees. Group the words $(c_1, \dots, c_n)$ with weights $\phi_{c_1} \cdots \phi_{c_n}$ and the sum $n - k$ into classes of rotations, and count the forest words in each class with @prop:lgi-lukasiewicz.
:::

::: exercise exr:lgi-residue-powers {level=3}
1. Prove the Lagrange-Bürmann formula @eq:lgi-burmann directly by formal residues, as in the proof of @thm:lgi-lagrange-inversion.
2. Prove the second form @eq:lgi-burmann-second: $[x^n] \, H(T)/(1 - x\phi'(T)) = [w^n] \, H(w)\phi(w)^n$.
3. Use part 2 to show that $\sum_n \binom{2n}{n} x^n = 1/\sqrt{1 - 4x}$.
:::

::: exercise exr:lgi-labelled-proof {level=3}
Prove @thm:lgi-labelled-degrees by induction on $n$. Some $d_i$ is 1, say $d_n = 1$. Remove the leaf $n$, sum over its neighbour, and use the recurrence of the multinomial coefficients. Compare the proof with Prüfer's bijection in D1.
:::

::: exercise exr:lgi-dwass-proof {level=3}
1. Prove @thm:lgi-dwass for $k = 1$ by the cycle lemma, without generating functions, using the Łukasiewicz word of the family tree.
2. For the offspring law $p_0 = 1 - p$, $p_2 = p$, find $\mathbb{P}(N = 2m + 1)$, and show that $\mathbb{P}(N < \infty) = \min\bigl(1, (1 - p)/p\bigr)$ by summing the series.
3. For the Poisson law with $\lambda < 1$, show that $\mathbb{P}(N = n)$ decays like $n^{-3/2} (\lambda e^{1 - \lambda})^n$.
:::

::: exercise exr:lgi-lagrange-paper {level=4 source=lagrange1770b}
Lagrange found his series in 1770 to solve the equation $\alpha - x + \varphi(x) = 0$ for a root $x$ near $\alpha$. Read the first part of his memoir. Restate his formula for a function $\psi(x)$ of the root in the notation of @thm:lgi-burmann, and apply it to Kepler's equation $u - e \sin u = M$ to find $u$ to the order $e^3$.
:::

::: exercise exr:lgi-raney {level=4 source=raney1960}
G. N. Raney proved the cycle lemma and used it to prove Lagrange's formula. Read his paper, and explain how his functional composition patterns correspond to the Łukasiewicz words of this chapter. Prove his identity for the series $B_m(x)$ with $B_m = 1 + x B_m^m$: the powers $B_m^r$ have the coefficients $\frac{r}{mn + r}\binom{mn + r}{n}$.
:::

::: exercise exr:lgi-gessel {level=4 source=gessel2016}
I. Gessel's survey collects many forms and proofs of Lagrange inversion. Read the part on the multivariate formula. Use it to count the plane trees whose nodes are red or blue, in which a red node has only blue children and the children of a blue node may have either colour.
:::

::: exercise exr:lgi-lambert-branches {level=4 source=corless1996}
R. M. Corless and his coauthors named the Lambert W function and collected its uses. Read their sections on the branches and on the series. Prove that the series of $W(x)$ at 0 converges for $\lvert x \rvert < 1/e$, and find the series of $W$ near the branch point $x = -1/e$ in powers of $p = \sqrt{2(ex + 1)}$ up to $p^3$.
:::

::: exercise exr:lgi-progeny {level=4 source=dwass1969}
Read Dwass's paper and Otter's paper of 1949 [@otter1949]. Prove @eq:lgi-critical for a critical offspring law with a finite variance $\sigma^2 > 0$ that is not concentrated on a lattice $d\mathbb{Z}$ with $d > 1$, from the local limit theorem. Then show that a supercritical process with $p_0 > 0$, conditioned to die out, is a subcritical process with the offspring pgf $\phi(qw)/q$, where $q$ is the extinction probability.
:::
