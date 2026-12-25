---
title: The Jacobson radical
---

## Maximal left ideals

Start with $R = \mathbb{Z}/72$. Its ideals are the $d\mathbb{Z}/72$ with $d \mid 72$, and an ideal is maximal when the quotient $\mathbb{Z}/d$ is a field. Since $72 = 2^3 \cdot 3^2$, there are two maximal ideals, $(2)$ and $(3)$. Their intersection is $(6)$, the $12$ multiples of $6$ (@fig:jrad-maximal). Each of these elements is nilpotent: $6^3 = 216 = 3 \cdot 72$. The definition below takes this intersection in any ring.

::: figure fig:jrad-maximal {fig=a6-jrad-maximal width=0.9}
The $72$ elements of $\mathbb{Z}/72$ in six rows of $12$, so that $n = 12q + c$ lies in column $c$. The maximal ideal $(2)$ is the six even columns, and $(3)$ is the columns $0$, $3$, $6$ and $9$. Their intersection, the radical $(6)$, is the columns $0$ and $6$, in the accent colour: $12$ elements.
:::

::: definition def:jrad-jacobson-radical (Jacobson radical)
The **Jacobson radical** $J(R)$ of a ring $R$ is the intersection of all maximal left ideals of $R$.
:::

::: lean def:jrad-jacobson-radical
:::

If $R \neq 0$, then $R$ is a cyclic module with a simple quotient $R/\mathfrak{m}$ (@cor:ssm-simple-quotient), so $R$ has a maximal left ideal $\mathfrak{m}$, and $J(R) \neq R$. The definition uses left ideals. We show below that maximal right ideals give the same set, and that $J(R)$ is a two-sided ideal.

## Descriptions of the radical

For a left module $S$, the annihilator $\operatorname{Ann}(S) = \{ r \in R : rS = 0 \}$ is a two-sided ideal: if $rS = 0$, then $(ar)S = 0$ and $(ra)S \subseteq rS = 0$.

::: theorem thm:jrad-characterizations (Characterizations of the radical) {lean="none: this library has only the equivalence of conditions 1 and 3"}
For $x$ in a ring $R$ the following are equivalent.

1. $x \in J(R)$.
2. $xS = 0$ for each simple left $R$-module $S$.
3. $1 - rx$ has a left inverse for each $r \in R$.
4. $1 - rx$ is a unit for each $r \in R$.
5. $1 - xr$ is a unit for each $r \in R$.

So $J(R) = \bigcap_S \operatorname{Ann}(S)$ is a two-sided ideal, and it is also the intersection of the maximal right ideals of $R$.
:::

::: proof
1 ⇔ 2. By @prop:ssm-simple-cyclic, each simple module is $S \cong R/\mathfrak{m}$ with $\mathfrak{m}$ a maximal left ideal, and $\operatorname{Ann}(s)$ is a maximal left ideal for each $s \neq 0$ in $S$. So $\operatorname{Ann}(S) = \bigcap_{s \neq 0} \operatorname{Ann}(s)$ contains $J(R)$. Conversely, $\mathfrak{m} = \operatorname{Ann}(1 + \mathfrak{m})$ in $R/\mathfrak{m}$, so $\bigcap_S \operatorname{Ann}(S) \subseteq \bigcap_{\mathfrak{m}} \mathfrak{m} = J(R)$.

1 ⇒ 3. Suppose $1 - rx$ has no left inverse. Then $R(1 - rx) \neq R$, and the cyclic module $R/R(1 - rx)$ has a simple quotient $R/\mathfrak{m}$, with $\mathfrak{m} \supseteq R(1 - rx)$ maximal. Since $x \in \mathfrak{m}$, also $rx \in \mathfrak{m}$, and $1 = (1 - rx) + rx \in \mathfrak{m}$. This is false.

3 ⇒ 1. Suppose $x \notin \mathfrak{m}$ for a maximal left ideal $\mathfrak{m}$. Then $\mathfrak{m} + Rx = R$, so $1 = m + rx$ with $m \in \mathfrak{m}$. Now $1 - rx = m$ lies in $\mathfrak{m}$. If $y m = 1$, then $1 \in \mathfrak{m}$. So $1 - rx$ has no left inverse.

