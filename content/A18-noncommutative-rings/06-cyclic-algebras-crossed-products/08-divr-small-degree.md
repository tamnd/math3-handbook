---
title: Small degrees
---

In degree $2$ every division algebra is a quaternion algebra, and so it is cyclic. In degree $3$ every division algebra is cyclic too, by a theorem of Wedderburn.

## Degree two

::: proposition prop:divr-degree-two (Division algebras of degree two) {lean="none: Mathlib has quaternion algebras but no cyclic algebras"}
Let $F$ be a field of characteristic $\neq 2$.

1. Let $a \in F$ be nonzero and not a square, let $K = F(\alpha)$ with $\alpha^2 = a$, and let $\sigma(x + y\alpha) = x - y\alpha$. Then $(K/F, \sigma, b) \cong (a, b)_F$ for each $b \in F^\times$.
2. Every central division algebra $D$ of degree $2$ over $F$ is isomorphic to a quaternion algebra $(a, b)_F$.
:::

::: proof
*Part 1.* The polynomial $X^2 - a$ has no root in $F$, so $K = F \oplus F\alpha$ is a field. The map $\sigma$ is an automorphism of $K$ of order $2$. Its fixed field is $F$, since $x - y\alpha = x + y\alpha$ gives $2y = 0$ and $y = 0$. In $A = (K/F, \sigma, b)$ we have
$$ \alpha^2 = a , \qquad u^2 = b , \qquad u \alpha = \sigma(\alpha) u = -\alpha u . $$
By A6, @lem:csa-quaternion-maps, there is a homomorphism $\varphi : (a, b)_F \to A$ with $\varphi(i) = \alpha$ and $\varphi(j) = u$, where $(a, b)_F$ is the quaternion algebra of @def:csa-quaternion-algebra. Its kernel is a two-sided ideal that does not contain $1$, and $(a, b)_F$ is simple (A6, @prop:csa-quaternion-simple). So $\varphi$ is one to one. Both algebras have dimension $4$, so $\varphi$ is an isomorphism.

*Part 2.* Let $x \in D$ with $x \notin F$. The ring $F[x]$ is commutative, has finite dimension over $F$ and has no zero divisors, so it is a field. By A6, @prop:csa-maximal-subfield, $[F[x] : F] \leq 2$, and so $[F[x] : F] = 2$. Let $X^2 + \beta X + \gamma$ be the minimal polynomial of $x$. Then $\alpha = x + \beta/2$ satisfies $\alpha^2 = \beta^2/4 - \gamma = a \in F$, and $\alpha \notin F$. If $a = c^2$ with $c \in F$, then $(\alpha - c)(\alpha + c) = 0$ in the field $F[x]$, and $\alpha = \pm c \in F$, which is false. So $a$ is not a square, $K = F[x] = F(\alpha)$, and $G = \{1, \sigma\}$ with the map $\sigma$ of part 1 is a group of $2$ automorphisms of $K$ with fixed field $F$. By @prop:divr-crossed-converse, $D \cong (K, G, c)$ for a factor set $c$. By @lem:divr-cyclic-crossed, $D \cong (K/F, \sigma, b)$ for some $b \in F^\times$, and by part 1, $D \cong (a, b)_F$.
:::

A6 proves part 2 for every central simple algebra of dimension $4$ in @exr:csa-degree-two, whose solution applies the Skolem-Noether theorem to $\alpha \mapsto -\alpha$ directly. Part 1 and @thm:divr-norm-criterion give the test of A6 again: $(a, b)_F$ is a division algebra exactly when $b$ is not of the form $x^2 - a y^2$ with $x, y \in F$. For example, $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 3) \cong (-1, 3)_{\mathbb{Q}}$ is the division algebra of @ex:divr-gaussian.

## Degree three

::: theorem thm:divr-wedderburn-cubic (Wedderburn's theorem on degree three) {lean="none: stated without proof"}
Let $D$ be a central division algebra of degree $3$ over a field $F$. Then $D \cong (K/F, \sigma, b)$ for a subfield $K$ of $D$ of degree $3$, an automorphism $\sigma$ of $K$ of order $3$ with fixed field $F$, and some $b \in F^\times$.
:::

The theorem goes back to Wedderburn's paper of 1921 [@wedderburn1921]. We do not prove it. By @prop:divr-crossed-converse and @lem:divr-cyclic-crossed, it suffices to find a subfield $K$ of $D$ of degree $3$ with an automorphism of order $3$. The work of the proof lies in finding such a subfield. For the algebra of @sec:divr-degree-three the subfield $\mathbb{Q}(\theta)$ is good by construction.

::: check chk:divr-small-degree

1. Write $\mathbb{H} = (\mathbb{C}/\mathbb{R}, \sigma, -1)$ as $(a, b)_{\mathbb{R}}$.
2. In part 2 of the proof, why does $F[x]$ have no zero divisors?
3. Is $(\mathbb{Q}(\sqrt 2)/\mathbb{Q}, \sigma, 3)$ a division algebra? Use $x^2 - 2y^2 = 3$.
:::
