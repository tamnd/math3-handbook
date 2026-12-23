---
title: Comparison with a Gaussian process
---

The upper bound @thm:gnc-upper holds for sub-Gaussian increments. The lower bound @thm:gnc-majorizing holds for Gaussian processes. Put together, they compare the two without any computation of $\gamma_2$.

::: theorem thm:gnc-comparison (Comparison) {lean="none: it rests on thm:gnc-majorizing"}
Let $(X_t)_{t \in T}$ be a centred process, let $(Y_t)_{t \in T}$ be a centred Gaussian process, and let $K \ge 0$ be a number with
$$ \lVert X_s - X_t \rVert_{\psi_2} \le K \, \big( \mathbb{E} (Y_s - Y_t)^2 \big)^{1/2} \qquad (s, t \in T) . $$ {#eq:gnc-comparison-increments}
Then, with a universal constant $C$,
$$ \mathbb{E} \sup_{t \in T} X_t \le C K \, \mathbb{E} \sup_{t \in T} Y_t . $$ {#eq:gnc-comparison}
If $(X_t)$ is not centred, then $\mathbb{E} \sup_{s, t \in T} \lvert X_s - X_t \rvert \le C K \, \mathbb{E} \sup_{t \in T} Y_t$ is still true.
:::

::: proof
Let $d$ be the canonical metric of $(Y_t)$. By @eq:gnc-comparison-increments $(X_t)$ has sub-Gaussian increments for $d$ with the constant $K$. So @thm:gnc-upper and the lower bound of @thm:gnc-majorizing give
$$ \mathbb{E} \sup_t X_t \le 3.5 \, K \, \gamma_2(T, d) \le \frac{3.5}{c} \, K \, \mathbb{E} \sup_t Y_t . $$
For a process that is not centred use @eq:gnc-upper-pairs, with $7$ in place of $3.5$.
:::

For a Gaussian process $(X_t)$ the theorem of Sudakov and Fernique says the same with the constant $1$. The new point is that $(X_t)$ can be any sub-Gaussian process. Gaussian processes have the largest suprema among all processes with the same increments, up to a constant.

::: example ex:gnc-signs (Signs and Gaussian variables)
Let $T \subseteq \mathbb{R}^n$ be bounded, let $\varepsilon_1, \ldots, \varepsilon_n$ be independent random signs, $X_t = \sum_i \varepsilon_i t_i$ and $Y_t = \sum_i g_i t_i$. By @prop:sgv-sum the increments satisfy @eq:gnc-comparison-increments with a universal $K$. So the process of signs is at most $C$ times the Gaussian one. How large is the loss?

*Sphere.* For $T = S^{n-1}$ the suprema are the lengths of the two vectors. The signs give exactly $\sqrt n$, and the Gaussian vector gives a mean between $\sqrt{n - 1}$ and $\sqrt n$. There is no loss.

*Coordinate vectors.* For $T = \{e_1, \ldots, e_n\}$ the maximum of the signs has the mean $1 - 2^{1-n} < 1$. The Gaussian maximum grows like $\sqrt{2 \log n}$. So @eq:gnc-comparison has no converse.
:::

@fig:gnc-comparison shows both sets. Section 12.8 comes back to the process of signs.

::: figure fig:gnc-comparison {fig=p8-gnc-comparison width=1.0 panels=2}
The mean of the supremum for signs (dashed) and for Gaussian variables (solid) against the dimension $n$. (a) The unit sphere, where the two curves are nearly equal. (b) The coordinate vectors, where the signs stay below $1$. The horizontal axis of (b) is logarithmic.
:::

## Chevet's inequality for sub-Gaussian matrices

@thm:gcp-chevet compares a Gaussian matrix with two Gaussian vectors. Its proof uses the exact covariances. The comparison theorem needs only an upper bound for the increments, so it also covers matrices with other entries. As in Chapter 8, $r(T) = \sup_{x \in T} \lvert x \rvert$, and $w(T)$ is the Gaussian width.

::: corollary cor:gnc-chevet (Chevet's inequality for sub-Gaussian matrices) {lean="none: it rests on thm:gnc-comparison"}
Let $A$ be an $m \times n$ matrix with independent entries $a_{ij}$ of mean $0$ and with $\lVert a_{ij} \rVert_{\psi_2} \le K$. Let $T \subseteq \mathbb{R}^n$ and $S \subseteq \mathbb{R}^m$ be bounded and nonempty. Then
$$ \mathbb{E} \sup_{x \in T, \, y \in S} \langle Ax, y \rangle \le C K \big( r(S) \, w(T) + r(T) \, w(S) \big) . $$ {#eq:gnc-chevet}
:::

The Gaussian process for the comparison is
$$ Y_{x,y} = r(S) \, \langle g, x \rangle + r(T) \, \langle h, y \rangle $$
with independent standard Gaussian vectors $g$ and $h$ (@exr:gnc-chevet). In contrast to @thm:gcp-chevet, no condition on the point $0$ or on spheres is necessary. For two unit spheres @eq:gnc-chevet is $\mathbb{E} \lVert A \rVert \le CK(\sqrt n + \sqrt m)$ again. Sparse vectors show what is new.

::: example ex:gnc-sparse (The norm on sparse vectors)
Let $n = 10{,}000$ and $m = 100$, let $T$ be the set of the unit vectors in $\mathbb{R}^n$ with at most $s = 5$ entries that are not $0$, and let $S = S^{m-1}$. The length of a part of $g$ with $s$ entries has a mean of at most $\sqrt s$, and by @thm:lsi-herbst it deviates like a Gaussian variable. So @prop:sgv-maximum for the $\binom ns$ supports gives $w(T) \le \sqrt s + \sqrt{2 \log \binom ns} < 11.4$. So for a matrix of random signs
$$ \mathbb{E} \sup_{x \in T} \lvert Ax \rvert \le CK (11.4 + 10) , $$
while $\mathbb{E} \lVert A \rVert$ has the order $\sqrt n + \sqrt m = 110$.
:::

## Convex hulls of small variables

In Section 12.1 the process is a sequence of variables whose standard deviations decrease like $1/\sqrt{\log k}$. By the union bound such a sequence has a finite supremum. It turns out that each bounded Gaussian process comes from such a sequence.

::: proposition prop:gnc-hull (Convex hull of a sequence) {lean="none: it rests on thm:gnc-majorizing"}
Let $(X_t)_{t \in T}$ be a centred Gaussian process with $X_{t_0} = 0$ for one point $t_0$ and with $M = \mathbb{E} \sup_t X_t < \infty$. There are variables $Y_1, Y_2, \ldots$, which are jointly Gaussian with the process and have the mean $0$, such that
$$ \lVert Y_k \rVert_{L^2} \le \frac{CM}{\sqrt{1 + \log k}} \qquad (k \ge 1) , $$ {#eq:gnc-hull}
and each $X_t$ is the limit in $L^2$ of convex combinations of $0, Y_1, Y_2, \ldots$
:::

Without the hypothesis on $t_0$ the statement holds for the differences $X_t - X_{t_0}$. The variables $Y_k$ are scaled links of a chain, and $X_t$ is the sum of its links (@exr:gnc-hull). Conversely, let @eq:gnc-hull hold. The supremum over a convex hull is the supremum over the sequence, so $\mathbb{E} \sup_t X_t \le \mathbb{E} \sup_k \lvert Y_k \rvert \le 2.1 \, CM$ by the union bound of @prop:chn-gap. In this sense the example at the start of the chapter is the general case.

::: check chk:gnc-comparison
1. In @thm:gnc-comparison let $T$ have two points. Which inequality is @eq:gnc-comparison then?
2. Is @thm:gnc-comparison true for a process $(X_t)$ with $\mathbb{E}(X_s - X_t)^2 \le \mathbb{E}(Y_s - Y_t)^2$ and no other condition? Test $n$ independent variables with $\mathbb{P}(X_i = \sqrt n) = \frac1n$ and $X_i = 0$ otherwise, minus their means.
3. Which $Y_k$ and $M$ does @prop:gnc-hull allow for the points of @ex:gnc-first-points together with $0$?
:::
