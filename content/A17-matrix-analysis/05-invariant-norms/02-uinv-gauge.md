---
title: Gauge functions
---

A unitarily invariant norm depends only on the singular values, so it is a function of a list in $\mathbb{R}^n$. In this section we find the functions that occur. For $x \in \mathbb{R}^n$ we write $|x| = (|x_1|, \dots, |x_n|)$, and $x \le y$ means $x_i \le y_i$ for each $i$. The vectors $e_1, \dots, e_n$ are the standard basis of $\mathbb{R}^n$.

::: definition def:uinv-gauge (Symmetric gauge function) {lean="none: Mathlib has norms, but not this class of norms"}
A function $\Phi : \mathbb{R}^n \to [0, \infty)$ is a symmetric gauge function if it is a norm on $\mathbb{R}^n$ and
$$ \Phi(Px) = \Phi(x) \quad \text{and} \quad \Phi(Dx) = \Phi(x) $$
for each $x \in \mathbb{R}^n$, each permutation matrix $P$ and each diagonal matrix $D$ with the diagonal entries $\pm 1$.
:::

So a symmetric gauge function does not change when you reorder the entries or change their signs. In particular $\Phi(x) = \Phi(|x|) = \Phi(|x|^\downarrow)$. The examples that we use most are these. For $1 \le p < \infty$ put
$$ \Phi_p(x) = \Big( \sum_{i = 1}^n |x_i|^p \Big)^{1/p} , \qquad \Phi_\infty(x) = \max_i |x_i| , $$
and for $1 \le k \le n$ put $\Phi_{(k)}(x) = S_k(|x|)$, the sum of the $k$ largest numbers $|x_i|$. Each of these functions is unchanged under orders and signs. Below, @lem:uinv-holder-lists proves that $\Phi_p$ is a norm. The function $\Phi_{(k)}$ is a norm by @eq:majz-max-form. It is the maximum over the sets $I$ with $k$ elements of $\sum_{i \in I} |x_i|$, and each of these sums satisfies the triangle inequality. A maximum of such functions satisfies it too. Also $\Phi_{(k)}(x) \ge \max_i |x_i|$, which is positive for $x \ne 0$. Note that $\Phi_{(1)} = \Phi_\infty$ and $\Phi_{(n)} = \Phi_1$.

@fig:uinv-gauges shows the unit balls of some of these functions for $n = 2$.

::: figure fig:uinv-gauges {fig=a17-uinv-gauges width=0.95}
The unit balls $\{x \in \mathbb{R}^2 : \Phi(x) \le 1\}$ of $\Phi_1$ (teal), $\Phi_{3/2}$ (purple), $\Phi_2$ (orange), $\Phi_4$ (red) and $\Phi_\infty$ (blue). For $n = 2$ the Ky Fan functions are $\Phi_{(1)} = \Phi_\infty$ and $\Phi_{(2)} = \Phi_1$. See that each ball lies between the teal square and the blue square, as @eq:uinv-gauge-bounds says. Each ball is unchanged by the reflections in the dashed lines.
:::

::: lemma lem:uinv-gauge-monotone (Gauge functions are monotone) {lean="none: Mathlib has no symmetric gauge functions and no majorization"}
Let $\Phi$ be a symmetric gauge function on $\mathbb{R}^n$, and let $x, y \in \mathbb{R}^n$.

1. If $|x_i| \le |y_i|$ for each $i$, then $\Phi(x) \le \Phi(y)$.
2. If $x$ and $y$ have entries $\ge 0$ and $x \prec_w y$, then $\Phi(x) \le \Phi(y)$.
:::

