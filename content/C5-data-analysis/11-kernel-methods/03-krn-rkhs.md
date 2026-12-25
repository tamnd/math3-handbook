---
title: Reproducing kernel Hilbert spaces
---

A kernel method fits a function, such as the decision function of a classifier. This section builds a complete space of such functions with an inner product from the kernel. The construction proves that every positive definite kernel is an inner product of features.

## The definition

A vector space of functions $\mathcal{X} \to \mathbb{R}$ has the pointwise sum and multiple, $(f + g)(x) = f(x) + g(x)$ and $(a f)(x) = a f(x)$. A complete inner product space is an inner product space (@def:inner-product-space) that is complete for the distance $\lVert f - g \rVert$, as a metric space.

::: definition def:krn-rkhs (Reproducing kernel Hilbert space)
Let $\mathcal{H}$ be a vector space of functions $\mathcal{X} \to \mathbb{R}$ with an inner product $\langle \cdot, \cdot \rangle_{\mathcal{H}}$ for which it is complete. A function $k \colon \mathcal{X} \times \mathcal{X} \to \mathbb{R}$ is a reproducing kernel of $\mathcal{H}$ if

1. $k(\cdot, x) \in \mathcal{H}$ for each $x \in \mathcal{X}$, and
2. $f(x) = \langle f, k(\cdot, x) \rangle_{\mathcal{H}}$ for each $f \in \mathcal{H}$ and each $x \in \mathcal{X}$.

A space with a reproducing kernel is a **reproducing kernel Hilbert space**, or RKHS. Rule 2 is the **reproducing property**.
:::

::: lean def:krn-rkhs
:::

Rule 2 applied to $f = k(\cdot, y)$ gives $k(x, y) = \langle k(\cdot, y), k(\cdot, x) \rangle_{\mathcal{H}}$. So $k$ is a positive definite kernel, by part 1 of @prop:krn-closure, with the feature map $\varphi(x) = k(\cdot, x)$ into $\mathcal{H}$.

For the linear kernel $\langle x, y \rangle$ on $\mathbb{R}^p$, the space is the set of the linear functions $f_w(x) = \langle w, x \rangle$ with $\langle f_w, f_v \rangle_{\mathcal{H}} = \langle w, v \rangle$. It is complete, as $\mathbb{R}^p$ is, it contains $k(\cdot, x) = f_x$, and $\langle f_w, f_x \rangle_{\mathcal{H}} = \langle w, x \rangle = f_w(x)$. So the norm of a linear function is the length of its weight vector, the quantity that the support vector machine of C4 minimizes.

## Evaluation is continuous

::: proposition prop:krn-evaluation (Evaluation is bounded by the norm)
Let $\mathcal{H}$ be an RKHS with kernel $k$. For all $f \in \mathcal{H}$ and $x, y \in \mathcal{X}$,
$$ |f(x)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{k(x, x)} , \qquad |f(x) - f(y)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{k(x, x) + k(y, y) - 2 k(x, y)} . $$
So if $\lVert f_m - f \rVert_{\mathcal{H}} \to 0$, then $f_m(x) \to f(x)$ at each $x$, uniformly on each set where $k(x, x)$ is bounded.
:::

::: proof
By the reproducing property and the Cauchy-Schwarz inequality (@thm:orth-cauchy-schwarz), $|f(x)| = |\langle f, k(\cdot, x) \rangle_{\mathcal{H}}| \le \lVert f \rVert_{\mathcal{H}} \lVert k(\cdot, x) \rVert_{\mathcal{H}}$, and $\lVert k(\cdot, x) \rVert_{\mathcal{H}}^2 = k(x, x)$. In the same way $f(x) - f(y) = \langle f, k(\cdot, x) - k(\cdot, y) \rangle_{\mathcal{H}}$, and the squared norm of $k(\cdot, x) - k(\cdot, y)$ is $k(x, x) + k(y, y) - 2 k(x, y)$. The last claim is the first bound applied to $f_m - f$.
:::

::: lean prop:krn-evaluation
:::

For the Gaussian kernel the second bound reads $|f(x) - f(y)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{2 - 2 k(x, y)}$. A function of small norm changes little between points at distance well below $\sigma$. A penalty on the norm is therefore a penalty on roughness at the scale $\sigma$, and @sec:krn-representer uses it so.

## Every kernel has its space

::: theorem thm:krn-moore-aronszajn (Moore and Aronszajn)
Let $k$ be a positive definite kernel on $\mathcal{X}$. There is exactly one RKHS $\mathcal{H}_k$ of functions on $\mathcal{X}$ with the reproducing kernel $k$. The span $\mathcal{H}_0$ of the functions $k(\cdot, x)$, $x \in \mathcal{X}$, is dense in $\mathcal{H}_k$.
:::

