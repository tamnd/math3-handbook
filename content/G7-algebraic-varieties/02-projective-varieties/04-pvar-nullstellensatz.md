---
title: The projective Nullstellensatz
---

## When is the zero set empty?

In affine space over the algebraically closed field $k$, a system of equations has no solution only when the ideal contains $1$. In $\mathbb{P}^1$ the forms $x^2$ and $y^2$ have no common zero, and $(x^2, y^2)$ does not contain $1$. Their only common zero in affine space is the origin, which is no point of $\mathbb{P}^1$. The next theorem says that this is the only new way to have no solution.

::: theorem thm:pvar-nullstellensatz (Projective Nullstellensatz) {lean="none: Mathlib has the affine Nullstellensatz, but not the projective form with the irrelevant ideal and homogeneous ideals"}
Let $J$ be a homogeneous ideal of $S = k[x_0, \dots, x_n]$, with $k$ algebraically closed.

1. $V(J) = \emptyset$ if and only if $S_d \subseteq J$ for some $d \ge 0$. Then $S_e \subseteq J$ for all $e \ge d$.
2. If $V(J) \ne \emptyset$, then $I(V(J)) = \operatorname{rad}(J)$.
:::

::: proof
If $J = S$, then $V(J) = \emptyset$ and $S_0 \subseteq J$, so let $J \ne S$. By @prop:pvar-cone, $V_{\mathrm{aff}}(J) = C(V(J))$. The strong Nullstellensatz (A7, @thm:nlst-strong) says that the ideal of $V_{\mathrm{aff}}(J)$ in $S$ is $\operatorname{rad}(J)$.

1. $V(J)$ is empty exactly when $V_{\mathrm{aff}}(J) = \{0\}$. The ideal of the point $0$ is $(x_0, \dots, x_n)$. So if $V(J) = \emptyset$, then $\operatorname{rad}(J) = (x_0, \dots, x_n)$, and there is an $m \ge 1$ with $x_i^m \in J$ for every $i$. Let $d = (n + 1)(m - 1) + 1$. In a monomial of degree $d$ some variable has an exponent of at least $m$, since otherwise the degree is at most $(n + 1)(m - 1)$. So every monomial of degree $d$ is in $J$, and $S_d \subseteq J$. Conversely let $S_d \subseteq J$. Then $x_i^d \in J$ for every $i$. At a common zero all coordinates are $0$, and this is no point of $\mathbb{P}^n$. If $S_d \subseteq J$, then $J$ contains all monomials of degree $d + 1$, because each is a variable times a monomial of degree $d$.
2. Let $V(J) \ne \emptyset$. By @prop:pvar-cone, $I(V(J))$ is the ideal of the affine variety $C(V(J)) = V_{\mathrm{aff}}(J)$, which is $\operatorname{rad}(J)$.
:::

The theorem is the **projective Nullstellensatz**. The ideal $\mathfrak{m} = (x_0, \dots, x_n)$ has the zero set $\emptyset$, and no projective variety $X$ has $I(X) = \mathfrak{m}$, since $I(\emptyset) = S$. For this reason some books call $\mathfrak{m}$ the *irrelevant ideal*.

::: corollary cor:pvar-dictionary (Projective varieties and ideals) {lean="none: Mathlib has the affine Nullstellensatz, but not the projective form with the irrelevant ideal, so the bijection with homogeneous radical ideals is not there"}
The maps $X \mapsto I(X)$ and $J \mapsto V(J)$ are inverse bijections between the projective varieties in $\mathbb{P}^n$ and the homogeneous radical ideals of $S$ different from $\mathfrak{m}$. They reverse inclusions, and the irreducible varieties match the prime ideals among these.
:::

