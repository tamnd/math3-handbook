---
title: Weil divisors
---

## Orders and divisors

In this section $X$ is a Noetherian integral normal scheme with the function field $K = K(X)$.

::: definition def:lbd-weil (Prime divisor, Weil divisor)
A **prime divisor on a scheme** $X$ is a closed integral subscheme $Y$ of codimension $1$. A **Weil divisor** on $X$ is an element $D = \sum_Y n_Y Y$ of the free abelian group $\operatorname{Div}(X)$ on the prime divisors: $n_Y \in \mathbb{Z}$, and only finitely many $n_Y$ are not $0$. The divisor $D$ is *effective*, $D \geq 0$, if all $n_Y \geq 0$.
:::

::: lean def:lbd-weil
:::

A closed integral subscheme is determined by its generic point. So prime divisors correspond to the points $y$ with $\dim\mathcal{O}_{X, y} = 1$. Such a local ring is Noetherian and integrally closed. So it is a discrete valuation ring (@thm:dede-dvr), with a valuation $v_Y : K^\times \to \mathbb{Z}$. We call $v_Y(f)$ the *order* of $f$ along $Y$. If it is positive, then $f$ has a zero along $Y$, and if it is negative, a pole.

::: lemma lem:lbd-finite (Finitely many zeros and poles) {lean="none: the proof is long and is left to a later pass"}
For $f \in K^\times$ only finitely many prime divisors $Y$ have $v_Y(f) \neq 0$.
:::

::: proof
The scheme $X$ is a finite union of affine open sets $U = \operatorname{Spec} A$. The prime divisors that meet $U$ correspond to the primes of height $1$ of $A$. Let $f = a/b$ with nonzero $a, b \in A$. If $v_{\mathfrak{p}}(f) \neq 0$, then $a \in \mathfrak{p}$ or $b \in \mathfrak{p}$. A prime of height $1$ that contains $a \neq 0$ is minimal over $(a)$, and in a Noetherian ring there are finitely many of these (@cor:prsp-minimal-components, @thm:prsp-components).
:::

