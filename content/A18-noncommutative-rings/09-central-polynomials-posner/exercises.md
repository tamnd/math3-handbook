---
title: Exercises
---

In these exercises $k$ is a field, $C$ is a commutative ring, and an algebra is a $k$-algebra with $1$.

::: exercise exr:cpol-square-values {level=1}
1. Let $\gamma \in C$. Find $x, y \in M_2(C)$ with $[x, y]^2 = \gamma I$.
2. Show that $[x_1, x_2]^2$ is an identity of the ring $T_2(C)$ of upper triangular $2 \times 2$ matrices over $C$, and of $M_1(C) = C$.
:::

::: exercise exr:cpol-center-matrices {level=1}
Let $n \geq 1$ and $z \in M_n(C)$. Show that $z E_{ij} = E_{ij} z$ for all $i, j$ exactly when $z = \gamma I$ for some $\gamma \in C$. Conclude that the center of $M_n(C)$ is $C I$.
:::

::: exercise exr:cpol-three-values {level=1}
Let $n = 3$, let $C$ be a commutative ring, and let $x = \operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$ with $\lambda_i \in C$. Use @eq:cpol-diagonal-formula to compute $G_3(x; y_1, y_2, y_3)$ for the three lists below.

1. $(E_{12}, E_{23}, E_{31})$.
2. $(E_{13}, E_{32}, E_{21})$.
3. $(E_{12}, E_{21}, E_{33})$.
:::

::: exercise exr:cpol-char-two {level=1}
1. Show that $G_2(x; y, y) = -2 [x, y]^2$.
2. Let $k$ have characteristic $2$. Show that $G_2(x; y, y)$ is an identity of $M_2(k)$, while $[x, y]^2$ is a central polynomial of $M_2(k)$.
:::

::: exercise exr:cpol-commutative-degree {level=1}
Let $R$ be a commutative algebra that is a prime ring. Show that $R$ is a domain, that $R$ satisfies $s_2$, and that the PI-degree of $R$ is $1$.
:::

::: exercise exr:cpol-b-generators {level=1}
Let $B$ be the algebra of @ex:cpol-posner-b, and put $u = s E_{12}$ and $v = E_{21}$. Show that $(uv)^i = s^i E_{11}$ and $(vu)^i = s^i E_{22}$ for $i \geq 1$, and that $(uv)^i u = s^{i+1} E_{12}$ and $v (uv)^i = s^i E_{21}$ for $i \geq 0$. Conclude that $B$ is generated as an algebra by $u$ and $v$.
:::

::: exercise exr:cpol-domain-division {level=1}
Let $R$ be a prime algebra that satisfies a polynomial identity, and let $Q$ be as in @thm:cpol-posner. Show that $R$ is a domain exactly when $Q$ is a division ring.
:::

::: exercise exr:cpol-radical-examples {level=2}
Use @thm:cpol-amitsur to find $J(R[t])$ in the two cases below.

1. $R = T_2(k)$, the upper triangular $2 \times 2$ matrices over $k$.
2. $R = M_2(k[\varepsilon])$, with $\varepsilon^2 = 0$.
:::

::: exercise exr:cpol-power-series {level=2}
Let $R = k[[x]]$ be the ring of formal power series over $k$.

1. Show that a power series $a = \sum_i a_i x^i$ with $a_0 \neq 0$ is a unit of $R$.
2. Show that $J(R) = xR$.
3. Show that $J(R[t]) = 0$.
:::

::: exercise exr:cpol-semiprime-field {level=2}
Let $R$ be a semiprime algebra that satisfies a polynomial identity of degree $d$. Let the center $Z$ of $R$ be a field.

1. Show that $R$ is a simple ring.
2. Show that $\dim_Z R = n^2$ for an integer $n$ with $2n \leq d$.
:::

::: exercise exr:cpol-quaternion {level=2}
Let $1 + 1 \neq 0$ in $k$.

1. Let $a, b \in k$ be nonzero. Show that the quaternion algebra $(a, b)_k$ of A6, @def:csa-quaternion-algebra, is prime of PI-degree $2$, and that its ring $Q$ of @thm:cpol-posner is isomorphic to $(a, b)_k$.
2. Let $R = k_{-1}[x, y]$ be the quantum plane with $yx = -xy$, and let $F$ be the center of its ring $Q$. Show that $Q \cong (x^2, y^2)_F$.
:::

::: exercise exr:cpol-minimal-left {level=2}
Let $R$ be a prime algebra that satisfies a polynomial identity, and suppose that $R$ has a minimal left ideal $L$. Show that $R$ is a simple ring, that its center $F$ is a field, and that $\dim_F R$ is the square of an integer.
:::

::: exercise exr:cpol-b-not-matrix {level=2}
Let $B$ be the algebra of @ex:cpol-posner-b.

1. For $w = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \in B$ put $\rho(w) = a(0) + c(0) \varepsilon \in k[\varepsilon]$, with $\varepsilon^2 = 0$. Show that $\rho$ is a homomorphism of $k$-algebras from $B$ onto $k[\varepsilon]$.
2. Let $C$ be a commutative ring. Show that every ring homomorphism from $M_2(C)$ to a commutative ring sends $1$ to $0$.
3. Conclude that $B$ is not isomorphic to $M_2(C)$ for any commutative ring $C$.
:::

