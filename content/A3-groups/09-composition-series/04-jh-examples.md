---
title: Composition factors of familiar groups
---

To find the composition factors of a group, it helps to cut the group at a normal subgroup first.

::: proposition prop:jh-normal-factors (Factors of a normal subgroup and its quotient)
Let $N$ be a normal subgroup of a finite group $G$. The composition factors of $G$ are the composition factors of $N$ together with those of $G/N$, counted with multiplicity.
:::

::: proof
Take a composition series $G/N = Q_0 \supseteq Q_1 \supseteq \dots \supseteq Q_k = \{N\}$ of $G/N$ (@prop:jh-existence). By the correspondence theorem (@thm:hom-correspondence), $Q_i = G_i/N$ for a subgroup $G_i$ of $G$ that contains $N$, with $G_0 = G$ and $G_k = N$. The correspondence theorem for the group $G_i$ and its normal subgroup $N$ shows that $G_{i+1}$ is normal in $G_i$, since $G_{i+1}/N$ is normal in $G_i/N$. The third isomorphism theorem (@thm:hom-third-isomorphism) gives
$$ G_i / G_{i+1} \cong (G_i/N) / (G_{i+1}/N) = Q_i / Q_{i+1} , $$
which is simple. Follow $G_0 \supseteq \dots \supseteq G_k = N$ with a composition series of $N$. The result is a composition series of $G$ whose factors are those of $G/N$ and then those of $N$. By @thm:jh-jordan-holder every composition series of $G$ has these factors.
:::

::: corollary cor:jh-product-factors (Products)
The composition factors of $G \times H$, for finite groups $G$ and $H$, are those of $G$ together with those of $H$.
:::

::: proof
The projection $(g, h) \mapsto h$ is a homomorphism of $G \times H$ onto $H$ with kernel $G \times \{e\}$ (@sec:sdp-external). So $G \times \{e\}$ is normal, it is isomorphic to $G$, and the quotient is isomorphic to $H$ by the first isomorphism theorem (@thm:hom-first-isomorphism). Apply @prop:jh-normal-factors.
:::

## Cyclic groups

Let $n = p_1^{a_1} \cdots p_r^{a_r}$ with distinct primes $p_i$, and put $k = a_1 + \dots + a_r$. As for $\mathbb{Z}/60$ in @ex:jh-z60, a composition series of $\mathbb{Z}/n$ divides the order by a prime at each step. So the composition factors are the groups $\mathbb{Z}/p_i$, each $a_i$ times, and the composition length is $k$. There is one composition series for each order of the list of primes, and so there are
$$ \frac{k!}{a_1! \, a_2! \cdots a_r!} $$
composition series. For $n = 60 = 2^2 \cdot 3 \cdot 5$ this gives $4!/(2! \, 1! \, 1!) = 12$. @fig:jh-opening shows two of them.

## Symmetric and alternating groups

::: example ex:jh-s4 (The composition series of $S_4$)
@fig:jh-s4-series shows the composition series
$$ S_4 \supseteq A_4 \supseteq V \supseteq \langle (1\ 2)(3\ 4) \rangle \supseteq \{e\} , $$
with $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. Here $A_4$ has index 2 in $S_4$, the group $V$ is normal in $A_4$ (@ex:alt-classes-a4) with quotient of order 3, and the last two steps have index 2. The composition factors of $S_4$ are $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$. The program of @sec:jh-series finds that $A_4$ is the only maximal normal subgroup of $S_4$, and $V$ the only one of $A_4$. So $S_4$ has exactly three composition series, one for each subgroup of order 2 of $V$.
:::

::: figure fig:jh-s4-series {fig=a3-jh-s4-series width=0.9}
A composition series of $S_4$, with the factors on the steps and the orders below the subgroups. The last two steps have index 2 and are normal in the term before. The subgroup $\langle (1\ 2)(3\ 4) \rangle$ is not normal in $S_4$.
:::