So the *divisor of the function* $f$ is defined:
$$ \operatorname{div} f = \sum_Y v_Y(f)\,Y . $$ {#eq:lbd-div}
Since $v_Y(fg) = v_Y(f) + v_Y(g)$, the divisors of functions form a subgroup. They are called *principal*.

::: definition def:lbd-class-group (Class group) {lean="none: the definition is left to a later pass, with the results that use it"}
The **Weil divisor class group** of $X$ is the quotient $\operatorname{Cl}(X)$ of $\operatorname{Div}(X)$ by the principal divisors. Two divisors are *linearly equivalent*, $D \sim E$, if $D - E$ is principal.
:::

For $X = \operatorname{Spec} A$ with a Dedekind domain $A$ the prime divisors are the nonzero primes. By @thm:dede-factorization $\operatorname{Div}(X)$ is the group of fractional ideals, and $\operatorname{Cl}(X) = \operatorname{Cl}(A)$. For instance $\operatorname{div}(12) = 2(2) + (3)$ on $\operatorname{Spec}\mathbb{Z}$.

::: example ex:lbd-plane-function (A function on the plane)
Let $k$ be a field and $f = (x^2 - y^2)/z^2$ on $\mathbb{P}^2_k$. The only prime divisor that does not meet $D_+(z)$ is $V_+(z)$. On $D_+(z)$ the function is $(x/z - y/z)(x/z + y/z)$. If the characteristic is not $2$, the factors are not proportional, and
$$ \operatorname{div} f = V_+(x - y) + V_+(x + y) - 2V_+(z) . $$ {#eq:lbd-plane-function}
The coefficient at $V_+(z)$ is computed on $D_+(x)$: there $f = (1 - (y/x)^2)/(z/x)^2$, and the numerator is not divisible by $z/x$. In characteristic $2$ the two lines are equal, and $\operatorname{div} f = 2V_+(x - y) - 2V_+(z)$. The cubic over a cubic in @fig:lbd-divisor works in the same way.
:::

::: figure fig:lbd-divisor {fig=g13-lbd-divisor width=0.9}
The function $f = z(xy - z^2)/(x + y)^3$ on the plane, drawn in the coordinates $x/z$ and $y/z$. The hyperbola $xy = z^2$ is a zero of order $1$. The line $x + y = 0$ is a pole of order $3$. The line $z = 0$ at infinity is not in the picture, and there $f$ has a zero of order $1$. The signs show where $f$ is positive and where it is negative.
:::

::: proposition prop:lbd-factorial-ring (Class group zero) {lean="none: the statement uses the class group of a scheme, which this library has not stated yet"}
Let $A$ be a Noetherian integrally closed domain. Then $\operatorname{Cl}(\operatorname{Spec} A) = 0$ if and only if $A$ is a unique factorization domain. In this case the prime divisors are the $V(f)$ for the prime elements $f$, and $\operatorname{div} f = V(f)$.
:::

::: proof
By @prop:kpit-ufd the ring $A$ is a unique factorization domain exactly when each prime of height $1$ is principal. If $\mathfrak{p} = (f)$ has height $1$, then $v_{\mathfrak{p}}(f) = 1$. For another prime $\mathfrak{q}$ of height $1$ we have $f \notin \mathfrak{q}$, so $v_{\mathfrak{q}}(f) = 0$. Hence $\operatorname{div} f = V(\mathfrak{p})$. Conversely, let $V(\mathfrak{p}) = \operatorname{div} f$. By @thm:lbd-intersection $f \in A$, and so $f \in \mathfrak{p}A_{\mathfrak{p}} \cap A = \mathfrak{p}$. For $g \in \mathfrak{p}$, $g \neq 0$, all orders of $g/f$ are at least $0$. So $g/f \in A$ by the same theorem, and $\mathfrak{p} = (f)$.
:::

So $\operatorname{Cl}(\mathbb{A}^n_k) = 0$ for each field $k$, and $\operatorname{Cl}(\mathbb{A}^n_{\mathbb{Z}}) = 0$, since polynomial rings over $k$ and over $\mathbb{Z}$ have unique factorization.

## Removing a closed subset

::: proposition prop:lbd-open (Class group of an open subset) {lean="none: the statement uses the class group of a scheme, which this library has not stated yet"}
Let $Z$ be a closed subset of $X$ with $Z \neq X$, and $U = X \setminus Z$. Let $Z_1, \dots, Z_r$ be the irreducible components of $Z$ that have codimension $1$ in $X$. Then the sequence
$$ \mathbb{Z}^r \xrightarrow{\ (n_i) \mapsto \sum n_i[Z_i]\ } \operatorname{Cl}(X) \xrightarrow{\ Y \mapsto Y \cap U\ } \operatorname{Cl}(U) \to 0 $$ {#eq:lbd-open}
is exact. Here $Y \cap U$ counts as $0$ if it is empty. In particular $\operatorname{Cl}(X) \cong \operatorname{Cl}(U)$ if each component of $Z$ has codimension at least $2$.
:::

::: proof
The points of codimension one of $U$ are those of $X$ that lie in $U$, with the same local rings. So $Y \mapsto Y \cap U$ is a bijection from the prime divisors of $X$ that meet $U$ to the prime divisors of $U$, and it keeps the orders. Hence $\operatorname{div}_X f$ restricts to $\operatorname{div}_U f$. The second map is defined and onto. The composite of the two maps is $0$.

Let $D \in \operatorname{Div}(X)$ restrict to $\operatorname{div}_U f$. Then only prime divisors $Y \subseteq Z$ occur in $D - \operatorname{div}_X f$. Such a $Y$ lies in an irreducible component $Z'$ of $Z$, and $Z' \neq X$. As the codimension of $Y$ is $1$, we get $Y = Z'$. So $Y$ is one of the $Z_i$.
:::

::: theorem thm:lbd-class-pn (Class group of projective space) {lean="none: the statement uses the class group of a scheme, which this library has not stated yet"}
Let $k$ be a field and $n \geq 1$. The prime divisors of $\mathbb{P}^n_k$ are the $V_+(F)$ for the irreducible forms $F$, and $F$ is unique up to a factor in $k^\times$. The rule $V_+(F) \mapsto \deg F$ gives an isomorphism
$$ \deg : \operatorname{Cl}(\mathbb{P}^n_k) \to \mathbb{Z} . $$ {#eq:lbd-class-pn}
:::

::: proof
Let $S = k[x_0, \dots, x_n]$. Let $F$ be an irreducible form of degree $d$. Then $(F)$ is a homogeneous prime of $S$. It is a point $y$ of $\operatorname{Proj} S = \mathbb{P}^n_k$, since $n \ge 1$ (@prop:prj-projective-space), and its closure is $V_+(F)$. If $x_i \notin (F)$, then the prime of $y$ in $A_i = S_{(x_i)}$ consists of the elements $FG/x_i^{d + e}$ with $G \in S_e$. So it is generated by $F/x_i^d$. It has height $1$ by @thm:kpit-principal. Hence $V_+(F)$ is a prime divisor, and $F/x_i^d$ has the order $1$ along it. Along the other prime divisors that meet $U_i$ its order is $0$.

Let $H = V_+(x_0)$. By the last two sentences, for $F \ne cx_0$,
$$ \operatorname{div}(F/x_0^d) = V_+(F) - dH . $$ {#eq:lbd-form-divisor}
For the coefficient at $H$ take some $i \neq 0$. On $U_i$ the function is $(F/x_i^d)/(x_0/x_i)^d$, and $F/x_i^d$ has the order $0$ along $H$.

Conversely, let $Y \neq H$ be a prime divisor. It meets $U_0$, since a prime divisor inside $H$ is equal to $H$. Then $Y \cap U_0 = V(g)$ with a prime element $g$ of $A_0$ by @prop:lbd-factorial-ring. For the least $d$ with $F = x_0^dg \in S$ the form $F$ is not divisible by $x_0$. It is irreducible, since a factorization of $F$ gives one of $g$. The set $V_+(F)$ is irreducible, and it agrees with $Y$ on $U_0$. So $V_+(F) = Y$.

By @eq:lbd-form-divisor each class is a multiple of $[H]$. Suppose that $mH = \operatorname{div} f$. On $U_0 = \mathbb{A}^n_k$ this divisor is $0$. So $f$ is a unit of $A_0$ by @cor:lbd-codim-one, that is, a constant, and $m = 0$. So $m \mapsto m[H]$ is an isomorphism $\mathbb{Z} \to \operatorname{Cl}(\mathbb{P}^n_k)$. The class of $V_+(F)$ is $\deg(F)[H]$.
:::

Together with the last proposition this gives the class group of the plane without a curve (@fig:lbd-complement).

::: corollary cor:lbd-complement (The plane without a curve) {lean="none: the statement uses the class group of a scheme, which this library has not stated yet"}
Let $F$ be an irreducible form of degree $d$ in three variables over $k$. The class group of $\mathbb{P}^2_k \setminus V_+(F)$ is $\mathbb{Z}/d$.
:::

::: proof
In @eq:lbd-open the image of $\mathbb{Z}$ in $\operatorname{Cl}(\mathbb{P}^2_k) = \mathbb{Z}$ is $d\mathbb{Z}$.
:::

::: figure fig:lbd-complement {fig=g13-lbd-complement width=0.95}
The plane without a conic $C$. A line $L$ is a divisor on the complement $U$ and has the class $1$. Its double is linearly equivalent to $C$ on the plane, by the function $\ell^2/F$. On $U$ the curve $C$ is missing, so $2L$ is principal there. The class group of $U$ has two elements, the class of $L$ and $0$.
:::

::: example ex:lbd-real-conic (The field matters)
Over $\mathbb{R}$ the form $F = x^2 + y^2$ is irreducible. So the plane over $\mathbb{R}$ without $V_+(F)$ has the class group $\mathbb{Z}/2$. Over $\mathbb{C}$ the form has the factors $x \pm iy$, and the complement of the two lines has the class group $0$, because the class of a line is $1$. There is no contradiction. The class group over $k$ is made from forms with coefficients in $k$, and neither $x + iy$ nor a power of it times a constant is such a form.
:::

::: check chk:lbd-weil
1. Find the divisor of $y^2/(x(x - z))$ on $\mathbb{P}^2_k$. Check that its degree is $0$.
2. Let $X = \operatorname{Spec}\mathbb{Z}[x]$. Find the divisor of $(x^2 - 4)/6$.
3. Find $\operatorname{Cl}(U)$ for $U = \mathbb{P}^3_k \setminus Z$, where $Z$ is a line, and where $Z$ is the union of a plane and a quadric cone.
4. Let $U$ be as in @cor:lbd-complement with $d = 2$, and let $\ell$ be a linear form. Find a function on $U$ with the divisor $2(V_+(\ell) \cap U)$.
:::
