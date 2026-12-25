---
title: Divisors and their classes
---

In this chapter $X$ is a compact Riemann surface, which is connected by definition, unless we say otherwise.

## Divisors and degree

::: definition def:divl-divisor (Divisor)
A **divisor on a Riemann surface** $X$ that is compact is a function $D \colon X \to \mathbb{Z}$ that is $0$ outside a finite set. We write it as a formal sum
$$ D = \sum_{p \in X} n_p \, p , \qquad n_p = D(p) . $$
Divisors are added point by point, and they form an abelian group $\operatorname{Div}(X)$. The divisor $D$ is an **effective divisor**, written $D \geq 0$, if all $n_p \geq 0$. We write $D \geq E$ if $D - E \geq 0$.
:::

::: lean def:divl-divisor
:::

So a divisor is a finite combination of points with integer coefficients, and a point $p$ is itself a divisor, with $n_p = 1$. The group $\operatorname{Div}(X)$ is the free abelian group on the set $X$. Unlike the groups of @def:fab-free-abelian its basis is infinite, but each element uses finitely many basis elements.

::: definition def:divl-degree (Degree of a divisor)
The **degree of a divisor** $D = \sum_p n_p \, p$ is $\deg D = \sum_p n_p$.
:::

::: lean def:divl-degree
:::

The degree is a homomorphism $\operatorname{Div}(X) \to \mathbb{Z}$. An effective divisor of degree $d$ is a list of $d$ points, repetitions allowed and without order.