3 ⇒ 4. Let $u = 1 - rx$ and $yu = 1$. Then $y = 1 + yrx = 1 - (-yr)x$. By 3 for the element $-yr$, $y$ has a left inverse $z$. Then $z = z(yu) = (zy)u = u$, so $uy = zy = 1$. So $u$ is a unit with inverse $y$. Condition 4 implies 3 at once.

4 ⇔ 5. If $1 - rx$ has the inverse $v$, then $1 - xr$ has the inverse $1 + xvr$:
$$ (1 - xr)(1 + xvr) = 1 - xr + x(1 - rx)vr = 1, \qquad (1 + xvr)(1 - xr) = 1 - xr + xv(1 - rx)r = 1 . $$
The same formula with the letters $x$ and $r$ exchanged gives the converse.

Condition 2 gives $J(R) = \bigcap_S \operatorname{Ann}(S)$, an intersection of two-sided ideals. Condition 5 does not mention left ideals. Apply 1 ⇔ 4 to the opposite ring $R^{\mathrm{op}}$ (@def:lmod-opposite-ring), whose left ideals are the right ideals of $R$. It says that $x$ lies in each maximal right ideal exactly when 5 holds.
:::

In $\mathbb{Z}/72$ the simple modules are $\mathbb{Z}/2$ and $\mathbb{Z}/3$, and $x$ kills both exactly when $6 \mid x$. Condition 4 gives a test that needs no list of maximal ideals. In $\mathbb{Z}$, the element $x = 2$ fails it, since $1 - 2 \cdot 2 = -3$ is not a unit.

## Units and nilpotent elements

::: proposition prop:jrad-unit-criterion (Units modulo the radical) {lean="none: this library has not stated the test in the quotient by the radical yet"}
Let $R$ be a ring.

1. If $x \in R$ is nilpotent, then $1 - x$ is a unit.
2. An element $u \in R$ is a unit exactly when its image $\bar u$ in $R/J(R)$ is a unit.
:::

::: proof
1. If $x^m = 0$, then $(1 - x)(1 + x + \dots + x^{m-1}) = 1 - x^m = 1$, and the same holds with the factors in the other order.

2. A ring map sends units to units. Conversely, let $\bar u \bar v = \bar v \bar u = 1$. Then $uv = 1 - j$ and $vu = 1 - j'$ with $j, j' \in J(R)$. By @thm:jrad-characterizations, $uv$ and $vu$ are units. So $u$ has a right inverse $v(uv)^{-1}$ and a left inverse $(vu)^{-1}v$, and $u$ is a unit.
:::

In $\mathbb{Z}/72$ the inverse of $1 + 6$ is $1 - 6 + 36 = 31$, since $6^3 = 0$. Check: $7 \cdot 31 = 217 = 3 \cdot 72 + 1$.

::: proposition prop:jrad-quotient (The radical of a quotient)
Let $f : R \to R'$ be an onto ring homomorphism. Then $f(J(R)) \subseteq J(R')$. If $I$ is a two-sided ideal with $I \subseteq J(R)$, then $J(R/I) = J(R)/I$. In particular $J(R/J(R)) = 0$.
:::

::: proof
If $\mathfrak{m}'$ is a maximal left ideal of $R'$, then $R/f^{-1}(\mathfrak{m}') \cong R'/\mathfrak{m}'$ is simple, so $f^{-1}(\mathfrak{m}')$ is a maximal left ideal. It contains $J(R)$, so $f(J(R)) \subseteq \mathfrak{m}'$. For the second statement, the maximal left ideals of $R/I$ are the $\mathfrak{m}/I$ with $\mathfrak{m}$ maximal in $R$ (@thm:modh-isomorphism-theorems). Each $\mathfrak{m}$ contains $I$, so the intersection of the $\mathfrak{m}/I$ is $J(R)/I$.
:::

::: lean prop:jrad-quotient
:::

::: check chk:jrad-radical
1. Find $J(\mathbb{Z}/12)$ from the maximal ideals of $\mathbb{Z}/12$.
2. Find the inverse of $1 + 12$ in $\mathbb{Z}/72$ with the geometric series.
3. Use condition 4 of @thm:jrad-characterizations to show that $3 \notin J(\mathbb{Z})$.
:::
