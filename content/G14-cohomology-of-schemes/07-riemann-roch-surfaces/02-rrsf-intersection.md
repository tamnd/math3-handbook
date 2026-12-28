---
title: The intersection number
---

## Surfaces, curves and divisors

Let $k$ be an algebraically closed field. In this chapter a *surface* is a connected scheme of dimension $2$ that is smooth and projective over $k$. Its local rings are regular (@thm:smo-regular), hence domains, so a surface is integral.

Let $X$ be a surface. A *curve on $X$* is an integral closed subscheme of dimension $1$. An *effective divisor* on $X$ is an effective Cartier divisor (@def:lbd-effective), and it may be $0$. An effective divisor $C \neq 0$ is a projective scheme of pure dimension $1$, so it is a curve in the wider sense of Chapter 6. There a curve can have several components and nilpotent functions, and we use the degree of @def:rrcv-degree for $C$.

Each invertible sheaf on $X$ is $\mathcal{O}_X(D)$ for a divisor $D$, and $\mathcal{O}_X(D) \cong \mathcal{O}_X(D')$ means $D \sim D'$ (@thm:lbd-cartier-pic). An effective divisor $C$ has the exact sequence
$$ 0 \to \mathcal{O}_X(-C) \to \mathcal{O}_X \to \mathcal{O}_C \to 0 . $$ {#eq:rrsf-divisor-sequence}

## The definition

Let $C$ and $D$ be two effective divisors that meet in finitely many points, with the local equations $f$ and $g$. If $f, g$ is a regular sequence at each common point, then the Koszul complex gives an exact sequence
$$ 0 \to \mathcal{O}_X(-C - D) \to \mathcal{O}_X(-C) \oplus \mathcal{O}_X(-D) \to \mathcal{O}_X \to \mathcal{O}_{C \cap D} \to 0 . $$
So $\chi(\mathcal{O}_{C \cap D})$, the number of common points with multiplicities, is $\chi(\mathcal{O}_X) - \chi(\mathcal{O}_X(-C)) - \chi(\mathcal{O}_X(-D)) + \chi(\mathcal{O}_X(-C - D))$. This expression needs no curves.

::: definition def:rrsf-intersection (Intersection number) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $X$ be a surface. The **intersection number on a surface** of two invertible sheaves $\mathcal{L}$ and $\mathcal{M}$ is the integer
$$ \mathcal{L} \cdot \mathcal{M} = \chi(\mathcal{O}_X) - \chi(\mathcal{L}^{-1}) - \chi(\mathcal{M}^{-1}) + \chi(\mathcal{L}^{-1} \otimes \mathcal{M}^{-1}) . $$ {#eq:rrsf-intersection}
For divisors we put $D \cdot D' = \mathcal{O}_X(D) \cdot \mathcal{O}_X(D')$. The number $D^2 = D \cdot D$ is the **self-intersection number on a surface** of $D$.
:::

The number is symmetric, it depends only on the classes in $\operatorname{Pic} X$, and $\mathcal{O}_X \cdot \mathcal{M} = 0$. It is not clear from the formula that it is additive.

::: theorem thm:rrsf-pairing (The intersection pairing) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $X$ be a surface.

1. For each effective divisor $C \neq 0$ and each invertible sheaf $\mathcal{L}$ we have $\mathcal{L} \cdot \mathcal{O}_X(C) = \deg(\mathcal{L}|_C)$.
2. The map $\operatorname{Pic} X \times \operatorname{Pic} X \to \mathbb{Z}$, $(\mathcal{L}, \mathcal{M}) \mapsto \mathcal{L} \cdot \mathcal{M}$, is symmetric and additive in both entries.
:::

::: proof
The plan has four steps. We compute $\mathcal{L} \cdot \mathcal{O}_X(C)$ with the sequence of $C$, and this is additive in $\mathcal{L}$. We write down the defect of additivity and see that it is symmetric in three sheaves. So it is zero if any one of them is $\mathcal{O}_X(C)$. At last we write each invertible sheaf as a difference of two effective divisors.

*Step 1.* Twist @eq:rrsf-divisor-sequence by $\mathcal{L}^{-1}$. By @prop:sfin-euler we get $\chi(\mathcal{L}^{-1}) - \chi(\mathcal{L}^{-1}(-C)) = \chi(\mathcal{L}^{-1}|_C)$. For $\mathcal{L} = \mathcal{O}_X$ this is $\chi(\mathcal{O}_X) - \chi(\mathcal{O}_X(-C)) = \chi(\mathcal{O}_C)$. So
$$ \mathcal{L} \cdot \mathcal{O}_X(C) = \chi(\mathcal{O}_C) - \chi(\mathcal{L}^{-1}|_C) = -\deg(\mathcal{L}^{-1}|_C) = \deg(\mathcal{L}|_C) , $$
because the degree is a homomorphism (@thm:rrcv-degree). This is part 1, and it is additive in $\mathcal{L}$. For $C = 0$ the number is $0$.

*Step 2.* For three invertible sheaves let
$$ s(\mathcal{L}_1, \mathcal{L}_2, \mathcal{L}_3) = \mathcal{L}_1 \cdot (\mathcal{L}_2 \otimes \mathcal{L}_3) - \mathcal{L}_1 \cdot \mathcal{L}_2 - \mathcal{L}_1 \cdot \mathcal{L}_3 . $$
Put $\mathcal{A}_i = \mathcal{L}_i^{-1}$ and write $\mathcal{A}_i\mathcal{A}_j$ for a tensor product. The definition gives
$$ s = -\chi(\mathcal{O}_X) + \sum_i \chi(\mathcal{A}_i) - \sum_{i < j} \chi(\mathcal{A}_i\mathcal{A}_j) + \chi(\mathcal{A}_1\mathcal{A}_2\mathcal{A}_3) . $$ {#eq:rrsf-defect}
Indeed, the terms $\chi(\mathcal{O}_X)$ and $\chi(\mathcal{A}_1)$ occur once with their sign in $\mathcal{L}_1 \cdot (\mathcal{L}_2 \otimes \mathcal{L}_3)$ and are subtracted twice. The other terms occur once each. So $s$ does not change under a permutation of the three sheaves.

*Step 3.* Let one of the three sheaves be $\mathcal{O}_X(C)$ for an effective divisor $C$. By symmetry we may take $\mathcal{L}_1 = \mathcal{O}_X(C)$. Then $s = 0$ by Step 1.

*Step 4.* Let $\mathcal{M}$ be invertible and $\mathcal{H}$ a very ample sheaf on $X$. For some $n \geq 1$ the sheaf $\mathcal{M} \otimes \mathcal{H}^n$ is globally generated (@def:lbd-ample, @thm:lbd-ample), and so is $\mathcal{H}^n$. So both have nonzero sections. Their zeros are effective divisors $C$ and $C'$ (@prop:lbd-zeros), and $\mathcal{M} \cong \mathcal{O}_X(C - C')$. By Step 3 we have $s(\mathcal{L}, \mathcal{M}, \mathcal{O}_X(C')) = 0$. This says
$$ \mathcal{L} \cdot \mathcal{M} = \mathcal{L} \cdot \mathcal{O}_X(C) - \mathcal{L} \cdot \mathcal{O}_X(C') . $$ {#eq:rrsf-difference}
Both terms on the right are additive in $\mathcal{L}$. So the pairing is additive in the first entry, and by symmetry also in the second.
:::

We move a curve in this way without a family of curves (@fig:rrsf-move). To compute $L^2$ we replace one copy of $L$ by $C - C'$ with $L \sim C - C'$, where $C$ and $C'$ do not contain $L$.

::: figure fig:rrsf-move {fig=g14-rrsf-move width=0.95}
A line $L$ on a smooth cubic surface is $H - L' - L''$ up to linear equivalence. The plane section $H$ meets $L$ once, and $L'$ and $L''$ each meet it once. So $L^2 = 1 - 2 = -1$.
:::

## Curves without a common component

::: proposition prop:rrsf-local (Local intersection numbers) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $C$ and $D$ be effective divisors on a surface $X$ without a common component. Then $C \cap D$ is a finite set of closed points. If $f_P$ and $g_P$ are local equations of $C$ and $D$ at $P$, then
$$ C \cdot D = \sum_{P \in C \cap D} \dim_k \mathcal{O}_{X, P}/(f_P, g_P) . $$ {#eq:rrsf-local}
In particular $C \cdot D \geq 0$, and $C \cdot D = 0$ only if $C \cap D = \emptyset$.
:::

::: proof
We may assume $D \neq 0$. The closed set $C \cap D$ contains no component of $D$, so it is finite. Let $P$ be one of its points and $g = g_P$. The regular ring $\mathcal{O}_{X, P}$ is Cohen-Macaulay, and so is $B = \mathcal{O}_{X, P}/(g)$ by part 1 of @prop:sdua-cm-rules. By part 2 its associated primes are the generic points of the components of $D$ through $P$. The equation $f_P$ vanishes at none of them, so it is a nonzerodivisor on $B$ (@thm:pdec-zero-divisors).

So the canonical section of $\mathcal{O}_X(C)$ restricts to a regular section of $\mathcal{O}_X(C)|_D$, and its scheme of zeros is $C \cap D$. By part 5 of @thm:rrcv-degree the degree of $\mathcal{O}_X(C)|_D$ is $\dim_k\Gamma(C \cap D, \mathcal{O})$. This is the sum in @eq:rrsf-local. On the other side the degree is $C \cdot D$ by @thm:rrsf-pairing.
:::

On $\mathbb{P}^2_k$ the summand at $P$ is the number $i_P(F, G)$ of @def:bzt-number. There $\operatorname{Pic} = \mathbb{Z}$, and two different lines meet in one point. So $\mathcal{O}(d) \cdot \mathcal{O}(e) = de\,\mathcal{O}(1) \cdot \mathcal{O}(1) = de$, which is Bézout's theorem (@thm:bzt-bezout). On a plane with some points blown up the pairing is the one of @thm:blw-classes.

::: corollary cor:rrsf-positive (Ample divisors are positive) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
Let $H$ be an ample divisor on a surface $X$. Then $H \cdot C > 0$ for each effective divisor $C \neq 0$, and $H^2 > 0$.
:::

::: proof
The restriction of $\mathcal{O}_X(H)$ to $C$ is ample (@lem:lbd-ample-rules). So its degree is positive on each component of $C$ (@prop:rrcv-ample), and the degree on $C$ is a sum of these degrees with positive multiplicities (@thm:rrcv-degree). For the second claim let $mH$ with $m \geq 1$ be very ample, and embed $X$ in $\mathbb{P}^N_k$ with it. A linear form that vanishes at one point of $X$ and not on all of $X$ gives an effective divisor $C \sim mH$ with $C \neq 0$. So $mH^2 = H \cdot C > 0$.
:::

::: example ex:rrsf-quadric (The quadric)
Let $X = \mathbb{P}^1_k \times_k \mathbb{P}^1_k$, the smooth quadric surface, with $\mathcal{O}(a, b) = \mathrm{pr}_1^\ast\mathcal{O}(a) \otimes \mathrm{pr}_2^\ast\mathcal{O}(b)$. Let $F = \{P\} \times \mathbb{P}^1_k$ and $G = \mathbb{P}^1_k \times \{Q\}$. Then $\mathcal{O}_X(F) = \mathcal{O}(1, 0)$ and $\mathcal{O}_X(G) = \mathcal{O}(0, 1)$. Two different fibres of a projection are disjoint, so $F^2 = G^2 = 0$. And $F$ and $G$ cross in one point, so $F \cdot G = 1$. Hence
$$ \mathcal{O}(a, b) \cdot \mathcal{O}(c, d) = ad + bc . $$ {#eq:rrsf-quadric}
The definition gives the same without any curve. By Künneth's formula (@thm:cech-kunneth) $\chi(\mathcal{O}(a, b)) = (a + 1)(b + 1)$, and
$$ 1 - (1 - a)(1 - b) - (1 - c)(1 - d) + (1 - a - c)(1 - b - d) = ad + bc . $$
The diagonal is the zero scheme of $x_0y_1 - x_1y_0$, a section of $\mathcal{O}(1, 1)$. Its self-intersection number is $2$.
:::

::: check chk:rrsf-intersection

1. The curves $y = 0$ and $y = x^3$ in the plane have degrees $1$ and $3$. Check Bézout's theorem at the origin.
2. Let $C$ be an effective divisor on $X$ such that $\mathcal{O}_X(C)|_C$ is trivial. What is $C^2$? Give an example on the quadric.
3. Compute $L^2$ for a line $L$ in $\mathbb{P}^2_k$ from the definition, with $\chi(\mathcal{O}(m)) = \frac{(m + 1)(m + 2)}{2}$.
:::
