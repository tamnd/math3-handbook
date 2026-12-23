---
title: Convex bodies for a number field
---

To find an element of $\mathfrak{a}$ with a small norm, we need a convex symmetric set in $\mathbb{R}^n$ on which the function @eq:geon-norm is small. For an imaginary quadratic field the set of all points with $\lvert\operatorname{N}\rvert \leq c$ is a disc. For other fields of degree $n \geq 2$ it is not convex. For $\mathbb{Q}(\sqrt2)$ it is the region between four branches of hyperbolas. So we choose a convex set inside such a region. Two choices are useful.

## A bound for each embedding

The first set has one bound for each embedding.

::: proposition prop:geon-box (An element with given bounds)
Let $\mathfrak{a}$ be a nonzero ideal of $\mathcal{O}_K$, and let $c_1, \dots, c_{r_1+r_2}$ be positive numbers with
$$ \prod_{i=1}^{r_1} c_i \cdot \prod_{i=r_1+1}^{r_1+r_2} c_i^2 \;\geq\; \Bigl( \frac2\pi \Bigr)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
Then there is $\alpha \in \mathfrak{a}$, $\alpha \neq 0$, with $\lvert\sigma_i(\alpha)\rvert \leq c_i$ for $i = 1, \dots, r_1 + r_2$.
:::

::: proof
The set of the points with $\lvert x_i \rvert \leq c_i$ and $\lvert z_k \rvert \leq c_{r_1+k}$ is a product of intervals and discs. It is compact, convex and symmetric, and its volume is
$$ \prod_{i=1}^{r_1} 2c_i \cdot \prod_{i=r_1+1}^{r_1+r_2} \pi c_i^2 \;\geq\; 2^{r_1}\pi^{r_2}\Bigl( \frac2\pi \Bigr)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} = 2^{r_1+r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
By @thm:geon-covolume the last number is $2^{r_1+2r_2}\operatorname{covol}(j_K(\mathfrak{a})) = 2^n\operatorname{covol}(j_K(\mathfrak{a}))$. So @cor:geon-compact gives the element.
:::

::: lean prop:geon-box
:::

The element has a norm of absolute value at most $\prod c_i \prod c_i^2$, so with the smallest product we get $\lvert\operatorname{N}(\alpha)\rvert \leq (2/\pi)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a}$. This is already a bound of the type that we want. But the box has the freedom to be long in one direction and thin in the others. @sec:geon-hermite uses this freedom.

## The best body for the norm

