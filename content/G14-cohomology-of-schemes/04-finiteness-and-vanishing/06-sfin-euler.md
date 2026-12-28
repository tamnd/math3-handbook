---
title: The Euler characteristic
---

## Numbers that jump and a number that does not

On $\mathbb{P}^1_k$ the numbers $h^0$ and $h^1$ of $\mathcal{O}(m)$ follow different rules for $m \geq 0$ and for $m \leq -2$. Their difference follows one rule.

| $m$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | $0$ | $0$ | $0$ | $0$ | $1$ | $2$ | $3$ |
| $h^1$ | $3$ | $2$ | $1$ | $0$ | $0$ | $0$ | $0$ |
| $h^0 - h^1$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |

In @cor:cpsp-numbers we saw the same for all $\mathbb{P}^n_k$. Section 4.5 allows us to form the alternating sum for each coherent sheaf on a proper scheme.

::: definition def:sfin-euler (Euler characteristic) {lean="none: the definition uses the cohomology of coherent sheaves on schemes, which this library has not stated yet"}
Let $X$ be a proper scheme over a field $k$ and $\mathcal{F}$ a coherent sheaf on $X$. The **Euler characteristic of a coherent sheaf** is the integer
$$ \chi(X, \mathcal{F}) = \sum_{i \geq 0} (-1)^i h^i(X, \mathcal{F}) , \qquad h^i(X, \mathcal{F}) = \dim_k H^i(X, \mathcal{F}) . $$ {#eq:sfin-euler}
We also write $\chi(\mathcal{F})$.
:::

By @thm:sfin-proper all $h^i$ are finite, and almost all are $0$. The number depends on $k$: over $\mathbb{R}$ the Euler characteristic of $\mathcal{O}$ on $\mathbb{P}^1_{\mathbb{C}}$ is $2$, and over $\mathbb{C}$ it is $1$.

::: proposition prop:sfin-euler (Rules for the Euler characteristic) {lean="none: the statement uses the cohomology of coherent sheaves on schemes, which this library has not stated yet"}
Let $X$ and $X'$ be proper schemes over a field $k$, and let $\mathcal{F}$ be a coherent sheaf on $X$.

1. For an exact sequence $0 \to \mathcal{F}_1 \to \mathcal{F}_2 \to \cdots \to \mathcal{F}_r \to 0$ of coherent sheaves on $X$ we have $\sum_{j=1}^r (-1)^j\chi(\mathcal{F}_j) = 0$. For $r = 3$ this is $\chi(\mathcal{F}_2) = \chi(\mathcal{F}_1) + \chi(\mathcal{F}_3)$.
2. For a field extension $K/k$ we have $\chi(X_K, \mathcal{F}_K) = \chi(X, \mathcal{F})$.
3. For a coherent sheaf $\mathcal{G}$ on $X'$ we have $\chi(X \times_k X', \mathcal{F} \boxtimes \mathcal{G}) = \chi(X, \mathcal{F})\,\chi(X', \mathcal{G})$.
4. For a finite morphism $f : X \to X'$ over $k$ we have $\chi(X', f_\ast\mathcal{F}) = \chi(X, \mathcal{F})$.
:::

::: proof
1. For $r = 3$ the long exact sequence of cohomology is a bounded exact complex of finite-dimensional spaces. By @prop:chcx-euler the alternating sum of its dimensions is $0$. We group the terms by sheaves and get the claim. For $r > 3$ let $\mathcal{N}$ be the image of $\mathcal{F}_{r-2} \to \mathcal{F}_{r-1}$. The sequence splits into $0 \to \mathcal{F}_1 \to \cdots \to \mathcal{F}_{r-2} \to \mathcal{N} \to 0$ and $0 \to \mathcal{N} \to \mathcal{F}_{r-1} \to \mathcal{F}_r \to 0$. By induction on $r$ the alternating sum is $\pm(\chi(\mathcal{N}) - \chi(\mathcal{F}_{r-1}) + \chi(\mathcal{F}_r)) = 0$. For $r = 1$ and $r = 2$ the claim holds since isomorphic sheaves have the same $\chi$.

2. The scheme $X_K$ is proper over $K$. A field extension is flat, so $H^i(X_K, \mathcal{F}_K) \cong K \otimes_k H^i(X, \mathcal{F})$ by @thm:cech-flat-base-change. The dimensions are equal.

