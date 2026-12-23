---
title: Graded rings and modules
---

A polynomial is the sum of its parts of degree $0, 1, 2, \dots$, and degrees add under multiplication. These two facts are the definition of a grading.

::: definition def:hsam-graded-ring (Graded ring)
A **graded ring** is a ring $S$ with additive subgroups $S_0, S_1, S_2, \dots$ such that $S = \bigoplus_{n \ge 0} S_n$ and $S_m S_n \subseteq S_{m + n}$ for all $m, n \ge 0$. The elements of $S_n$ are homogeneous of degree $n$. The ring $S$ is generated in degree $1$ when every element of $S$ is a polynomial in elements of $S_1$ with coefficients in $S_0$.
:::

::: lean def:hsam-graded-ring
:::

The unit $1$ lies in $S_0$. For write $1 = \sum_i e_i$ with $e_i \in S_i$. For $s \in S_n$, comparing the parts of degree $n$ in $s = \sum_i s e_i$ gives $s = se_0$. So $e_0$ is a unit element of $S$, and $e_0 = 1$. Hence $S_0$ is a ring, $S$ is an $S_0$-algebra, and each $S_n$ is an $S_0$-module. The set $S_+ = \bigoplus_{n \ge 1} S_n$ is an ideal with $S/S_+ \cong S_0$.

The polynomial ring $A[x_1, \dots, x_r]$ over any ring $A$ is graded by degree, with $S_0 = A$, and it is generated in degree $1$. @fig:hsam-graded shows the pieces for two variables.

::: figure fig:hsam-graded {fig=a7-hsam-graded width=0.5}
The monomials $x^a y^b$ of $k[x, y]$ as the points $(a, b)$ of a grid. The piece of degree $n$ is the diagonal $a + b = n$, with $n + 1$ points.
:::

::: definition def:hsam-graded-module (Graded module)
Let $S$ be a graded ring. A **graded module** over $S$ is an $S$-module $M$ with additive subgroups $M_0, M_1, \dots$ such that $M = \bigoplus_{n \ge 0} M_n$ and $S_m M_n \subseteq M_{m + n}$ for all $m, n \ge 0$. A submodule $N$ is graded when $N = \bigoplus_n (N \cap M_n)$.
:::

::: lean def:hsam-graded-module
:::

Each $M_n$ is an $S_0$-module. For a graded submodule $N$ the quotient $M/N$ is graded, with pieces $M_n/(N \cap M_n)$. A nonzero $x \in S_1$ gives a map $M \to M$ that sends $M_n$ to $M_{n + 1}$, and its kernel and image are graded submodules.

::: definition def:hsam-homogeneous (Homogeneous ideal)
A **homogeneous ideal** of a graded ring $S$ is an ideal $I$ that contains the homogeneous parts of each of its elements, so $I = \bigoplus_n (I \cap S_n)$.
:::

::: lean def:hsam-homogeneous
:::

An ideal is homogeneous exactly when homogeneous elements generate it. If $I$ is homogeneous, the parts of any generators generate it. Conversely, let homogeneous elements $f_i$ generate $I$, and let $g = \sum_i h_i f_i$. The part of $g$ of degree $n$ is $\sum_i h_i' f_i$, where $h_i'$ is the part of $h_i$ of degree $n - \deg f_i$. So it lies in $I$.

Thus $(xz - y^2)$ and $(x^2, xy)$ are homogeneous, and $(y^2 - x^3)$ is not. The quotient $S/I$ by a homogeneous ideal is a graded ring, and the cone ring of @sec:hsam-opening is one.

::: proposition prop:hsam-graded-noetherian (Noetherian graded rings)
Let $S$ be a graded ring.

1. $S$ is Noetherian if and only if $S_0$ is Noetherian and $S$ is generated as an $S_0$-algebra by finitely many elements.
2. If $S$ is Noetherian and $M$ is a finitely generated graded $S$-module, then each $M_n$ is a finitely generated $S_0$-module.
:::

