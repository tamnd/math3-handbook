---
title: Random vectors, Cramér-Wold and Bochner
---

Let $X$ and $Y$ be independent fair signs, each $\pm 1$ with the probability $\frac12$, and look at the pair $(X, XY)$. Its four values $(\pm 1, \pm 1)$ each have the probability $\frac14$. The mean of $e^{i(sX + tXY)}$ over the four values is
$$ \frac14 \big( e^{i(s + t)} + e^{i(s - t)} + e^{i(-s - t)} + e^{i(-s + t)} \big) = \cos s \cos t , $$
the product of the characteristic functions of two fair signs. This section shows that a function of two variables like this one fixes the joint law, and that a product means independence. So $X$ and $XY$ are independent, although $XY$ is computed from $X$.

## The characteristic function of a vector

::: definition def:chf-vector (Characteristic function of a random vector)
Let $X = (X_1, \ldots, X_d)$ be a random vector. Its characteristic function is the function $\varphi_X : \mathbb{R}^d \to \mathbb{C}$,
$$ \varphi_X(t) = \mathbb{E}\big[e^{i \langle t, X \rangle}\big] , \qquad \langle t, X \rangle = t_1 X_1 + \cdots + t_d X_d . $$
:::

::: lean def:chf-vector
:::

As for $d = 1$, $\varphi_X(0) = 1$, $\lvert \varphi_X \rvert \le 1$ and $\varphi_X$ is uniformly continuous. Two facts tie it to the case $d = 1$. First, $\varphi_X(st) = \varphi_{\langle t, X \rangle}(s)$ for real $s$: the values of $\varphi_X$ on the line through $t$ form the characteristic function of the projection $\langle t, X \rangle$. Second, $\varphi_X(0, \ldots, 0, t_j, 0, \ldots, 0) = \varphi_{X_j}(t_j)$.

::: proposition prop:chf-vector-uniqueness (Uniqueness for vectors)
1. If two random vectors in $\mathbb{R}^d$ have the same characteristic function, they have the same law.
2. The coordinates $X_1, \ldots, X_d$ are independent if and only if $\varphi_X(t) = \varphi_{X_1}(t_1) \cdots \varphi_{X_d}(t_d)$ for all $t \in \mathbb{R}^d$.
:::

::: proof
1. Let $X$ and $Y$ have the same characteristic function $\varphi$. Let $a_j < b_j$ for $j = 1, \ldots, d$, let $k_j(s) = \int_{a_j}^{b_j} e^{-isu} \, du$ as in the proof of @thm:chf-inversion, and let
$$ I_T = \frac{1}{(2\pi)^d} \int_{[-T, T]^d} k_1(t_1) \cdots k_d(t_d) \, \varphi(t) \, dt . $$
The integrand, written as an integral over $x$ against the law of $X$, is bounded by $\prod_j (b_j - a_j)$. As in that proof, Fubini's theorem (@thm:fub-fubini) gives $I_T = \mathbb{E}\big[ \prod_j \frac{1}{2\pi} J_{j,T}(X_j) \big]$, where $J_{j,T}$ is the function $J_T$ of that proof for the interval $(a_j, b_j)$. Each factor is bounded by $8/\pi$, and it tends to $h_j(x) = \frac12 \big( \operatorname{sgn}(x - a_j) - \operatorname{sgn}(x - b_j) \big)$. By the bounded convergence theorem, $I_T \to \mathbb{E}\big[ \prod_j h_j(X_j) \big]$, and the same holds for $Y$.

As in @thm:chf-uniqueness, the set of the points $c$ with $\mathbb{P}(X_j = c) > 0$ or $\mathbb{P}(Y_j = c) > 0$ for some $j$ is countable. Its complement contains a countable dense set $D$: for each pair of rational numbers $r < r'$, choose one point of the complement in $(r, r')$. If all $a_j$ and $b_j$ lie in $D$, then $\prod_j h_j(X_j) = \mathbf{1}\{X \in B\}$ almost surely, where $B = (a_1, b_1] \times \cdots \times (a_d, b_d]$. So $\mathbb{P}(X \in B) = \mathbb{P}(Y \in B)$ for all such boxes. They form a π-system, since the intersection of two of them is empty or another one. There are countably many of these boxes, and each open set of $\mathbb{R}^d$ is a union of them, since $D$ is dense, so they generate the Borel sets. By @thm:pspace-law-unique, $X$ and $Y$ have the same law.

2. Let the coordinates be independent. The variables $e^{it_j X_j}$ are bounded complex functions of the independent coordinates. The argument in the proof of @prop:chf-sum, with induction on $d$, shows that the mean of their product is the product of their means. Conversely, let $\mu_1, \ldots, \mu_d$ be the laws of the coordinates, and let $Y$ have the product law $\mu_1 \otimes \cdots \otimes \mu_d$. By Fubini's theorem, $\varphi_Y(t) = \prod_j \varphi_{X_j}(t_j) = \varphi_X(t)$. By part 1, $X$ has the product law, and by @prop:indep-product-law its coordinates are independent.
:::

