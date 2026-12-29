---
title: The problem of Dixmier and the Jacobian conjecture
---

When $k$ has characteristic $0$, the ring $A_n(k)$ is simple by @thm:weya-simple. The kernel of an endomorphism is a two-sided ideal that does not contain $1$, so every endomorphism of $A_n(k)$ is injective. Is every endomorphism also onto? Dixmier asked this for $A_1$ in 1968. We prove that a positive answer for $A_n$ would give the Jacobian conjecture in dimension $n$. Then we use a polynomial map in three variables, announced by Levent Alpöge in July 2026, to show that the answer is negative for every $n \geq 3$.

## Two conjectures

In this section $k$ is a field of characteristic $0$, and an endomorphism of $A_n(k)$ is a homomorphism of $k$-algebras $A_n(k) \to A_n(k)$. A polynomial map $F \colon k^n \to k^n$ is a list $F = (F_1, \dots, F_n)$ of polynomials in $k[x_1, \dots, x_n]$. Its Jacobian matrix is $J_F = (\partial F_i / \partial x_j)$, a matrix with polynomial entries, and its Jacobian determinant is $\det J_F$. A polynomial inverse of $F$ is a polynomial map $G$ with $G(F(x)) = x$ and $F(G(x)) = x$ as polynomials.

If $F$ has a polynomial inverse $G$, the chain rule gives $J_G(F(x))\, J_F(x) = I$. Then $\det J_F$ is a unit of $k[x_1, \dots, x_n]$, so it is a nonzero constant. A polynomial map whose Jacobian determinant is a nonzero constant is a *Keller map*. The conjecture asks whether every Keller map has a polynomial inverse.

::: definition def:weya-two-conjectures (The two conjectures) {lean="none: Mathlib has no Weyl algebra; the Jacobian matrix of a polynomial map is not in Mathlib in this form"}
Let $k$ be a field of characteristic $0$ and $n \geq 1$.

1. The **Dixmier conjecture** for $A_n(k)$ states that every endomorphism of $A_n(k)$ is an automorphism.
2. The **Jacobian conjecture** in dimension $n$ over $k$ states that every polynomial map $F \colon k^n \to k^n$ with $\det J_F$ a nonzero constant has a polynomial inverse.
:::

Dixmier asked the question for $A_1$ as Problem 11.1 of [@dixmier1968], in this form: if $P, Q \in A_1$ satisfy $[P, Q] = 1$, do $P$ and $Q$ generate $A_1$? The two forms agree. An endomorphism is fixed by its values $P$ on $\partial$ and $Q$ on $x$, by @def:weya-weyl-algebra these can be any pair with $[P, Q] = 1$, and the image is the subalgebra that $P$ and $Q$ generate. Keller raised the second question in 1939 [@keller1939]; see [@gao2026, Section 1]. For $n = 1$ the Jacobian conjecture holds: if $F'(x)$ is a nonzero constant, then $F$ has degree $1$ and is invertible.

## From operators to maps

Fix a polynomial map $F$ with $\det J_F = c$, a nonzero constant. The adjugate formula gives $J_F^{-1} = c^{-1} \operatorname{adj} J_F$, a matrix with polynomial entries. For $i = 1, \dots, n$ we set

$$
D_i = \sum_{l=1}^{n} (J_F^{-1})_{li}(x)\, \partial_l \in A_n(k) .
$$

Under $\theta$ the element $D_i$ becomes the derivation $\sum_l (J_F^{-1})_{li}\, \partial / \partial x_l$ of $k[x_1, \dots, x_n]$. For polynomials $g$ and $f$, $[g(x) \partial_l, f(x)] = g\, \frac{\partial f}{\partial x_l}$ by @eq:weya-leibniz and @lem:weya-brackets. So

