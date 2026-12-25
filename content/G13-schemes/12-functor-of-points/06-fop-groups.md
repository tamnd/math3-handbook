---
title: Group schemes
---

## Groups for every test scheme

The circle and $\operatorname{GL}_n$ give a group for each ring. The points of the spaces do not form a group in a useful way, so we put the group on the functor.

::: definition def:fop-group-scheme (Group scheme)
A **group scheme** over $S$ is an $S$-scheme $G$ with a group structure on $G(T)$ for each $S$-scheme $T$ such that the maps $G(T) \to G(T')$ are homomorphisms. A *homomorphism of group schemes* $G \to H$ is an $S$-morphism such that all maps $G(T) \to H(T)$ are homomorphisms of groups.
:::

::: lean def:fop-group-scheme
:::

By the Yoneda lemma this is the same as three morphisms. The multiplications $G(T) \times G(T) \to G(T)$ form a natural map from the functor of $G \times_S G$ to $h_G$ (@eq:fpr-functor-base). So they come from one morphism $m : G \times_S G \to G$. The neutral elements come from a morphism $e : S \to G$, and the inverses from a morphism $G \to G$. The laws of a group become equalities of morphisms, for example $m \circ (m \times \operatorname{id}) = m \circ (\operatorname{id} \times m)$. If $S = \operatorname{Spec} k$, then by @thm:fop-rings it is enough to give the groups $G(A)$ for $k$-algebras $A$. For affine $G = \operatorname{Spec} B$ the morphism $m$ is a homomorphism $B \to B \otimes_k B$.

::: example ex:fop-groups (Four group schemes)
| Group scheme | Points in $A$ | Ring | Homomorphism of $m$ |
| --- | --- | --- | --- |
| $\mathbb{G}_a$ | $A$ with addition | $k[x]$ | $x \mapsto x \otimes 1 + 1 \otimes x$ |
| $\mathbb{G}_m$ | $A^\times$ | $k[x, x^{-1}]$ | $x \mapsto x \otimes x$ |
| $\operatorname{GL}_n$ | invertible matrices | $k[x_{ij}, 1/\det]$ | $x_{ij} \mapsto \sum_l x_{il} \otimes x_{lj}$ |
| the circle $C$ | $x^2 + y^2 = 1$ | $k[x, y]/(x^2 + y^2 - 1)$ | $x \mapsto x \otimes x - y \otimes y$, $y \mapsto x \otimes y + y \otimes x$ |

The determinant is a homomorphism $\operatorname{GL}_n \to \mathbb{G}_m$. The map $A^\times \to A^\times$, $a \mapsto a^2$, is a homomorphism $\mathbb{G}_m \to \mathbb{G}_m$.
:::

::: pitfall pit:fop-point-set (The set of points is not a group)
The points of the space $\mathbb{G}_a = \mathbb{A}^1_k$ have no useful addition. A point of $\mathbb{G}_a \times_k \mathbb{G}_a$ is more than a pair of points: over the pair of the two generic points lie the generic point of the plane and the generic points of infinitely many curves. The morphism $m$ sends the generic point of the plane to the generic point of $\mathbb{A}^1_k$, but it sends the generic point of the curve $x + y = 0$ to the point $0$. So a pair of points has no sum.
:::

## Kernels and roots of unity

For a homomorphism $f : G \to H$ the groups $\ker(G(T) \to H(T))$ are the values of the fibre product $G \times_H S$ of $f$ and $e : S \to H$. So the kernel of $f$ is again a group scheme, the closed fibre of $f$ over the neutral element if $H$ is separated.

::: definition def:fop-mu (Roots of unity) {lean="none: Mathlib has the group of roots of unity of one ring, but not the scheme"}
Let $n \ge 1$. The **scheme of n-th roots of unity** $\mu_n$ over $S$ is the kernel of $\mathbb{G}_m \to \mathbb{G}_m$, $a \mapsto a^n$. So
$$ \mu_n(A) = \{ a \in A : a^n = 1 \} , \qquad \mu_n = \operatorname{Spec} k[x]/(x^n - 1) \quad\text{for } S = \operatorname{Spec} k . $$ {#eq:fop-mu}
:::

The ring is free over $k$ with the basis $1, x, \dots, x^{n - 1}$. So $\mu_n$ is a flat family of $n$ points, counted with degrees and multiplicities. @fig:fop-mu shows $\mu_3$ over four prime numbers.

::: figure fig:fop-mu {fig=g13-fop-mu width=0.95}
The scheme $\mu_3$ over the primes $2$, $3$, $5$ and $7$. A program factored $x^3 - 1$. Over $2$ and $5$ there are a point of degree $1$ and a point of degree $2$, over $3$ there is one triple point, and over $7$ there are three points.
:::

::: example ex:fop-mu-two (Square roots of one)
The group $\mu_2(A)$ has $2, 2, 4, 2$ elements for $A = \mathbb{Z}/5, \mathbb{Z}/7, \mathbb{Z}/8, \mathbb{Z}/9$. In $\mathbb{Z}/8$ all four odd classes have the square $1$. The scheme $\mu_2 = \operatorname{Spec}\mathbb{Z}[x]/(x^2 - 1)$ is the union of the two sections $x = 1$ and $x = -1$, and they meet over the prime $2$.
:::

Let $p$ be a prime number and $k$ a ring in which $p = 0$. Then $(a + b)^p = a^p + b^p$ in every $k$-algebra. So the *Frobenius map* $a \mapsto a^p$ is a homomorphism $\mathbb{G}_a \to \mathbb{G}_a$. Its kernel is
$$ \alpha_p = \operatorname{Spec} k[x]/(x^p) , \qquad \alpha_p(A) = \{ a \in A : a^p = 0 \} . $$ {#eq:fop-alpha}
If $k$ is a field, then $\alpha_p(K)$ is the trivial group for each field $K$ over $k$. A group with one element looks boring, but the scheme $\alpha_p$ is not $\operatorname{Spec} k$: for instance $\alpha_p(k[\varepsilon]) \cong k$. The scheme $\mu_n$ exists over every base, but $\alpha_p$ exists only where $p = 0$.

## Smooth or not

Over a field of characteristic $p$ the scheme $\mu_p = \operatorname{Spec} k[x]/((x - 1)^p)$ is not reduced, so it is not smooth. The same is true for $\alpha_p$. In characteristic $0$ this cannot happen, by a theorem that has the name of Cartier.

::: theorem thm:fop-cartier (Cartier) {lean="none: stated here, not proved"}
Let $k$ be a field of characteristic $0$ and $G$ a group scheme that is locally of finite type over $k$. Then $G$ is smooth over $k$.
:::

For a proof see [@stacksproject2026, Tag 047N]. The idea is that after a base change to an algebraic closure of $k$ the translations move $e$ to every other closed point, so the sheaf of differentials is free, and in characteristic $0$ a free sheaf of differentials gives smoothness. So a system of polynomial equations over $\mathbb{Q}$ whose solutions form a group in every $\mathbb{Q}$-algebra defines a smooth scheme. No derivative has to be computed.

The tangent space $T_eG$ of a group scheme over $k$ is a vector space, and by @ex:fop-tangent-groups it consists of all matrices for $\operatorname{GL}_n$. The commutator of matrices comes from the group too, and it makes $T_eG$ a Lie algebra (A9).

::: check chk:fop-groups
1. Write the inverse of $\operatorname{GL}_2$ as a homomorphism of the ring $k[x_{ij}, 1/\det]$.
2. Is $a \mapsto 1 + a$ a homomorphism $\alpha_2 \to \mu_2$ over $\mathbb{F}_2$? Test it on $A = \mathbb{F}_2[s, t]/(s^2, t^2)$.
3. For which primes $p$ is the fibre of $\mu_6$ over $p$ reduced?
4. Find $T_1\mu_n$ over a field $k$. When is it not $0$?
:::