::: lean prop:chf-vector-uniqueness
:::

## The Cramér-Wold device

The pair of @pit:wconv-marginals shows that the convergence in law of each coordinate does not give the convergence of the vector: with $X_n = Z$ and $Y_n = (-1)^n Z$, the sum $X_n + Y_n$ jumps between $2Z$ and $0$. The sum is a projection $\langle t, (X_n, Y_n) \rangle$ with $t = (1, 1)$. If all the projections converge, the vector converges.

::: theorem thm:chf-cramer-wold (The Cramér-Wold device)
Let $X, X_1, X_2, \ldots$ be random vectors in $\mathbb{R}^d$. The following are equivalent:

1. $X_n \Rightarrow X$;
2. $\langle t, X_n \rangle \Rightarrow \langle t, X \rangle$ for each $t \in \mathbb{R}^d$;
3. $\varphi_{X_n}(t) \to \varphi_X(t)$ for each $t \in \mathbb{R}^d$.
:::

::: lean thm:chf-cramer-wold
:::

We call the step from 2 to 1 the **Cramér-Wold device**. It reduces the convergence in law of vectors to that of real random variables.

::: proof
From 1 to 2: the map $x \mapsto \langle t, x \rangle$ is continuous, so this is the continuous mapping theorem (@thm:wconv-mapping).

From 2 to 3: $\varphi_{X_n}(t) = \varphi_{\langle t, X_n \rangle}(1) \to \varphi_{\langle t, X \rangle}(1) = \varphi_X(t)$, by part 1 of @thm:chf-levy-continuity.

From 3 to 1. Step 1: tightness. For each $j$, $\varphi_{X_{n,j}}(s) = \varphi_{X_n}(s e_j) \to \varphi_{X_j}(s)$, where $e_j$ is the $j$th unit vector. By @thm:chf-levy-continuity, $X_{n,j} \Rightarrow X_j$. The laws of a weakly convergent sequence on $\mathbb{R}$ form a relatively compact family, so they are tight by part 2 of @thm:wconv-prokhorov. Given $\varepsilon > 0$, choose $a$ with $\mathbb{P}(\lvert X_{n,j} \rvert > a) \le \varepsilon / d$ for all $n$ and $j$. Then $\mathbb{P}(X_n \notin [-a, a]^d) \le \varepsilon$, and the cube is compact.

Step 2: the limit. Suppose that 1 fails. Then there are $f \in C_b(\mathbb{R}^d)$, $\delta > 0$ and a subsequence with $\lvert \mathbb{E} f(X_{n_k}) - \mathbb{E} f(X) \rvert \ge \delta$ for all $k$. By step 1 and part 1 of @thm:wconv-prokhorov, a further subsequence converges in law to some random vector $W$. By the direction from 1 to 3, applied to it, $\varphi_W = \lim \varphi_{X_{n_k}} = \varphi_X$ along it. By @prop:chf-vector-uniqueness, $W$ has the law of $X$, so $\mathbb{E} f(X_{n_k}) \to \mathbb{E} f(X)$ along the further subsequence. This contradicts the choice of $\delta$.
:::

For example, let $(U_n, V_n)$ be pairs with independent coordinates $U_n$ and $V_n$, with $U_n \Rightarrow U$ and $V_n \Rightarrow V$, and let $U$ and $V$ be independent. By part 2 of @prop:chf-vector-uniqueness and part 1 of @thm:chf-levy-continuity, $\varphi_{(U_n, V_n)}(s, t) = \varphi_{U_n}(s) \varphi_{V_n}(t) \to \varphi_U(s) \varphi_V(t) = \varphi_{(U, V)}(s, t)$, so $(U_n, V_n) \Rightarrow (U, V)$. For independent coordinates, the convergence of each coordinate is enough.

## Which functions are characteristic functions?

A characteristic function is continuous with $\varphi(0) = 1$ and $\lvert \varphi \rvert \le 1$. These conditions are not enough: by @exr:chf-not-cf, $e^{-t^4}$ has all three and is not a characteristic function. Bochner found the exact condition.

