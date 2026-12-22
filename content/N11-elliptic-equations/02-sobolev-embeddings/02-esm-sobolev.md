---
title: The Sobolev inequality
---

The derivative in the direction of the axis $i$ controls $u$ on each line parallel to this axis. For $u \in C_c^1(\mathbb{R}^n)$ and $x \in \mathbb{R}^n$ the integrals from the left and from the right give
$$ 2 |u(x)| \le \int_{-\infty}^\infty |\partial_i u| \, dx_i , \qquad i = 1, \dots, n . $$ {#eq:esm-lines}
The right side does not depend on $x_i$. So $|u|$ has $n$ bounds, and each of them forgets one coordinate. The next lemma says how to join such bounds.

## Volume and shadows

For $x \in \mathbb{R}^n$ let $\hat x_i \in \mathbb{R}^{n-1}$ be the point $x$ without its coordinate $x_i$.

::: lemma lem:esm-loomis-whitney (Loomis-Whitney inequality)
Let $n \ge 2$, and let $f_1, \dots, f_n \colon \mathbb{R}^{n-1} \to [0, \infty]$ be measurable. With the rule $0 \cdot \infty = 0$
$$ \int_{\mathbb{R}^n} \prod_{i=1}^n f_i(\hat x_i) \, dx \le \prod_{i=1}^n \Big( \int_{\mathbb{R}^{n-1}} f_i^{\,n-1} \, dy \Big)^{1/(n-1)} . $$ {#eq:esm-loomis-whitney}
This is the **Loomis-Whitney inequality**.
:::

::: proof
We use induction on $n$. For $n = 2$ both sides are $\int f_1 \, dy \int f_2 \, dy$ by Tonelli's theorem.

*The step from $n$ to $n + 1$.* We fix the last coordinate $t = x_{n+1}$, use the lemma for $n$, and then integrate over $t$. Write $x = (x', t)$ with $x' \in \mathbb{R}^n$. Then $f_{n+1}$ is a function of $x'$, and for $i \le n$ the function $f_i(\hat x_i)$ depends on $\hat x'_i$ and $t$. Let $F(t)$ be the integral of the product over $x' \in \mathbb{R}^n$. By Hölder's inequality with the exponents $n$ and $n' = \frac{n}{n-1}$
$$ F(t) \le \lVert f_{n+1} \rVert_{L^n(\mathbb{R}^n)} \Big( \int_{\mathbb{R}^n} \prod_{i=1}^n f_i(\hat x'_i, t)^{n'} \, dx' \Big)^{1/n'} . $$
The lemma for $n$ and the functions $f_i(\cdot, t)^{n'}$ applies to the last integral. Since $n' (n - 1) = n$ and $\frac{1}{n'} \cdot \frac{1}{n-1} = \frac1n$, the result is
$$ F(t) \le \lVert f_{n+1} \rVert_{L^n(\mathbb{R}^n)} \prod_{i=1}^n h_i(t)^{1/n} , \qquad h_i(t) = \int_{\mathbb{R}^{n-1}} f_i(y, t)^n \, dy . $$
Now integrate over $t$. Hölder's inequality for $n$ factors with the exponent $n$ each, which follows from the case of two factors by induction, gives
$$ \int_{\mathbb{R}} \prod_{i=1}^n h_i^{1/n} \, dt \le \prod_{i=1}^n \Big( \int_{\mathbb{R}} h_i \, dt \Big)^{1/n} = \prod_{i=1}^n \lVert f_i \rVert_{L^n(\mathbb{R}^n)} . $$
This is @eq:esm-loomis-whitney for $n + 1$.
:::

The lemma has a meaning in geometry. Let $E \subset \mathbb{R}^n$ be open and bounded, and let $E_i$ be its *shadow* in the direction $i$, the set of all $\hat x_i$ with $x \in E$. If $f_i$ is $1$ on $E_i$ and $0$ elsewhere, then the product is at least $1$ on $E$. So
$$ |E|^{n-1} \le |E_1| \, |E_2| \cdots |E_n| . $$ {#eq:esm-shadows}
A body with small shadows has a small volume, as in @fig:esm-loomis-whitney.

::: figure fig:esm-loomis-whitney {fig=n11-esm-loomis-whitney width=0.75}
A body $E$ in $\mathbb{R}^3$ made of four unit cubes, and its three shadows on the walls and on the floor. Each shadow has the area $3$. @eq:esm-shadows reads $4^2 = 16 \le 3 \cdot 3 \cdot 3 = 27$.
:::

## The inequality

::: theorem thm:esm-sobolev (Gagliardo-Nirenberg-Sobolev inequality)
Let $n \ge 2$ and $1 \le p < n$. Each $u \in W^{1,p}(\mathbb{R}^n)$ is in $L^{p^*}(\mathbb{R}^n)$, and
$$ \lVert u \rVert_{L^{p^*}(\mathbb{R}^n)} \le K_{n,p} \, \lVert \nabla u \rVert_{L^p(\mathbb{R}^n)} , \qquad K_{n,p} = \frac{1}{2 \sqrt n} \cdot \frac{p (n - 1)}{n - p} . $$ {#eq:esm-sobolev}
This is the **Gagliardo-Nirenberg-Sobolev inequality**.
:::

::: proof
The plan: for $p = 1$ and $u \in C_c^1(\mathbb{R}^n)$ the lemma joins the bounds @eq:esm-lines. For $p > 1$ we use the case $p = 1$ for a power of $|u|$. Then we take limits.

*The case $p = 1$, $u \in C_c^1(\mathbb{R}^n)$.* Here $1^* = \frac{n}{n-1}$. Let $g_i(\hat x_i) = \frac12 \int_{\mathbb{R}} |\partial_i u| \, dx_i$. By @eq:esm-lines $|u|^n \le \prod_i g_i$, so $|u|^{n/(n-1)} \le \prod_i g_i^{1/(n-1)}$. The lemma with $f_i = g_i^{1/(n-1)}$ gives
$$ \int_{\mathbb{R}^n} |u|^{n/(n-1)} \, dx \le \prod_{i=1}^n \Big( \int_{\mathbb{R}^{n-1}} g_i \, dy \Big)^{1/(n-1)} = \prod_{i=1}^n \Big( \frac12 \lVert \partial_i u \rVert_{L^1} \Big)^{1/(n-1)} . $$
We raise this to the power $\frac{n-1}{n}$. The geometric mean is at most the arithmetic mean, and $\sum_i |\partial_i u| \le \sqrt n \, |\nabla u|$. So
$$ \lVert u \rVert_{L^{n/(n-1)}} \le \frac12 \prod_{i=1}^n \lVert \partial_i u \rVert_{L^1}^{1/n} \le \frac{1}{2n} \sum_{i=1}^n \lVert \partial_i u \rVert_{L^1} \le \frac{1}{2 \sqrt n} \, \lVert \nabla u \rVert_{L^1} . $$

*The case $1 < p < n$, $u \in C_c^\infty(\mathbb{R}^n)$, $u \ne 0$.* Let $s = \frac{p(n-1)}{n-p}$. Then $s > 1$, so $|t|^s$ is of class $C^1$, and $v = |u|^s$ is in $C_c^1(\mathbb{R}^n)$ with $|\nabla v| = s |u|^{s-1} |\nabla u|$. The first case for $v$ and Hölder's inequality give
$$ \Big( \int |u|^{sn/(n-1)} \, dx \Big)^{(n-1)/n} \le \frac{s}{2 \sqrt n} \int |u|^{s-1} |\nabla u| \, dx \le \frac{s}{2 \sqrt n} \Big( \int |u|^{(s-1) p'} \, dx \Big)^{1/p'} \lVert \nabla u \rVert_{L^p} . $$
We chose $s$ such that both powers of $|u|$ are $p^*$. Indeed $\frac{sn}{n-1} = \frac{np}{n-p} = p^*$. Also $s - 1 = \frac{n(p-1)}{n-p}$, and so $(s - 1) p' = \frac{np}{n-p} = p^*$. The inequality is $\lVert u \rVert_{L^{p^*}}^s \le \frac{s}{2\sqrt n} \lVert u \rVert_{L^{p^*}}^{s-1} \lVert \nabla u \rVert_{L^p}$. Since $0 < \lVert u \rVert_{L^{p^*}} < \infty$, we can divide by its power $s - 1$.

*Limits.* Let $u \in W^{1,p}(\mathbb{R}^n)$, and take test functions $u_j \to u$ in $W^{1,p}(\mathbb{R}^n)$ (@prop:esb-local-approximation). The inequality for $u_j - u_k$ shows that $(u_j)$ is a Cauchy sequence in $L^{p^*}$. A subsequence converges almost everywhere to its limit in $L^{p^*}$ and to $u$, so the two limits agree. Now let $j \to \infty$ in the inequality for $u_j$.
:::

The step with $|u|^s$ is the trick to remember. A power of $u$ is a new function, and the easy inequality for it is a stronger inequality for $u$. Trudinger's inequality in @sec:esm-limit and Moser's method in Chapter 9 use the same idea many times in a row. The power also shows what happens at $p = n$: there $s = \infty$, and $K_{n,p}$ tends to $\infty$ for $p \to n$.

The constant $K_{n,p}$ is explicit, but it is not the best one. For $n = 3$ and $p = 2$ it is $\frac{2}{\sqrt 3} = 1.155$. @sec:esm-best-constant finds the best constant $0.427$.

## The exponents between

A function in $L^a \cap L^b$ lies in all spaces between. Let $1 \le a < q < b \le \infty$ and $\frac1q = \frac\theta a + \frac{1-\theta}{b}$ with $0 < \theta < 1$. Then
$$ \lVert u \rVert_{L^q} \le \lVert u \rVert_{L^a}^\theta \, \lVert u \rVert_{L^b}^{1-\theta} . $$ {#eq:esm-between}
For $b < \infty$ this is Hölder's inequality for $|u|^q = |u|^{\theta q} |u|^{(1-\theta) q}$ with the exponents $\frac{a}{\theta q}$ and $\frac{b}{(1-\theta) q}$, whose reciprocals have the sum $1$. For $b = \infty$ we have $|u|^q \le |u|^a \, \lVert u \rVert_{L^\infty}^{q-a}$ almost everywhere.

So $W^{1,p}(\mathbb{R}^n) \subset L^q(\mathbb{R}^n)$ for all $p \le q \le p^*$, and these are all exponents that scaling allows.

::: example ex:esm-h1-space (Between energy and mass)
Let $n = 3$, $p = 2$ and $q = 4$. From $\frac14 = \frac\theta2 + \frac{1-\theta}{6}$ we get $\theta = \frac14$. So for $u \in H^1(\mathbb{R}^3)$
$$ \lVert u \rVert_{L^4} \le \lVert u \rVert_{L^2}^{1/4} \lVert u \rVert_{L^6}^{3/4} \le K_{3,2}^{3/4} \, \lVert u \rVert_{L^2}^{1/4} \lVert \nabla u \rVert_{L^2}^{3/4} . $$
In the plane the same powers are $\frac12$ and $\frac12$ by @eq:esb-ladyzhenskaya. For the Navier-Stokes equations the powers of the plane are strong enough to prove that weak solutions are unique, and the powers of space are too weak for this proof.
:::

::: check chk:esm-sobolev
In the proof for $p > 1$ we divide by $\lVert u \rVert_{L^{p^*}}^{s-1}$. Why is this number finite? Where would the proof fail for the constant function $u = 1$?
:::
