---
title: The polynomial
---

## Polynomials with integral values

The polynomial $\frac{1}{2}z(z - 1)$ has rational coefficients, but its values at the integers are integers. Euler characteristics lead to polynomials of this kind. In this chapter the zero polynomial has degree $-\infty$, and the empty space has dimension $-\infty$.

::: definition def:hpol-numerical (Numerical polynomial) {lean="none: this library has not stated the definition yet"}
Let $r \geq 1$. A **numerical polynomial** in $r$ variables is a polynomial $P \in \mathbb{Q}[z_1, \dots, z_r]$ with $P(m) \in \mathbb{Z}$ for all $m \in \mathbb{Z}^r$.
:::

For $a \geq 0$ let $\binom{z}{a} = \frac{1}{a!}z(z - 1)\cdots(z - a + 1)$, and for $\alpha \in \mathbb{Z}^r_{\geq 0}$ let $B_\alpha = \binom{z_1}{\alpha_1}\cdots\binom{z_r}{\alpha_r}$, of degree $\lvert\alpha\rvert = \alpha_1 + \dots + \alpha_r$. These are numerical polynomials: for a negative integer use $\binom{-m}{a} = (-1)^a\binom{m+a-1}{a}$. For a function $f$ on $\mathbb{Z}^r$ and the unit vector $e_j$ put $(\Delta_jf)(m) = f(m + e_j) - f(m)$.

::: lemma lem:hpol-numerical (Differences) {lean="none: this library has not stated the lemma yet"}
Let $r \geq 1$ and let $d \geq 0$ be an integer.

1. The $B_\alpha$ with $\lvert\alpha\rvert \leq d$ are a basis of the $\mathbb{Q}$-vector space of polynomials of degree at most $d$ in $r$ variables. A polynomial is numerical if and only if its coefficients in the $B_\alpha$ are integers.
2. Let $f : \mathbb{Z}^r \to \mathbb{Z}$ be a function such that each $\Delta_jf$ is given by a polynomial of degree at most $d - 1$. Then $f$ is given by a numerical polynomial of degree at most $d$. If $r = 1$, $d \geq 1$ and $\Delta_1f$ has degree exactly $d - 1$, then $f$ has degree exactly $d$.
:::

::: proof

1. The term of highest degree of $B_\alpha$ is $z^\alpha/\alpha!$. So the $B_\alpha$ are a basis, by induction on the degree. The rule $\binom{z+1}{a} - \binom{z}{a} = \binom{z}{a-1}$ gives $\Delta_jB_\alpha = B_{\alpha - e_j}$, and $0$ if $\alpha_j = 0$. Moreover $B_\alpha(0) = 0$ for $\alpha \neq 0$ and $B_0 = 1$. Put $\Delta^\beta = \Delta_1^{\beta_1}\cdots\Delta_r^{\beta_r}$. For a polynomial $P = \sum c_\alpha B_\alpha$ we get $c_\beta = (\Delta^\beta P)(0)$. This is an integer if $P$ is numerical. The converse holds because the $B_\alpha$ are numerical.

2. Let $g = f(0) + \sum_{0 < \lvert\alpha\rvert \leq d}(\Delta^\alpha f)(0)\,B_\alpha$. The operators $\Delta_i$ commute. So
$$ \Delta_jg = \sum_{\alpha_j \geq 1}(\Delta^{\alpha - e_j}\Delta_jf)(0)\,B_{\alpha - e_j} = \Delta_jf $$
by part 1 for the polynomial $\Delta_jf$. Hence $f - g$ does not change under a step in any direction, so it is constant. It is $0$ at $0$. So $f = g$, and the coefficients are integers. For $r = 1$ the operator $\Delta_1$ lowers the degree of a polynomial of degree at least $1$ by exactly one.
:::

## The theorem

Let $X$ be a projective scheme over a field $k$, and let $\mathcal{L}$ be a [[very-ample-sheaf|very ample invertible sheaf]] on $X$. So there is a closed immersion $i : X \to \mathbb{P}^n_k$ with $i^\ast\mathcal{O}(1) \cong \mathcal{L}$. For $X = \mathbb{P}^n_k$, $\mathcal{L} = \mathcal{O}(1)$ and $\mathcal{F} = \mathcal{O}$ the numbers $\chi(\mathcal{O}(m)) = \binom{m+n}{n}$ of @eq:cpsp-euler are values of a polynomial of degree $n$ in $m$, also for $m < 0$.

