---
title: The conjugacy theorem
---

From here on $G$ is a compact connected Lie group, and $T$ is a maximal torus of $G$ with the Weyl group $W$.

::: theorem thm:mtor-conjugacy (Maximal tori are conjugate) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Let $G$ be a compact connected Lie group and $T$ a maximal torus of $G$.

1. Each element of $G$ is conjugate to an element of $T$.
2. If $T'$ is another maximal torus of $G$, then $T' = gTg^{-1}$ for some $g \in G$.
:::

For $U(n)$ part 1 is the spectral theorem: each unitary matrix has an orthonormal basis of eigenvectors. For $SO(m)$ it is @prop:mtor-angles. For the general case we need a proof without eigenvectors. We look at all conjugates at once, with the map
$$ q \colon G/T \times T \to G , \qquad q(gT, t) = gtg^{-1} . $$ {#eq:mtor-q}
Both sides have the dimension $\dim G$. We show that $q$ has the degree $|W|$. A map whose degree is not $0$ is onto.

::: proof
If $T = G$, then part 1 holds, and a maximal torus $T'$ is contained in $T$, so $T' = T$. This covers the trivial group too. So let $T \ne G$.

*The map.* For $s \in T$ we have $(gs)t(gs)^{-1} = gtg^{-1}$, so $q$ is well defined. The map $G \times T \to G$, $(g, t) \mapsto gtg^{-1}$, is smooth, and $G \to G/T$ is a submersion (@thm:gsub-quotient), so $q$ is smooth. The spaces $G/T \times T$ and $G$ are compact and connected.

*The derivative.* Take a scalar product on $\mathfrak{g}$ that $\operatorname{Ad}(G)$ keeps (@thm:lhaa-averaging). Let $\mathfrak{m}$ be the orthogonal complement of $\mathfrak{t}$. Since $\operatorname{Ad}(T)$ keeps $\mathfrak{t}$, it keeps $\mathfrak{m}$. For a fixed $g$ the map $X \mapsto \frac{d}{ds}\big|_{s=0} g\exp(sX)T$ is an isomorphism from $\mathfrak{m}$ to the tangent space of $G/T$ at $gT$. Let $X \in \mathfrak{m}$ and $H \in \mathfrak{t}$, and consider the curve $(g\exp(sX)T, t\exp(sH))$. Its image under $q$, multiplied from the left by $(gtg^{-1})^{-1}$, is
$$ g\big( t^{-1}\exp(sX)t \cdot \exp(sH) \cdot \exp(-sX) \big)g^{-1} . $$
The derivative at $s = 0$ is
$$ \operatorname{Ad}(g)\big( (\operatorname{Ad}(t^{-1}) - 1)X + H \big) . $$ {#eq:mtor-dq}
So in these identifications $dq$ is a linear map of $\mathfrak{m} \oplus \mathfrak{t} = \mathfrak{g}$ to itself. The map $\operatorname{Ad}(g)$ is orthogonal, and $\det\operatorname{Ad}(g)$ is continuous on the connected group $G$, so it is $1$. The rest keeps $\mathfrak{m}$ and is the identity on $\mathfrak{t}$. Hence
$$ \det dq_{(gT, t)} = \det\big( (\operatorname{Ad}(t^{-1}) - 1)|_{\mathfrak{m}} \big) . $$ {#eq:mtor-jacobian}
It does not depend on $g$.

*The orientations.* Choose orientations of $\mathfrak{m}$ and of $\mathfrak{t}$, and give $\mathfrak{g} = \mathfrak{m} \oplus \mathfrak{t}$ the orientation of the sum. Left translations carry them to $T$ and to $G$. On $G/T$ we use the isomorphism of $\mathfrak{m}$ with the tangent space at $gT$. It depends on $g$. If we replace $g$ by $gs$ with $s \in T$, then
$$ gs\exp(uX)T = g\exp(u\operatorname{Ad}(s)X)T , $$
so the isomorphism changes by $\operatorname{Ad}(s)|_{\mathfrak{m}}$. Its determinant is $1$ or $-1$ and continuous in $s$. As $T$ is connected, it is $1$. So the orientation of the tangent space at $gT$ is well defined, and it varies continuously because $G \to G/T$ has smooth local sections. With these orientations the sign of $dq$ is the sign of @eq:mtor-jacobian.

*The sign at a generator.* Let $t$ be a topological generator of $T$ (@thm:mtor-kronecker). The map $\operatorname{Ad}(t^{-1})|_{\mathfrak{m}}$ is orthogonal, so its eigenvalues have the absolute value $1$. Suppose that it has the eigenvalue $1$, with $X \in \mathfrak{m}$. Then $\operatorname{Ad}(t^k)X = X$ for all $k$, so $\operatorname{Ad}(s)X = X$ for all $s \in T$, and $[H, X] = 0$ for all $H \in \mathfrak{t}$. As $\mathfrak{t}$ is maximal abelian (@prop:mtor-maximal), $X \in \mathfrak{t} \cap \mathfrak{m} = 0$. Suppose that it has the eigenvalue $-1$. Then $\operatorname{Ad}(t^{-2})$ has the eigenvalue $1$ on $\mathfrak{m}$. But $t^2$ is a topological generator too, so this is not possible. So all eigenvalues are nonreal, and they come in pairs $\mu, \bar\mu$. Hence $\dim G/T$ is even, and
$$ \det dq_{(gT, t)} = \prod (\mu - 1)(\bar\mu - 1) = \prod |\mu - 1|^2 > 0 , $$ {#eq:mtor-positive}
where the product runs over the pairs.

*The preimages of a generator.* Let $q(gT, s) = t$ with $s \in T$. Then $g^{-1}tg = s \in T$, so all powers of $t$ are in $gTg^{-1}$. This group is closed, so $T \subseteq gTg^{-1}$. As $T$ is maximal, the two are equal, and $g \in N(T)$. So the preimages of $t$ are the points $(nT, n^{-1}tn)$ with $nT \in W$, and there are $|W|$ of them. At each one the second component is again a topological generator of $T$, so the sign of $dq$ is $+1$ by @eq:mtor-positive. So $t$ is a regular value of $q$, and @prop:drc-degree-count gives
$$ \deg q = |W| \ge 1 . $$ {#eq:mtor-degree}
A map that is not onto has the degree $0$. So $q$ is onto, and this is part 1.

*Part 2.* Let $t'$ be a topological generator of $T'$. By part 1 $t' = gtg^{-1}$ with $t \in T$. So $t' \in gTg^{-1}$, and hence $T' \subseteq gTg^{-1}$. As $T'$ is maximal, $T' = gTg^{-1}$.
:::

The [[degree-of-smooth-map|degree]] is defined with the top cohomology of a compact connected oriented manifold. G4 states the theorem that is needed (@thm:drc-top-cohomology), and it takes one step of the proof from a book. The rest of the proof is complete here.

::: example ex:mtor-degree-two (The map $S^2 \times S^1 \to S^3$)
Let $G = SU(2)$ be the group of the unit quaternions, and $T$ the circle of the $\cos\theta + \sin\theta\,\mathbf{i}$. The map $gT \mapsto g\mathbf{i}g^{-1}$ identifies $G/T$ with the sphere $S^2$ of the pure unit quaternions (@thm:gsub-quotient, @prop:gsub-orbit). Then
$$ q(u, \theta) = \cos\theta + \sin\theta \; u . $$ {#eq:mtor-su2-map}
Each $x \in S^3$ with $x \ne \pm1$ has the two preimages $(u, \theta)$ and $(-u, -\theta)$. Both count with the sign $+1$, so the degree is $2 = |W|$. The points $1$ and $-1$ have whole spheres of preimages. @fig:mtor-degree shows the two preimages of one point.
:::

::: figure fig:mtor-degree {fig=g12-mtor-degree width=1.0}
The map $q \colon S^2 \times S^1 \to S^3$. Left: a point $u$ of $S^2$ and its opposite point. Middle: the angles $\theta$ and $-\theta$ on the circle. Right: the part of $S^3$ that is spanned by $1$, $\mathbf{i}$ and $\mathbf{j}$. The pair $(u, \theta)$ and the pair $(-u, -\theta)$ have the same image $x$. The curve is the image of $\{u\} \times S^1$, which is the maximal torus through $x$.
:::

## First consequences

::: corollary cor:mtor-exp-onto (The exponential map is onto) {lean="none: Mathlib has no exponential map of a Lie group"}
Let $G$ be a compact connected Lie group. Then $\exp \colon \mathfrak{g} \to G$ is onto.
:::

::: proof
Let $x = gtg^{-1}$ with $t \in T$. By @thm:gexp-abelian $t = \exp H$ with $H \in \mathfrak{t}$. So $x = \exp(\operatorname{Ad}(g)H)$.
:::

::: corollary cor:mtor-center (The center) {lean="none: the proof needs the conjugacy of maximal tori, which this library has not stated yet"}
Let $G$ be a compact connected Lie group. The [[center-of-group|center]] $Z(G)$ is the intersection of all maximal tori of $G$.
:::

::: proof
Let $z \in Z(G)$, and let $T$ be a maximal torus. By @thm:mtor-conjugacy $z = gtg^{-1}$ with $t \in T$. As $z$ is central, $t = g^{-1}zg = z$. So $z \in T$. Conversely, let $x$ be in all maximal tori, and let $y \in G$. Then $y$ lies in a maximal torus. This group is abelian and contains $x$, so $xy = yx$.
:::

By part 2 of the theorem all maximal tori of $G$ have the same dimension.

::: definition def:mtor-rank (Rank)
Let $G$ be a compact connected Lie group. The **rank of a compact Lie group** $G$ is the dimension of its maximal tori.
:::

::: lean def:mtor-rank
:::

By @ex:mtor-classical-tori the groups $U(n)$, $SO(2n)$, $SO(2n + 1)$ and $Sp(n)$ have the rank $n$, and $SU(n)$ has the rank $n - 1$. A product $T_1 \times T_2$ of maximal tori is a maximal torus of $G_1 \times G_2$, so ranks add up.

::: pitfall pit:mtor-hypotheses (Both hypotheses are needed)
*Connected.* The group $O(2)$ is compact, and its maximal torus is $SO(2)$. A reflection lies in no torus. *Compact.* A torus in $SL(2, \mathbb{R})$ is a compact group. The powers of $\operatorname{diag}(2, \frac12)$ are not bounded, so this element lies in no torus.
:::

::: check chk:mtor-conjugacy
1. Find the rank of $SU(3) \times SO(4)$.
2. Let $T \subset SO(3)$ be the turns about the $z$-axis. How many preimages has the turn by $180^\circ$ about the $z$-axis under $q$, and what is the determinant in @eq:mtor-jacobian there?
3. Use @cor:mtor-center to show that the center of $U(2)$ consists of the scalar matrices.
:::