::: proof
*An inner product on the span.* For $f = \sum_i a_i k(\cdot, x_i)$ and $g = \sum_j b_j k(\cdot, y_j)$ in $\mathcal{H}_0$, put
$$ \langle f, g \rangle_0 = \sum_i \sum_j a_i b_j \, k(x_i, y_j) = \sum_j b_j f(y_j) = \sum_i a_i g(x_i) . $$
The middle expression depends on $f$ only through its values, and the right one on $g$ only through its values. So the number does not depend on how $f$ and $g$ are written as sums. It is bilinear and symmetric, $\langle f, f \rangle_0 = a^{\mathsf T} K a \ge 0$ by @eq:krn-psd, and $\langle f, k(\cdot, x) \rangle_0 = f(x)$. For each real $t$, $0 \le \langle f + t g, f + t g \rangle_0$, a quadratic in $t$, so its discriminant gives $\langle f, g \rangle_0^2 \le \langle f, f \rangle_0 \langle g, g \rangle_0$. With $g = k(\cdot, x)$ this gives $f(x)^2 \le \langle f, f \rangle_0 \, k(x, x)$. So $\langle f, f \rangle_0 = 0$ forces $f = 0$, and $\mathcal{H}_0$ is an inner product space. The bounds of @prop:krn-evaluation hold in $\mathcal{H}_0$.

*Cauchy sequences converge pointwise.* Let $(f_m)$ be a Cauchy sequence in $\mathcal{H}_0$. By the bound, $|f_m(x) - f_l(x)| \le \lVert f_m - f_l \rVert_0 \sqrt{k(x, x)}$, so $(f_m(x))$ is a Cauchy sequence of reals with a limit $f(x)$. We claim that if the pointwise limit is $0$, then $\lVert f_m \rVert_0 \to 0$. The norms are bounded, say by $B$. Given $\varepsilon > 0$, take $N$ with $\lVert f_m - f_l \rVert_0 < \varepsilon$ for $m, l \ge N$. Fix $m \ge N$ and write $f_m = \sum_i a_i k(\cdot, x_i)$. Then
$$ \lVert f_m \rVert_0^2 = \langle f_m, f_m - f_l \rangle_0 + \sum_i a_i f_l(x_i) \le B \varepsilon + \sum_i a_i f_l(x_i) , $$
and the last sum tends to 0 as $l \to \infty$. So $\lVert f_m \rVert_0^2 \le B \varepsilon$ for all $m \ge N$.

