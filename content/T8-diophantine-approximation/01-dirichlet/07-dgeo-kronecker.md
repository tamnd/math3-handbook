---
title: Kronecker's theorem
---

Now let $\beta \in \mathbb{R}^n$ be a target. Can we find an integer $q$ such that each $q\alpha_i$ is near $\beta_i$ modulo $1$? A relation can forbid it: if $\alpha_2 = 2\alpha_1$, then a point with $\beta_2 \neq 2\beta_1$ modulo $1$ is out of reach. Kronecker's theorem says that relations are the only obstacle.

::: theorem thm:dgeo-kronecker (Kronecker's approximation theorem) {lean="none: Mathlib has the theorem only for one number"}
Let $\alpha \in \mathbb{R}^n$, and let $1, \alpha_1, \dots, \alpha_n$ be linearly independent over $\mathbb{Q}$. For every $\beta \in \mathbb{R}^n$, every $\varepsilon > 0$ and every $Q_0$ there is an integer $q > Q_0$ with $\lVert q\alpha_i - \beta_i \rVert < \varepsilon$ for $i = 1, \dots, n$.
:::

This is **Kronecker's approximation theorem** [@kronecker1884]. The proof needs one lemma: if there are $n$ independent short lattice vectors, then each point of the space is near a lattice point.

::: lemma lem:dgeo-round (Rounding to a lattice point) {lean="none: Mathlib has no successive minima of a lattice"}
Let $K$ be a convex body and $\Lambda$ a lattice in $\mathbb{R}^n$. For every $z \in \mathbb{R}^n$ there is $v \in \Lambda$ with $|z - v|_K \leq \frac12(\lambda_1 + \dots + \lambda_n) \leq \frac n2\lambda_n$.
:::

::: proof
Let $v_1, \dots, v_n$ attain the minima, and write $z = \sum t_iv_i$ with real $t_i$. Let $k_i$ be an integer nearest to $t_i$, and let $v = \sum k_iv_i$. By the triangle inequality $|z - v|_K \leq \sum|t_i - k_i|\lambda_i \leq \frac12\sum\lambda_i$.
:::

The plan of the main proof: by the independence the dual lattice has no short vector in a long box. So the last minimum of the lattice itself is small. Then the lemma puts a lattice point near a chosen point of $\mathbb{R}^{n+1}$.

::: proof (of @thm:dgeo-kronecker)
Let $N = n + 1$ and let $\Lambda$ and $\Lambda^*$ be the lattices of @eq:dgeo-two-lattices. Let $\eta = \frac\varepsilon2$. For $T \geq 1$ let $K_T$ be the box $|x_0| \leq T$, $|x_i| \leq \eta$ for $i = 1, \dots, n$.

*Step 1: $\lambda_1(K_T^*, \Lambda^*) \to \infty$ for $T \to \infty$.* Let $R > 0$. The body $RK_T^*$ lies in the box $|y_0| \leq \frac RT$, $|y_i| \leq \frac R\eta$. Let $(r - a \cdot \alpha, a) \neq 0$ be a point of $\Lambda^*$ in this box. If $a = 0$, then $1 \leq |r| \leq \frac RT$, which is false for $T > R$. If $a \neq 0$, then $a$ is one of finitely many vectors. For each of them $\lVert a \cdot \alpha \rVert > 0$ by the independence. Let $\mu > 0$ be the smallest of these numbers. Then $\mu \leq \frac RT$, which is false for $T > \frac R\mu$. So for all large $T$ there is no such point.

*Step 2.* By @thm:dgeo-dual-minima, $\lambda_N(K_T, \Lambda) \leq c(N)/\lambda_1(K_T^*, \Lambda^*)$. By step 1 this tends to $0$. Choose $T > Q_0$ with $\frac N2\lambda_N(K_T, \Lambda) \leq 1$.

*Step 3.* Apply @lem:dgeo-round to the point $z = (2T, \beta)$. There are $q \in \mathbb{Z}$ and $p \in \mathbb{Z}^n$ with $(2T, \beta) - (q, q\alpha - p) \in K_T$. So $|2T - q| \leq T$, which gives $q \geq T > Q_0$. And $|\beta - q\alpha + p|_\infty \leq \eta < \varepsilon$.
:::

The proof gives a bound for $q$ if we know a lower bound for $\lVert a \cdot \alpha \rVert$. For a badly approximable $\alpha$ it is $q \leq C\varepsilon^{-n}$ (@exr:dgeo-quantitative). Without such a lower bound the proof gives no bound for $q$. Two other proofs are well known. One shows that the closure of the multiples on the torus is a subgroup. The other uses sums of the numbers $e^{2\pi i q(a \cdot \alpha)}$, and it shows that the multiples are spread evenly.

::: example ex:dgeo-half (A target in the middle)
Let $\alpha = (\sqrt2, \sqrt3)$ and $\beta = (\frac12, \frac12)$. The numbers $1, \sqrt2, \sqrt3$ are independent (@exr:dgeo-independent). The multiple $q = 88$ has the larger error $0.0795\ldots$, and $q = 752$ has $0.0114\ldots$. For $q = 8970$ it is $0.00434\ldots$, since $8970\sqrt2 = 12685.4956\ldots$ and $8970\sqrt3 = 15536.4957\ldots$.
:::

## With relations

::: corollary cor:dgeo-kronecker-relations (The points that are approached) {lean="none: Mathlib has no Kronecker theorem for several numbers"}
Let $\alpha, \beta \in \mathbb{R}^n$. The following are equivalent.

1. For every $\varepsilon > 0$ there is an integer $q \geq 1$ with $\lVert q\alpha_i - \beta_i \rVert < \varepsilon$ for all $i$.
2. For every $a \in \mathbb{Z}^n$ with $a \cdot \alpha \in \mathbb{Z}$ we have $a \cdot \beta \in \mathbb{Z}$.
:::

::: proof
*From 1 to 2.* If $a \cdot \alpha \in \mathbb{Z}$ and $q\alpha - p$ is near $\beta$, then the integer $a \cdot (q\alpha - p)$ is near $a \cdot \beta$. So $a \cdot \beta$ is a limit of integers, and it is an integer.

*From 2 to 1.* Let $A_0 = \{ a \in \mathbb{Z}^n : a \cdot \alpha \in \mathbb{Z} \}$. By A4, @prop:snf-stacked there are a basis $b_1, \dots, b_n$ of $\mathbb{Z}^n$ and integers $d_1, \dots, d_s \geq 1$ such that $d_1b_1, \dots, d_sb_s$ is a basis of $A_0$. The matrix $U$ with the rows $b_1, \dots, b_n$ has the determinant $\pm1$, so it maps $\mathbb{Z}^n$ onto itself. We may replace $\alpha$ and $\beta$ by $U\alpha$ and $U\beta$. So we may assume that $b_i$ is the $i$-th unit vector. Now $d_i\alpha_i \in \mathbb{Z}$ and $d_i\beta_i \in \mathbb{Z}$ for $i \leq s$. The numbers $1, \alpha_{s+1}, \dots, \alpha_n$ are independent over $\mathbb{Q}$, because a relation would give an element of $A_0$ outside the span of the first $s$ unit vectors.

*The first $s$ coordinates.* Let $\alpha' = (\alpha_1, \dots, \alpha_s)$ and $\Gamma = \mathbb{Z}^s + \mathbb{Z}\alpha'$. This lattice is contained in the lattice $M$ of all $x \in \mathbb{R}^s$ with $d_ix_i \in \mathbb{Z}$ for all $i$. An $a \in \mathbb{Z}^s$ has $a \cdot \alpha' \in \mathbb{Z}$ exactly when $d_i$ divides $a_i$ for all $i$. So $\Gamma^* = M^*$. By @eq:dgeo-dual-lattice $\Gamma$ and $M$ have the same covolume, so $\Gamma = M$. Therefore $(\beta_1, \dots, \beta_s) \in \Gamma$, and there is an integer $q_0$ with $q_0\alpha_i - \beta_i \in \mathbb{Z}$ for all $i \leq s$.

*The other coordinates.* Let $D = d_1 \cdots d_s$. The numbers $1, D\alpha_{s+1}, \dots, D\alpha_n$ are independent. By @thm:dgeo-kronecker there is an integer $k$, as large as we want, with $\lVert kD\alpha_i - (\beta_i - q_0\alpha_i) \rVert < \varepsilon$ for all $i > s$. Let $q = q_0 + kD \geq 1$. For $i \leq s$ we still have $q\alpha_i - \beta_i \in \mathbb{Z}$, since $D\alpha_i \in \mathbb{Z}$.
:::

The multiples of $(\sqrt2, 1 - \sqrt2)$ in @fig:dgeo-kronecker stay on one line.

::: figure fig:dgeo-kronecker {fig=t8-dgeo-kronecker width=0.98}
The first $100$ multiples (large dots) and the first $700$ multiples (small dots) of a point modulo $1$. Left: $(\sqrt2, \sqrt3)$, with no relation. Right: $(\sqrt2, 1 - \sqrt2)$. There the sum of the coordinates is an integer.
:::

## First digits of powers

The number $2^k$ starts with the digits $2026$ if and only if $\log_{10}2.026 \leq x < \log_{10}2.027$ for the part $x$ of $k\log_{10}2$ after the decimal point. The number $\log_{10}2$ is irrational. So by the theorem with $n = 1$ there are infinitely many such $k$. The first is $2^{589} = 20261306\ldots$. For the digits $2027$ the first is $2^{6997} = 20271209\ldots$.

::: pitfall pit:dgeo-digits (Two powers that are not independent)
The numbers $\log_{10}2$ and $\log_{10}5$ are both irrational, but their sum is $1$. If $2^k$ starts with $2026$, then $5^k$ starts with $493$, since $\frac{10}{2.027} = 4.933\ldots$ and $\frac{10}{2.026} = 4.935\ldots$. For $2^k$ and $3^k$ there is no relation (@exr:dgeo-digits).
:::

::: check chk:dgeo-kronecker
1. For which $\beta \in \mathbb{R}$ do the multiples of $\alpha = \frac34$ come near $\beta$ modulo $1$?
2. Let $\alpha = (\sqrt2, 2\sqrt2)$. Which points $\beta$ are approached?
3. Where does the proof of the theorem use that $1, \alpha_1, \dots, \alpha_n$ are independent, and not only $\alpha_1, \dots, \alpha_n$?
:::
