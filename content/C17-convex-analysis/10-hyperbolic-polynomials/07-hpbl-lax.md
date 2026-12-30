---
title: Is each such cone a slice of the semidefinite cone?
---

Every example of a hyperbolic polynomial so far was a determinant of symmetric matrices, or a factor of one. This section asks how far this goes.

::: lemma lem:hpbl-determinantal (Determinants of symmetric pencils) {lean="none: Mathlib has the eigenvalues of hermitian matrices but no hyperbolic polynomials"}
Let $A_1, \dots, A_n \in \mathbb{S}^d$, let $M(x) = \sum_j x_j A_j$, and let $e \in \mathbb{R}^n$ with $M(e) \succ 0$. Then $p(x) = \det M(x)$ is hyperbolic in the direction $e$, of degree $d$, and $\Lambda_+(p, e) = \{ x : M(x) \succeq 0 \}$ [@lewisparriloramana2005, Proposition 2].
:::

::: proof
Let $G = M(e)$ and let $G^{-1/2}$ be the inverse of its positive definite square root (@thm:spec-square-root). Then
$$ p(x - t e) = \det\big( M(x) - t G \big) = \det G \cdot \det\big( G^{-1/2} M(x) G^{-1/2} - t I \big) . $$
The matrix $G^{-1/2} M(x) G^{-1/2}$ is symmetric, so its eigenvalues are real (@thm:spectral-real), and they are the roots. Also $p(e) = \det G > 0$, and $p$ is homogeneous of degree $d$ because the entries of $M(x)$ are linear. All roots are $\ge 0$ exactly when $G^{-1/2} M(x) G^{-1/2} \succeq 0$, that is, when $v^{\mathsf T} M(x) v \ge 0$ for all $v = G^{-1/2} w$, which are all vectors.
:::

A **determinantal representation** of a polynomial $p$, hyperbolic in the direction $e$, is an identity $p(x) = \det(\sum_j x_j A_j)$ with $A_j \in \mathbb{S}^d$ and $\sum_j e_j A_j \succ 0$. A cone of the form $\{ x : \sum_j x_j A_j \succeq 0 \}$ with $\sum_j e_j A_j \succ 0$ is called *spectrahedral*; it is a spectrahedron in the sense of @def:cprg-spectrahedron. By the lemma, every spectrahedral cone is a hyperbolicity cone. In 1958 Lax conjectured a converse in three variables. Helton and Vinnikov proved it.

::: theorem thm:hpbl-helton-vinnikov (Helton and Vinnikov; the Lax conjecture) {lean="none: Mathlib has no hyperbolic polynomials, and the proof uses Riemann surfaces"}
A polynomial $p$ on $\mathbb{R}^3$ is hyperbolic of degree $d$ in the direction $e = (1, 0, 0)$ with $p(e) = 1$ if and only if there are $B, C \in \mathbb{S}^d$ with
$$ p(x, y, z) = \det(x I + y B + z C) . $$
:::

The "if" part is @lem:hpbl-determinantal. The other part is the theorem of Helton and Vinnikov on real zero polynomials in two variables [@heltonvinnikov2007, Theorem 2.2]. Lewis, Parrilo and Ramana stated the form above as Lax's conjecture and showed that it is equivalent to the theorem of Helton and Vinnikov [@lewisparriloramana2005, Conjecture 4 and Theorem 8]. The proof uses the theory of Riemann surfaces, and this handbook does not give it.

A cubic with an oval shows the shape of the theorem. Let $p = (x^2 - y^2 - z^2)(x - \frac12 y)$, the product of a Lorentz form and a linear form, both positive at $e$. In the plane $x = 1$ its zero set is the circle $y^2 + z^2 = 1$ and the line $y = 2$. Here
$$ p = \det \begin{pmatrix} x + y & z & 0 \\ z & x - y & 0 \\ 0 & 0 & x - \frac12 y \end{pmatrix} , \quad B = \operatorname{diag}\big( 1, -1, -\tfrac12 \big) , \quad C = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} . $$

## Elementary symmetric polynomials

