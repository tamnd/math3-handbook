---
title: The Riemann-Roch theorem
---

## The theorem

::: theorem thm:cdiv-riemann-roch (Riemann-Roch theorem) {lean="none: Mathlib has no Riemann-Roch theorem for curves, which needs the duality of repartitions that is not there either"}
Let $C$ be a smooth projective curve of genus $g$, and let $K$ be a canonical divisor. For every divisor $D$ on $C$
$$ l(D) - l(K - D) = \deg D + 1 - g . $$ {#eq:cdiv-riemann-roch}
:::

::: proof
By the definition of the index the claim is $i(D) = l(K - D)$. Let $K = \operatorname{div}\omega$. By @prop:cdiv-dual every element of $\Omega$ is $f\omega$ with exactly one $f \in k(C)$. For $f \ne 0$ we have
$$ f\omega \in \Omega(D) \iff D \le \operatorname{div}(f\omega) = \operatorname{div} f + K \iff f \in L(K - D) . $$ {#eq:cdiv-serre-duality}
So $f \mapsto f\omega$ is an isomorphism $L(K - D) \to \Omega(D)$, and $l(K - D) = \dim_k\Omega(D) = i(D)$ by @eq:cdiv-omega-dimension.
:::

This is the **Riemann-Roch theorem for curves**. The number $i(D)$ was a dimension of conditions on polar parts. Now it is the dimension of a space of functions on the same curve. The equation is symmetric: if we replace $D$ by $K - D$, both sides change their sign.

::: corollary cor:cdiv-canonical-degree (Degree of $K$, and the exact bound) {lean="none: Mathlib has no Riemann-Roch theorem for curves, so the degree of the canonical divisor has no statement there"}
1. $l(K) = g$ and $\deg K = 2g - 2$.
2. If $\deg D \ge 2g - 1$, then $l(D) = \deg D + 1 - g$.
:::

::: proof
1. For $D = 0$ the theorem gives $1 - l(K) = 1 - g$. For $D = K$ it gives $l(K) - 1 = \deg K + 1 - g$, so $\deg K = 2g - 2$.
2. Here $\deg(K - D) < 0$, so $l(K - D) = 0$.
:::

The bound $2g - 1$ cannot be improved, since $l(K) = g$ is larger than $\deg K + 1 - g = g - 1$. There are three ranges of the degree (@fig:cdiv-duality). In the middle one, $0 \le \deg D \le 2g - 2$, the number $l(D)$ can depend on $D$ and not only on its degree.

::: figure fig:cdiv-duality {fig=g7-cdiv-duality width=0.95}
The degree axis for genus $g = 4$. The map $D \mapsto K - D$ is the reflection at $g - 1$. It exchanges the range $\deg D < 0$, where $l(D) = 0$, with the range $\deg D > 2g - 2$, where $l(K - D) = 0$.
:::

::: lemma lem:cdiv-canonical-test (A test for canonical divisors) {lean="none: Mathlib has no Riemann-Roch theorem for curves, so this test for canonical divisors has no statement there"}
A divisor $D$ with $\deg D = 2g - 2$ and $l(D) \ge g$ is a canonical divisor.
:::

::: proof
By the theorem $l(K - D) = l(D) - (2g - 2) - 1 + g \ge 1$. So there is a nonzero $f$ with $\operatorname{div} f + K - D \ge 0$. This effective divisor has degree $0$, so it is $0$, and $D = K + \operatorname{div} f$. If $K = \operatorname{div}\omega$, then $D = \operatorname{div}(f\omega)$.
:::

::: example ex:cdiv-hyperelliptic-canonical (The canonical class of $y^2 = h(x)$)
Let $\operatorname{char} k \ne 2$, $\deg h = 2m + 1$ with only simple roots, and $m \ge 1$. The genus is $m$. The space $L((2m - 2)O)$ has the basis $1, x, \dots, x^{m - 1}$, since the function $y$ has the larger pole order $2m + 1$. So its dimension is $m$, and $K = (2m - 2)O$ is a canonical divisor. For $m = 1$ we have $K = 0$. For $m \ge 2$ the map $\varphi_K = [1 : x : \dots : x^{m - 1}]$ sends $(x, y)$ and $(x, -y)$ to the same point. It is no embedding.
:::

## Maps from divisors of large degree

::: proposition prop:cdiv-large-degree (Base points and embeddings) {lean="none: Mathlib has no Riemann-Roch theorem and no maps phi_D of curves to projective space, so this statement is not there"}
Let $D$ be a divisor on a curve of genus $g$.

1. If $\deg D \ge 2g$, then $|D|$ has no base point.
2. If $\deg D \ge 2g + 1$, then $\varphi_D$ is an isomorphism from $C$ onto a smooth projective curve in $\mathbb{P}^r$ with $r = \deg D - g$, and its hyperplane sections have degree $\deg D$.
:::

::: proof
1. The degrees of $D$ and $D - p$ are at least $2g - 1$. So $l(D - p) = l(D) - 1$ by @cor:cdiv-canonical-degree.
2. The degree of $D - p - q$ is at least $2g - 1$. So $l(D - p - q) = l(D) - 2$ for all $p$ and $q$, and we apply @prop:cdiv-embedding. Here $r = l(D) - 1 = \deg D - g$.
:::

So every smooth projective curve of genus $g$ is isomorphic to a curve of degree $2g + 1$ in $\mathbb{P}^{g + 1}$. For genus $0$ this is a line in $\mathbb{P}^1$. For genus $1$ it is a cubic in the plane.

::: corollary cor:cdiv-affine (Without one point a curve is affine) {lean="none: Mathlib has no Riemann-Roch theorem and no affine varieties among quasi-projective ones, so this corollary has no statement there"}
Let $p \in C$. Then $C \setminus \{ p \}$ is an affine variety.
:::

::: proof
Let $n = 2g + 1$. The divisor $np$ is a hyperplane section of $C \subseteq \mathbb{P}^r$ in the embedding $\varphi_{np}$, since $np \in |np|$. So $C \setminus \{ p \}$ is a closed subset of the complement of a hyperplane, which is $\mathbb{A}^r$.
:::

## Genus zero and genus one

::: proposition prop:cdiv-low-genus (Curves of low genus) {lean="none: Mathlib has no Riemann-Roch theorem for curves, so the curves of genus 0 and 1 have no statement there"}
Let $C$ be a smooth projective curve of genus $g$.

1. $g = 0$ if and only if $C \cong \mathbb{P}^1$.
2. If $g = 1$, then $C$ is isomorphic to a smooth plane cubic, and $K = 0$ is a canonical divisor.
:::

::: proof
1. The line has genus $0$ (@ex:cdiv-genus). Let $g = 0$ and $p \in C$. Then $l(p) = 2$ by @cor:cdiv-canonical-degree, so there is a function $f \in L(p)$ that is not constant. It has one simple pole, and $C \cong \mathbb{P}^1$ by @cor:cdiv-one-pole.
2. The divisor $0$ has degree $2g - 2 = 0$ and $l(0) = 1 = g$. So it is canonical (@lem:cdiv-canonical-test). Let $D = 3p$ for a point $p$. Since $3 = 2g + 1$, $\varphi_D$ embeds $C$ as a smooth curve $C' \subseteq \mathbb{P}^2$ whose line sections have degree $3$. The prime ideal $I(C')$ is not $0$, so it contains an irreducible form $F$. The set $V(F)$ is irreducible of dimension $1$ (@thm:vdim-hypersurface), and it contains $C'$. So $C' = V(F)$. By @prop:tspc-smooth-form $F$ is a smooth form. Its line sections have degree $\deg F$ (@thm:bzt-bezout), so $\deg F = 3$.
:::

For genus $1$ there are infinitely many classes of smooth cubics. Conversely, every smooth plane cubic has genus $1$ (@thm:cdiv-plane-genus). On a curve of genus $1$ with a chosen point $O$ the points correspond to the classes of degree $0$ by $p \mapsto p - O$ (@exr:cdiv-cubic-classes). So the points form a group.

| Genus | $\deg K$ | A model |
| --- | --- | --- |
| $0$ | $-2$ | the line |
| $1$ | $0$ | a smooth plane cubic, embedded by $3p$ |
| $2$ | $2$ | a curve of degree $5$ in $\mathbb{P}^3$, embedded by $5p$ |
| $3$ | $4$ | a curve of degree $7$ in $\mathbb{P}^4$, embedded by $7p$ |

The models in the table are not always the simplest ones. The next section shows that a smooth plane quartic has genus $3$. A curve of genus $2$ has no smooth plane model, but it has a map of degree $2$ to the line (@exr:cdiv-genus-two).

::: check chk:cdiv-riemann-roch
1. Let $C$ have genus $3$ and let $\deg D = 4$. Which values can $l(D)$ have, and for which $D$ is it largest?
2. Let $C$ have genus $2$ and $p \in C$. Show that $l(2p) = 2$ if and only if $2p$ is a canonical divisor.
3. Let $C$ have genus $1$. Find $l(D)$ for all divisors $D$ on $C$.
:::