The second set gives a better bound for the norm. For $t > 0$ let
$$ B_{r_1,r_2}(t) = \Bigl\{ (x_1, \dots, x_{r_1}, z_1, \dots, z_{r_2}) \in \mathbb{R}^n : \sum_{i=1}^{r_1}\lvert x_i \rvert + 2\sum_{k=1}^{r_2}\lvert z_k \rvert \leq t \Bigr\} . $$ {#eq:geon-body}
The factor $2$ is there because a complex coordinate stands for two embeddings. For a point $j_K(\alpha)$ the sum is $\sum\lvert\sigma(\alpha)\rvert$ over all $n$ embeddings $\sigma$. For $\mathbb{Q}(\sqrt2)$ the body is the square of @fig:geon-real-field, for $\mathbb{Q}(\sqrt{-5})$ it is a disc of radius $t/2$, and for $\mathbb{Q}(\sqrt[3]2)$ it is a double cone (@fig:geon-body).

::: figure fig:geon-body {fig=t2-geon-body width=0.37}
The body $\lvert x \rvert + 2\lvert z \rvert \leq t$ in $\mathbb{R} \times \mathbb{C}$, for a cubic field with one real embedding. It is two cones on a common disc of radius $t/2$, each of height $t$. Its volume is $2 \cdot \frac13 \cdot \pi\frac{t^2}{4} \cdot t = \frac{\pi t^3}{6}$, as @lem:geon-volume says.
:::

::: lemma lem:geon-volume (The body $B_{r_1,r_2}(t)$)
Let $r_1, r_2 \geq 0$ and $n = r_1 + 2r_2 \geq 1$.

1. The body $B_{r_1,r_2}(t)$ is compact, convex and symmetric, and its volume is
$$ v(B_{r_1,r_2}(t)) = 2^{r_1}\Bigl( \frac\pi2 \Bigr)^{r_2}\frac{t^n}{n!} . $$
2. Every point of the body satisfies $\lvert x_1 \cdots x_{r_1} \rvert \, \lvert z_1 \rvert^2 \cdots \lvert z_{r_2} \rvert^2 \leq (t/n)^n$.
:::

::: proof
1. The function $h(x, z) = \sum\lvert x_i \rvert + 2\sum\lvert z_k \rvert$ is continuous, $h(-p) = h(p)$, and $h(sp + (1 - s)q) \leq s\,h(p) + (1 - s)h(q)$ for $0 \leq s \leq 1$ by the triangle inequality. So the set $h \leq t$ is closed, symmetric and convex. It is bounded, since each coordinate is at most $t$ in absolute value. The volume is computed by induction on $r_1 + r_2$, one coordinate at a time. A real coordinate $x$ with $\lvert x \rvert \leq t$ leaves a body of the same type with $t - \lvert x \rvert$ in place of $t$. So
$$ v(B_{r_1+1,r_2}(t)) = \int_{-t}^{t} v(B_{r_1,r_2}(t - \lvert x \rvert)) \, dx . $$ {#eq:geon-volume-step}
A complex coordinate $z$ with $\lvert z \rvert \leq t/2$ leaves $t - 2\lvert z \rvert$. In polar coordinates with $\lvert z \rvert = \rho$,
$$ v(B_{r_1,r_2+1}(t)) = \int_0^{t/2} v(B_{r_1,r_2}(t - 2\rho)) \cdot 2\pi\rho \, d\rho . $$ {#eq:geon-volume-complex}
By induction the volumes under the integrals are powers of $t - \lvert x \rvert$ and $t - 2\rho$ with known factors. The first step multiplies the factor by $2$ and replaces $t^n/n!$ by $t^{n+1}/(n+1)!$. The second multiplies the factor by $\frac\pi2$ and replaces $t^n/n!$ by $t^{n+2}/(n+2)!$. The start of the induction and the two integrals are in @exr:geon-volume.
2. Let $y_1, \dots, y_n$ be the numbers $\lvert x_1 \rvert, \dots, \lvert x_{r_1} \rvert$ and each $\lvert z_k \rvert$ twice. Their sum is at most $t$, and we want $y_1 \cdots y_n \leq (t/n)^n$. From $1 + u \leq e^u$ with $u = ny_i/t - 1$ we get $ny_i/t \leq e^{ny_i/t - 1}$. The product over all $i$ is
$$ \Bigl( \frac nt \Bigr)^n y_1 \cdots y_n \leq e^{(n/t)\sum y_i - n} \leq e^0 = 1 . $$
:::

::: lean lem:geon-volume
:::

Part 2 is the inequality between the geometric and the arithmetic mean. There is equality only when all $y_i$ are $t/n$.

Is the body better than the box? For $r_2 = 0$ the largest box inside the region $\lvert x_1 \cdots x_n \rvert \leq c$ has the volume $2^nc$. The body $B_{n,0}(t)$ with $(t/n)^n = c$ has the volume $2^nc \cdot n^n/n!$. This is larger by the factor $n^n/n!$, which is $2$ for $n = 2$, $4.5$ for $n = 3$ and $10.6\ldots$ for $n = 4$.

::: check chk:geon-bodies
1. Compute the volume of $B_{1,1}(t)$ from the lemma, and compare it with the double cone.
2. For which $t$ is the volume of $B_{2,0}(t)$ equal to $4\operatorname{covol}(j_K(\mathcal{O}_K))$ for $K = \mathbb{Q}(\sqrt{10})$? Which elements of $\mathcal{O}_K$ does the body contain?
3. Let $K = \mathbb{Q}(\sqrt2)$. Use @prop:geon-box with $c_1 = 10$ to find a bound for the conjugate of some $\alpha \neq 0$ in $\mathcal{O}_K$ with $\lvert\alpha\rvert \leq 10$. Give such an $\alpha$.
:::