::: proposition prop:hpbl-elementary-determinant (A determinant for $e_{n-1}$) {lean="none: Mathlib has determinants and elementary symmetric polynomials, but no hyperbolic polynomials"}
Let $n \ge 2$ and let $J$ be the $(n - 1) \times (n - 1)$ matrix of ones. Then
$$ e_{n-1}(x_1, \dots, x_n) = \det\big( \operatorname{diag}(x_1, \dots, x_{n-1}) + x_n J \big) . $$
So $\Lambda_+(e_{n-1}, \mathbf{1}) = \{ x : \operatorname{diag}(x_1, \dots, x_{n-1}) + x_n J \succeq 0 \}$ is a spectrahedral cone.
:::

::: proof
Let $\varepsilon_j$ be the standard basis of $\mathbb{R}^{n-1}$. Column $j$ of the matrix is $x_j \varepsilon_j + x_n \mathbf{1}$. The determinant is linear in each column. Expand every column into its two parts. A term with two or more columns equal to $x_n \mathbf{1}$ has two equal columns and vanishes. The term with no such column is $x_1 \cdots x_{n-1}$. The term with column $j$ equal to $x_n \mathbf{1}$ has the columns $x_i \varepsilon_i$ for $i \ne j$; expanding along them leaves the entry $x_n$ in place $(j, j)$, so the term is $x_n \prod_{i \ne j, i < n} x_i$. The sum of all terms is $e_{n-1}$: its monomials either omit $x_n$, or contain $x_n$ and omit one $x_j$ with $j < n$. At $x = \mathbf{1}$ the matrix is $I + J \succ 0$, so @lem:hpbl-determinantal gives the cone.
:::

For $n = 3$ this reads $x_1 x_2 + x_1 x_3 + x_2 x_3 = \det \begin{pmatrix} x_1 + x_3 & x_3 \\ x_3 & x_2 + x_3 \end{pmatrix}$. So the round cone of @fig:hpbl-elementary is a slice of $\mathbb{S}^2_+$. Sanyal proved that the cone of $e_{n-1}$ is spectrahedral, and Brändén proved that the cones of all $e_k$ are spectrahedral [@branden2014, Theorem 1.2]. For $p = \ell_1 \cdots \ell_d$ with linear forms scaled to $\ell_j(e) = 1$, @eq:hpbl-derivatives gives $D_e^k p = k! \, e_{d-k}(\ell_1, \dots, \ell_d)$. So every derivative cone of a polyhedral cone is spectrahedral [@branden2014, Corollary 1.3].

## A quartic that is not hyperbolic

Not every convex region bounded by an algebraic curve is a hyperbolicity cone. Let $q = x_3^4 - x_1^4 - x_2^4$ on $\mathbb{R}^3$. The plane $x_3 = 1$ cuts the set $\{ q \ge 0, x_3 \ge 0 \}$ in the convex set $x_1^4 + x_2^4 \le 1$ of @ex:cprg-tv-screen.

::: example ex:hpbl-quartic (A convex quartic region) {lean="none: Mathlib has no hyperbolic polynomials"}
Neither $q$ nor $-q$ is hyperbolic in any direction.
:::

::: proof
Let $N(u) = (u_1^4 + u_2^4)^{1/4}$, a norm on $\mathbb{R}^2$. The set $\{ q \ne 0 \}$ is the union of three disjoint open sets: $W_+ = \{ x_3 > N(x_1, x_2) \}$, $W_- = -W_+$ and $W_0 = \{ N(x_1, x_2) > \lvert x_3 \rvert \}$. Each is connected: $W_\pm$ are convex, and in $W_0$ a point $(u, x_3)$ is joined to $(u, 0)$ by a segment, and $\mathbb{R}^2 \setminus \{ 0 \}$ is connected by paths. So each is a component of $\{ q \ne 0 \}$.

Suppose that $q$ is hyperbolic in a direction $a$. Then $q(a) > 0$, so $a \in W_+$ or $a \in W_-$; say $W_+$, as $q(-x) = q(x)$. By @thm:hpbl-garding, part 1, $\Lambda_{++}(q, a) = W_+$, and by part 2, $q$ is hyperbolic in the direction $(0, 0, 1) \in W_+$. But $q((1, 0, 0) - t (0, 0, 1)) = t^4 - 1$ has the roots $\pm i$ (@fig:hpbl-quartic). Suppose that $-q$ is hyperbolic in a direction $a$. Then $a \in W_0$, and by part 1, $\Lambda_{++}(-q, a) = W_0$. By part 3 this set is convex. But $(\pm 1, 0, 0) \in W_0$ and $0 \notin W_0$.
:::

