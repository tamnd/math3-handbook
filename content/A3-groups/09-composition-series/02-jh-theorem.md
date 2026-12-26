---
title: The Jordan-Hölder theorem
---

The group $\mathbb{Z}/60$ has 12 composition series. @fig:jh-opening draws two of them, with the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$ in one order and $\mathbb{Z}/5, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$ in another. The other ten series give the same four factors in the other orders. The theorem of this section says that the list of factors is the same for every composition series of every finite group.

## Equivalent series

::: definition def:jh-equivalent-series (Equivalent series)
Two subnormal series $G = G_0 \supseteq \dots \supseteq G_m = \{e\}$ and $G = H_0 \supseteq \dots \supseteq H_n = \{e\}$ of a group $G$ are **equivalent** if $m = n$ and there is a bijection $\sigma$ of $\{0, 1, \dots, n - 1\}$ with
$$ G_i / G_{i+1} \cong H_{\sigma(i)} / H_{\sigma(i)+1} \qquad \text{for } i = 0, 1, \dots, n - 1 . $$
:::

::: lean def:jh-equivalent-series
:::

In words, two series are equivalent when they have the same factors, up to order and isomorphism, each counted as often as it occurs. Equivalence of series is an equivalence relation: take $\sigma$ the identity, then $\sigma^{-1}$, then a composite of two bijections. The three composition series of $\mathbb{Z}/12$ in @fig:jh-z12-paths are equivalent to each other.

## The theorem

::: theorem thm:jh-jordan-holder (Jordan-Hölder theorem)
Any two composition series of a finite group are equivalent.
:::

::: proof
We use induction on $|G|$. If $|G| = 1$, both series have length 0. Let $|G| > 1$, and let
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_m = \{e\}, \qquad G = H_0 \supseteq H_1 \supseteq \dots \supseteq H_n = \{e\} $$
be composition series. Then $m, n \geq 1$.

*Case $G_1 = H_1$.* The two tails $G_1 \supseteq \dots \supseteq G_m$ and $H_1 \supseteq \dots \supseteq H_n$ are composition series of $G_1$, and $|G_1| < |G|$. By the induction hypothesis they are equivalent, so $m = n$. Adding the common factor $G/G_1$ to both gives the equivalence of the two series of $G$.