::: proof
Part 1. Since $\Phi(x) = \Phi(|x|)$, we may assume $0 \le x \le y$. First let $x$ and $y$ differ only in the entry $i$, so $0 \le x_i \le y_i$. If $y_i = 0$, then $x = y$, and there is nothing to prove. So let $y_i > 0$. Let $y'$ be $y$ with the entry $i$ replaced by $-y_i$, so $\Phi(y') = \Phi(y)$. Put $t = x_i/y_i \in [0, 1]$. Then
$$ x = \frac{1 + t}{2} \, y + \frac{1 - t}{2} \, y' , $$
since the entry $i$ of the right side is $\frac{1 + t}2 y_i - \frac{1 - t}2 y_i = ty_i = x_i$, and the other entries are those of $y$. By the triangle inequality, $\Phi(x) \le \frac{1 + t}2 \Phi(y) + \frac{1 - t}2 \Phi(y') = \Phi(y)$. In general, let $z^{(j)}$ have the entries $y_1, \dots, y_j, x_{j + 1}, \dots, x_n$, so $z^{(0)} = x$ and $z^{(n)} = y$. The lists $z^{(j - 1)}$ and $z^{(j)}$ differ only in the entry $j$, and $0 \le x_j \le y_j$. So $\Phi(z^{(j - 1)}) \le \Phi(z^{(j)})$ for each $j$, and $\Phi(x) \le \Phi(y)$.

Part 2. By part 2 of @thm:majz-weak there is a $u \in \mathbb{R}^n$ with $x \le u$ and $u \prec y$. By part 4 of @thm:majz-hlp, $u = \sum_P t_PPy$ with weights $t_P \ge 0$ of sum $1$, where $P$ runs over the permutation matrices. So
$$ \Phi(u) \le \sum_P t_P \Phi(Py) = \sum_P t_P \Phi(y) = \Phi(y) . $$
Since $0 \le x \le u$, we have $|x_i| \le |u_i|$ for each $i$, and part 1 gives $\Phi(x) \le \Phi(u) \le \Phi(y)$.
:::

The signs matter in part 2. For $n = 1$ the list $(-2)$ is weakly majorized by $(1)$, but $\Phi(-2) = 2\Phi(1)$.

Part 1 also gives bounds. Let $m = \max_i |x_i| = |x_j|$. Then $|me_j| \le |x|$, so $m\Phi(e_j) \le \Phi(x)$. The triangle inequality for $x = \sum_i x_ie_i$ gives the upper bound. Since $\Phi(e_j) = \Phi(e_1)$ by symmetry,
$$ \Phi(e_1) \max_i |x_i| \le \Phi(x) \le \Phi(e_1) \sum_{i = 1}^n |x_i| . $$ {#eq:uinv-gauge-bounds}
Hence $|\Phi(x) - \Phi(y)| \le \Phi(x - y) \le \Phi(e_1) \sum_i |x_i - y_i|$, and $\Phi$ is continuous.

Next we prove that $\Phi_p$ is a norm. The proof gives Hölder's inequality for lists, which Section 5.4 needs. For $1 \le p \le \infty$ the conjugate exponent $q$ is given by $1/p + 1/q = 1$, with $q = \infty$ for $p = 1$ and $q = 1$ for $p = \infty$. For a real $t$ put $\operatorname{sgn} t = 1$ if $t \ge 0$ and $\operatorname{sgn} t = -1$ if $t < 0$, so $t \operatorname{sgn} t = |t|$.

::: lemma lem:uinv-holder-lists (Hölder's inequality for lists) {lean="none: Mathlib has Hölder's inequality for finite sums, but not in this form with the maximum"}
Let $1 \le p \le \infty$ with the conjugate exponent $q$. For $x, y \in \mathbb{R}^n$,
$$ \Big| \sum_{i = 1}^n x_iy_i \Big| \le \Phi_p(x)\Phi_q(y) , $$
and for each $x$ there is a $y$ with $\Phi_q(y) = 1$ and $\sum_i x_iy_i = \Phi_p(x)$. So $\Phi_p(x) = \max\{\sum_i x_iy_i : \Phi_q(y) \le 1\}$, and $\Phi_p$ is a symmetric gauge function.
:::

::: proof
The case $p = 1$ follows from $\sum_i |x_i||y_i| \le \max_j |y_j| \sum_i |x_i|$, and the case $p = \infty$ is the same with $x$ and $y$ exchanged. Let $1 < p < \infty$, so $1 < q < \infty$. First we prove Young's inequality: $ab \le a^p/p + b^q/q$ for $a, b \ge 0$. It is clear if $a = 0$ or $b = 0$. Otherwise use the function $-\log$, which is convex on $(0, \infty)$ by @prop:convex-second-derivative, since its second derivative is $1/t^2 > 0$. With the weights $1/p$ and $1/q$,
$$ -\log\Big(\frac{a^p}{p} + \frac{b^q}{q}\Big) \le -\frac1p \log a^p - \frac1q \log b^q = -\log(ab) , $$
and the logarithm is increasing. Now $\Phi_p(x) = 0$ only for $x = 0$, and the inequality is clear if $x = 0$ or $y = 0$. Otherwise put $a_i = |x_i|/\Phi_p(x)$ and $b_i = |y_i|/\Phi_q(y)$. Then $\sum_i a_i^p = \sum_i b_i^q = 1$, and Young's inequality gives
$$ \frac{\sum_i |x_iy_i|}{\Phi_p(x)\Phi_q(y)} = \sum_i a_ib_i \le \frac1p \sum_i a_i^p + \frac1q \sum_i b_i^q = \frac1p + \frac1q = 1 . $$
So $|\sum_i x_iy_i| \le \sum_i |x_iy_i| \le \Phi_p(x)\Phi_q(y)$.

Now the vector $y$. For $x = 0$ take $y = e_1$. Let $x \ne 0$. For $p = 1$ take $y_i = \operatorname{sgn} x_i$. For $p = \infty$ choose $j$ with $|x_j| = \max_i |x_i|$ and take $y = (\operatorname{sgn} x_j)e_j$. For $1 < p < \infty$ take
$$ y_i = \frac{\operatorname{sgn}(x_i)\, |x_i|^{p - 1}}{\Phi_p(x)^{p - 1}} . $$
Then $\sum_i x_iy_i = \sum_i |x_i|^p/\Phi_p(x)^{p - 1} = \Phi_p(x)$. Since $(p - 1)q = p$, we get $\Phi_q(y)^q = \sum_i |x_i|^p/\Phi_p(x)^p = 1$. In all cases $\Phi_q(y) = 1$ and $\sum_i x_iy_i = \Phi_p(x)$. With the first part this gives the formula with the maximum.

The formula gives the triangle inequality. Choose $y$ with $\Phi_q(y) \le 1$ and $\sum_i (x_i + x'_i)y_i = \Phi_p(x + x')$. Then $\Phi_p(x + x') = \sum_i x_iy_i + \sum_i x'_iy_i \le \Phi_p(x) + \Phi_p(x')$. Also $\Phi_p(cx) = |c|\Phi_p(x)$, and $\Phi_p(x) > 0$ for $x \ne 0$. Orders and signs do not change $\Phi_p$.
:::

Now we pass to matrices. For a symmetric gauge function $\Phi$ on $\mathbb{R}^n$ and $A \in M_n$ put
$$ \lVert A \rVert_\Phi = \Phi(\sigma(A)) = \Phi(\sigma_1(A), \dots, \sigma_n(A)) . $$

::: theorem thm:uinv-von-neumann (von Neumann) {lean="none: Mathlib has no unitarily invariant norms"}
1. For each symmetric gauge function $\Phi$ on $\mathbb{R}^n$, the function $A \mapsto \lVert A \rVert_\Phi$ is a unitarily invariant norm on $M_n$.
2. For each unitarily invariant norm $N$ on $M_n$, the function $\Phi_N(x) = N(\operatorname{diag}(x))$ is a symmetric gauge function on $\mathbb{R}^n$, and $N(A) = \Phi_N(\sigma(A))$ for each $A \in M_n$.
3. The maps $\Phi \mapsto \lVert \cdot \rVert_\Phi$ and $N \mapsto \Phi_N$ are bijections, and each is the inverse of the other.
:::

::: proof
Part 1. The number $\lVert A \rVert_\Phi$ is $\ge 0$. If $\lVert A \rVert_\Phi = 0$, then $\sigma(A) = 0$, so $\lVert Ax \rVert \le \sigma_1(A)\lVert x \rVert = 0$ for each $x$ by @eq:wmin-sigma-bounds, and $A = 0$. For a complex $c$ we have $(cA)^*(cA) = |c|^2A^*A$, so $\sigma(cA) = |c|\sigma(A)$ and $\lVert cA \rVert_\Phi = |c| \lVert A \rVert_\Phi$. For the triangle inequality let $A, B \in M_n$. By @cor:wmin-singular-sum,
$$ \sum_{i = 1}^k \sigma_i(A + B) \le \sum_{i = 1}^k \big(\sigma_i(A) + \sigma_i(B)\big) \qquad (k = 1, \dots, n) . $$
The list $\sigma(A) + \sigma(B)$ is decreasing, as a sum of two decreasing lists, so the right side is $S_k(\sigma(A) + \sigma(B))$. Thus $\sigma(A + B) \prec_w \sigma(A) + \sigma(B)$, and both lists have entries $\ge 0$. Part 2 of @lem:uinv-gauge-monotone gives
$$ \lVert A + B \rVert_\Phi = \Phi(\sigma(A + B)) \le \Phi(\sigma(A) + \sigma(B)) \le \Phi(\sigma(A)) + \Phi(\sigma(B)) . $$
Finally $\sigma(UAV) = \sigma(A)$ for unitary $U$ and $V$, as we saw in Section 5.1. So $\lVert UAV \rVert_\Phi = \lVert A \rVert_\Phi$.

Part 2. The map $x \mapsto \operatorname{diag}(x)$ from $\mathbb{R}^n$ to $M_n$ is linear and one to one, so $\Phi_N$ is a norm on $\mathbb{R}^n$. Let $P$ be a permutation matrix with $Pe_j = e_{\pi(j)}$. Then $(Px)_{\pi(j)} = x_j$, and
$$ P\operatorname{diag}(x)P^Te_{\pi(j)} = P\operatorname{diag}(x)e_j = x_je_{\pi(j)} = (Px)_{\pi(j)} e_{\pi(j)} . $$
So $P\operatorname{diag}(x)P^T = \operatorname{diag}(Px)$. The matrix $P$ is real orthogonal, hence unitary, so $\Phi_N(Px) = N(P\operatorname{diag}(x)P^T) = \Phi_N(x)$. A diagonal matrix $D$ with the entries $\pm 1$ is unitary, and $D\operatorname{diag}(x) = \operatorname{diag}(Dx)$, so $\Phi_N(Dx) = \Phi_N(x)$. Thus $\Phi_N$ is a symmetric gauge function. By @cor:spec-svd there are unitary matrices $U$ and $V$ with $A = U\operatorname{diag}(\sigma(A))V^*$. Hence $N(A) = N(\operatorname{diag}(\sigma(A))) = \Phi_N(\sigma(A))$.

Part 3. Part 2 says that the norm $\lVert \cdot \rVert_{\Phi_N}$ is $N$. Conversely, start with $\Phi$ and put $N = \lVert \cdot \rVert_\Phi$. The matrix $\operatorname{diag}(x)^*\operatorname{diag}(x) = \operatorname{diag}(|x_1|^2, \dots, |x_n|^2)$ has the eigenvalues $|x_i|^2$, so $\sigma(\operatorname{diag}(x)) = |x|^\downarrow$. Thus $\Phi_N(x) = \Phi(|x|^\downarrow) = \Phi(x)$, and $\Phi_N = \Phi$.
:::

So every unitarily invariant norm has the form $\lVert \cdot \rVert_\Phi$, and we use this notation from now on. The norms of the examples have names. The Ky Fan $k$-norm is the sum of the $k$ largest singular values,
$$ \lVert A \rVert_{(k)} = \sigma_1(A) + \dots + \sigma_k(A) , $$
the norm of $\Phi_{(k)}$. The Schatten $p$-norm is the norm of $\Phi_p$: $\lVert A \rVert_p = (\sum_i \sigma_i(A)^p)^{1/p}$ for $1 \le p < \infty$, and $\lVert A \rVert_\infty = \sigma_1(A) = \lVert A \rVert$. The Schatten $2$-norm is the Frobenius norm, since $\sum_i \sigma_i(A)^2 = \operatorname{tr} A^*A$. The Schatten $1$-norm $\lVert A \rVert_1 = \lVert A \rVert_{(n)}$ is the trace norm, also called the nuclear norm. In Section 5.1 we met $\lVert \cdot \rVert_\infty$, $\lVert \cdot \rVert_2$ and $\lVert \cdot \rVert_1$.

A unitarily invariant norm on rectangular matrices works in the same way. Let $A$ be $m \times n$, put $s = \max(m, n)$, and let $\hat A$ be the $s \times s$ matrix with $A$ in the upper left corner and zeros elsewhere. Then $\hat A^*\hat A$ has the eigenvalues of $A^*A$ and some zeros, so $\sigma_i(\hat A) = \sigma_i(A)$ for each $i$. For a symmetric gauge function $\Phi$ on $\mathbb{R}^s$ we put $\lVert A \rVert_\Phi = \lVert \hat A \rVert_\Phi = \Phi(\sigma_1(A), \dots, \sigma_s(A))$. The results of this chapter for square matrices then apply to $\hat A$. Chapter 6 uses this form.

::: check chk:uinv-gauge
1. Let $A = \begin{pmatrix} 0 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$. Find $\sigma(A)$, the three Ky Fan norms of $A$ and $\lVert A \rVert_2$.
2. Is $\Phi(x) = |x_1| + 2|x_2|$ a symmetric gauge function on $\mathbb{R}^2$?
3. Prove that $\Phi(x) = \max(\Phi_\infty(x), \Phi_1(x)/2)$ is a symmetric gauge function on $\mathbb{R}^3$.
:::