::: theorem thm:hpol-polynomial (The Hilbert polynomial) {lean="none: Mathlib has the polynomial of a power series as Polynomial.hilbertPoly, and no Euler characteristic of a coherent sheaf"}
Let $X$ be a projective scheme over a field $k$, $\mathcal{L}$ a very ample invertible sheaf on $X$, and $\mathcal{F}$ a coherent sheaf on $X$. There is exactly one polynomial $P \in \mathbb{Q}[z]$ with
$$ P(m) = \chi(X, \mathcal{F} \otimes \mathcal{L}^m) \qquad \text{for all } m \in \mathbb{Z} . $$ {#eq:hpol-polynomial}
It is a numerical polynomial, and its degree is $d = \dim\operatorname{Supp}\mathcal{F}$. For $\mathcal{F} \neq 0$ its leading coefficient is $e/d!$ with an integer $e \geq 1$. For all large $m$ we have $P(m) = h^0(X, \mathcal{F} \otimes \mathcal{L}^m)$.
:::

::: proof
A polynomial with infinitely many zeros is $0$, so there is at most one. The last claim follows from Serre vanishing (@thm:sfin-serre).

*Reduction to projective space.* The projection formula (@prop:cech-projection) gives $i_\ast(\mathcal{F} \otimes \mathcal{L}^m) \cong (i_\ast\mathcal{F})(m)$. By part 4 of @prop:sfin-euler these sheaves have the same Euler characteristic. The supports of $\mathcal{F}$ and $i_\ast\mathcal{F}$ are homeomorphic. So we may assume $X = \mathbb{P}^n_k$ and $\mathcal{L} = \mathcal{O}(1)$.

*Integral subschemes.* Let $Z \subseteq \mathbb{P}^n_k$ be an integral closed subscheme of dimension $d$. We show the theorem for $\mathcal{F} = \mathcal{O}_Z$ by induction on $d$, together with the general case in dimension $d - 1$. For $d = 0$ the scheme $Z$ is one closed point. Then $\mathcal{O}_Z(m) \cong \mathcal{O}_Z$, and $P$ is the constant $\dim_k H^0(Z, \mathcal{O}_Z) \geq 1$.

Let $d \geq 1$. Some coordinate $x_j$ is not $0$ on all of $Z$. Let $H$ be the hyperplane $x_j = 0$. If $Z \cap H$ were empty, then $Z$ would be a closed subscheme of the affine space $x_j \neq 0$, so $Z = \operatorname{Spec} A$ with $A = H^0(Z, \mathcal{O}_Z)$. By @thm:sfin-serre $A$ would have finite dimension over $k$, and $Z$ would have dimension $0$. So $Z \cap H \neq \emptyset$. Let $x$ be a closed point of $Z \cap H$. Then $\dim\mathcal{O}_{Z,x} = d$ by @prop:mph-dimension. The scheme $Z \cap H$ is given at $x$ by one element that is not $0$ in the domain $\mathcal{O}_{Z,x}$. So $\dim\mathcal{O}_{Z \cap H,x} = d - 1$ by @prop:hsam-hypersurface. Hence $\dim(Z \cap H) = d - 1$. For each $m$ the sequence
$$ 0 \to \mathcal{O}_Z(m - 1) \xrightarrow{\ x_j\ } \mathcal{O}_Z(m) \to \mathcal{O}_{Z \cap H}(m) \to 0 $$ {#eq:hpol-cut}
is exact, because $Z$ is integral. So $\chi(\mathcal{O}_Z(m)) - \chi(\mathcal{O}_Z(m - 1)) = \chi(\mathcal{O}_{Z \cap H}(m))$. By induction the right side is a polynomial of degree $d - 1$ with a positive leading coefficient. By @lem:hpol-numerical the left side comes from a numerical polynomial of degree $d$, again with a positive leading coefficient.

*All coherent sheaves with support of dimension $d$.* Let $M$ be the graded module $\Gamma_{\geq 0}(\mathcal{F})$ over $S = k[x_0, \dots, x_n]$. It is finitely generated, and its sheaf is $\mathcal{F}$ (@thm:sfin-gamma-star). If $M \neq 0$, then among the annihilators of the nonzero homogeneous elements of $M$ there is a maximal one, $\mathfrak{p} = \operatorname{Ann}(u)$. It is a prime ideal. For this it is enough to look at homogeneous $f, g$ with $fgu = 0$ and $gu \neq 0$: then $f \in \operatorname{Ann}(gu) = \mathfrak{p}$. So $Su$ is isomorphic to $S/\mathfrak{p}$ up to a shift of degrees. We divide by $Su$ and repeat. Since $M$ is Noetherian, we get a finite chain of graded submodules with quotients $(S/\mathfrak{p}_i)(-e_i)$. The functor from graded modules to sheaves is exact. So $\mathcal{F}$ has a finite chain of coherent subsheaves whose quotients are $0$, if $\mathfrak{p}_i$ contains all variables, or $\mathcal{O}_{Z_i}(-e_i)$ for the integral closed subscheme $Z_i = V_+(\mathfrak{p}_i)$. The support of $\mathcal{F}$ is the union of the $Z_i$, and
$$ \chi(\mathcal{F}(m)) = \sum_i\chi(\mathcal{O}_{Z_i}(m - e_i)) . $$
Each summand is a numerical polynomial in $m$ of degree $\dim Z_i$ with a positive leading coefficient. In the sum the terms of highest degree cannot cancel, so its degree is $\max\dim Z_i = \dim\operatorname{Supp}\mathcal{F}$. By @lem:hpol-numerical the leading coefficient is an integer divided by $d!$.
:::

The field $k$ may be finite: the proof uses one coordinate for each $Z$ and no general hyperplane.

::: definition def:hpol-polynomial (Hilbert polynomial of a sheaf) {lean="none: Mathlib has no Euler characteristic of a coherent sheaf"}
The polynomial $P$ of the theorem is the **Hilbert polynomial of a coherent sheaf** $\mathcal{F}$ with respect to $\mathcal{L}$. We write $P_{\mathcal{F}}$, and $P_X$ for $\mathcal{F} = \mathcal{O}_X$. For $\mathcal{F} \neq 0$ the integer $e$ is the *degree* of $\mathcal{F}$. For a nonempty closed subscheme $X \subseteq \mathbb{P}^n_k$ with $\mathcal{L} = \mathcal{O}_X(1)$ it is the degree $\deg X$.
:::

For an invertible sheaf on a curve the number $e$ is not the degree of Chapter 6. That degree is in the constant term of the polynomial.

So $P_X$ contains three numbers: the dimension of $X$ as its degree, $\deg X$ in the leading coefficient, and $P_X(0) = \chi(\mathcal{O}_X)$. For $X \neq \emptyset$ the last one gives the [[arithmetic-genus]] $p_a(X) = (-1)^{\dim X}(P_X(0) - 1)$. An extension of the field $k$ does not change $P_X$, by part 2 of @prop:sfin-euler.

::: example ex:hpol-list (Points and curves)

1. If $X$ is finite over $k$, then $P_X$ is the constant $\dim_k H^0(X, \mathcal{O}_X)$. For $r$ different $k$-rational points this is $r$, and for one of them it is $1$.
2. Let $C \subseteq \mathbb{P}^n_k$ be a closed subscheme of pure dimension $1$. By @thm:rrcv-degree we have $\chi(\mathcal{O}_C(m)) = m\deg\mathcal{O}_C(1) + \chi(\mathcal{O}_C)$. So $P_C(m) = dm + 1 - p_a(C)$, and the degree $d$ of $C$ is the degree of the line bundle $\mathcal{O}_C(1)$.
3. A line has $P(m) = m + 1$. A plane curve of degree $d$ has
$$ P(m) = dm + 1 - \frac{(d - 1)(d - 2)}{2} $$ {#eq:hpol-plane-curve}
by @eq:sfin-plane-genus. This is $m + 1$, $2m + 1$, $3m$, $4m - 2$ for $d = 1, 2, 3, 4$.

4. Two skew lines have $P(m) = 2(m + 1) = 2m + 2$. The degree is $2$, as for a conic, but $p_a = -1$.
:::

## The Hilbert function

A closed subscheme $X \subseteq \mathbb{P}^n_k$ has a saturated ideal $I \subseteq S$ and a graded ring $R = S/I$. Its [[hilbert-function|Hilbert function]] is $H_X(m) = \dim_k R_m$. Three numbers now compete in degree $m$: $H_X(m)$, $h^0(\mathcal{O}_X(m))$ and $P_X(m)$.

::: proposition prop:hpol-agreement (Function and polynomial) {lean="none: the statement uses the cohomology of coherent sheaves on projective space, which this library has not stated yet"}
Let $n \geq 1$, let $X \subseteq \mathbb{P}^n_k$ be a closed subscheme with the ideal sheaf $\mathcal{I}_X$, and let $H_X$ be its Hilbert function.

1. For all $m \geq -n$
$$ H_X(m) - P_X(m) = \sum_{i \geq 1}(-1)^i h^i(\mathbb{P}^n_k, \mathcal{I}_X(m)) . $$ {#eq:hpol-difference}

2. Let $\mathcal{I}_X$ be $r$-regular with $r \geq 0$. Then $H_X(m) = h^0(X, \mathcal{O}_X(m)) = P_X(m)$ for all $m \geq r - 1$.
3. Let $J \subseteq S$ be any homogeneous ideal with the sheaf $\mathcal{I}_X$. Then $P_X$ is the [[hilbert-polynomial]] of the graded module $S/J$. If $k$ is algebraically closed and $X$ is reduced, then $P_X$ is also the Hilbert polynomial of the projective variety of the closed points of $X$ (@def:bzt-hilbert-polynomial).
:::

::: proof

1. The saturated ideal is $I_m = H^0(\mathcal{I}_X(m))$, so $H_X(m) = \dim S_m - h^0(\mathcal{I}_X(m))$. For $m \geq -n$ we have $\dim S_m = \chi(\mathcal{O}(m))$ by @cor:cpsp-numbers. Moreover $P_X(m) = \chi(\mathcal{O}(m)) - \chi(\mathcal{I}_X(m))$. We subtract and get $\chi(\mathcal{I}_X(m)) - h^0(\mathcal{I}_X(m))$.

2. We use @thm:sfin-mumford. For $m \geq r - 1$ and $i \geq 1$ the group $H^i(\mathcal{I}_X(m))$ is $0$, since $m \geq r - i$. So $H_X(m) = P_X(m)$ by part 1, because $m \geq -1 \geq -n$. By @cor:sfin-equations $H^i(\mathcal{O}_X(m)) = 0$ for $i > 0$. So $h^0(\mathcal{O}_X(m)) = P_X(m)$.

3. The ideals $J$ and $I$ have the same sheaf, so $J_m = I_m$ for all large $m$ by @thm:sfin-gamma-star. Hence $\dim(S/J)_m = P_X(m)$ for large $m$ by part 2, since $\mathcal{I}_X$ is $r$-regular for some $r$. This is the property that defines the polynomial of @thm:hsam-hilbert. In the second case the ideal of all forms that vanish on the variety is radical, and it defines $X$.
:::

::: example ex:hpol-quartic (The rational quartic)
Let $C \subset \mathbb{P}^3_k$ be the image of $(s : t) \mapsto (s^4 : s^3t : st^3 : t^4)$. Then $\mathcal{O}_C(1)$ has degree $4$ and $\chi(\mathcal{O}_C) = 1$, so $P_C(m) = 4m + 1$. The function $H_C$ counts the exponents that $m$ numbers from $\{0, 1, 3, 4\}$ have as a sum:
$$ H_C = 1, 4, 9, 13, 17, \dots , \qquad P_C = 1, 5, 9, 13, 17, \dots \qquad (m = 0, 1, 2, 3, 4) . $$
The two differ only at $m = 1$ (@fig:hpol-function). The sum $2$ is not possible with one number. By @eq:hpol-difference the difference $-1$ is $-h^1(\mathcal{I}_C(1))$: the section $s^2t^2$ of $\mathcal{O}_C(1)$ is no linear form on $\mathbb{P}^3$. The regularity of $\mathcal{I}_C$ is $3$ (@ex:sfin-regularities), and part 2 gives equality for $m \geq 2$. This is the best possible bound here.
:::

::: figure fig:hpol-function {fig=g14-hpol-function width=0.8}
The Hilbert function of the rational quartic (dots) and its Hilbert polynomial $4m + 1$ (line). They differ only at $m = 1$, where one section of $\mathcal{O}_C(1)$ is missing.
:::

::: example ex:hpol-three-points (Three points)
Three different $k$-rational points in $\mathbb{P}^2_k$ have $P_X(m) = 3$. If they lie on a line, then $H_X = 1, 2, 3, 3, \dots$, since on the line forms of degree $m$ in two variables are determined by their values at $3$ points for $m \leq 2$. If they do not lie on a line, then linear forms already separate them, and $H_X = 1, 3, 3, 3, \dots$ (@fig:hpol-points). The polynomial sees the number of points, and the function also sees their position. The first case has regularity $3$, the second one has regularity $2$.
:::

::: figure fig:hpol-points {fig=g14-hpol-points width=0.9}
Three points in general position and three points on a line. The polynomial is $3$ in both cases. The Hilbert functions are $1, 3, 3, 3$ and $1, 2, 3, 3$ for $m = 0, 1, 2, 3$.
:::

::: check chk:hpol-polynomial

1. What are the coefficients of $\frac{1}{2}z(z + 1)$ in the basis $1, z, \binom{z}{2}$?
2. What is the Hilbert polynomial of $\mathcal{O}_{\mathbb{P}^1}(3) \oplus \mathcal{O}_x$ for a $k$-rational point $x$ of $\mathbb{P}^1_k$?
3. A closed subscheme $X \subset \mathbb{P}^4_k$ has $P_X(m) = 7m - 3$. What are its dimension, its degree and its arithmetic genus?
:::
