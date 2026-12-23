---
title: Lieb's theorem
---

To prove @eq:mci-wish we must replace $e^{X_1}$ by its mean, while the other summands stay fixed. Write $Y = e^{X_1}$ and collect the rest in a symmetric matrix $H$. We want $\mathbb{E} \operatorname{tr} e^{H + \log Y} \le \operatorname{tr} e^{H + \log \mathbb{E} Y}$. This is Jensen's inequality for the function $A \mapsto \operatorname{tr} e^{H + \log A}$, so we need that this function is concave. For numbers it is the linear function $e^H A$. For matrices the concavity is a theorem of Elliott Lieb.

We write the function as a maximum. For positive definite $n \times n$ matrices $A$ and $B$ let
$$ D(A \Vert B) = \operatorname{tr}\big( A \log A - A \log B - A + B \big) . $$ {#eq:mci-relative-entropy}
This is the relative entropy of matrices. For diagonal matrices whose entries are the probabilities of two laws it is the relative entropy of Chapter 5.

::: theorem thm:mci-joint-convexity (Joint convexity) {lean="none: not in Mathlib"}
We have $D(A \Vert B) \ge 0$, with equality only for $A = B$. The function $D$ is convex on the pairs of positive definite matrices. More generally, let $(T, Y)$ be a random pair of positive definite matrices with integrable entries. Then
$$ D(\mathbb{E} T \Vert \mathbb{E} Y) \le \mathbb{E} D(T \Vert Y) . $$ {#eq:mci-joint-convexity}
:::

The idea is to write $D$ as an integral of maxima of functions that are linear in the pair. For such a function the mean goes through, and the maximum of the means is at most the mean of the maximum.

::: proof
*Step 1: numbers.* For $a, b > 0$
$$ a \log \frac ab - a + b = \int_0^\infty \frac{(a - b)^2}{b + sa} \cdot \frac{ds}{(1 + s)^2} . $$ {#eq:mci-scalar-entropy}
Put $u = 1 + s$ and $d = b - a$. Then $b + sa = d + au$, and $\frac{d^2}{(d + au) u^2} = \frac{d}{u^2} - \frac au + \frac{a^2}{d + au}$. The integral over $u \ge 1$ is $d - a \big[ \log \frac{u}{d + au} \big]_1^\infty = d - a \log \frac ba$.

*Step 2: matrices.* Let $u_1, \ldots, u_n$ be an orthonormal basis with $A u_i = a_i u_i$, and $v_1, \ldots, v_n$ one with $B v_j = b_j v_j$. The squares $\langle u_i, v_j \rangle^2$ have the sum $1$ over $i$ and over $j$, and $\operatorname{tr}(A \log B) = \sum_{i,j} a_i \log(b_j) \langle u_i, v_j \rangle^2$. So $D(A \Vert B) = \sum_{i,j} \langle u_i, v_j \rangle^2 \big( a_i \log \frac{a_i}{b_j} - a_i + b_j \big)$. Since $\langle u_i, (A - B) v_j \rangle = (a_i - b_j) \langle u_i, v_j \rangle$, Step 1 gives
$$ D(A \Vert B) = \int_0^\infty \sum_{i,j} \frac{\langle u_i, (A - B) v_j \rangle^2}{b_j + s a_i} \, \frac{ds}{(1 + s)^2} . $$ {#eq:mci-entropy-integral}
So $D(A \Vert B) \ge 0$. If $D(A \Vert B) = 0$, then all numbers $\langle u_i, (A - B) v_j \rangle$ are $0$, and $A = B$.

*Step 3: a maximum.* For numbers $k$ and $c > 0$ we have $k^2/c = \max_y (2ky - cy^2)$. Take a real $n \times n$ matrix $R$ with the coordinates $y_{ij} = \langle u_i, R v_j \rangle$. Then $\sum_{i,j} a_i y_{ij}^2 = \operatorname{tr}(R^{\mathsf T} A R)$ and $\sum_{i,j} b_j y_{ij}^2 = \operatorname{tr}(R B R^{\mathsf T})$. So the sum in @eq:mci-entropy-integral is
$$ q_s(A, B) = \max_R \, \ell_{s,R}(A, B) , \qquad \ell_{s,R}(A, B) = 2 \operatorname{tr}\big( R^{\mathsf T} (A - B) \big) - s \operatorname{tr}(R^{\mathsf T} A R) - \operatorname{tr}(R B R^{\mathsf T}) . $$
For fixed $s$ and $R$ the function $\ell_{s,R}$ is linear in $(A, B)$.

*Step 4: the mean.* The matrix $\mathbb{E} Y$ is positive definite, since $\langle x, (\mathbb{E} Y) x \rangle = \mathbb{E} \langle x, Yx \rangle > 0$ for $x \ne 0$. The same holds for $\mathbb{E} T$. By linearity $\ell_{s,R}(\mathbb{E} T, \mathbb{E} Y) = \mathbb{E} \, \ell_{s,R}(T, Y) \le \mathbb{E} \, q_s(T, Y)$ for each $R$. Take the maximum over $R$ on the left, and then the integral over $s$. All functions are at least $0$, so Tonelli's theorem (@thm:fub-tonelli) gives @eq:mci-joint-convexity. The function $q_s(T, Y)$ is measurable in $s$ and the outcome together, because the supremum over the $R$ with rational entries has the same value. A pair with two values, of the probabilities $\theta$ and $1 - \theta$, gives the convexity.
:::

::: lemma lem:mci-variational (Variational formula) {lean="none: not in Mathlib"}
Let $H$ be symmetric and $A$ positive definite. Then
$$ \operatorname{tr} e^{H + \log A} = \max_T \big( \operatorname{tr}(TH) + \operatorname{tr} A - D(T \Vert A) \big) , $$ {#eq:mci-variational}
where $T$ runs over the positive definite matrices. The maximum is at $T = e^{H + \log A}$ and at no other $T$.
:::

This is @thm:lsi-variational for matrices, and it follows from $D \ge 0$ (@exr:mci-variational).

::: theorem thm:mci-lieb (Lieb's concavity theorem) {lean="none: not in Mathlib"}
Let $H$ be a symmetric $n \times n$ matrix. The function $f(A) = \operatorname{tr} e^{H + \log A}$ is concave on the positive definite $n \times n$ matrices. For a random positive definite matrix $Y$ with integrable entries
$$ \mathbb{E} \operatorname{tr} e^{H + \log Y} \le \operatorname{tr} e^{H + \log \mathbb{E} Y} . $$ {#eq:mci-lieb}
:::

This is **Lieb's concavity theorem** in the form that we need.

::: proof
As in the proof of @thm:mci-joint-convexity, $\mathbb{E} Y$ is positive definite. Let $T = e^{H + \log Y}$ be the point of the maximum in @eq:mci-variational for $A = Y$. The logarithm is continuous on the positive definite matrices, by @eq:mci-log-integral for matrices and dominated convergence (@thm:mct-dominated), so $T$ is a random matrix. By @thm:mci-golden-thompson and @eq:mci-trace-norm, $\operatorname{tr} T \le \operatorname{tr}(e^H Y) \le \lVert e^H \rVert \operatorname{tr} Y$. So the entries of $T$ are integrable, and
$$ \mathbb{E} f(Y) = \operatorname{tr}\big( (\mathbb{E} T) H \big) + \operatorname{tr} \mathbb{E} Y - \mathbb{E} D(T \Vert Y) \le \operatorname{tr}\big( (\mathbb{E} T) H \big) + \operatorname{tr} \mathbb{E} Y - D(\mathbb{E} T \Vert \mathbb{E} Y) \le f(\mathbb{E} Y) . $$
The first inequality is @thm:mci-joint-convexity. The second one is @eq:mci-variational for $A = \mathbb{E} Y$, where $\mathbb{E} T$ is one of the matrices in the maximum. A matrix $Y$ with two values gives the concavity.
:::

@fig:mci-lieb shows $f$ on a segment of matrices.

::: figure fig:mci-lieb {fig=p8-mci-lieb width=0.85}
The function $f$ of @thm:mci-lieb on the segment $(1 - s) A_0 + s A_1$, solid, and its chord, dashed. Here $A_0 = \operatorname{diag}(4, \frac1{10})$, $A_1 = \operatorname{diag}(\frac1{10}, 4)$, and $H$ has the rows $(0, 1)$ and $(1, 0)$. The vertical axis starts at $4$.
:::

::: theorem thm:mci-master (Master inequality) {lean="none: rests on Lieb's concavity theorem"}
Let $X_1, \ldots, X_N$ be independent random symmetric $n \times n$ matrices such that the entries of each $e^{X_i}$ are integrable. Then
$$ \mathbb{E} \operatorname{tr} \exp\Big( \sum_{i=1}^N X_i \Big) \le \operatorname{tr} \exp\Big( \sum_{i=1}^N \log \mathbb{E} e^{X_i} \Big) . $$ {#eq:mci-master}
:::

::: proof
Let $L_i = \log \mathbb{E} e^{X_i}$ and $H_k = \sum_{i < k} X_i + \sum_{i > k} L_i$. The matrices $H_k$ and $X_k$ are independent. Take the mean over $X_k$ first, for a fixed value of $H_k$. This is allowed by Tonelli's theorem. Then @eq:mci-lieb with $H = H_k$ and $Y = e^{X_k}$ gives
$$ \mathbb{E} \operatorname{tr} e^{H_k + X_k} \le \mathbb{E} \operatorname{tr} e^{H_k + L_k} . $$
For $k = N$ the left side is that of @eq:mci-master. Since $H_k + L_k = H_{k-1} + X_{k-1}$, we go on with $k - 1$. After the step $k = 1$ no random matrix is left.
:::

The summands are not bounded here, and the entries within one $X_i$ may depend on each other in any way. With @prop:mci-laplace the theorem gives, for all $\lambda > 0$ with integrable $e^{\lambda X_i}$,
$$ \mathbb{P}\Big( \lambda_{\max}\Big( \sum_i X_i \Big) \ge t \Big) \le e^{-\lambda t} \operatorname{tr} \exp\Big( \sum_i \log \mathbb{E} e^{\lambda X_i} \Big) . $$ {#eq:mci-master-tail}

::: check chk:mci-lieb
1. Compute $D(A \Vert B)$ for $n = 1$, and check @eq:mci-variational there.
2. What is $f$ in @thm:mci-lieb for $H = 0$?
3. Is $A \mapsto \operatorname{tr} e^{H + A}$ concave on the symmetric matrices? Take $n = 1$.
:::
