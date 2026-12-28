---
title: Finite duality and Frobenius algebras
---

The algebra $K^G$ of functions on a finite group is the dual space of $K[G]$: a function on $G$ is a linear form on $K[G]$. Its product comes from the coproduct of $K[G]$, and its coproduct comes from the product. Does each finite-dimensional Hopf algebra have such a partner?

## The dual Hopf algebra

Let $H$ be a finite-dimensional Hopf algebra with the [[dual-space|dual space]] $H^*$. For $f, f' \in H^*$ let $f \otimes f'$ be the form $x \otimes y \mapsto f(x) f'(y)$ on $H \otimes H$. This identifies $H^* \otimes H^*$ with $(H \otimes H)^*$, since it sends a product of dual bases to a dual basis.

::: theorem thm:hpfm-dual (The dual of a Hopf algebra)
Let $H$ be a finite-dimensional Hopf algebra. Then $H^*$ is a Hopf algebra with the product, coproduct and antipode
$$ (f f')(x) = \sum f(x_1) f'(x_2) , \qquad \Delta(f)(x \otimes y) = f(xy) , \qquad S(f) = f \circ S , $$ {#eq:hpfm-dual}
the unit $\varepsilon$ and the counit $f \mapsto f(1)$. The evaluation $H \to H^{**}$ is an isomorphism of Hopf algebras. $H^*$ is commutative exactly if $H$ is cocommutative.
:::

::: proof
Two elements of $H^* \otimes H^* \otimes H^*$ are equal if they have the same values on all $x \otimes y \otimes z$. So we evaluate each axiom. If $\Delta(f) = \sum f_1 \otimes f_2$, then @eq:hpfm-dual says $f(xy) = \sum f_1(x) f_2(y)$.

- *Algebra.* The product is the convolution of $\operatorname{Hom}(H, K)$ with the unit $\varepsilon$ (@prop:hpfm-convolution).
- *Coalgebra.* Both sides of the coassociative law have the value $f(xyz)$. The counit laws are $\sum f_1(1) f_2(x) = f(1x) = f(x)$ and $\sum f_1(x) f_2(1) = f(x)$.
- *Bialgebra.* By the axioms of $H$, the value of $\Delta(f f')$ on $x \otimes y$ is
$$ \begin{aligned} (f f')(xy) &= \sum f(x_1 y_1) f'(x_2 y_2) = \sum f_1(x_1) f_2(y_1) f'_1(x_2) f'_2(y_2) \\ &= \sum (f_1 f'_1)(x) \, (f_2 f'_2)(y) , \end{aligned} $$
and this is the value of $\Delta(f) \Delta(f')$. The equation $\varepsilon(xy) = \varepsilon(x) \varepsilon(y)$ says that the unit $\varepsilon$ of $H^*$ is group-like. The counit respects products and units since $(f f')(1) = f(1) f'(1)$ and $\varepsilon(1) = 1$.
- *Antipode.* The value of $\sum S(f_1) f_2$ on $x$ is $\sum f_1(S(x_1)) f_2(x_2) = f\bigl( \sum S(x_1) x_2 \bigr) = \varepsilon(x) f(1)$. This is the counit of $f$ times the unit. The other equation is the same.

The evaluation sends $x$ to the form $f \mapsto f(x)$ and is bijective in finite dimension. The product of the images of $x$ and $y$ sends $f$ to $\sum f_1(x) f_2(y) = f(xy)$. The coproduct of the image of $x$ sends $f \otimes f'$ to $(f f')(x) = \sum f(x_1) f'(x_2)$. The image of $1$ is $f \mapsto f(1)$, the counit of $H^*$ and so the unit of $H^{**}$. The counit of $H^{**}$ is the value at the unit $\varepsilon$ of $H^*$, and for the image of $x$ this is $\varepsilon(x)$. So the evaluation is a map of bialgebras, and it respects $S$ by @thm:hpfm-antipode.

If $H$ is cocommutative, then $f f' = f' f$ by @eq:hpfm-dual. Conversely, let $H^*$ be commutative. Then $f \otimes f'$ has the same value on $\Delta(x)$ and on $\sigma(\Delta(x))$ for all $f$ and $f'$, so the two are equal.
:::

For $H = K[G]$ we get the Hopf algebra $K^G$ of @ex:hpfm-antipodes. For some groups the dual is again a group algebra. This explains the isomorphism with $\mathbb{C}^4$ in @sec:hpfm-opening.

::: proposition prop:hpfm-fourier (The characters of a finite abelian group)
Let $G$ be a finite abelian group with $|G|$ different homomorphisms $G \to K^\times$. They form a group $\widehat{G}$ under the product of functions. The map
$$ K[G] \to K^{\widehat{G}} , \qquad g \mapsto (\chi \mapsto \chi(g)) , $$
is an isomorphism of Hopf algebras, and so is the linear map $K[\widehat{G}] \to K^G$ with $\chi \mapsto \chi$.
:::

::: proof
Let $f \in K^G$. Then $\Delta(f) = f \otimes f$ means $f(gh) = f(g) f(h)$, and the counit condition is $f(1) = 1$. So the group-like elements of $K^G$ are the homomorphisms $G \to K^\times$. By @prop:hpfm-grouplike they are independent. There are $|G| = \dim K^G$ of them, so $\widehat{G}$ is a basis of $K^G$. The map $K[\widehat{G}] \to K^G$ is bijective, and it respects products. It respects coproducts and counits, since $\chi$ is group-like on both sides. So it is an isomorphism of Hopf algebras. Its dual is an isomorphism from $(K^G)^* \cong K[G]$ to $K[\widehat{G}]^* = K^{\widehat{G}}$, and it sends $g$ to the function $\chi \mapsto \chi(g)$.
:::

For $\mathbb{Z}/4$ over $\mathbb{C}$ this is the map $F$ of @sec:hpfm-opening. The algebra $K^{\widehat{G}}$ depends only on the number $|G|$. The group $\widehat{G}$ is needed for its coproduct.

## Algebras that are their own dual

The matrix algebra has a coproduct $\Delta(e_{ij}) = \sum_k e_{ik} \otimes e_{kj}$ that does not fit the product as in a bialgebra. Does it fit in another way? For $a, b \in M_n(K)$ one finds $\Delta(ab) = a \Delta(b) = \Delta(a) b$, where $a(u \otimes v) b = au \otimes vb$. This is the subject of the rest of the section.

::: definition def:hpfm-frobenius (Frobenius algebra)
A **Frobenius algebra** is a finite-dimensional algebra $A$ with a linear form $\tau \colon A \to K$ whose kernel contains no left ideal except 0.
:::

The dual space $A^*$ is a left module over $A$ with $(af)(x) = f(xa)$. A map of modules $\Phi \colon A \to A^*$ is determined by $\tau = \Phi(1)$, since $\Phi(a) = a \tau$ is the form $x \mapsto \tau(xa)$.

::: theorem thm:hpfm-frobenius (Three descriptions of a Frobenius algebra)
Let $A$ be a finite-dimensional algebra and $\tau \colon A \to K$ a linear form. The following are equivalent.

1. The kernel of $\tau$ contains no left ideal except 0.
2. The map of modules $A \to A^*$, $a \mapsto a \tau$, is an isomorphism.
3. There is a coproduct $\Delta$ on $A$ with the counit $\tau$ such that $\Delta(ab) = a \Delta(b) = \Delta(a) b$ for all $a, b \in A$.
:::

::: proof
*1 and 2 are equivalent.* An element $a$ is in the kernel of $a \mapsto a \tau$ exactly if $\tau(xa) = 0$ for all $x$, that is, if the left ideal $Aa$ lies in $\ker \tau$. So 1 says that the map is injective. Since $\dim A = \dim A^*$, this means bijective.

*From 3 to 1.* Let $\Delta(1) = \sum_i u_i \otimes v_i$, and let $a$ be in a left ideal $L$ with $\tau(L) = 0$. Then $\Delta(a) = \Delta(1) a = \sum_i u_i \otimes v_i a$. By the counit law $a = \sum_i u_i \tau(v_i a)$. This is 0, since $v_i a \in L$.

*From 2 to 3.* The bilinear form $(x, y) \mapsto \tau(xy)$ has the property that only $y = 0$ satisfies $\tau(xy) = 0$ for all $x$. So it is nondegenerate. Take a basis $v_1, \dots, v_n$ of $A$ and the basis $u_1, \dots, u_n$ with $\tau(v_i u_j) = \delta_{ij}$. For all $a \in A$
$$ a = \sum_i u_i \, \tau(v_i a) , \qquad a = \sum_i \tau(a u_i) \, v_i , $$ {#eq:hpfm-dual-bases}
since the first equation holds for $a = u_j$ and the second one for $a = v_j$. Let $c = \sum_i u_i \otimes v_i$. We claim that $ac = ca$. Use the first formula for $a u_i$ and then the second one for $v_j a$:
$$ ac = \sum_i a u_i \otimes v_i = \sum_{i, j} u_j \, \tau(v_j a u_i) \otimes v_i = \sum_j u_j \otimes v_j a = ca . $$
Define $\Delta(a) = ac = ca$. Then $\Delta(ab) = a(bc) = a \Delta(b)$ and $\Delta(ab) = (ca) b = \Delta(a) b$. The counit laws are @eq:hpfm-dual-bases. For the coassociative law, both sides are maps that respect multiplication by $a$ from the left on the first factor. So it is enough to compare them at 1:
$$ \sum_i \Delta(u_i) \otimes v_i = \sum_i c u_i \otimes v_i = \sum_{i, j} u_j \otimes v_j u_i \otimes v_i = \sum_j u_j \otimes v_j c = \sum_j u_j \otimes \Delta(v_j) . $$
:::

In @fig:hpfm-frobenius the two equations are three pictures of one shape.

::: figure fig:hpfm-frobenius {fig=f14-hpfm-frobenius width=0.95}
The Frobenius law $a \Delta(b) = \Delta(ab) = \Delta(a) b$. A strand between a coproduct and a product can slide from one side to the other. All three pictures have the same connected shape, with two ends above and two ends below.
:::

::: example ex:hpfm-frobenius (Three Frobenius algebras)
1. *Matrices.* Let $\tau$ be the trace on $M_n(K)$. The bases $v_{ij} = e_{ij}$ and $u_{ij} = e_{ji}$ satisfy $\tau(v_{ij} u_{kl}) = \delta_{ik} \delta_{jl}$. So $c = \sum_{i, j} e_{ji} \otimes e_{ij}$, and $\Delta(e_{ij}) = e_{ij} c = \sum_k e_{ik} \otimes e_{kj}$. The trace does not respect products for $n \ge 2$, since $\tau(e_{12} e_{21}) = 1$ and $\tau(e_{12}) = 0$. So this is not a bialgebra.
2. *Group algebras.* Let $\tau(g) = 1$ for $g = 1$ and $\tau(g) = 0$ for $g \neq 1$. The basis $g^{-1}$ is dual to the basis $g$, and $\Delta(h) = \sum_g h g^{-1} \otimes g$. This is not the coproduct $h \otimes h$.
3. *Truncated polynomials.* Let $A = K[x]/(x^n)$, and let $\tau$ take the coefficient of $x^{n - 1}$. A nonzero ideal contains $x^{n - 1}$, so condition 1 holds. Here $\Delta(1) = \sum_i x^i \otimes x^{n - 1 - i}$. For $n = 2$ this is $\Delta(1) = x \otimes 1 + 1 \otimes x$ with $\tau(a + bx) = b$, and $\mu(\Delta(1)) = 2x$.
:::

Not each algebra is of this kind. In $A = K[x, y]/(x^2, xy, y^2)$ each subspace of the plane spanned by $x$ and $y$ is an ideal. The kernel of a linear form has dimension at least 2 in the space $A$ of dimension 3, so it meets this plane in a nonzero ideal.

The axioms of condition 3 are pictures again, so a *Frobenius monoid* makes sense in each monoidal category, without a symmetry. Each finite-dimensional Hopf algebra is also a Frobenius algebra, and Chapter 9 proves this.

::: check chk:hpfm-frobenius
1. What is the dual basis of $1, x, x^2$ for $\tau$ on $K[x]/(x^3)$?
2. Is the form $\tau(a + bx) = a$ on $K[x]/(x^2)$ a Frobenius form?
3. For which $x \in K^G$ is $\Delta(x) = x \otimes x$, if $G$ is the symmetric group $S_3$ and $K = \mathbb{C}$?
:::
