---
title: The degree
---

If $Z$ is one point, the intersection number is the degree modulo 2 of G4. The boundary theorem then shows that compact manifolds are not contractible, and that a product cannot be a sphere.

## The degree is a case

Let $X$ be compact and $N$ connected, both without boundary, with $\dim X = \dim N$. For a continuous map $f \colon X \to N$ and a point $y \in N$ the set $\{y\}$ is a closed submanifold, and a smooth map is transverse to it exactly if $y$ is a regular value.

::: proposition prop:mint-degree (Degree and intersection number) {lean="none: Mathlib has no degree of a smooth map"}
Under these hypotheses $I_2(f, \{y\})$ is the same for all $y \in N$. If $f$ is smooth, it is the degree modulo 2 of @def:pou-mod2-degree. So we write $\deg_2 f = I_2(f, \{y\})$ for a continuous $f$ too. If $N$ is not compact, then $\deg_2 f = 0$.
:::

::: proof
For $y, z \in N$ choose a smooth map $g$ that is homotopic to $f$ and transverse to $\{y, z\}$. Both points are regular values of $g$. By @thm:pou-mod2-degree the numbers $\# g^{-1}(y)$ and $\# g^{-1}(z)$ have the same parity, which is the degree of $g$. This gives the first claim. If $f$ is smooth, then $f$ and $g$ are smoothly homotopic by @cor:trnv-smooth-homotopy, and they have the same degree by the same theorem. If $N$ is not compact, then the compact set $f(X)$ is not all of $N$. For $y \notin f(X)$ the map $f$ is transverse to $\{y\}$, and no point lies over $y$.
:::

For example, $z \mapsto z^n$ on $S^1$ has $|n|$ points over $1$ if $n \neq 0$, and all are regular. So $\deg_2 (z^n) \equiv n \pmod 2$. This also holds for $n = 0$ by @lem:mint-constant.

::: proposition prop:mint-contractible (Compact manifolds are not contractible) {lean="none: Mathlib has no degree of a smooth map"}
Let $M$ be a compact connected manifold without boundary, and let $\dim M \geq 1$. Then $M$ is not contractible. If $M = \partial W$ for a compact manifold $W$, then no continuous map $W \to M$ is the identity on $M$.
:::

::: proof
The identity of $M$ has one point over each point, and each point is a regular value. So $\deg_2 \operatorname{id} = 1$. If $M$ were contractible, the identity would be homotopic to a constant map, which has degree $0$ by @lem:mint-constant. If the identity extended to $W$, its degree would be $0$ by @thm:mint-boundary.
:::

The condition $\dim M \geq 1$ is needed, since a point is contractible. For $n \geq 2$ the second claim says that there is no retraction of $D^{n}$ onto $S^{n-1}$. For $n = 1$ this follows from the intermediate value theorem. The fixed point theorem of Brouwer [@brouwer1911] is a consequence. G4 proves both by counting too, with smooth retractions (@prop:pou-no-retraction, @thm:pou-brouwer), and G5 proves them with homology.

## Intersection numbers in a sphere

::: proposition prop:mint-sphere (Intersections in a sphere) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $f \colon X \to S^n$ and $Z \subset S^n$ be as in @def:mint-intersection-number, with $\dim X \geq 1$ and $\dim Z \geq 1$. Then $I_2(f, Z) = 0$.
:::

::: proof
Since $f$ is homotopic to a smooth map, let $f$ be smooth. Then $\dim X = n - \dim Z < n$, so $f(X)$ has measure zero by @prop:pou-mini-sard and misses a point $p$. The space $S^n \setminus \{p\}$ is diffeomorphic to $\mathbb{R}^n$, and there each map is homotopic to a constant one. So $I_2(f, Z) = 0$ by @lem:mint-constant.
:::

Both conditions on the dimensions are needed. For $\dim Z = 0$ the number can be the degree of $f$, and the identity has degree $1$. For $\dim X = 0$ take one point and $Z = S^n$.

::: example ex:mint-product (A product is not a sphere)
Let $M$ and $N$ be compact connected manifolds without boundary, of dimensions $m \geq 1$ and $n \geq 1$. In $M \times N$ the submanifolds $M \times \{q\}$ and $\{p\} \times N$ meet in the point $(p, q)$ only, and there they are transverse. So
$$ (M \times \{q\}) \cdot (\{p\} \times N) = 1 . $$ {#eq:mint-product}
By @prop:mint-sphere $M \times N$ is not homeomorphic to $S^{m + n}$. A homeomorphism $h$ need not be smooth. So we use it as follows. The inclusion of $M \times \{q\}$ would be homotopic to a constant map, because this is so after $h$ and we can go back with $h^{-1}$. But then the number is $0$ by @lem:mint-constant.

For $m = n = 1$ this shows again that the torus is not a sphere. It works in the same way for $S^2 \times S^2$ and $S^4$. Both of them are simply connected, so the fundamental group does not separate them.
:::

::: check chk:mint-degree
1. Let $f \colon S^2 \to S^2$ be the map that turns the sphere twice as fast, $(\theta, \varphi) \mapsto (2\theta, \varphi)$, with the longitude $\theta$. Find $\deg_2 f$.
2. Let $M$ be compact without boundary and not connected, $\dim M \geq 1$. Is $M$ contractible?
3. Let $N$ be a point in @ex:mint-product. Then $M \times N$ can be a sphere. Which step fails?
:::
