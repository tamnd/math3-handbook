---
title: Embeddings by divisors of large degree
---

By @thm:divl-linear-system-map a divisor $D$ with $l(D) = n + 1 \geq 1$ gives a holomorphic map $\varphi_D \colon X \to \mathbb{P}^n$, and by part 3 a hyperplane pulls back to a divisor in $|D|$ if the system has no base point. So the geometry of $\varphi_D$ can be read off from dimensions.

::: definition def:acrv-very-ample (Very ample divisor) {lean="none: a holomorphic embedding into projective space needs a complex manifold structure on projective space, which Mathlib does not have"}
A divisor $D$ on a compact Riemann surface is a **very ample divisor** if $l(D) \geq 1$, $|D|$ is base point free, and $\varphi_D$ is an embedding.
:::

The condition on base points cannot be left out. If $p$ is a base point of $|D|$, then $\varphi_D = \varphi_{D - p}$, so $\varphi_D$ can be an embedding while the hyperplanes do not cut out the divisors in $|D|$.

::: proposition prop:acrv-separate (Separating points and tangents) {lean="none: the proof uses the Riemann-Roch theorem, which Mathlib does not have"}
Let $D$ be a divisor with $l(D) \geq 1$ on a compact Riemann surface $X$. Then $D$ is very ample if and only if
$$ l(D - p - q) = l(D) - 2 \quad \text{for all } p, q \in X, \text{ with } p = q \text{ allowed} . $$ {#eq:acrv-separate}
:::

::: proof
Let $f_0, \dots, f_n$ be a basis of $L(D)$. Removing a point lowers $l$ by $0$ or $1$ (@thm:divl-dimension-bound).

*Suppose @eq:acrv-separate.* Then both steps from $D$ to $D - p$ to $D - p - q$ lower the dimension by $1$. The first step shows that $|D|$ is base point free (@eq:divl-base-point-free). Let $p \neq q$. There is an $f = \sum_j a_j f_j$ in $L(D - q)$ that is not in $L(D - p - q)$. By part 3 of @thm:divl-linear-system-map the hyperplane $\sum_j a_j X_j = 0$ contains $\varphi_D(q)$ and not $\varphi_D(p)$. So $\varphi_D$ is injective. Let $p = q$, let $z$ be a chart centred at $p$, and let $F_j = z^{D(p)} f_j$. These functions are holomorphic near $p$, and some $F_k(p) \neq 0$, since $p$ is no base point. There is an $f = \sum_j a_j f_j$ in $L(D - p)$ that is not in $L(D - 2p)$. So $\sum_j a_j F_j$ has a simple zero at $p$, and so has $\sum_j a_j F_j/F_k$. Hence some $F_j/F_k$ has a nonzero derivative at $p$, and $\varphi_D$ is an immersion at $p$.

*Suppose that $D$ is very ample.* Then $l(D - p) = l(D) - 1$ for each $p$. Let $p \neq q$. There is a hyperplane that contains $\varphi_D(q)$ and not $\varphi_D(p)$. It gives a function in $L(D - q)$ that is not in $L(D - p - q)$, so $l(D - p - q) = l(D) - 2$. Let $p = q$, and let $F_j/F_k$ have a nonzero derivative at $p$, with $F_k(p) \neq 0$. For $c = F_j(p)/F_k(p)$ the function $F_j - c F_k = F_k (F_j/F_k - c)$ has a simple zero at $p$. So $f_j - c f_k$ is in $L(D - p)$ and not in $L(D - 2p)$, and $l(D - 2p) = l(D) - 2$.
:::

@fig:acrv-separate shows the two cases. For $p \neq q$ the condition separates two points, and for $p = q$ it finds a hyperplane through $\varphi_D(p)$ that is not tangent to the curve.

::: figure fig:acrv-separate {fig=g6-acrv-separate width=0.95}
The two conditions of @prop:acrv-separate for a curve in the plane, with a dashed line as the hyperplane. (a) A line through $\varphi(q)$ that misses $\varphi(p)$ comes from a function in $L(D - q)$ outside $L(D - p - q)$. (b) A line that crosses the curve at $\varphi(p)$ comes from a function in $L(D - p)$ outside $L(D - 2p)$. The dotted line is the tangent.
:::

::: theorem thm:acrv-very-ample (Divisors of degree at least 2g + 1) {lean="none: the proof uses the Riemann-Roch theorem and embeddings into projective space, which Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $g$, and let $D$ be a divisor with $\deg D \geq 2g + 1$. Then $D$ is very ample, and $\varphi_D$ embeds $X$ in $\mathbb{P}^n$ with $n = \deg D - g$. In particular $X$ has an embedding in $\mathbb{P}^{g + 1}$.
:::

::: proof
By @prop:rroc-large-degree, $l(D) = \deg D + 1 - g \geq g + 2$, and @eq:acrv-separate holds. So $D$ is very ample by @prop:acrv-separate, and $n = l(D) - 1 = \deg D - g$. The divisor $D = (2g + 1) p$ gives $n = g + 1$.
:::

The map $\varphi_D$ is continuous and injective, and $X$ is compact. So $\varphi_D$ is a homeomorphism onto its image, which is closed in $\mathbb{P}^n$. For $g = 0$ and $\deg D = 1$ the map is a biholomorphic map onto $\mathbb{P}^1$. For $g = 1$ and $\deg D = 3$ it is the plane cubic of Section 8.1.

The bound $2g + 1$ is the best one that depends only on the degree. Let $g \geq 1$ and $D = K + p + q$, of degree $2g$. Then $l(D) = g + 1$ and $l(D - p - q) = l(K) = g$ by @prop:rroc-canonical, so $D$ is not very ample. The map $\varphi_D$ takes $p$ and $q$ to the same point, or has derivative $0$ at $p$ if $p = q$.

::: proposition prop:acrv-genus-two-space (Genus 2 in space) {lean="none: the proof uses the theorem that a divisor of degree at least 2g + 1 is very ample, which rests on the Riemann-Roch theorem that Mathlib does not have"}
Let $X$ be a compact Riemann surface of genus $2$, and let $\deg D = 5$. Then $\varphi_D$ embeds $X$ in $\mathbb{P}^3$. The image lies in no plane, and each plane meets it in $5$ points, counted by the multiplicities of the divisor @eq:divl-hyperplane-divisor.
:::

::: proof
Here $2g + 1 = 5$ and $\deg D - g = 3$, so the first claim is @thm:acrv-very-ample. The others are part 3 of @thm:divl-linear-system-map, since the divisors in $|D|$ have degree $5$.
:::

For $y^2 = x^5 - 1$ and $D = 5 \infty$ this is the map $(1 : x : x^2 : y)$ of @ex:acrv-genus-two. The plane $\alpha + \beta x + \gamma x^2 + \delta y = 0$ with $\delta \neq 0$ meets the image where $\delta^2 (x^5 - 1) = (\alpha + \beta x + \gamma x^2)^2$, a polynomial equation of degree $5$ in $x$.

::: check chk:acrv-embedding
1. On $\mathbb{P}^1$, for which $D$ is $D$ very ample?
2. On a torus let $\deg D = 2$. Find $l(D - p - q)$ when $D \sim p + q$, and conclude that $D$ is not very ample.
3. Find the least $n$ that @thm:acrv-very-ample gives for a surface of genus $3$, and the degree of the curve in $\mathbb{P}^n$.
:::
