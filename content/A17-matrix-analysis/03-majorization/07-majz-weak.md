---
title: Weak majorization and products
---

Many inequalities for singular values give the inequalities of majorization without the equality of the totals. This section studies this weaker relation.

::: definition def:majz-weak (Weak majorization) {lean="none: Mathlib has no majorization"}
Let $x, y \in \mathbb{R}^n$. Then $x$ is **weakly majorized** by $y$, written $x \prec_w y$, when $S_k(x) \le S_k(y)$ for $k = 1, \dots, n$. This relation is **weak majorization**. A square matrix with entries $\ge 0$ whose row sums and column sums are all at most $1$ is a **doubly substochastic matrix**.
:::

So $x \prec y$ means $x \prec_w y$ and $S_n(x) = S_n(y)$. If $x \le u$ entry by entry, then $S_k(x) \le S_k(u)$ by @eq:majz-max-form, since no sum over a set $I$ becomes smaller. So $x \le u \prec y$ implies $x \prec_w y$. The theorem says that every weak majorization has this form.

::: theorem thm:majz-weak (Weak majorization) {lean="none: Mathlib has no majorization"}
For $x, y \in \mathbb{R}^n$ the following are equivalent.

1. $x \prec_w y$.
2. There is a $u \in \mathbb{R}^n$ with $x \le u$ entry by entry and $u \prec y$.
3. $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ for every convex and increasing $\varphi : \mathbb{R} \to \mathbb{R}$.

If $y$ has entries $\ge 0$ and $S$ is doubly substochastic, then $Sy \prec_w y$. If $x$ and $y$ have entries $\ge 0$ and $x \prec_w y$, then $x = Sy$ for a doubly substochastic $S$.
:::

::: proof
1 implies 2. Put $a = x^\downarrow$ and $b = y^\downarrow$. For real $t$ let $h(t) = \sum_i \max(a_i, t)$. This function is continuous and increasing, $h(a_n) = S_n(x) \le S_n(y)$, and $h(t) \ge nt$. By @thm:intermediate-value there is a $t^* \ge a_n$ with $h(t^*) = S_n(y)$. Put $u_i = \max(a_i, t^*)$. Then $a \le u$, and $u$ is decreasing. Let $p$ be the number of $i$ with $a_i \ge t^*$. Then $u_i = a_i$ for $i \le p$ and $u_i = t^*$ for $i > p$. For $k \le p$ we get $S_k(u) = S_k(a) \le S_k(b)$. For $p \le k \le n$ consider $g(k) = S_k(b) - S_k(u)$. We have $g(p) \ge 0$ and $g(n) = 0$, and the steps $g(k) - g(k - 1) = b_k - t^*$ for $k > p$ decrease. If $g(k) < 0$ for some $p < k < n$, then some step up to $k$ is negative, so all later steps are negative, and $g(n) < g(k) < 0$, which is false. So $u \prec b$. For $x$ in any order, let $Q$ be a permutation matrix with $x = Qa$. Then $x \le Qu$ and $Qu \prec y$ by @prop:majz-order.

2 implies 3. Since $\varphi$ is increasing, $\sum_i \varphi(x_i) \le \sum_i \varphi(u_i)$, and @thm:majz-hlp gives $\sum_i \varphi(u_i) \le \sum_i \varphi(y_i)$.

3 implies 1. Fix $k$, put $c = b_k$ and $\varphi(t) = \max(t - c, 0)$, a convex and increasing function. Then $\sum_i \varphi(y_i) = \sum_{i \le k}(b_i - c) = S_k(y) - kc$, and $\sum_i \varphi(x_i) \ge \sum_{i \le k} (a_i - c) = S_k(x) - kc$, since $\varphi(t) \ge t - c$ and $\varphi \ge 0$. So $S_k(x) \le S_k(y)$.

The first matrix statement. Let $x = Sy$ and $b = Ry$ decreasing for a permutation matrix $R$. Then $x = (SR^{-1})b$, and $SR^{-1}$ is doubly substochastic. Fix $1 \le k \le n$ and a set $I$ with $k$ elements, and put $w_j = \sum_{i \in I} (SR^{-1})_{ij}$. Then $0 \le w_j \le 1$ and $\sum_j w_j \le k$. The identity @eq:majz-weights holds for these $w_j$. Its first two sums are $\le 0$ as before, and now its last term is $\le 0$, since $b_k \ge 0$. So $\sum_{i \in I} x_i \le S_k(y)$, and @eq:majz-max-form gives $S_k(x) \le S_k(y)$.

The second matrix statement. Take $u$ with $a \le u \prec b$ as above, and a doubly stochastic $D$ with $u = Db$ by @thm:majz-doubly-stochastic. Put $c_i = a_i/u_i$ if $u_i > 0$, and $c_i = 0$ if $u_i = 0$, where $a_i = 0$ too. Then $0 \le c_i \le 1$ and $a = \operatorname{diag}(c)Db$. The matrix $\operatorname{diag}(c)D$ has entries $\ge 0$, row sums $c_i \le 1$ and column sums at most those of $D$. With $x = Qa$ and $b = Ry$, the matrix $S = Q\operatorname{diag}(c)DR$ is doubly substochastic and $x = Sy$.
:::

The signs matter in both matrix statements. For $n = 1$, $(-1) \prec_w (0)$, but $S(0) = (0)$ for each $S$. And $(0)(-1) = (0)$ is not weakly majorized by $(-1)$.

