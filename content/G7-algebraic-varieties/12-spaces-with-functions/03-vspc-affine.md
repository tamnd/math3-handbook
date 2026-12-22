---
title: Affine varieties without equations
---

A closed subset of $\mathbb{A}^n$ and its image under a change of coordinates are different sets, but they are the same space with functions. From now on an *affine variety* is a space with functions that is isomorphic to a closed subset of some $\mathbb{A}^n$ with its regular functions. Its ring is $k[X] = \mathcal{O}_X(X)$. In Chapter 1 the equations came first and the ring second. We can now start with the ring.

::: theorem thm:vspc-affine (Affine varieties and their rings)
Let $A$ be a [[affine-algebra|affine algebra]] over $k$ without nilpotent elements other than $0$.

1. There is an affine variety $X$ with an isomorphism $\alpha : A \to k[X]$ of $k$-algebras.
2. Let $\alpha' : A \to k[X']$ be another isomorphism of this kind. Then there is exactly one isomorphism $\theta : X' \to X$ with $\theta^* \circ \alpha = \alpha'$.
3. The variety $X$ is found again from its ring $A = k[X]$. The map $p \mapsto \mathfrak{m}_p = \{ f \in A : f(p) = 0 \}$ is a bijection from $X$ to the set of the maximal ideals of $A$. The closed sets correspond to the sets $\{ \mathfrak{m} : \mathfrak{m} \supseteq J \}$ for ideals $J$ of $A$. The value $f(p)$ is the only $c \in k$ with $f - c \in \mathfrak{m}_p$. A function on an open set $U$ is regular exactly when it is, near each point of $U$, a quotient $a/h$ with $a, h \in A$ and $h$ without a zero there.
:::

::: proof
1. Choose generators $a_1, \dots, a_n$ of $A$, and let $I$ be the kernel of the homomorphism $k[x_1, \dots, x_n] \to A$, $x_i \mapsto a_i$. Then $k[x_1, \dots, x_n]/I \cong A$. Since $A$ has no nilpotent elements other than $0$, the ideal $I$ is a radical ideal. Let $X = V(I) \subseteq \mathbb{A}^n$. By the Nullstellensatz the polynomials that vanish on $X$ are the elements of $I$, so $k[X] = k[x_1, \dots, x_n]/I \cong A$.
2. We may take $X$ and $X'$ as closed subsets of affine spaces. By @prop:vspc-to-affine there is exactly one morphism $\theta : X' \to X$ with $\theta^* = \alpha' \circ \alpha^{-1}$, and exactly one morphism $\eta : X \to X'$ with $\eta^* = \alpha \circ \alpha'^{-1}$. Then $(\theta \circ \eta)^* = \eta^* \circ \theta^*$ is the identity of $k[X]$. By uniqueness $\theta \circ \eta$ is the identity of $X$, and in the same way $\eta \circ \theta$ is the identity of $X'$.
3. The bijection is part 3 of @thm:avar-dictionary. A closed set is $V(J)$ for an ideal $J$ of $A$, and $p \in V(J)$ means $J \subseteq \mathfrak{m}_p$. The function $f - f(p)$ vanishes at $p$. If $f - c$ vanishes at $p$ too, then $c = f(p)$. The last statement is @thm:mrat-affine-regular on the principal open sets.
:::

So we may say "the affine variety with the ring $A$". Its points are the maximal ideals of $A$, and we do not choose generators. A homomorphism $A \to B$ gives a morphism from the variety of $B$ to the variety of $A$, and composition is preserved.

::: example ex:vspc-conic-ring (One ring, two sets of equations)
Let $A = k[s^2, st, t^2] \subseteq k[s, t]$. With the three generators $s^2$, $st$, $t^2$ the variety is the cone $xz = y^2$ in $\mathbb{A}^3$. We can add the generator $s^2 + t^2$, which is not needed. Then the variety is the set $xz = y^2$, $w = x + z$ in $\mathbb{A}^4$. The two sets are different, and the isomorphism of part 2 is the projection that forgets $w$.
:::

## When is an open set affine?

An open subset of an affine variety is a space with functions, and it may be affine again. For $f \in k[X]$ the set $D(f)$ is affine with the ring $k[X]_f$ (@prop:mrat-affine-basis). There is a test for any space.

::: proposition prop:vspc-affine-test (A test for affine spaces)
Let $U$ be a space with functions such that $A = \mathcal{O}_U(U)$ is an affine algebra. Let $Y$ be the affine variety with the ring $A$, and let $\varepsilon : U \to Y$ be the morphism that belongs to the identity $A \to \mathcal{O}_U(U)$ by @prop:vspc-to-affine. Then $U$ is affine if and only if $\varepsilon$ is an isomorphism.
:::

::: proof
A ring of functions with values in a field has no nilpotent elements other than $0$, so $Y$ exists. If $\varepsilon$ is an isomorphism, then $U$ is affine. If $U$ is affine, then $U$ and $Y$ are affine varieties and $\varepsilon^*$ is an isomorphism of their rings. So $\varepsilon$ is an isomorphism by part 2 of @thm:vspc-affine.
:::

For the plane without the origin, $\mathcal{O}_U(U) = k[x, y]$ by @prop:mrat-punctured. So $Y = \mathbb{A}^2$, and $\varepsilon$ is the inclusion, which misses the origin. The ring sees the point that is not there. For $\mathbb{P}^1$ the ring is $k$, the variety $Y$ is one point, and $\varepsilon$ forgets everything. A space with too few functions is not affine, and it must be described on smaller pages.

::: check chk:vspc-affine
1. What is the affine variety with the ring $k \times k$? What are its maximal ideals?
2. Which affine variety has the ring $k[x, y]/(xy - 1)$, and which open subset of $\mathbb{A}^1$ is it isomorphic to?
3. Why is there no affine variety with the ring $k[x]/(x^2)$?
:::