::: proposition prop:chf-bochner (Bochner's theorem)
A function $g : \mathbb{R} \to \mathbb{C}$ is the characteristic function of a law if and only if $g$ is continuous, $g(0) = 1$ and $g$ is positive definite: for all $n$, all real $t_1, \ldots, t_n$ and all complex $z_1, \ldots, z_n$,
$$ \sum_{j=1}^{n} \sum_{k=1}^{n} g(t_j - t_k) \, z_j \overline{z_k} \ge 0 . $$
:::

::: lean prop:chf-bochner
:::

We call this result **Bochner's theorem**, and we prove only the first direction here. The other direction needs more Fourier analysis; the second volume of Feller's book has a proof [@feller1971].

::: proof
Let $g = \varphi_X$. By @lem:chf-complex-exp, $e^{i(t_j - t_k)X} z_j \overline{z_k} = \big(z_j e^{it_j X}\big) \overline{\big(z_k e^{it_k X}\big)}$. Summing over $j$ and $k$ and taking the mean,
$$ \sum_{j, k} \varphi_X(t_j - t_k) \, z_j \overline{z_k} = \mathbb{E}\Big[ \Big\lvert \sum_{j} z_j e^{it_j X} \Big\rvert^2 \Big] \ge 0 . $$
The continuity and $g(0) = 1$ are parts 3 and 1 of @prop:chf-basic.
:::

Positive definiteness is hard to check by hand. Pólya gave a simple condition that covers many even functions, and its main step is the next proposition.

::: proposition prop:chf-polya (Mixtures of triangles)
1. The triangle function $(1 - \lvert t \rvert)_+ = \max(1 - \lvert t \rvert, 0)$ is the characteristic function of the law with the density $\frac{1 - \cos x}{\pi x^2}$.
2. For each $s > 0$, $(1 - \lvert t \rvert / s)_+$ is a characteristic function.
3. If $\nu$ is a probability on $(0, \infty)$, then $g(t) = \int (1 - \lvert t \rvert / s)_+ \, d\nu(s)$ is a characteristic function.
:::

::: proof
1. Let $U_1$ and $U_2$ be independent and uniform on $[-\frac12, \frac12]$. Their sum has the triangle density $(1 - \lvert x \rvert)_+$, and by @prop:chf-table, @prop:chf-basic and @prop:chf-sum its characteristic function is
$$ \Big( \frac{\sin(t/2)}{t/2} \Big)^2 = \frac{2(1 - \cos t)}{t^2} . $$
This is at most $\min(1, 4/t^2)$, so it is integrable. By @prop:chf-density, $(1 - \lvert x \rvert)_+ = \frac{1}{2\pi} \int e^{-itx} \frac{2(1 - \cos t)}{t^2} \, dt$. Replace $t$ by $-t$, which does not change the even fraction, and exchange the names $x$ and $t$:
$$ (1 - \lvert t \rvert)_+ = \int_{\mathbb{R}} e^{itx} \, \frac{1 - \cos x}{\pi x^2} \, dx . $$
At $t = 0$ this shows that $\frac{1 - \cos x}{\pi x^2}$, which is at least $0$, has the integral $1$. So it is a density, and the display is its characteristic function.
2. If $X$ has the law of part 1, then $X/s$ has the characteristic function $(1 - \lvert t \rvert / s)_+$, by @prop:chf-basic.
3. Let $S$ have the law $\nu$, independent of $X$. The law of $(X, S)$ is the product law (@prop:indep-product-law), so Fubini's theorem gives $\mathbb{E}\big[e^{itX/S}\big] = \int \varphi_X(t/s) \, d\nu(s) = g(t)$.
:::

::: lean prop:chf-polya
:::

::: example ex:chf-cauchy-mixture (The Cauchy law as a mixture)
Take for $\nu$ the gamma law with the density $s e^{-s}$ on $(0, \infty)$. For $t \ne 0$,
$$ \int_{\lvert t \rvert}^{\infty} \Big(1 - \frac{\lvert t \rvert}{s}\Big) s e^{-s} \, ds = \int_{\lvert t \rvert}^{\infty} (s - \lvert t \rvert) e^{-s} \, ds = e^{-\lvert t \rvert} . $$
So $e^{-\lvert t \rvert}$ is a mixture of triangles, and the standard Cauchy law is the law of $X/S$, with $X$ as in @prop:chf-polya and $S$ gamma, independent. The figure program checks the mixture at $t = 0.5$, $1$ and $2$ with the midpoint rule.
:::

@fig:chf-polya draws four of the triangles and the mixture.

::: figure fig:chf-polya {fig=p3-chf-polya width=0.8}
The triangle functions $(1 - \lvert t \rvert / s)_+$ for $s = 0.5$, $1$, $2$ and $4$, and their mixture $e^{-\lvert t \rvert}$ (thick) with the weight $s e^{-s}$. Each triangle is a characteristic function, so the mixture is one too.
:::

Every even continuous function $g$ with $g(0) = 1$ that is convex and nonincreasing on $[0, \infty)$ with the limit $0$ is such a mixture. This is Pólya's criterion, the subject of @exr:chf-polya-general. It shows, for example, that $e^{-\lvert t \rvert^a}$ is a characteristic function for $0 < a \le 1$.

::: check chk:chf-vectors
1. Let $X$ be standard normal and $Y = X$. Is $\varphi_{(X, Y)}(s, t)$ the product $\varphi_X(s) \varphi_Y(t)$?
2. Use @thm:chf-cramer-wold to show that $(Z, (-1)^n Z)$ does not converge in law for a standard normal $Z$.
3. Show that $\frac12 (1 - \lvert t \rvert)_+ + \frac12 (1 - \lvert t \rvert / 3)_+$ is a characteristic function, and find its value at $t = 2$. Why is $\cos t$ positive definite?
:::