3. Let $a_i = h^i(X, \mathcal{F})$ and $b_j = h^j(X', \mathcal{G})$. By @thm:cech-kunneth the left side is $\sum_{i,j} (-1)^{i+j}a_ib_j$. This is $\bigl(\sum_i (-1)^ia_i\bigr)\bigl(\sum_j (-1)^jb_j\bigr)$.

4. All $h^i$ agree by @cor:cech-affine-morphism.
:::

For example $\chi(\mathcal{O}(a, b)) = (a + 1)(b + 1)$ on $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ follows from part 3. Part 1 makes $\chi$ easy to compute: we need only the sheaves in a sequence, and no connecting map. If $X$ is a closed subscheme of $\mathbb{P}^n_k$, then @thm:sfin-serre gives
$$ \chi(X, \mathcal{F}(m)) = h^0(X, \mathcal{F}(m)) \quad \text{for all large } m . $$ {#eq:sfin-euler-large}
So $\chi$ counts sections in large degrees. Chapter 9 shows that it is a polynomial in $m$.

## The arithmetic genus

::: definition def:sfin-arithmetic-genus (Arithmetic genus) {lean="none: the definition uses the cohomology of coherent sheaves on schemes, which this library has not stated yet"}
Let $X$ be a nonempty proper scheme over a field $k$ of dimension $n$. The **arithmetic genus** of $X$ is
$$ p_a(X) = (-1)^n\bigl(\chi(X, \mathcal{O}_X) - 1\bigr) . $$ {#eq:sfin-arithmetic-genus}
:::

Let $X$ be a curve, which means here that $n = 1$. By @thm:shfc-vanishing $H^i(X, \mathcal{O}_X) = 0$ for $i > 1$. So $p_a(X) = 1 - h^0(\mathcal{O}_X) + h^1(\mathcal{O}_X)$. If $H^0(X, \mathcal{O}_X) = k$, then $p_a(X) = h^1(X, \mathcal{O}_X)$.

::: example ex:sfin-plane-curves (Plane curves and surfaces in space)
Let $F \neq 0$ be a form of degree $d \geq 1$ in three variables and $X = V_+(F) \subset \mathbb{P}^2_k$. By @prop:cpsp-hypersurface $h^0(\mathcal{O}_X) = 1$ and
$$ p_a(X) = h^1(\mathcal{O}_X) = \binom{d-1}{2} . $$ {#eq:sfin-plane-genus}
This is $0, 0, 1, 3, 6$ for $d = 1, 2, 3, 4, 5$. The curve $X$ may be singular, reducible or not reduced: only $d$ enters (@fig:sfin-genus). In particular the double line $x^2 = 0$ has $p_a = 0$, as a smooth conic has.

For a form of degree $d$ in four variables and its surface $X \subset \mathbb{P}^3_k$ we get $\chi(\mathcal{O}_X) = 1 + \binom{d-1}{3}$. This is $1, 1, 2, 5$ for $d = 2, 3, 4, 5$, and $p_a(X) = \binom{d-1}{3}$.
:::

::: figure fig:sfin-genus {fig=g14-sfin-genus width=1.0}
Real points of three plane curves of degree $4$, all with $p_a = 3$. Left: a smooth curve. Middle: $(x^2 + y^2)^2 = x^3 - 3xy^2$ with a triple point. Right: two ellipses that meet in four points.
:::

::: example ex:sfin-three-leaves (The curve with three leaves)
Let $X$ be the middle curve of @fig:sfin-genus over $\mathbb{C}$. With $t = y/x$ we get the parametrization
$$ x = \frac{1 - 3t^2}{(1 + t^2)^2} , \qquad y = \frac{t(1 - 3t^2)}{(1 + t^2)^2} . $$
It is the normalization $\nu : \mathbb{P}^1 \to X$. Let $\mathcal{T}$ be the cokernel of the injective map $\mathcal{O}_X \to \nu_\ast\mathcal{O}_{\mathbb{P}^1}$. It lives on the singular points, so $\chi(\mathcal{T}) = h^0(\mathcal{T})$. By parts 1 and 4 of @prop:sfin-euler
$$ h^0(\mathcal{T}) = \chi(\mathcal{O}_{\mathbb{P}^1}) - \chi(\mathcal{O}_X) = 1 - (1 - 3) = 3 . $$
We can see this number at the triple point. Three points of $\mathbb{P}^1$ lie over it. A function on $X$ has one value there, which is $2$ conditions. The linear part of a function in $x$ and $y$ has only $2$ coefficients, but the three branches together have $3$ slopes. This is $1$ more condition, and $2 + 1 = 3$. So $X$ has no other singular point.
:::

The normalization of $X$ has $p_a = 0$. So the arithmetic genus of $X$ is not the genus of a smooth curve with the same function field. It sees the singular points. This is a strength: when the coefficients of $F$ change, the smooth curve can become singular, and $p_a$ stays the same. It is constant in many families, and Chapter 8 says why.

## Negative values

Let $X$ be the disjoint union of two curves $X_1$ and $X_2$. Then $\chi(\mathcal{O}_X) = \chi(\mathcal{O}_{X_1}) + \chi(\mathcal{O}_{X_2})$, so
$$ p_a(X) = p_a(X_1) + p_a(X_2) - 1 . $$ {#eq:sfin-disjoint}
For two disjoint lines this is $-1$.

::: example ex:sfin-skew (Two skew lines)
Let $L_1 = V_+(x_0, x_1)$ and $L_2 = V_+(x_2, x_3)$ in $\mathbb{P}^3_k$, let $X = L_1 \cup L_2$, and let $\mathcal{I}$ be its ideal sheaf. The sections of $\mathcal{O}_X(m)$ are the pairs of a form in $x_2, x_3$ and a form in $x_0, x_1$, both of degree $m$. For $m \geq 1$ each pair is the restriction of the sum of the two forms. For $m = 0$ the pairs of constants form $k^2$, and only the pairs $(c, c)$ come from $S_0 = k$. By @eq:sfin-gap
$$ h^1(\mathcal{I}(m)) = \begin{cases} 1 & \text{if } m = 0 , \\ 0 & \text{if } m \neq 0 . \end{cases} $$ {#eq:sfin-skew}
The missing class is the function $f$ that is $0$ on $L_1$ and $1$ on $L_2$ (@fig:sfin-skew).
:::

::: figure fig:sfin-skew {fig=g14-sfin-skew width=0.6}
Two skew lines and the function $f$ on their union. It is no restriction of a constant, and it gives the class in $H^1(\mathcal{I})$.
:::

::: example ex:sfin-double-line (A double line with $p_a = -1$)
Now let $X$ be given in $\mathbb{P}^3_k$ by $x_0^2, x_0x_1, x_1^2$ and $x_0x_2 - x_1x_3$. Its reduced subscheme is the line $L = L_1$. Let $\mathcal{N}$ be the ideal sheaf of $L$ in $X$. Then $\mathcal{N}^2 = 0$, so $\mathcal{N}$ is an $\mathcal{O}_L$-module. It is generated by $x_0$ and $x_1$ with the one relation $x_2x_0 = x_3x_1$. This gives an exact sequence
$$ 0 \to \mathcal{O}_L(-2) \xrightarrow{(x_2, -x_3)} \mathcal{O}_L(-1)^2 \to \mathcal{N} \to 0 . $$
The map $(a, b) \mapsto ax_3 + bx_2$ from $\mathcal{O}_L(-1)^2$ to $\mathcal{O}_L$ is onto and has the same kernel. So $\mathcal{N} \cong \mathcal{O}_L$ and $\chi(\mathcal{O}_X) = \chi(\mathcal{O}_L) + \chi(\mathcal{N}) = 2$. Hence $p_a(X) = -1$, the value for two skew lines. The double line in a plane has $p_a = 0$. So $p_a$ depends on the nilpotent functions and not only on $X_{\mathrm{red}}$.
:::

::: check chk:sfin-euler

1. Find $\chi(\mathcal{I}(m))$ for the ideal sheaf of the rational quartic of Section 4.1. Compare $m = 2$ with the numbers $h^i(\mathcal{I}(2))$.
2. Let $X_1$ and $X_2$ be curves over $k$ with $H^0 = k$ and genera $p_a = g_1$ and $g_2$. Find $\chi(\mathcal{O})$ and $p_a$ of $X_1 \times_k X_2$.
3. Let $V_+(F)$ and $V_+(G)$ be plane curves of degrees $d$ and $e$. Show from @eq:sfin-plane-genus and @eq:sfin-disjoint that they meet.
:::