::: proof
We know $V(I(X)) = X$. The ideal $I(X)$ is homogeneous (@exr:pvar-ideal-homogeneous) and radical, since $f^m(a) = 0$ gives $f(a) = 0$. If $I(X) = \mathfrak{m}$, then $X = V(\mathfrak{m}) = \emptyset$ and $I(X) = S$, which is a contradiction. Now let $J \ne \mathfrak{m}$ be homogeneous and radical. If $V(J) \ne \emptyset$, then $I(V(J)) = J$ by part 2 of the theorem. If $V(J) = \emptyset$, then $J$ contains a power of each variable, so $\mathfrak{m} \subseteq \operatorname{rad}(J) = J$. As $J \ne \mathfrak{m}$, we get $J = S = I(\emptyset)$. The statement on primes is part of @exr:pvar-irreducible-cone.
:::

The field must be algebraically closed. Over $\mathbb{R}$ the form $x^2 + y^2 + z^2$ has no zero in $\mathbb{P}^2(\mathbb{R})$, and its multiples do not contain all forms of any degree. Over $\mathbb{C}$ it has many zeros, for example $[1 : i : 0]$.

## A line and a hypersurface

Here is the fundamental theorem of algebra in projective form. With the points at infinity it has no exceptions.

::: proposition prop:pvar-line-hypersurface (Lines meet hypersurfaces) {lean="none: Mathlib has no factorization of a binary form over an algebraically closed field into linear forms, nor the zeros of a form on a line of P^n"}
1. A nonzero form $F(s, t)$ of degree $d \ge 1$ in two variables over $k$ is a product of $d$ linear forms. So $F$ has at least one and at most $d$ zeros in $\mathbb{P}^1$, and exactly $d$ when we count each linear factor.
2. Let $F$ be a form of degree $d \ge 1$ on $\mathbb{P}^n$, and let $L$ be a line in $\mathbb{P}^n$. Then $L \subseteq V(F)$, or $L$ meets $V(F)$ in at least one and at most $d$ points.
:::

::: proof
1. Let $t^e$ be the highest power of $t$ that divides $F$. Then $F = t^eG$, where $G$ has degree $m = d - e$ and the coefficient of $s^m$ in $G$ is some $c \ne 0$. The polynomial $G(s, 1)$ has degree $m$, and it splits as $c(s - \beta_1) \cdots (s - \beta_m)$, because $k$ is algebraically closed. By @eq:pvar-scaling, $G(s, t) = t^mG(s/t, 1) = c(s - \beta_1t) \cdots (s - \beta_mt)$. A linear form $\alpha s - \beta t \ne 0$ has one zero in $\mathbb{P}^1$, the point $[\beta : \alpha]$.
2. Let $L$ be the line through $[a]$ and $[b]$, with the points $[sa + tb]$. The polynomial $F(sa + tb)$ is $0$ or a form of degree $d$ in $s$ and $t$. In the first case $L \subseteq V(F)$. In the second case apply part 1.
:::

A line and a conic that does not contain it meet in two points, or in one point that counts twice. In the real affine plane they can also miss each other, for two reasons. The points can have coordinates outside $\mathbb{R}$, or they can lie at infinity. The line $x = 1$ meets the parabola $y = x^2$ in one affine point $(1, 1)$. Put $x = z$ into $x^2 = yz$ and get $z(z - y) = 0$: the second point is $[0 : 1 : 0]$.

The proof of the second part also gives a rule that we use often: a form of degree $d$ with more than $d$ zeros on a line vanishes on the whole line. For this rule the field need not be algebraically closed, since a nonzero form in two variables of degree $d$ has at most $d$ zeros over every field. To see this, go to an algebraically closed field that contains it. Different points stay different there.

::: check chk:pvar-nullstellensatz
1. Find the smallest $d$ such that $(x^3, y^2)$ contains all forms of degree $d$ in $k[x, y]$.
2. What is the ideal of the projective variety $V(x^2y, \, xy^2)$ in $\mathbb{P}^1$?
3. The line $y = 0$ and the curve $y^2z = x^3 - xz^2$ of @fig:pvar-cone: in which points do they meet?
:::