::: corollary cor:majz-weak-image (Images under convex functions) {lean="none: Mathlib has no majorization"}
Let $I$ be an interval, let $g : I \to \mathbb{R}$ be convex, and write $g(x) = (g(x_1), \dots, g(x_n))$ for $x \in I^n$.

1. If $x, y \in I^n$ and $x \prec y$, then $g(x) \prec_w g(y)$.
2. If $g$ is also increasing, and $x, y \in I^n$ with $x \prec_w y$, then $g(x) \prec_w g(y)$.
:::

::: proof
Part 1. Fix $k$, let $c$ be the $k$-th largest entry of $g(y)$, and put $\varphi(t) = \max(t - c, 0)$. Then $\varphi \circ g$ is convex on $I$, since $\varphi$ is increasing and convex: $\varphi(g((1 - s)p + sq)) \le \varphi((1 - s)g(p) + sg(q)) \le (1 - s)\varphi(g(p)) + s\varphi(g(q))$. By @cor:majz-convex-interval, $\sum_i \varphi(g(x_i)) \le \sum_i \varphi(g(y_i))$. Now the step "3 implies 1" above gives $S_k(g(x)) \le S_k(g(y))$.

Part 2. Take $u$ with $x \le u \prec y$ from the theorem. By part 3 of @prop:majz-order the entries of $u$ lie between the smallest and the largest entry of $y$, so $u \in I^n$. Then $g(x) \le g(u)$ entry by entry, and part 1 gives $S_k(g(x)) \le S_k(g(u)) \le S_k(g(y))$.
:::

## Products

For lists with entries $\ge 0$ there is the same order for products.

::: definition def:majz-log (Log-majorization) {lean="none: Mathlib has no majorization"}
Let $x, y \in [0, \infty)^n$. Then $x$ is **weakly log-majorized** by $y$, written $x \prec_{w \log} y$, when
$$ x^\downarrow_1 x^\downarrow_2 \cdots x^\downarrow_k \le y^\downarrow_1 y^\downarrow_2 \cdots y^\downarrow_k \qquad (k = 1, \dots, n) . $$ {#eq:majz-log}
If also the full products are equal, we write $x \prec_{\log} y$. This relation is **log-majorization**.
:::

For positive lists, $x \prec_{w \log} y$ says $\log x \prec_w \log y$, entry by entry. The definition also allows zero entries, and then no logarithm exists.

::: proposition prop:majz-log (Log-majorization) {lean="none: Mathlib has no majorization"}
Let $x, y \in [0, \infty)^n$ with $x \prec_{w \log} y$. Let $f : [0, \infty) \to \mathbb{R}$ be increasing, and let $t \mapsto f(e^t)$ be convex on $\mathbb{R}$. Then $f(x) \prec_w f(y)$. In particular $x^p \prec_w y^p$ for each $p > 0$, where $x^p = (x_1^p, \dots, x_n^p)$, and $x \prec_w y$.
:::

::: proof
Put $a = x^\downarrow$ and $b = y^\downarrow$. Since $f$ is increasing, $f(a)$ and $f(b)$ are decreasing, so $S_k(f(x)) = \sum_{i \le k} f(a_i)$ and the same holds for $y$. Let $m$ be the number of positive entries of $a$, so $a_1, \dots, a_m > 0$ and the other entries are $0$. Then $b_1 \cdots b_m \ge a_1 \cdots a_m > 0$, so $b_1, \dots, b_m > 0$.

Let $k \le m$, and put $\alpha_i = \log a_i$ and $\beta_i = \log b_i$ for $i \le k$. These lists in $\mathbb{R}^k$ are decreasing, and the logarithm of @eq:majz-log gives $\alpha \prec_w \beta$. The function $g(t) = f(e^t)$ is convex and increasing on $\mathbb{R}$. By part 2 of @cor:majz-weak-image with $I = \mathbb{R}$, the full sums satisfy $\sum_{i \le k} f(a_i) \le \sum_{i \le k} f(b_i)$.

Let $k > m$. Then $a_i = 0$ for $m < i \le k$, and $f(0) \le f(b_i)$, since $b_i \ge 0$. Add these inequalities to the case $k = m$, which is empty when $m = 0$.

For $f(t) = t^p$, with $0^p = 0$, the function $f(e^t) = e^{pt}$ is convex by @prop:convex-second-derivative, and $f$ is increasing. The case $p = 1$ gives $x \prec_w y$.
:::

For example, $x = (2, 2, 0)$ and $y = (4, 1, 1)$ satisfy $2 \le 4$, $4 \le 4$ and $0 \le 4$, so $x \prec_{w \log} y$, and indeed $x \prec_w y$. Chapter 5 applies the proposition to the absolute values of the eigenvalues and the singular values of a matrix.

::: check chk:majz-weak
1. Find the vector $u$ of the proof for $x = (3, 1, 0)$ and $y = (4, 2, 2)$.
2. Show that $(1, 1) \prec_w (2, 0)$ but not $(1, 1) \prec_{w \log} (2, 0)$.
3. Show that the matrix $\begin{pmatrix} 1/2 & 1/2 \\ 0 & 1/3 \end{pmatrix}$ is doubly substochastic, and check the first matrix statement for $y = (3, 6)$.
:::
