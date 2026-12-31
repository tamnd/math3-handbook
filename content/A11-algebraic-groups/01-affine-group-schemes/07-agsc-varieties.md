---
title: Smooth groups and varieties
---

Over an algebraically closed field a smooth group scheme is determined by its group of points. This lets the rest of the book work with varieties: from Chapter 2 on, an algebraic group is a variety with a group law. In this section we prove this, and we attach to every algebraic group scheme a smooth one with the same points.

In this section $k$ is algebraically closed. An *affine algebraic group* over $k$ is an affine variety $X$ with a group structure for which the multiplication $m \colon X \times X \to X$ and the inverse $i \colon X \to X$ are polynomial maps. A homomorphism of affine algebraic groups is a polynomial map that is a homomorphism of groups.

## Functions on a reduced algebra

The key fact is that a function on a reduced algebra is fixed by its values at points. Let $A$ be a reduced finitely generated $k$-algebra, and write $A = P/J$ with $P = k[x_1, \dots, x_N]$. Since $A$ is reduced, $J$ is a radical ideal. Let $X = V(J) \subseteq k^N$. By @prop:nlst-varieties, $J = I(X)$, so $A$ is the [[coordinate-ring|coordinate ring]] $k[X]$. A homomorphism $A \to k$ is fixed by the values $a_i$ of the $x_i$, and such a homomorphism exists exactly when all elements of $J$ vanish at $a$. So the points of $X$ are the homomorphisms $A \to k$. If $f \in A$ vanishes at every point of $X$, then a representative of $f$ lies in $I(V(J)) = \operatorname{rad} J = J$ by @thm:nlst-strong, so $f = 0$. Hence two elements of $A$ with the same values at all points are equal.