::: figure fig:hpbl-quartic {fig=c17-hpbl-quartic width=0.9}
Left: the curve $x_1^4 + x_2^4 = 1$, which bounds a convex set, and the line $x_2 = 0$, which meets it in only two points. A hyperbolic polynomial of degree 4 gives four real points on each line through an inner point, counted with multiplicity in the projective plane. Right: the roots $\pm 1$, $\pm i$ of $t \mapsto q((1, 0, 0) - t (0, 0, 1)) = t^4 - 1$.
:::

## The generalized Lax conjecture

In more than three variables the count of parameters shows that a polynomial of degree $d$ need not be the determinant of a $d \times d$ pencil. Larger matrices and powers do not always help. A polynomial $f$ on $\mathbb{R}^n$ is a *real zero polynomial* if $f(0) \ne 0$ and $t \mapsto f(t x)$ has only real roots for each $x$. If $p$ is hyperbolic in the direction $e$, then $p(x + e)$ is one.

::: theorem thm:hpbl-branden (Brändén) {lean="none: Mathlib has no matroids with the half-plane property"}
Let $h_{V_8}$ be the basis generating polynomial of the Vámos cube $V_8$, a matroid of rank 4 on 8 elements, and let $f(x) = h_{V_8}(x + \mathbf{1}) / h_{V_8}(\mathbf{1})$ with $\mathbf{1} = (1, \dots, 1)$. Then $f$ is a real zero polynomial, and there is no positive integer $N$ such that $f^N = \det(I + x_1 A_1 + \dots + x_8 A_8)$ with hermitian matrices $A_i$, in particular with real symmetric ones [@branden2011, Theorem 3.3].
:::

Here $h_{V_8}$ is hyperbolic with a cone that contains $\mathbb{R}^8_+$, by a theorem of Wagner and Wei that Brändén cites, and $V_8$ is representable over no field. This handbook does not prove the first claim, and @exr:hpbl-branden proves the second. The denominator gives $f(0) = 1$, the value of the determinant at $x = 0$. Brändén leaves it out in the statement of his theorem. The theorem does not decide whether the *cone* of $h_{V_8}$ is spectrahedral, since a cone can have many polynomials.

The **generalized Lax conjecture** says: for every $p$ hyperbolic in a direction $e$ on $\mathbb{R}^n$, there are $d$ and $A_1, \dots, A_n \in \mathbb{S}^d$ with $\sum_i e_i A_i \succ 0$ and
$$ \Lambda_+(p, e) = \Big\{ x : \sum_i x_i A_i \succeq 0 \Big\} . $$ {#eq:hpbl-lax}

The conjecture holds for $n = 3$, by @thm:hpbl-helton-vinnikov, for $p$ of degree 2, and for the elementary symmetric polynomials [@branden2014, Conjecture 1.1 and Theorem 1.2]. In the sources of this chapter, of 2005 and 2014, it is open [@lewisparriloramana2005; @branden2014]. @fig:hpbl-lax maps these classes.

::: figure fig:hpbl-lax {fig=c17-hpbl-lax width=0.9}
Classes of closed convex cones with nonempty interior. Polyhedral cones lie inside spectrahedral cones, which lie inside hyperbolicity cones. Derivative cones of polyhedral cones are spectrahedral (2014). In three variables all hyperbolicity cones are spectrahedral (2007, conjectured in 1958). Powers of polynomials need not be determinants (2011). Whether the two outer classes are equal is the generalized Lax conjecture.
:::

::: check chk:hpbl-lax
(a) Check the $2 \times 2$ determinant for $e_2$ above at $x = (1, 2, 3)$. (b) Find $B, C \in \mathbb{S}^2$ with $x^2 - y^2 - z^2 = \det(x I + y B + z C)$. (c) Why is $\{ q \ne 0 \}$ not connected?
:::