::: exercise exr:cpol-degree-four {level=2}
Put $H(x_1, x_2; y_1, y_2) = G_2(x_1 + x_2; y_1, y_2) - G_2(x_1; y_1, y_2) - G_2(x_2; y_1, y_2)$.

1. Show that $H = -\bigl( [x_1, y_1][x_2, y_2] + [x_2, y_1][x_1, y_2] + [x_1, y_2][x_2, y_1] + [x_2, y_2][x_1, y_1] \bigr)$, so that $H$ is multilinear of degree $4$.
2. Show that $H(E_{11}, E_{21}; E_{12}, E_{11}) = -I$. Conclude that $H$ is a central polynomial of $M_2(C)$ for every commutative $k$-algebra $C \neq 0$, for every field $k$.
3. Show that no multilinear polynomial of degree $1$ or $2$ in $k\langle X \rangle$ is a central polynomial of $M_2(k)$.
:::

::: exercise exr:cpol-compute {level=2 compute=true}
Use `NonzeroUnitCount` and `SeparableCompanion` of `examples/A18/central`, or your own program. Let $c \in M_n(\mathbb{F}_p)$ be the companion matrix of part 3 of @prop:cpol-generic.

1. For $n = 2$ with $p = 2, 3$, and for $n = 3$ with $p = 2, 3, 5$, count the lists of $n$ matrix units $y_1, \dots, y_n \in M_n(\mathbb{F}_p)$ with $G_n(c; y_1, \dots, y_n) \neq 0$.
2. Let $x = \operatorname{diag}(2, 3, 5, 7)$ over $\mathbb{Z}$, or its upper left corner of size $n \leq 3$. Check @lem:cpol-cycle-value and @eq:cpol-diagonal-formula on all lists of $n$ matrix units.
3. Explain why the counts of part 1 are not $0$.
:::

::: exercise exr:cpol-lean {level=2 lean=true}
In Lean 4 with Mathlib, fill in the proof. It is @eq:cpol-square.

```lean
example {R : Type*} [CommRing R] (x y : Matrix (Fin 2) (Fin 2) R) :
    (x * y - y * x) ^ 2 = -(x * y - y * x).det • (1 : Matrix (Fin 2) (Fin 2) R) := by
  sorry
```
:::

::: exercise exr:cpol-essential {level=3}
Let $R$ be a prime algebra that satisfies a polynomial identity, with center $Z$. Let $L$ be a left ideal of $R$.

1. Show that $L$ is an essential left ideal (@def:gold-essential) exactly when $L \cap Z \neq 0$.
2. Let $R = M_2(k)$. Show that $R E_{11}$ is not essential, and find a nonzero left ideal $L'$ with $R E_{11} \cap L' = 0$.
:::

::: exercise exr:cpol-prime-central {level=3}
Let $R$ be a prime algebra that satisfies a polynomial identity, with PI-degree $n$ and center $Z$.

1. Show that $G_n$ is a central polynomial of $R$, and that all its values on $R$ lie in $Z$.
2. Let $I \neq 0$ be an ideal of $R$. Show that $G_n(a_0; a_1, \dots, a_n) \neq 0$ for some $a_0, \dots, a_n \in I$.
3. Show that $G_m$ is an identity of $R$ for every $m > n$. So $n$ is the largest $m$ for which $G_m$ is not an identity of $R$.
:::

::: exercise exr:cpol-goldie-rank {level=3}
Let $R$ be a prime algebra that satisfies a polynomial identity, with PI-degree $n$, and let $Q$ be as in @thm:cpol-posner.

1. Let $r = \operatorname{u.dim} R$. Show that $Q \cong M_r(D)$ for a division ring $D$ with $\dim D = d^2$ over the center of $D$, and that $n = rd$.
2. Find $r$ and $d$ for $M_2(k[s])$, for the algebra $B$ of @ex:cpol-posner-b, and for the quantum plane of @ex:cpol-posner-quantum.
:::

## Talk about it

- The Formanek polynomial has integer coefficients. Why is a polynomial with rational coefficients not enough, even after we multiply it by a common denominator?
- The proof of @thm:cpol-rowen works with the primitive quotients of $R[t]$ and not with those of $R$. What goes wrong for the ring $k[[x]]$ if we use the primitive quotients of $R$?
- @thm:cpol-posner inverts only central elements, while Goldie's theorem inverts all regular elements. Why do both give the same ring for a prime PI-algebra?
- *Teach it.* Explain to a friend with @fig:cpol-shifts why one $g_p$ does not give a scalar matrix, and why the $n$ rotations do.
- Project: extend `examples/A18/central` to find, by linear algebra over $\mathbb{Q}$, all multilinear central polynomials of degree $4$ of $M_2(\mathbb{Q})$. Compare them with the polynomial $H$ of @exr:cpol-degree-four.
