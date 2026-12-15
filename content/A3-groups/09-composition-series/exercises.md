---
title: Exercises
---

::: exercise exr:jh-cyclic-count {level=1}
Write down one composition series of $\mathbb{Z}/105$ and of $\mathbb{Z}/16$, with their factors. How many composition series does each group have?
:::

::: exercise exr:jh-which-series {level=1}
Which of the following chains are composition series? For each one that is not, say why.

1. $S_4 \supseteq A_4 \supseteq V \supseteq \{e\}$.
2. $S_4 \supseteq A_4 \supseteq V \supseteq \langle (1\ 2)(3\ 4) \rangle \supseteq \{e\}$.
3. $\mathbb{Z}/8 \supseteq \langle 4 \rangle \supseteq \{0\}$.
4. $\mathbb{Z}/6 \supseteq \langle 2 \rangle \supseteq \langle 2 \rangle \supseteq \{0\}$.
:::

::: exercise exr:jh-d6-series {level=1}
Write down a composition series of the dihedral group $D_6$ of order 12, with its factors. Find a second one in which the factors come in a different order.
:::

::: exercise exr:jh-q8-series {level=1}
Find the composition factors of the quaternion group $Q_8$. Show that $Q_8$ has exactly three composition series.
:::

::: exercise exr:jh-pq-squared {level=2}
Let $p$ and $q$ be distinct primes. Find all composition series of $\mathbb{Z}/p^2 q$, and check that they are equivalent.
:::

::: exercise exr:jh-dihedral {level=2}
Let $n \geq 3$. Show that the composition factors of $D_n$ are $\mathbb{Z}/2$ together with the composition factors of $\mathbb{Z}/n$. Find the composition length of $D_{30}$.
:::

::: exercise exr:jh-length-bound {level=2}
For a finite group $G$, let $\Omega(|G|)$ be the number of prime factors of $|G|$, counted with multiplicity. Show that the composition length of $G$ is at most $\Omega(|G|)$, with equality exactly when every composition factor is cyclic of prime order.
:::

::: exercise exr:jh-order-eight {level=2}
Show that the five groups $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$, $(\mathbb{Z}/2)^3$, $D_4$ and $Q_8$ all have the same composition factors, and that no two of them are isomorphic. What does this say about the converse of @thm:jh-jordan-holder?
:::

::: exercise exr:jh-abelian-finite {level=2}
Show that an abelian group has a composition series exactly when it is finite. Deduce again that $\mathbb{Z}$ and $\mathbb{Q}$ have no composition series.
:::

::: exercise exr:jh-series-compute {level=2 compute=true}
Use the package `series` of @alg:jh-maximal-normal.

1. Count the composition series of $D_4$, of $A_4$ and of $\mathbb{Z}/2 \times \mathbb{Z}/6$ with `AllComposition`.
2. Explain the count for $D_4$ by hand, from the subgroups of index 2 in $D_4$ and their subgroups of index 2.
3. Print the factor orders of each series of $\mathbb{Z}/2 \times \mathbb{Z}/6$ with `FactorOrders`, and check that each one is a reordering of $2, 2, 3$.
:::

::: exercise exr:jh-subgroup-series {level=3}
Let $H$ be a subgroup of a finite group $G$, and let $G = G_0 \supseteq \dots \supseteq G_n = \{e\}$ be a composition series of $G$.

1. Show that $H \cap G_{i+1}$ is normal in $H \cap G_i$ for each $i$.
2. Show that $(H \cap G_i)/(H \cap G_{i+1})$ is isomorphic to a subgroup of $G_i / G_{i+1}$.
3. Take $H = A_4$ in $G = A_5$. Show that the composition length of $H$ can be larger than that of $G$, although the factors of part 2 are subgroups of the composition factors of $G$.
:::

::: exercise exr:jh-quotient-series {level=3}
Let $N$ be a normal subgroup of a finite group $G$, and let $G = G_0 \supseteq \dots \supseteq G_n = \{e\}$ be a composition series of $G$. Show that the subgroups $G_i N / N$ form a subnormal series of $G/N$, and that each of its factors is trivial or isomorphic to $G_i / G_{i+1}$. How many of the factors are trivial?
:::

::: exercise exr:jh-p-group-orders {level=3}
Let $G$ be a group of order $p^n$ with $p$ prime, and let $0 \leq k \leq n$.

1. Show that $G$ has a normal subgroup of order $p^k$.
2. Show that every subgroup $H$ of $G$ is a term of some subnormal series of $G$ in which every factor has order $p$.
:::

::: exercise exr:jh-direct-cancel {level=3}
Let $G$, $H$ and $K$ be finite groups with $G \times K \cong H \times K$. Show that $G$ and $H$ have the same composition factors. Then show that the converse fails: give finite groups $G$ and $H$ with the same composition factors for which $G \times \mathbb{Z}/2$ and $H \times \mathbb{Z}/2$ are not isomorphic.
:::

::: exercise exr:jh-two-maximal {level=3}
Let $M$ and $N$ be distinct maximal normal subgroups of a finite group $G$. Show that $G/M \cong N/(M \cap N)$, and that $G/(M \cap N) \cong G/M \times G/N$.
:::

::: exercise exr:jh-chief-series {level=4 source=schreier1928}
A chief series of a group $G$ is a chain $G = G_0 \supsetneq G_1 \supsetneq \dots \supsetneq G_n = \{e\}$ of normal subgroups of $G$ such that no normal subgroup of $G$ lies strictly between $G_i$ and $G_{i+1}$.

1. Show that a finite group has a chief series.
2. Show that if all the $H_i$ and $K_j$ in the proof of @thm:jh-schreier are normal in $G$, then so are all the $H_{i,j}$ and $K_{j,i}$.
3. Deduce that any two chief series of a finite group have the same length and isomorphic factors, up to order.
4. Find a chief series of $S_4$, and show that its factor $V$ is not simple.
:::

::: exercise exr:jh-zassenhaus-cyclic {level=4 source=zassenhaus1934}
In $\mathbb{Z}/n$ there is one subgroup of each order $d$ dividing $n$. Write $\langle d \rangle'$ for it, so that the sum of $\langle a \rangle'$ and $\langle b \rangle'$ is $\langle \operatorname{lcm}(a, b) \rangle'$ and their intersection is $\langle \gcd(a, b) \rangle'$.

1. Let $A = \langle a \rangle'$, $A^* = \langle a^* \rangle'$, $B = \langle b \rangle'$ and $B^* = \langle b^* \rangle'$ with $a^* \mid a$ and $b^* \mid b$. Show that the two quotients of @lem:jh-zassenhaus have the orders
$$ \frac{\operatorname{lcm}(a^*, \gcd(a, b))}{\operatorname{lcm}(a^*, \gcd(a, b^*))} \quad \text{and} \quad \frac{\operatorname{lcm}(b^*, \gcd(a, b))}{\operatorname{lcm}(b^*, \gcd(a^*, b))} . $$
2. Check that the two orders agree for $n = 60$, $a = 60$, $a^* = 4$, $b = 30$ and $b^* = 5$.
3. Prove that the two orders agree in general, by comparing the exponent of each prime.
:::

::: exercise exr:jh-refine-to-composition {level=4 source=holder1889}
Let $G$ be a finite group.

1. Show that every subnormal series of $G$ can be refined to a composition series.
2. Show that a subnormal series of $G$ with no repeated terms has length at most the composition length of $G$.
3. Let $N$ be a normal subgroup of $G$. Show that the composition length of $G$ is the sum of the composition lengths of $N$ and of $G/N$.
:::