For $n \geq 5$ the only normal subgroups of $S_n$ are $\{e\}$, $A_n$ and $S_n$ (@cor:alt-normal-sn), and $A_n$ is simple (@thm:alt-an-simple). So $S_n \supseteq A_n \supseteq \{e\}$ is the only composition series of $S_n$, and its factors are $\mathbb{Z}/2$ and $A_n$. A group can be large and still have a short composition series: $S_5$ has order 120 and composition length 2.

## Dihedral groups

The rotations $\langle r \rangle$ form a subgroup of index 2 in $D_n$, so they are normal, with $D_n / \langle r \rangle \cong \mathbb{Z}/2$. By @prop:jh-normal-factors the composition factors of $D_n$ are $\mathbb{Z}/2$ and those of $\langle r \rangle \cong \mathbb{Z}/n$. For $D_6$, of order 12, they are $\mathbb{Z}/2$, $\mathbb{Z}/2$ and $\mathbb{Z}/3$.

## Groups of prime power order

::: proposition prop:jh-p-group-series (Series of a p-group)
Let $G$ be a group of order $p^n$ with $p$ prime. There are normal subgroups
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\} $$
of $G$ with $|G_i| = p^{n-i}$. In particular, every composition factor of $G$ is $\mathbb{Z}/p$.
:::

::: proof
We use induction on $n$. For $n = 0$ there is nothing to prove. Let $n \geq 1$. The center $Z(G)$ has more than one element (@prop:act-p-group-center), and its order is a power of $p$, so by Cauchy's theorem (@thm:act-cauchy) it has an element $z$ of order $p$. The subgroup $N = \langle z \rangle$ is normal in $G$, since $z$ commutes with every element. The quotient $G/N$ has order $p^{n-1}$. By the induction hypothesis it has normal subgroups $G/N = Q_0 \supseteq \dots \supseteq Q_{n-1} = \{N\}$ with $|Q_i| = p^{n-1-i}$. By the correspondence theorem, $Q_i = G_i/N$ for a normal subgroup $G_i$ of $G$ that contains $N$, and $|G_i| = p \cdot |Q_i| = p^{n-i}$. Put $G_n = \{e\}$. Each factor has order $p$, so it is $\mathbb{Z}/p$, which is simple.
:::

::: lean prop:jh-p-group-series
:::

For $D_4$, of order 8, the proof starts from the center $\langle r^2 \rangle$, and it can give the series of @fig:jh-p-group-series. All three steps are normal in $D_4$, not only in the term before.

::: figure fig:jh-p-group-series {fig=a3-jh-p-group-series width=0.9}
The series $D_4 \supseteq \langle r \rangle \supseteq \langle r^2 \rangle \supseteq \{e\}$ of normal subgroups of $D_4$, as nested boxes around its eight elements. Each step has index 2. The subgroup $\langle r^2 \rangle$ is the center of $D_4$.
:::

## The factors do not determine the group

@fig:jh-factor-bars shows that different groups can have the same composition factors. The groups $S_4$ and $\mathbb{Z}/24$ both have the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3$, and every group of order 8 has the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/2$ by @prop:jh-p-group-series. The composition factors are the pieces of a group, and the way they fit together is more information. To find all groups with given factors is the extension problem of @sec:sdp-extensions.

::: figure fig:jh-factor-bars {fig=a3-jh-factor-bars width=0.95}
The composition factors of eight groups, as stacked bars. The height of a block is $\log_2$ of the order of the factor, so the height of a bar is $\log_2 |G|$, and the order $|G|$ stands on top. The groups $S_4$ and $\mathbb{Z}/24$ have the same factors, and so do $Q_8$, $D_4$ and $\mathbb{Z}/8$.
:::

::: check chk:jh-examples
1. Find the composition factors of $D_5$ and of $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3$.
2. How many composition series does $\mathbb{Z}/72$ have?
3. Find the composition factors of $A_4 \times \mathbb{Z}/5$ and of $S_5 \times S_3$.
:::