::: proof
1. If the condition holds, $S$ is a quotient of a polynomial ring $S_0[T_1, \dots, T_r]$, which is Noetherian by A4, @cor:noeth-polynomials. Conversely, let $S$ be Noetherian. Then $S_0 \cong S/S_+$ is Noetherian. The ideal $S_+$ is finitely generated, and by homogeneous elements $s_1, \dots, s_r$ of degrees $c_1, \dots, c_r \ge 1$. We show by induction on $n$ that $S_n \subseteq S_0[s_1, \dots, s_r]$. For $n = 0$ this holds. For $n \ge 1$ write $s \in S_n$ as $\sum_i h_i s_i$. Taking parts of degree $n$, we may assume that $h_i \in S_{n - c_i}$, and $h_i = 0$ if $c_i > n$. By induction each $h_i$ lies in $S_0[s_1, \dots, s_r]$, and so does $s$.
2. Take $s_1, \dots, s_r$ as in part 1, and homogeneous generators $u_1, \dots, u_l$ of $M$. Then $M_n$ is generated over $S_0$ by the products $s_1^{a_1} \cdots s_r^{a_r} u_j$ of total degree $n$. There are finitely many, because each $c_i \ge 1$.
:::

::: lean prop:hsam-graded-noetherian
:::

## The associated graded ring

A local ring such as $k[x, y]_{(x, y)}/(y^2 - x^3)$ has no useful grading, since its equation is not homogeneous. But the powers of an ideal filter the ring, and the layers of the filtration form a graded ring.

::: definition def:hsam-associated-graded (Associated graded ring)
Let $I$ be an ideal of a ring $A$. The **associated graded ring** of $I$ is
$$ \operatorname{gr}_I(A) = \bigoplus_{n \ge 0} I^n/I^{n + 1}, \qquad (a + I^{m + 1})(b + I^{n + 1}) = ab + I^{m + n + 1} $$
for $a \in I^m$ and $b \in I^n$, with $I^0 = A$. For an $A$-module $M$ put $\operatorname{gr}_I(M) = \bigoplus_{n \ge 0} I^nM/I^{n + 1}M$, a graded module over $\operatorname{gr}_I(A)$ by the same rule.
:::

::: lean def:hsam-associated-graded
:::

The product is well defined. If $a$ changes by an element of $I^{m + 1}$, then $ab$ changes by an element of $I^{m + n + 1}$, and the same holds for $b$.

::: lemma lem:hsam-associated-graded (Finiteness of the associated graded ring)
Let $A$ be a Noetherian ring, $I = (a_1, \dots, a_r)$ an ideal and $M$ a finitely generated $A$-module. Then the classes of $a_1, \dots, a_r$ in $I/I^2$ generate $\operatorname{gr}_I(A)$ as an algebra over $A/I$. So $\operatorname{gr}_I(A)$ is Noetherian and generated in degree $1$. The module $\operatorname{gr}_I(M)$ is finitely generated over it.
:::

::: proof
The ideal $I^n$ is generated by the monomials of degree $n$ in $a_1, \dots, a_r$, so their classes generate $I^n/I^{n + 1}$ over $A/I$. These classes are products of the classes of the $a_i$ in $I/I^2$. Now part 1 of @prop:hsam-graded-noetherian applies, as $A/I$ is Noetherian. The piece $I^nM/I^{n + 1}M$ is the product of $I^n/I^{n + 1}$ and $M/IM$. So classes in $M/IM$ of generators of $M$ generate $\operatorname{gr}_I(M)$.
:::

::: lean lem:hsam-associated-graded
:::

## The tangent cone

