---
title: Exercises
---

::: exercise exr:uncp-moved {level=1}
Let $f(x) = e^{10\pi i x} e^{-\pi (x - 3)^2}$. Find the means and the spreads of $f$ and $\hat f$. Compare both sides of @eq:uncp-heisenberg and of @eq:uncp-heisenberg-spread.
:::

::: exercise exr:uncp-box {level=1}
Compute the transform of $\mathbf{1}_{[-1, 1]}$. Show that it extends to an entire function, and find its exponential type and its zeros.
:::

::: exercise exr:uncp-evens {level=1}
Find the supports of the indicators of $\{0, 2, 4, 6\}$ and of $\{0, 1\}$ in $\mathbb{Z}/8\mathbb{Z}$ and of their transforms. Compare the products with $8$.
:::

::: exercise exr:uncp-triangle {level=2}
Let $f(x) = \max(0, 1 - |x|)$. Show that $\Delta(f) \Delta(\hat f) = \sqrt{\frac65} \cdot \frac{1}{4\pi}$.
:::

::: exercise exr:uncp-hermite-spread {level=2}
Show that $\Delta(h_n) \, \Delta(\hat h_n) = \frac{2n + 1}{4\pi}$. Write $x h_n$ and $h_n'$ with $C h_n$ and $D h_n$.
:::

::: exercise exr:uncp-type {level=2}
1. Let $F$ and $G$ have the exponential types $\sigma$ and $\tau$. Show that $FG$ has type $\sigma + \tau$, and that $F'$ has type $\sigma$.
2. Let $n \ge 1$. Find the smallest $M$ for which the transform of $\big( \frac{\sin \pi x}{\pi x} \big)^n$ is $0$ outside $[-M, M]$.
:::

::: exercise exr:uncp-dimension {level=2}
Let $f \in \mathcal{S}(\mathbb{R}^n)$. Show that $n \lVert f \rVert_2^2 \le 4\pi \, \lVert |x| f \rVert_2 \, \lVert |\xi| \hat f \rVert_2$, and that $e^{-\pi |x|^2}$ gives equality.
:::

::: exercise exr:uncp-recovery {level=2}
A signal $f$ on $\mathbb{Z}/12\mathbb{Z}$ has at most $2$ nonzero values.

1. Show that $f$ is determined by $\hat f$ if any two values of $\hat f$ are lost.
2. Find two such signals whose transforms differ only at $k = 0, 4, 8$.
:::

::: exercise exr:uncp-window {level=2}
Let $f(t) = e^{i\pi c t^2}$ with $c > 0$, and let $g(t) = (2a)^{1/4} e^{-\pi a t^2}$. Find $|V_g f|^2$. For which $a$ is the band around the line $\xi = cx$ narrowest?
:::

::: exercise exr:uncp-heisenberg-hermite {level=3}
This proves a stronger form of @thm:uncp-heisenberg. Let $m \ge 0$, and let $f \in \mathcal{S}(\mathbb{R})$ be orthogonal to $h_0, \dots, h_{m-1}$. Show that $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 \ge \frac{2m + 1}{2\pi} \lVert f \rVert^2$. When does equality hold?
:::

::: exercise exr:uncp-donoho-equality {level=3}
Show the converse of @prop:uncp-subgroups: if equality holds in @thm:uncp-donoho-stark, then $f$ is a multiple of one of the functions in the proposition.
:::

::: exercise exr:uncp-benedicks {level=3}
Benedicks strengthened @prop:uncp-compact-support [@benedicks1985]. Let $f \in L^1(\mathbb{R})$, and let $\{f \ne 0\}$ and $\{\hat f \ne 0\}$ have finite measure. Show that $f = 0$ almost everywhere.

1. Reduce to the case where $\{f \ne 0\}$ has measure less than $1$.
2. For almost every $\xi$, show that $x \mapsto \sum_{k} f(x + k) e^{-2\pi i (x + k) \xi}$ is a trigonometric polynomial that is $0$ on a set of positive measure.
:::

::: exercise exr:uncp-bernstein {level=3}
Prove a form of @thm:uncp-paley-wiener without complex analysis. Let $f \in L^2(\mathbb{R})$ and $M > 0$. Show that $\hat f = 0$ almost everywhere outside $[-M, M]$ if and only if $\xi^k \hat f \in L^2(\mathbb{R})$ and $\lVert \xi^k \hat f \rVert \le M^k \lVert f \rVert$ for all $k \ge 1$. What does the condition say about the derivatives of $f$?
:::

::: exercise exr:uncp-half-plane {level=3}
Let $F$ have exponential type $\tau$, with $|F(x)| \le 1$ for $x \in \mathbb{R}$. Show that $|F(x + iy)| \le e^{\tau |y|}$ for all real $x, y$.
:::

::: exercise exr:uncp-hardy-polynomial {level=4 source=hardy1933}
Hardy's paper allows polynomial factors. Let $m \ge 0$ be an integer, and let $|f(x)| \le K (1 + |x|)^m e^{-\pi x^2}$ and $|\hat f(\xi)| \le K (1 + |\xi|)^m e^{-\pi \xi^2}$. Show that $f$ is almost everywhere a polynomial of degree at most $m$ times $e^{-\pi x^2}$.
:::

::: exercise exr:uncp-half-line {level=4 source=paleywiener1934}
The book of Paley and Wiener treats a half-line. Let $f \in L^2(\mathbb{R})$. Show that $\hat f = 0$ almost everywhere on $(-\infty, 0)$ if and only if there is a holomorphic $F$ on the upper half plane with $\sup_{y > 0} \int |F(x + iy)|^2 \, dx < \infty$ and $F(\cdot + iy) \to f$ in $L^2(\mathbb{R})$ as $y \to 0$.
:::

::: exercise exr:uncp-compute {level=2 compute=true}
Compute $\Delta(f) \Delta(\hat f)$ with @alg:uncp-spreads for the Gaussian, $e^{-|x|}$, the triangle of @exr:uncp-triangle and $h_1$. Compare each with $\frac{1}{4\pi} = 0.0795775$.
:::

::: exercise exr:uncp-lean {level=2 lean=true}
State in Lean that for $\operatorname{Re} b > 0$ the transform of $e^{-\pi b x^2}$ is $b^{-1/2} e^{-\pi \xi^2 / b}$. Prove it from Mathlib.
:::

## Talk about it

- Explain to a friend why a drum has no clear pitch and a flute has one. Use @eq:uncp-tone.
- Discuss with your group: which principle of this chapter speaks about averages, which about infinity, and which about supports?
- Teach the main idea of Section 11.3 in your own words: why does a lowest eigenvalue give an inequality for a product?
- Project: record a melody, compute its spectrogram with a short window and with a long one, and mark what each picture shows better.