*The completion as functions.* Let $\widehat{\mathcal{H}}$ be the completion of the metric space $\mathcal{H}_0$, the classes of its Cauchy sequences (@thm:cmpl-completion-exists). Map the class of $(f_m)$ to the pointwise limit $f$. Two sequences in one class differ by a sequence with norms tending to 0, so they have the same limit by the bound. Two sequences with the same limit differ by a Cauchy sequence with limit 0, so they are in one class by the claim. So the map is well defined and one to one, and it is linear. Let $\mathcal{H}_k$ be its image, with $\langle f, g \rangle = \lim_m \langle f_m, g_m \rangle_0$. The limit exists, since by Cauchy-Schwarz
$$ |\langle f_m, g_m \rangle_0 - \langle f_l, g_l \rangle_0| \le \lVert f_m - f_l \rVert_0 \lVert g_m \rVert_0 + \lVert f_l \rVert_0 \lVert g_m - g_l \rVert_0 . $$
The limit does not depend on the representatives: if $(f'_m)$ is in the class of $(f_m)$, then $|\langle f_m - f'_m, g_m \rangle_0| \le \lVert f_m - f'_m \rVert_0 \lVert g_m \rVert_0 \to 0$, and in the same way for $g$. The limit is bilinear, symmetric and $\ge 0$, with $\lVert f \rVert = \lim_m \lVert f_m \rVert_0$, the distance of the completion. If $\lVert f \rVert = 0$, then the class of $(f_m)$ is the class of 0, so $f = 0$ because the map to functions is one to one. So this is an inner product, $\mathcal{H}_k$ is complete, and $\mathcal{H}_0$, the image of the constant sequences, is dense in it. For $f$ the limit of $(f_m)$, $\langle f, k(\cdot, x) \rangle = \lim_m \langle f_m, k(\cdot, x) \rangle_0 = \lim_m f_m(x) = f(x)$. So $\mathcal{H}_k$ is an RKHS with the kernel $k$.

*Uniqueness.* Let $\mathcal{G}$ be an RKHS with the kernel $k$. It contains $\mathcal{H}_0$, with $\langle k(\cdot, x), k(\cdot, y) \rangle_{\mathcal{G}} = k(x, y)$, so with the inner product $\langle \cdot, \cdot \rangle_0$. A Cauchy sequence of $\mathcal{H}_0$ converges in $\mathcal{G}$, and by @prop:krn-evaluation its limit in $\mathcal{G}$ is its pointwise limit. So $\mathcal{G}$ contains $\mathcal{H}_k$ with the same inner product, and $\mathcal{H}_k$ is closed in $\mathcal{G}$, being complete. Let $g \in \mathcal{G}$, let $d$ be its distance to $\mathcal{H}_k$, and take $h_m \in \mathcal{H}_k$ with $\lVert g - h_m \rVert_{\mathcal{G}} \to d$. The parallelogram law gives
$$ \tfrac14 \lVert h_m - h_l \rVert^2 = \tfrac12 \lVert g - h_m \rVert^2 + \tfrac12 \lVert g - h_l \rVert^2 - \big\lVert g - \tfrac12 (h_m + h_l) \big\rVert^2 \le \tfrac12 \lVert g - h_m \rVert^2 + \tfrac12 \lVert g - h_l \rVert^2 - d^2 , $$
which tends to 0. So $h_m$ converges to some $h \in \mathcal{H}_k$ with $\lVert g - h \rVert = d$. For $u \in \mathcal{H}_k$ and real $t$, $\lVert g - h - t u \rVert^2 \ge d^2$, so $\langle g - h, u \rangle_{\mathcal{G}} = 0$. With $u = k(\cdot, x)$ this gives $(g - h)(x) = 0$ for each $x$. So $g = h \in \mathcal{H}_k$, and $\mathcal{G} = \mathcal{H}_k$.
:::

::: lean thm:krn-moore-aronszajn
:::

The theorem answers the question of @sec:krn-opening. A function $k$ is an inner product of some feature map exactly when it is a positive definite kernel, and $\varphi(x) = k(\cdot, x) \in \mathcal{H}_k$ is a feature map for it.

## Mercer's theorem

On a compact interval a continuous kernel has a feature map made of eigenfunctions, as a Gram matrix has one made of eigenvectors by the spectral theorem.

::: theorem thm:krn-mercer (Mercer) {lean="none: Mathlib has no spectral theorem for a compact self-adjoint integral operator on L^2 with continuous eigenfunctions, on which the series of Mercer rests"}
Let $k$ be a continuous positive definite kernel on $[a, b]$, and let $T f(x) = \int_a^b k(x, y) f(y) \, dy$ for continuous $f$. There are numbers $\mu_1 \ge \mu_2 \ge \dots \ge 0$ and continuous functions $e_1, e_2, \dots$ with $T e_j = \mu_j e_j$ and $\int_a^b e_j e_l = 1$ if $j = l$ and $0$ otherwise, such that
$$ k(x, y) = \sum_j \mu_j \, e_j(x) \, e_j(y) , $$
where the series converges absolutely and uniformly on $[a, b] \times [a, b]$.
:::

Mercer proved the theorem in 1909 [@mercer1909]. It gives the feature map $\varphi(x) = (\sqrt{\mu_j} \, e_j(x))_j$ into the square summable sequences. We do not use it later.

## Link: Hilbert spaces {#sec:krn-link-n6 link=N6}

N6 calls a complete inner product space a Hilbert space and proves two facts about it that this section used in special cases. Each closed subspace has an orthogonal projection, which is the argument by the parallelogram law in the uniqueness part above. And each continuous linear functional $\ell$ has the form $\ell(f) = \langle f, g \rangle$ for one $g$, by the Riesz representation theorem.

With these facts there is a shorter definition. An RKHS is a Hilbert space of functions on $\mathcal{X}$ in which each evaluation $f \mapsto f(x)$ is continuous. Riesz then gives the function $k(\cdot, x)$ that represents evaluation at $x$, and the reproducing property is its defining equation. @prop:krn-evaluation is the converse.

::: check chk:krn-rkhs
1. In the space of linear functions of the linear kernel, find $\lVert f \rVert_{\mathcal{H}}$ for $f(x) = 3 x_1 - 4 x_2$ on $\mathbb{R}^2$, and check @prop:krn-evaluation at $x = (1, 1)$.
2. Let $f = k(\cdot, x_1) - k(\cdot, x_2)$ for the Gaussian kernel of width 1 at $x_1 = 0$ and $x_2 = 1$ on the line. Find $\lVert f \rVert_{\mathcal{H}}^2$.
3. Why must every function in the RKHS of the Gaussian kernel be bounded?
:::