::: definition def:divl-principal (Principal divisor)
For a nonzero meromorphic function $f$ on $X$ the divisor of $f$ is
$$ \operatorname{div} f = \sum_{p \in X} (\operatorname{ord}_p f) \, p . $$ {#eq:divl-div}
A divisor of this form is a **principal divisor**.
:::

::: lean def:divl-principal
:::

The sum is finite, since the zeros and poles of $f$ have no limit point by @prop:rsurf-identity and $X$ is compact. From $\operatorname{ord}_p(fg) = \operatorname{ord}_p f + \operatorname{ord}_p g$ we get
$$ \operatorname{div}(fg) = \operatorname{div} f + \operatorname{div} g , \qquad \operatorname{div}(1/f) = - \operatorname{div} f . $$ {#eq:divl-div-product}
So the principal divisors form a subgroup of $\operatorname{Div}(X)$.

::: theorem thm:divl-principal-degree (Principal divisors have degree 0) {lean="none: the proof uses the degree of a holomorphic map between compact surfaces, which Mathlib does not have"}
Let $f$ and $g$ be nonzero meromorphic functions on the compact Riemann surface $X$.

1. $\deg(\operatorname{div} f) = 0$.
2. $\operatorname{div} f = 0$ if and only if $f$ is constant.
3. $\operatorname{div} f = \operatorname{div} g$ if and only if $f = c g$ with a constant $c \neq 0$.
:::

::: proof
1. If $f$ is constant, then $\operatorname{div} f = 0$. Otherwise $f$ is a nonconstant holomorphic map to $\mathbb{P}^1$. The multiplicity of $f$ at a zero is the order of the zero, and at a pole it is the order of the pole. So $\deg(\operatorname{div} f)$ is the number of points over $0$ minus the number of points over $\infty$, both counted with multiplicity. These numbers are equal by @thm:brc-degree.
2. If $\operatorname{div} f = 0$, then $f$ has no pole, so it is holomorphic on $X$ and constant by @thm:rsurf-compact-constant.
3. By @eq:divl-div-product, $\operatorname{div} f = \operatorname{div} g$ means $\operatorname{div}(f/g) = 0$. Now use part 2.
:::

## Linear equivalence

::: definition def:divl-linear-equivalence (Linear equivalence)
The divisors $D$ and $E$ on $X$ are **linearly equivalent divisors**, written $D \sim E$, if $D - E$ is principal. The quotient group
$$ \operatorname{Cl}(X) = \operatorname{Div}(X) / \{ \operatorname{div} f \} $$ {#eq:divl-class-group}
of the classes is the **divisor class group** of $X$.
:::

::: lean def:divl-linear-equivalence
:::

By @thm:divl-principal-degree equivalent divisors have the same degree. So the degree is a homomorphism $\operatorname{Cl}(X) \to \mathbb{Z}$, onto since a point has degree $1$. Its kernel is the group $\operatorname{Cl}^0(X)$ of the classes of degree $0$. To know which divisors are principal is to know $\operatorname{Cl}^0(X)$. The group $\operatorname{Cl}(X)$ is also called the Picard group of $X$, for a reason that Section 5.4 gives.

::: definition def:divl-canonical (Canonical divisor)
The divisor of a nonzero meromorphic differential $\omega$ on $X$ is $\operatorname{div} \omega = \sum_p (\operatorname{ord}_p \omega) \, p$. A divisor of this form is a **canonical divisor**. We write $K$ for a canonical divisor.
:::

::: lean def:divl-canonical
:::

By @thm:hodg-functions-exist there is a nonconstant meromorphic function $f$ on $X$, and $df$ is then a nonzero meromorphic differential. So canonical divisors exist. If $\omega$ and $\eta$ are nonzero meromorphic differentials, then $\omega = \varphi \eta$ with a meromorphic function $\varphi$, and $\operatorname{div} \omega = \operatorname{div} \varphi + \operatorname{div} \eta$ (@prop:sdf-quotient). Conversely $\operatorname{div} \varphi + \operatorname{div} \eta$ is the divisor of $\varphi \eta$. So the canonical divisors form exactly one class in $\operatorname{Cl}(X)$. Its degree is $2g - 2$ by @thm:sdf-degree, where $g$ is the genus of $X$. On $\mathbb{P}^1$ the differential $dz$ gives $K = - 2 \infty$ by @eq:sdf-sphere-dz. On $\mathbb{C}/\Lambda$, $dz$ gives $K = 0$. On $y^2 = x^5 - 1$ we may take $K = 2 \infty$ by @eq:divl-dx.

## The classes on the sphere

::: proposition prop:divl-sphere-classes (Divisor classes on the sphere) {lean="none: divisors on the Riemann sphere need the sphere as a complex manifold, which Mathlib does not have"}
Two divisors on $\mathbb{P}^1$ are linearly equivalent if and only if they have the same degree. So the degree is an isomorphism $\operatorname{Cl}(\mathbb{P}^1) \to \mathbb{Z}$.
:::

::: proof
Equivalent divisors have the same degree. Conversely, let $D - E = \sum_a n_a \, [a] + n_\infty \, \infty$ have degree $0$, where $a$ runs over finitely many points of $\mathbb{C}$. The function $f = \prod_a (z - a)^{n_a}$ has the order $n_a$ at each of these $a$, and the order $- \sum_a n_a = n_\infty$ at $\infty$. So $D - E = \operatorname{div} f$.
:::

So each divisor of degree $d$ on $\mathbb{P}^1$ is equivalent to $d \, \infty$. This is special to the sphere. Suppose that two different points $p$ and $q$ of a compact surface $X$ are linearly equivalent. A function with the divisor $q - p$ has exactly one pole, of order $1$, so $X$ is biholomorphic to $\mathbb{P}^1$ by @cor:brc-simple-pole. On every other compact surface, two different points are never equivalent.

## The classes on a torus

On $X = \mathbb{C}/\Lambda$ points can be added. The sum of a divisor $D = \sum_a n_a \, [a]$ is the point $S(D) = \sum_a n_a a$ of $\mathbb{C}/\Lambda$.

::: proposition prop:divl-torus-classes (Divisor classes on a torus) {lean="none: the proof needs the sum of the zeros minus the poles of an elliptic function, which Mathlib does not have"}
A divisor $D$ on $\mathbb{C}/\Lambda$ is principal if and only if $\deg D = 0$ and $S(D) = 0$ in $\mathbb{C}/\Lambda$. The map
$$ \mathbb{C}/\Lambda \to \operatorname{Cl}^0(\mathbb{C}/\Lambda) , \qquad a \mapsto \text{class of } [a] - [0] , $$ {#eq:divl-torus-classes}
is an isomorphism of groups.
:::

::: proof
*The conditions are necessary.* Let $D = \operatorname{div} f$. If $f$ is constant, then $D = 0$. Otherwise $\deg D = 0$ by @thm:divl-principal-degree. Lift $f$ to an elliptic function, and choose the corner of the parallelogram so that no zero or pole lies on its boundary. This is possible, since the zeros and poles meet a bounded set in finitely many points. Then @thm:ell-abel says that $S(D) = 0$.

*Three points with sum $0$.* We show that
$$ [a] + [b] + [c] \sim 3 [0] \qquad \text{if } a + b + c = 0 . $$ {#eq:divl-three-points}
Suppose first that $a \neq 0$ and $b \neq 0$. The functions $f = \alpha + \beta \wp + \gamma \wp'$ with $\alpha, \beta, \gamma \in \mathbb{C}$ form a space of dimension $3$, since $1$, $\wp$ and $\wp'$ have the orders $0$, $-2$ and $-3$ at $[0]$. The conditions $f(a) = 0$ and $f(b) = 0$, or $f(a) = f'(a) = 0$ if $a = b$, are two linear equations. So there is a solution $f \neq 0$. Its only possible pole is $[0]$, of order at most $3$, so $\operatorname{div} f + 3 [0] \geq 0$. This divisor has degree $3$ and is at least $[a] + [b]$, so it is $[a] + [b] + [c']$ for one point $c'$. By the first step $a + b + c' = 0$, so $c' = c$.

If one of the three points is $0$, name the points so that $a = 0$ and $c = - b$. For $b = 0$ there is nothing to show. For $b \neq 0$, @eq:divl-wp gives $[b] + [- b] \sim 2 [0]$, and we add $[0]$ on both sides.

*The map is a homomorphism.* Let $a, b \in \mathbb{C}/\Lambda$ and $c = - a - b$. Then @eq:divl-three-points for $a, b, c$ and for $c, -c, 0$ gives
$$ [a] + [b] \sim 3 [0] - [c] \sim [a + b] + [0] . $$
So $([a] - [0]) + ([b] - [0]) \sim [a + b] - [0]$.

*The conditions are sufficient.* Let $D = \sum_a n_a \, [a]$ have degree $0$. Then $D = \sum_a n_a ([a] - [0])$, and by the last step $D \sim [S(D)] - [0]$. If $S(D) = 0$, then $D \sim 0$, so $D$ is principal. The same formula shows that the map @eq:divl-torus-classes is onto. It is injective, since $[a] - [0]$ is principal only if $a = S([a] - [0]) = 0$.
:::

So on a torus the only obstruction beyond the degree is a point of the torus itself. @fig:divl-lattice-sum shows three points with sum $0$, the zeros of a function $\alpha + \beta \wp + \gamma \wp'$. For $g \geq 2$ the group $\operatorname{Cl}^0(X)$ is larger than $X$. Chapter 7 shows that it is a torus of complex dimension $g$.

::: figure fig:divl-lattice-sum {fig=g6-divl-lattice-sum width=0.62}
A parallelogram of $\Lambda$ with $0$ at its centre, and three points $a$, $b$, $c$ with $a + b + c = 0$. The arrows add $a$ and $b$, and $c$ is the opposite point of $a + b$. The divisor $[a] + [b] + [c] - 3 [0]$ is principal.
:::

::: check chk:divl-divisors
1. Let $D = 2 [1] - 3 [0] + \infty$ on $\mathbb{P}^1$. Find $\deg D$ and a function $f$ with $\operatorname{div} f = D$.
2. On $\mathbb{C}/\Lambda$, for which $a$ is $4 [a] - 4 [0]$ principal? How many such points $a$ are there?
3. On $y^2 = x^5 - 1$, show that $2 Q_0 \sim 2 \infty$ but $Q_0 \not\sim \infty$.
:::