Let $R = k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$, with maximal ideal $\mathfrak{M}$. The order of a nonzero polynomial is the least degree of its terms, and its lowest form is the sum of the terms of that degree. Lowest forms multiply, since $k[x_1, \dots, x_r]$ is a domain. For a fraction $g = p/u$ with $u(0) \ne 0$ put $\operatorname{ord}(g) = \operatorname{ord}(p)$, with lowest form that of $p$ divided by $u(0)$. This does not depend on the fraction. For if $p/u = p'/u'$, then $pu' = p'u$, and the lowest forms $p_0$ of $p$ and $p_0'$ of $p'$ satisfy $u'(0)p_0 = u(0)p_0'$. The ideal $\mathfrak{M}^n$ consists of $0$ and the elements of order at least $n$. Send an element of $\mathfrak{M}^n$ to its lowest form if its order is $n$, and to $0$ otherwise. This map is additive, its kernel is $\mathfrak{M}^{n + 1}$, and its image is the space of forms of degree $n$. Lowest forms multiply, so together these maps respect products, and
$$ \operatorname{gr}_{\mathfrak{M}}(R) \cong k[x_1, \dots, x_r] . $$ {#eq:hsam-gr-regular}

::: lemma lem:hsam-lowest-form (Lowest form of a hypersurface)
Let $f \in k[x_1, \dots, x_r]$ be nonzero with $f(0) = 0$, let $f_s$ be its lowest form, of degree $s \ge 1$, and let $A = R/(f)$ with maximal ideal $\mathfrak{m}$. Then $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[x_1, \dots, x_r]/(f_s)$.
:::

::: proof
The map $\mathfrak{M}^n/\mathfrak{M}^{n + 1} \to \mathfrak{m}^n/\mathfrak{m}^{n + 1}$ is surjective. Its kernel consists of the classes of the elements of $\mathfrak{M}^n \cap (fR + \mathfrak{M}^{n + 1})$, so of the classes of the products $fh$ of order at least $n$. By @eq:hsam-gr-regular the class of such an $fh$ is zero, or it is the product of $f_s$ and the lowest form of $h$. Conversely, every $f_s p$ with $p$ a form of degree $n - s$ is the class of $fp$. So the kernel is the degree $n$ part of $(f_s)$.
:::

::: lean lem:hsam-lowest-form
:::

The node $y^2 = x^2 + x^3$ has the lowest form $y^2 - x^2$, and the cusp $y^2 = x^3$ has the lowest form $y^2$. The curve $f_s = 0$ is the tangent cone at the origin, drawn in @fig:hsam-tangent-cone. For the node over a field with $2 \ne 0$ it consists of the two tangents $y = \pm x$. For the cusp it is the line $y = 0$, counted twice, and $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[x, y]/(y^2)$ has nilpotent elements although $A$ is a domain. For the cone $xz = y^2$ the equation is its own lowest form.

The same holds for every cone. The next lemma says that the local ring at the vertex remembers the graded ring.

::: lemma lem:hsam-vertex (The vertex of a cone)
Let $S$ be a graded ring with $S_0 = k$ a field, generated by finitely many elements of $S_1$. Then $S_+$ is a maximal ideal. For $A = S_{S_+}$ with maximal ideal $\mathfrak{m}$ we have $A/\mathfrak{m}^n \cong S/S_+^n$ for all $n \ge 0$, and $\operatorname{gr}_{\mathfrak{m}}(A) \cong S$.
:::

::: proof
The ideal $S_+$ is maximal because $S/S_+ \cong k$. An element $s \in S$ outside $S_+$ is $b + s'$ with $b \in k$ not zero and $s' \in S_+$. The class of $s'$ in $S/S_+^n$ is nilpotent, so the class of $s$ is a unit there. Hence localizing at $S_+$ does not change $S/S_+^n$. Localization commutes with quotients (@prop:lclz-operations), so $A/\mathfrak{m}^n \cong S/S_+^n$, and also $\mathfrak{m}^n/\mathfrak{m}^{n + 1} \cong S_+^n/S_+^{n + 1}$. Since $S_1$ generates $S$ over $k$, $S_+^n = \bigoplus_{i \ge n} S_i$. So the $n$-th layer is $S_n$, with the product of $S$.
:::

::: lean lem:hsam-vertex
:::

::: figure fig:hsam-tangent-cone {fig=a7-hsam-tangent-cone width=0.85}
Left, the node $y^2 = x^2 + x^3$ and its tangent cone $y^2 = x^2$, two lines. Right, the cusp $y^2 = x^3$ and its tangent cone $y^2 = 0$, a double line.
:::

For an ideal with several generators, their lowest forms do not suffice. The ideal $(x, x + y^2)$ of $k[x, y]_{(x, y)}$ equals $(x, y^2)$, and the associated graded ring of its quotient is $k[x, y]/(x, y^2)$. But both given generators have the lowest form $x$.

::: check chk:hsam-graded
1. Is $(x + y^2, y^2)$ a homogeneous ideal of $k[x, y]$? Is $(x + y^2)$?
2. Describe $\operatorname{gr}_{(p)}(\mathbb{Z})$ for a prime number $p$.
3. Find the tangent cone of $y = x^2$ at the origin, and of $x^2 y = x^4 + y^4$.
:::