The same holds for $A \otimes A$ and $A \otimes A \otimes A$. By @prop:avar-product-ring the map $\tau$ with $\tau(f \otimes f')(x, y) = f(x)f'(y)$ is an isomorphism $A \otimes A \cong k[X \times X]$, and in the same way $A^{\otimes 3} \cong k[X \times X \times X]$. So an element of $A^{\otimes r}$ is fixed by its values at the points of $X^r$ for $r \leq 3$. The product map $A \otimes A \to A$ becomes the restriction to the diagonal, $\tau(f \otimes f')(x, x) = f(x)f'(x)$.

## Points and group schemes

::: theorem thm:agsc-points (Smooth group schemes are varieties) {lean="none: Mathlib has no affine varieties over an algebraically closed field as sets of points with polynomial maps, so this equivalence is not there"}
Let $k$ be algebraically closed. The functor $G \mapsto G(k)$ is an equivalence from the category of smooth algebraic group schemes over $k$ to the category of affine algebraic groups over $k$. Under it $\mathcal{O}(G) = k[G(k)]$, and a homomorphism $\varphi$ goes to the polynomial map with the pullback $\varphi^*$.
:::

*Plan of the proof.* A smooth $G$ has a reduced algebra, so its algebra is the coordinate ring of the variety $G(k)$, and $\Delta$ and $S$ are the pullbacks of the multiplication and the inverse. Conversely the coordinate ring of an affine algebraic group gets $\Delta$, the counit and $S$ as pullbacks. Each Hopf axiom is an equality of functions on $X^r$, so we check it at points. Morphisms match by the pullback bijection of G7.

::: proof
*From group schemes to varieties.* Let $G$ be smooth with $A = \mathcal{O}(G)$. Since $k = \overline{k}$, the algebra $A$ is reduced, and by the first part of this section $X = G(k)$ is an affine variety with $k[X] = A$. Let $g, h \in X$ and $f \in A$. By @eq:tnag-group-law the product $gh$ is the map $f \mapsto \sum f_1(g)f_2(h)$, where $\Delta(f) = \sum f_1 \otimes f_2$. So
$$ f(gh) = \tau(\Delta(f))(g, h) , \qquad f(g^{-1}) = S(f)(g) . $$
For $f = x_j$ this shows that the coordinates of $gh$ and of $g^{-1}$ are polynomials in those of $g$ and $h$. So $m$ and $i$ are polynomial maps with $m^* = \tau \circ \Delta$ and $i^* = S$, and $X$ is an affine algebraic group. A homomorphism $\varphi \colon G \to H$ gives the group homomorphism $\varphi(k)$, $g \mapsto g \circ \varphi^*$. It is the polynomial map whose pullback is $\varphi^*$ by @thm:avar-pullback.

*From varieties to group schemes.* Let $X$ be an affine algebraic group, and $A = k[X]$, a reduced finitely generated algebra. Define algebra homomorphisms
$$ \Delta = \tau^{-1} \circ m^* \colon A \to A \otimes A , \qquad \varepsilon(f) = f(e) , \qquad S = i^* . $$
So $\Delta(f)$ is the element with the values $f(xy)$ at $(x, y)$, and $S(f)$ is the function $x \mapsto f(x^{-1})$. We check the axioms at points, as the first part of this section allows.

1. Coassociativity: $(\Delta \otimes \mathrm{id})\Delta(f)$ and $(\mathrm{id} \otimes \Delta)\Delta(f)$ take the values $f((xy)z)$ and $f(x(yz))$ at $(x, y, z)$. These are equal by the associative law of $X$.
2. Counit: $(\mathrm{id} \otimes \varepsilon)\Delta(f)$ takes the value $f(xe) = f(x)$ at $x$, and $(\varepsilon \otimes \mathrm{id})\Delta(f)$ takes $f(ex) = f(x)$.
3. Antipode: with $\Delta(f) = \sum f_1 \otimes f_2$, the element $\sum S(f_1)f_2$ takes at $x$ the value $\sum f_1(x^{-1})f_2(x) = f(x^{-1}x) = f(e)$, which is the value of $\varepsilon(f)1$. The other antipode law follows from $f(xx^{-1}) = f(e)$ in the same way.

So $A$ is a commutative Hopf algebra. By part 1 of @thm:tnag-hopf it is the algebra of an affine group scheme $G_X$, which is algebraic, and smooth because $A$ is reduced. Its points over $k$ are the homomorphisms $A \to k$, which are the evaluations at the points of $X$. Their product is $f \mapsto (\mathrm{ev}_x \otimes \mathrm{ev}_y)\Delta(f) = f(xy)$, the evaluation at $xy$. So $G_X(k) = X$ as groups.

*Morphisms.* Let $G$ and $H$ be smooth, with $X = G(k)$ and $Y = H(k)$. By part 3 of @thm:tnag-hopf the homomorphisms $G \to H$ are the homomorphisms of Hopf algebras $\alpha \colon k[Y] \to k[X]$. By @thm:avar-pullback the algebra homomorphisms $\alpha$ are the pullbacks $\varphi^*$ of the polynomial maps $\varphi \colon X \to Y$. The condition $\Delta_X \circ \varphi^* = (\varphi^* \otimes \varphi^*) \circ \Delta_Y$ says at the point $(x, y)$ that $f(\varphi(xy)) = f(\varphi(x)\varphi(y))$ for all $f$, that is, that $\varphi$ is a homomorphism. A homomorphism also satisfies $\varphi(e) = e$ and $\varphi(x^{-1}) = \varphi(x)^{-1}$, which are the conditions for $\varepsilon$ and $S$. So the functor is bijective on morphisms. Every affine algebraic group $X$ is $G_X(k)$, so the functor is an equivalence.
:::

The theorem fails without smoothness. The groups $\mu_p$, $\alpha_p$ and $\mathrm{GL}_{n,(r)}$ of Section 1.3 all have one point over $k$. They are not trivial: their algebras have the dimensions $p$, $p$ and $p^{rn^2}$.

## The reduced subgroup

::: proposition prop:agsc-reduced (The reduced subgroup scheme) {lean="none: Mathlib has the nilradical, but no statement that it is a Hopf ideal of the Hopf algebra of a group scheme"}
Let $k$ be algebraically closed, $G$ an algebraic group scheme, $A = \mathcal{O}(G)$ and $N$ the [[nilradical]] of $A$. Then $N$ is a Hopf ideal. The closed subgroup scheme $G_{\mathrm{red}} = V(N)$ is smooth, and $G_{\mathrm{red}}(R) = G(R)$ for every reduced $k$-algebra $R$. In particular $G_{\mathrm{red}}(k) = G(k)$.
:::

::: proof
The algebra $A/N$ is reduced and finitely generated. By the first part of this section it is $k[X]$ for an affine variety $X$, and $(A/N) \otimes (A/N) \cong k[X \times X]$ is reduced. The composite $A \to A \otimes A \to (A/N) \otimes (A/N)$ of $\Delta$ and the quotient map is a homomorphism. It sends nilpotent elements to nilpotent elements, so it kills $N$. The kernel of the quotient map is $N \otimes A + A \otimes N$, so $\Delta(N) \subseteq N \otimes A + A \otimes N$. The counit sends $N$ into the reduced ring $k$, so $\varepsilon(N) = 0$. The antipode is a homomorphism of the commutative algebra $A$ (@thm:hpfm-antipode), so $S(N) \subseteq N$. Hence $N$ is a Hopf ideal, and $V(N)$ is a closed subgroup scheme with the algebra $A/N$ by @prop:tnag-closed. It is smooth, since $A/N$ is reduced and $k = \overline{k}$. A homomorphism $A \to R$ into a reduced ring kills $N$, so $G_{\mathrm{red}}(R) = G(R)$.
:::

::: example ex:agsc-reduced (Reduced subgroups)
For $\mu_p$ in characteristic $p$ the nilradical of $k[x]/(x^p - 1)$ is $(x - 1)$, since $(x - 1)^p = 0$ and the quotient is $k$. So $(\mu_p)_{\mathrm{red}}$ is the trivial group. In the same way $(\alpha_p)_{\mathrm{red}}$ and $(G_{(r)})_{\mathrm{red}}$ are trivial, by @eq:agsc-frobenius-kernel. By @thm:agsc-points, $G \mapsto G_{\mathrm{red}}$ replaces each algebraic group scheme by the affine algebraic group $G(k)$.
:::

::: check chk:agsc-varieties
1. Write $m^*$ and $i^*$ for the affine algebraic group $k^\times = \mathbb{G}_m(k)$, and compare with @prop:agsc-examples.
2. Which Hopf axiom corresponds to the law $x \cdot e = x$ in the proof of @thm:agsc-points?
3. Find $G_{\mathrm{red}}$ for $G = \mathrm{GL}_{n,(1)}$, and its group of points.
:::