$$
[D_i, F_j(x)] = \sum_l (J_F^{-1})_{li}\, \frac{\partial F_j}{\partial x_l} = (J_F J_F^{-1})_{ji} = \delta_{ij} .
$$ {#eq:weya-new-relation}

The elements $F_j(x)$ and $D_i$ satisfy one half of the relations of @def:weya-weyl-algebra. The next theorem shows that they satisfy all of them.

::: theorem thm:weya-dixmier-jacobian (The Dixmier conjecture implies the Jacobian conjecture) {lean="none: Mathlib has no Weyl algebra"}
Let $k$ be a field of characteristic $0$, and let $F \colon k^n \to k^n$ be a polynomial map with $\det J_F$ a nonzero constant.

1. There is a unique endomorphism $\varphi_F$ of $A_n(k)$ with $\varphi_F(x_i) = F_i(x)$ and $\varphi_F(\partial_i) = D_i$ for all $i$.
2. If $\varphi_F$ is onto, then $F$ has a polynomial inverse.

Hence the Dixmier conjecture for $A_n(k)$ implies the Jacobian conjecture in dimension $n$ over $k$.
:::

The last statement is an old observation, which Tsuchimoto lists as known [@tsuchimoto2005, Proposition 7.2]. We give the proof.

::: proof
(1) The $F_i(x)$ commute, and @eq:weya-new-relation gives $[D_i, F_j(x)] = \delta_{ij}$. It remains to show $[D_i, D_j] = 0$. The map $\theta$ is injective (@prop:weya-operators), so it is enough to show that $E = \theta([D_i, D_j])$ is $0$. The commutator of two derivations is a derivation: expand $E(st)$ and the mixed terms cancel. Also $E(F_m) = 0$ for every $m$, because $\theta(D_j)(F_m) = \delta_{jm}$ is a constant and derivations kill constants. A derivation of $k[x_1, \dots, x_n]$ is fixed by its values on the $x_l$, so $E = \sum_l E(x_l)\, \partial / \partial x_l$. Hence

$$
0 = E(F_m) = \sum_l \frac{\partial F_m}{\partial x_l}\, E(x_l) \quad \text{for all } m ,
$$

that is, $J_F v = 0$ for the column $v = (E(x_1), \dots, E(x_n))$. Multiply by $J_F^{-1}$: $v = 0$, and $E = 0$. Now the property of @def:weya-weyl-algebra gives the unique endomorphism $\varphi_F$.

(2) The centralizer of $x_1, \dots, x_n$ in $A_n(k)$ is $k[x_1, \dots, x_n]$. Indeed, if $[P, x_i] = 0$ for all $i$, then by @lem:weya-brackets every term $c_{ab}\, x^a \partial^b$ of $P$ has $c_{ab} b_i = 0$ for all $i$. In characteristic $0$ this forces $b = 0$ whenever $c_{ab} \neq 0$.

Suppose $\varphi_F$ is onto. It is injective by @thm:weya-simple, so it is an automorphism. An automorphism maps the centralizer of a set onto the centralizer of the image of the set. So the centralizer of $F_1(x), \dots, F_n(x)$ is $\varphi_F(k[x_1, \dots, x_n])$, the set of all $g(F_1, \dots, F_n)$ with $g$ a polynomial. Each $x_l$ commutes with the polynomials $F_i(x)$, so $x_l = G_l(F_1, \dots, F_n)$ for some polynomial $G_l$.

Let $G = (G_1, \dots, G_n)$, and define endomorphisms of the ring $k[x_1, \dots, x_n]$ by $\alpha(g) = g(F_1, \dots, F_n)$ and $\beta(g) = g(G_1, \dots, G_n)$. Then $\alpha(\beta(x_l)) = G_l(F) = x_l$, so $\alpha \circ \beta$ is the identity. The map $\alpha$ is the restriction of $\varphi_F$, so it is injective. From $\alpha \circ \beta = \mathrm{id}$, $\alpha$ is also onto, so $\beta = \alpha^{-1}$ and $\beta \circ \alpha = \mathrm{id}$. Thus $F_l(G_1, \dots, G_n) = \beta(\alpha(x_l)) = x_l$ and $G_l(F_1, \dots, F_n) = x_l$. So $G$ is a polynomial inverse of $F$.

For the last claim, let $F$ satisfy the hypothesis of the Jacobian conjecture. If the Dixmier conjecture holds for $A_n(k)$, then $\varphi_F$ is an automorphism, so by (2) $F$ has a polynomial inverse.
:::

Part (1) does not use the Dixmier conjecture. So every polynomial map with constant nonzero Jacobian determinant gives an endomorphism $\varphi_F$ of $A_n(k)$, and a map with no polynomial inverse gives an endomorphism that is not onto.

## A counterexample in three variables

Levent Alpöge announced the following map in July 2026 [@gao2026, Section 1; @ramoshulakdequeiroz2026]. We take it from Gao [@gao2026, Theorem 3.3], who also shows how it arises from the tangent lines of a plane curve and gives counterexamples of other degrees. Ramos, Hulak and de Queiroz checked the determinant and the three points below in the proof assistant Isabelle within days [@ramoshulakdequeiroz2026]. We checked them again in exact arithmetic, with a computer algebra system and with the programs of this chapter in `examples/A18/weyl/`.

We write $x, y, z$ for $x_1, x_2, x_3$.

::: theorem thm:weya-keller-counterexample (A Keller map with no inverse) {lean="none: Mathlib has MvPolynomial.pderiv and Matrix.det but no Jacobian matrix of a polynomial map; the exercise of this chapter checks the three points"}
Let $k$ be a field of characteristic $0$, and let $F \colon k^3 \to k^3$ have the components

$$
\begin{aligned} F_1 &= (1+xy)^3 z + y^2 (1+xy)(4+3xy), \\ F_2 &= y + 3x(1+xy)^2 z + 3xy^2 (4+3xy), \\ F_3 &= 2x - 3x^2 y - x^3 z . \end{aligned}
$$ {#eq:weya-keller-counterexample}

Then $\det J_F = -2$, and

$$
F\bigl(0, 0, -\tfrac14\bigr) = F\bigl(1, -\tfrac32, \tfrac{13}{2}\bigr) = F\bigl(-1, \tfrac32, \tfrac{13}{2}\bigr) = \bigl(-\tfrac14, 0, 0\bigr).
$$

So $F$ has no polynomial inverse.
:::

::: proof
*The three points.* The component $F_1$ depends on $x$ and $y$ only through $xy$ and $y^2$, while $F_2$ and $F_3$ change sign when $x$ and $y$ do. So $F(-x, -y, z) = (F_1, -F_2, -F_3)$, and the third point follows from the second. At $(0, 0, -\frac14)$ we get $(-\frac14, 0, 0)$ at once. At $(1, -\frac32, \frac{13}{2})$ we have $xy = -\frac32$, so $1 + xy = -\frac12$, $4 + 3xy = -\frac12$ and $y^2 = \frac94$. Then

$$
F_1 = -\tfrac18 \cdot \tfrac{13}{2} + \tfrac94 \cdot \tfrac14 = -\tfrac14, \qquad F_2 = -\tfrac32 + \tfrac34 \cdot \tfrac{13}{2} - \tfrac{27}{8} = 0, \qquad F_3 = 2 + \tfrac92 - \tfrac{13}{2} = 0 .
$$

A map with a polynomial inverse $G$ is injective on $k^3$, because $G(F(p)) = p$ for every point $p$. The three points are distinct, so $F$ has no polynomial inverse.

*The determinant.* We compute in the field $K = k(x, y, z)$ of rational functions. The partial derivatives extend to $K$ by the quotient rule, and the chain rule holds for them. Put

$$
a = xy, \qquad c = 2 - 3xy - x^2 z, \qquad u = 1 + a ,
$$

so that $x^2 z = 2 - 3a - c$. Expand $u^2 (2 - 3a) = 2 + a - 4a^2 - 3a^3$. Then $(a + 2) - u^2(2 - 3a) = a^2 (4 + 3a)$ and $(4a + 6) - 3u^2 (2 - 3a) = a + 12 a^2 + 9 a^3$, and with these two identities one checks that

$$
F_1 = \frac{P}{x^2}, \quad F_2 = \frac{Q}{x}, \quad F_3 = x c, \qquad \text{where} \quad P = u(a + 2) - u^3 c, \quad Q = 4a + 6 - 3u^2 c .
$$

So $F = H \circ \sigma$, where $\sigma(x, y, z) = (x, a, c)$ and $H(x, a, c) = (P/x^2,\ Q/x,\ xc)$, with $P$ and $Q$ polynomials in $a$ and $c$. The matrix $J_\sigma$ has rows $(1, 0, 0)$, $(y, x, 0)$ and $(-3y - 2xz, -3x, -x^2)$, so $\det J_\sigma = -x^3$. The matrix $J_H$ has rows

$$
\Bigl(-\frac{2P}{x^3}, \frac{P_a}{x^2}, \frac{P_c}{x^2}\Bigr), \qquad \Bigl(-\frac{Q}{x^2}, \frac{Q_a}{x}, \frac{Q_c}{x}\Bigr), \qquad (c, 0, x),
$$

where $P_a$ is the partial derivative in $a$, and so on. Multiply the first row by $x^3$ and the second by $x^2$, then take out a factor $x$ from the second and the third column. This gives $\det J_H = x^{-5} \cdot x^2 \cdot \Delta = x^{-3} \Delta$, where

$$
\Delta = \det \begin{pmatrix} -2P & P_a & P_c \\ -Q & Q_a & Q_c \\ c & 0 & 1 \end{pmatrix}.
$$

By the chain rule $\det J_F = \det J_H \cdot \det J_\sigma = -\Delta$. Now $P_a = 2a + 3 - 3u^2 c$, $P_c = -u^3$, $Q_a = 4 - 6uc$ and $Q_c = -3u^2$. Expand $\Delta$ along its last row:

$$
\Delta = c\,(P_a Q_c - P_c Q_a) + (Q P_a - 2 P Q_a).
$$

The first bracket is $-3u^2(2a+3) + 9u^4 c + 4u^3 - 6u^4 c = -(2a + 5) u^2 + 3 u^4 c$, since $4u - 3(2a + 3) = -(2a + 5)$. In the second bracket the terms free of $c$ are $2(2a+3)^2 - 8u(a+2) = 2$, the terms in $c$ are $u^2 c\,\bigl(12(a+2) + 8u - 9(2a+3)\bigr) = (2a + 5) u^2 c$, and the terms in $c^2$ are $9u^4 c^2 - 12 u^4 c^2 = -3u^4 c^2$. So

$$
\Delta = -(2a+5) u^2 c + 3u^4 c^2 + 2 + (2a+5) u^2 c - 3u^4 c^2 = 2,
$$

and $\det J_F = -2$. Both sides are polynomials, so the identity holds in $k[x, y, z]$.
:::

A computer algebra system confirms the determinant in a second: expand the $3 \times 3$ determinant of the partial derivatives of @eq:weya-keller-counterexample. Replacing $F_1$ by $-\frac12 F_1$ gives a map with $\det J_F = 1$ that is still not injective.

## The Dixmier conjecture fails for n at least 3

::: corollary cor:weya-dixmier-fails (Counterexamples for every n at least 3) {lean="none: Mathlib has no Weyl algebra"}
Let $k$ be a field of characteristic $0$ and $n \geq 3$. Let $F$ be the map of @thm:weya-keller-counterexample, and let $F^{(n)} = (F_1, F_2, F_3, x_4, \dots, x_n)$. Then:

1. $F^{(n)}$ is a Keller map of $k^n$ with no polynomial inverse, so the Jacobian conjecture in dimension $n$ fails over $k$;
2. the endomorphism $\varphi = \varphi_{F^{(n)}}$ of $A_n(k)$ is injective and not onto, and at least one of $x_1, x_2, x_3$ is not in its image. So the Dixmier conjecture for $A_n(k)$ fails.
:::

::: proof
The coefficients of $F$ are rational numbers, and $\mathbb{Q} \subseteq k$ since $k$ has characteristic $0$. So $F^{(n)}$ is a polynomial map of $k^n$. Its Jacobian matrix is block diagonal, with $J_F$ and the identity matrix of size $n - 3$ as blocks, so $\det J_{F^{(n)}} = -2$. The three points of @thm:weya-keller-counterexample, followed by $n - 3$ zeros, have the same image under $F^{(n)}$. So $F^{(n)}$ is not injective and has no polynomial inverse. This proves (1).

By @thm:weya-dixmier-jacobian, $\varphi$ exists and is not onto, and it is injective by @thm:weya-simple. For the last claim, note that $\varphi(x_l) = x_l$ for $l \geq 4$. Suppose that also $x_1, x_2, x_3$ lie in the image, so that $x_l = \varphi(G_l)$ with $G_l \in A_n(k)$ for every $l$. Then $\varphi([G_l, x_j]) = [x_l, F^{(n)}_j] = 0$ for all $j$, and $\varphi$ is injective, so $G_l$ commutes with every $x_j$. By the description of the centralizer in the proof of @thm:weya-dixmier-jacobian, $G_l$ is a polynomial, and $x_l = G_l(F^{(n)})$. The paragraph of that proof that defines $\alpha$ and $\beta$ now gives a polynomial inverse of $F^{(n)}$, which contradicts (1).
:::

The proof of @thm:weya-dixmier-jacobian works only from the polynomial side. It does not tell us which element of $A_3(k)$ is missing from the image, and no simple description of the image is known to us.

## What remains open

The converse of @thm:weya-dixmier-jacobian holds with a shift of dimension. Over a field of characteristic $0$, the Jacobian conjecture in dimension $2n$ implies the Dixmier conjecture for $A_n$. Tsuchimoto proved this [@tsuchimoto2005, Corollary 7.3], and Belov-Kanel and Kontsevich gave a second proof [@belovkanelkontsevich2007]. Both proofs reduce to fields of characteristic $p$, where $A_n$ has a large center. Before 2026 the two families of conjectures, taken over all $n$, were therefore equivalent.

The counterexample changes the picture. For $n \geq 3$ both conjectures are false. For $n \geq 2$ the hypothesis of the converse, the Jacobian conjecture in dimension $2n \geq 4$, is false, so the converse says nothing about $A_2$. In December 2026 three questions are open [@kanelbelovfedorov2026, Section 1.1]: the Jacobian conjecture in dimension $2$, the Dixmier conjecture for $A_1$, and the Dixmier conjecture for $A_2$. They are linked: the Dixmier conjecture for $A_2$ implies the Jacobian conjecture in dimension $2$ by @thm:weya-dixmier-jacobian, and the Jacobian conjecture in dimension $2$ implies the Dixmier conjecture for $A_1$ by the result of Tsuchimoto. Kanel-Belov and Fedorov note that no counterexample for $A_2$ has been announced. Zheglov has posted a proof of the Dixmier conjecture for $A_1$ [@zheglov2024]; it was not refereed in December 2026. @fig:weya-dixmier shows these links.

::: figure fig:weya-dixmier {fig=a18-weya-dixmier width=0.8}
The Jacobian conjecture $\mathrm{JC}_n$ and the Dixmier conjecture $\mathrm{DC}_n$ for $n = 1, 2, 3, 4$. A vertical arrow $\mathrm{DC}_n \Rightarrow \mathrm{JC}_n$ is @thm:weya-dixmier-jacobian. A slanted arrow $\mathrm{JC}_{2n} \Rightarrow \mathrm{DC}_n$ is the theorem of Tsuchimoto. $\mathrm{JC}_1$ is true. The statements for $n \geq 3$ are false, by @cor:weya-dixmier-fails. $\mathrm{JC}_2$, $\mathrm{DC}_1$ and $\mathrm{DC}_2$ are open in December 2026.
:::

::: check chk:weya-dixmier
1. Let $F(x, y) = (x, y + x^2)$, a map of $k^2$. Find $\det J_F$, the elements $D_1, D_2$ of $A_2(k)$, and the inverse of $F$. Check that $[D_1, F_2] = 0$.
2. Show that the map $F$ of @thm:weya-keller-counterexample satisfies $F(-x, -y, z) = (F_1, -F_2, -F_3)(x, y, z)$.
3. Why does a counterexample to the Jacobian conjecture in dimension $3$ give one in dimension $4$, but not one in dimension $2$?
:::