*Case $G_1 \neq H_1$.* Both $G_1$ and $H_1$ are normal in $G$, so $G_1 H_1$ is a normal subgroup of $G$ that contains $G_1$. If $G_1 H_1 = G_1$, then $H_1 \subseteq G_1 \subsetneq G$, and the maximality of $H_1$ (@lem:jh-maximal-simple) gives $H_1 = G_1$, which is false. So $G_1 \subsetneq G_1 H_1$, and the maximality of $G_1$ gives $G_1 H_1 = G$. Put $K = G_1 \cap H_1$, a normal subgroup of $G$. The second isomorphism theorem (@thm:hom-second-isomorphism) gives
$$ G/G_1 = G_1 H_1 / G_1 \cong H_1 / K, \qquad G/H_1 = H_1 G_1 / H_1 \cong G_1 / K . $$ {#eq:jh-diamond}
So $G_1/K$ and $H_1/K$ are simple. By @prop:jh-existence, $K$ has a composition series $K = K_0 \supseteq \dots \supseteq K_r = \{e\}$. Then
$$ G_1 \supseteq K_0 \supseteq K_1 \supseteq \dots \supseteq K_r $$
is a composition series of $G_1$ of length $r + 1$. By the induction hypothesis it is equivalent to $G_1 \supseteq G_2 \supseteq \dots \supseteq G_m$, so $m - 1 = r + 1$. In the same way $n - 1 = r + 1$, and $H_1 \supseteq K_0 \supseteq \dots \supseteq K_r$ is equivalent to $H_1 \supseteq H_2 \supseteq \dots \supseteq H_n$. So the following four series of $G$ are equivalent, each to the next:

1. $G \supseteq G_1 \supseteq G_2 \supseteq \dots \supseteq G_m$;
2. $G \supseteq G_1 \supseteq K_0 \supseteq \dots \supseteq K_r$, by the induction hypothesis for $G_1$;
3. $G \supseteq H_1 \supseteq K_0 \supseteq \dots \supseteq K_r$, since by @eq:jh-diamond the first two factors $G/G_1$ and $G_1/K$ of series 2 are isomorphic to the second and the first factor $H_1/K$ and $G/H_1$ of series 3;
4. $G \supseteq H_1 \supseteq H_2 \supseteq \dots \supseteq H_n$, by the induction hypothesis for $H_1$.

So the first series is equivalent to the last.
:::

@fig:jh-proof-diamond shows the step of the proof. For $G = \mathbb{Z}/6$, $G_1 = \langle 2 \rangle$ and $H_1 = \langle 3 \rangle$, the diamond has $K = \{0\}$, and the factors are $G/G_1 \cong H_1 \cong \mathbb{Z}/2$ and $G/H_1 \cong G_1 \cong \mathbb{Z}/3$.

::: figure fig:jh-proof-diamond {fig=a3-jh-proof-diamond width=0.6}
The step of the proof. The maximal normal subgroups $G_1$ and $H_1$ meet in $K$. Opposite sides of the diamond carry isomorphic factors, in the same colour: $G/G_1 \cong H_1/K$ and $G/H_1 \cong G_1/K$. The dashed lines are the rest of the three composition series, down to $\{e\}$.
:::

By @thm:jh-jordan-holder, the length of a composition series of a finite group $G$ and its list of factors, with their multiplicities, depend only on $G$. We call them the composition length and the composition factors of $G$. @sec:jh-refinement proves the theorem again for every group that has a composition series, finite or not.

::: example ex:jh-z60 (The composition series of $\mathbb{Z}/60$)
The subgroups of $\mathbb{Z}/60$ are the $\langle 60/d \rangle$ of order $d$, one for each divisor $d$ of 60. A composition series starts at order 60 and divides the order by a prime at each step, until it reaches 1. So it divides by 2, 2, 3 and 5 in some order, and each order gives one series. There are $4!/2! = 12$ orders of the list $2, 2, 3, 5$, and so 12 composition series, all with the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$.
:::

## Unique factorization again

The integers give the first example of the theorem. F1 proves that every integer $n \geq 2$ is a product of primes in one way only, up to order (@thm:fundamental-theorem-arithmetic). The uniqueness also follows from @thm:jh-jordan-holder.

::: corollary cor:jh-fta (Unique factorization)
If $n = p_1 p_2 \cdots p_k = q_1 q_2 \cdots q_l$ with primes $p_i$ and $q_j$, then $k = l$, and the $q_j$ are the $p_i$ in some order.
:::

::: proof
In $\mathbb{Z}/n$ the subgroup $\langle d \rangle$ for a divisor $d$ of $n$ has order $n/d$. So in the chain
$$ \mathbb{Z}/n \supseteq \langle p_1 \rangle \supseteq \langle p_1 p_2 \rangle \supseteq \dots \supseteq \langle p_1 \cdots p_k \rangle = \{0\} $$
the factor $\langle p_1 \cdots p_{i-1} \rangle / \langle p_1 \cdots p_i \rangle$ has order $p_i$. A group of prime order is cyclic and simple, so the chain is a composition series with the factors $\mathbb{Z}/p_1, \dots, \mathbb{Z}/p_k$. The $q_j$ give a second composition series, with the factors $\mathbb{Z}/q_1, \dots, \mathbb{Z}/q_l$. By @thm:jh-jordan-holder, $k = l$ and the two lists agree up to order and isomorphism. Since $\mathbb{Z}/p \cong \mathbb{Z}/q$ forces $p = q$, the lists of primes agree up to order.
:::

::: lean cor:jh-fta
:::

::: check chk:jh-theorem
1. List the composition factors of $\mathbb{Z}/36$, and count its composition series.
2. A finite group $G$ has a composition series with the factors $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/2$. Find $|G|$. Can $G$ have a composition series of length 2?
3. Show that a finite group is simple exactly when its composition length is 1.
:::
