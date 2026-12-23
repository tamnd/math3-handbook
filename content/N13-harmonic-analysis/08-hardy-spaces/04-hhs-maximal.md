---
title: The maximal function decides
---

How can we see that $f \in L^1(\mathbb{R}^n)$ is in $H^1$ if no atoms are given? @lem:hhs-dyadic uses the means $|f_R|$, in which $f$ can cancel. For all of $\mathbb{R}^n$ we take means with smooth weights at all scales.

Let $L = 3n + 2$. For $\varphi \in C^\infty(\mathbb{R}^n)$ let
$$ \lVert \varphi \rVert_{(L)} = \max_{|\gamma| \le L} \sup_x \, (1 + |x|)^L \, |\partial^\gamma \varphi(x)| . $$ {#eq:hhs-weight-size}
This number is finite for each Schwartz function.

::: definition def:hhs-grand (Grand maximal function) {lean="none: Mathlib has no maximal functions over families of kernels"}
For $f \in L^1(\mathbb{R}^n)$ the **grand maximal function** is
$$ \mathcal{G} f(x) = \sup \{ |f * \varphi_t(x)| : t > 0, \; \varphi \in C^\infty(\mathbb{R}^n), \; \lVert \varphi \rVert_{(L)} \le 1 \} . $$ {#eq:hhs-grand}
For one function $\Phi \in C^\infty(\mathbb{R}^n)$ with $\lVert \Phi \rVert_{(L)} < \infty$ and $\int \Phi \, dx = 1$ let $M_\Phi f(x) = \sup_{t > 0} |f * \Phi_t(x)|$.
:::

Each $f * \varphi_t$ is continuous, because $f \in L^1$ and $\varphi_t$ is bounded and uniformly continuous. So $\{\mathcal{G} f > \alpha\}$ is a union of open sets, and $\mathcal{G} f$ is a Borel function. The same holds for $M_\Phi f$. By @thm:hmx-majorant both are at most $C Mf$. Since $f * \Phi_t \to f$ in $L^1$ for $t \to 0$, some sequence converges almost everywhere, and
$$ |f| \le M_\Phi f \le \lVert \Phi \rVert_{(L)} \, \mathcal{G} f \qquad \text{almost everywhere.} $$ {#eq:hhs-below}

::: theorem thm:hhs-maximal (Maximal functions and $H^1$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Let $f \in L^1(\mathbb{R}^n)$, and let $\Phi$ be as in @def:hhs-grand. These are equivalent.

1. $f \in H^1(\mathbb{R}^n)$.
2. $M_\Phi f \in L^1(\mathbb{R}^n)$.
3. $\mathcal{G} f \in L^1(\mathbb{R}^n)$.

The numbers $\lVert f \rVert_{H^1}$, $\lVert M_\Phi f \rVert_1$ and $\lVert \mathcal{G} f \rVert_1$ are equivalent, with constants that depend only on $n$ and $\Phi$.
:::

So one kernel $\Phi$ is enough, and all $\Phi$ give the same space. We prove $1 \Rightarrow 3$, $2 \Rightarrow 3$ and $3 \Rightarrow 1$, and $3 \Rightarrow 2$ is @eq:hhs-below. In this section $C$ depends only on $n$ and $\Phi$.

::: proof
*$1 \Rightarrow 3$.* Let $a$ be an atom on $Q$ with the center $z$, and let $\lVert \varphi \rVert_{(L)} \le 1$. As $\lVert \varphi \rVert_1 \le C$, we have $|a * \varphi_t| \le \frac{C}{|Q|}$. Let $x \notin Q^*$. Each point $w$ on a segment from $x - z$ to $x - y$ with $y \in Q$ has $|w| \ge \frac12 |x - z|$, and $|\nabla \varphi_t(w)| \le C t^{-n-1} (1 + |w| / t)^{-n-1} \le C |w|^{-n-1}$. Since $\int a = 0$,
$$ |a * \varphi_t(x)| = \Big| \int_Q a(y) \big( \varphi_t(x - y) - \varphi_t(x - z) \big) \, dy \Big| \le C \, \frac{\ell(Q)}{|x - z|^{n+1}} . $$ {#eq:hhs-atom-grand}
We integrate the first bound over $Q^*$ and the second outside, and get $\lVert \mathcal{G} a \rVert_1 \le C$. If $f = \sum_j c_j a_j$ in $L^1$, then $f * \varphi_t = \sum_j c_j \, a_j * \varphi_t$ at each point. So $\mathcal{G} f \le \sum_j |c_j| \, \mathcal{G} a_j$ and $\lVert \mathcal{G} f \rVert_1 \le C \sum_j |c_j|$.
:::

## From one kernel to all kernels

::: lemma lem:hhs-one-kernel (One kernel controls all) {lean="none: new; Mathlib has no maximal functions over families of kernels"}
Let $f \in L^1(\mathbb{R}^n)$. For each $x \in \mathbb{R}^n$
$$ \mathcal{G} f(x) \le C \, \big( M \big( (M_\Phi f)^{1/2} \big)(x) \big)^2 . $$ {#eq:hhs-one-kernel}
:::

If $M_\Phi f \in L^1$, then $(M_\Phi f)^{1/2} \in L^2$, and $M$ is bounded on $L^2$. So by @prop:ldiff-maximal-lp the lemma gives $\lVert \mathcal{G} f \rVert_1 \le C \lVert M_\Phi f \rVert_1$, which is $2 \Rightarrow 3$.

The idea: we write each $\varphi$ as a sum of convolutions with $\Phi$ at small scales, and weights that fall fast.

::: proof
Let $N = 2n + 1$.

*Step 1: a decomposition of $\varphi$.* Let $\lVert \varphi \rVert_{(L)} < \infty$. We show that there are functions $\eta^k$ with
$$ \varphi = \sum_{k=0}^\infty \eta^k * \Phi_{2^{-k}} , \qquad |\eta^k(x)| \le C \, \lVert \varphi \rVert_{(L)} \, 2^{-kN} (1 + |x|)^{-N} , $$ {#eq:hhs-kernel-sum}
where the series converges uniformly. As $(1 + |x|)^N |\Phi|$ is integrable, $\hat\Phi$ has bounded continuous derivatives up to the order $N$. Also $\hat\Phi(0) = 1$, so $|\hat\Phi| \ge \frac12$ on some ball $|\xi| \le \rho$. Let $\psi_0 \in C_c^\infty$ be $1$ for $|\xi| \le \frac\rho2$ and $0$ for $|\xi| \ge \rho$, and let $\psi_k(\xi) = \psi_0(2^{-k} \xi) - \psi_0(2^{1-k} \xi)$ for $k \ge 1$. Then $\sum_k \psi_k = 1$. Define $\eta^k$ by $\widehat{\eta^k}(\xi) = \psi_k(\xi) \, \hat\varphi(\xi) / \hat\Phi(2^{-k} \xi)$.

On the support of $\psi_k$ the denominator is at least $\frac12$, and $\psi_k$ and $\hat\Phi(2^{-k} \xi)$ have derivatives that are bounded uniformly in $k$. For $|\gamma| \le N$ and $|\beta| \le L$ the function $\partial^\beta (x^\gamma \varphi)$ is at most $C \lVert \varphi \rVert_{(L)} (1 + |x|)^{N - L}$. This is integrable, because $L - N = n + 1$. So $|\partial^\gamma \hat\varphi(\xi)| \le C \lVert \varphi \rVert_{(L)} (1 + |\xi|)^{-L}$. For $k \ge 1$ we have $|\xi| \ge \frac14 \rho \, 2^k$ on the support of $\psi_k$, and the measure of the support is at most $C 2^{kn}$. Hence $\int |\partial^\gamma \widehat{\eta^k}| \, d\xi \le C \lVert \varphi \rVert_{(L)} 2^{-k(L-n)} \le C \lVert \varphi \rVert_{(L)} 2^{-kN}$ for all $|\gamma| \le N$. By Fourier inversion this bounds $|x^\gamma \eta^k(x)|$, and we have the bound in @eq:hhs-kernel-sum. So the series converges uniformly and in $L^1$. Its sum has the transform $\sum_k \psi_k \hat\varphi = \hat\varphi$, so it is $\varphi$.

*Step 2: a finite quantity.* For fixed $x$ and $t > 0$ let
$$ \Lambda = \sup_{y \in \mathbb{R}^n, \, k \ge 0} |f * \Phi_{2^{-k} t}(x - y)| \, 2^{-kN} \, \Big( 1 + \frac{|y|}{t} \Big)^{-N} . $$
As $|f * \Phi_{2^{-k} t}| \le C (2^{-k} t)^{-n} \lVert f \rVert_1$ and $N > n$, $\Lambda$ is finite. Let $h = (M_\Phi f)^{1/2}$. As $M_\Phi f \le C Mf$, $h$ is locally integrable by @thm:ldiff-maximal-inequality and @prop:hmx-kolmogorov. We write $w_k = f * \Phi_{2^{-k} t}$. We split off one half of the exponent, and get for all $y$ and $k$
$$ |w_k(x - y)| \, 2^{-kN} \Big( 1 + \frac{|y|}{t} \Big)^{-N} \le \Lambda^{1/2} \; h(x - y) \; 2^{-kN/2} \Big( 1 + \frac{|y|}{t} \Big)^{-N/2} . $$ {#eq:hhs-half}

*Step 3: a bound of $\Lambda$ by itself.* We use @eq:hhs-kernel-sum for $\varphi = \Phi$ at the scale $2^{-j} t$ and at the point $x - y$. With the substitution $u = y + v$ in the convolution,
$$ |w_j(x - y)| \le C \sum_{k=0}^\infty 2^{-kN} \int \frac{2^{jn}}{t^n} \Big( 1 + \frac{2^j |u - y|}{t} \Big)^{-N} |w_{j+k}(x - u)| \, du . $$
We multiply by $2^{-jN} (1 + |y| / t)^{-N}$. Since $(1 + |y| / t)(1 + 2^j |u - y| / t) \ge 1 + |u| / t$, @eq:hhs-half with $j + k$ and $u$ gives
$$ |w_j(x - y)| \, 2^{-jN} \Big( 1 + \frac{|y|}{t} \Big)^{-N} \le C \Lambda^{1/2} \sum_{k=0}^\infty 2^{jn - (j + k)N/2} \int t^{-n} \Big( 1 + \frac{|u|}{t} \Big)^{-N/2} h(x - u) \, du . $$
As $\frac N2 > n$, the powers of $2$ have a sum of at most $C$, uniformly in $j$. The function $(1 + |u|)^{-N/2}$ is radial, decreasing and integrable. So by @thm:hmx-majorant the integral is at most $C \, Mh(x)$. The supremum over $y$ and $j$ gives $\Lambda \le C \Lambda^{1/2} Mh(x)$. As $\Lambda < \infty$, we can divide, and $\Lambda \le C (Mh(x))^2$.

*Step 4: all kernels.* Let $\lVert \varphi \rVert_{(L)} \le 1$. We use @eq:hhs-kernel-sum for $\varphi$ at the scale $t$ and the point $x$. In the same way, with $j = 0$ and $y = 0$, $|f * \varphi_t(x)| \le C \Lambda^{1/2} Mh(x) \le C (Mh(x))^2$.
:::

## Cutting a function into atoms

For $3 \Rightarrow 1$ we follow the proof of @lem:hhs-dyadic. The open sets $O_k = \{\mathcal{G} f > 2^k\}$ do not come with cubes. So we divide them into cubes, and we use smooth functions in place of the indicator functions of the cubes.

::: lemma lem:hhs-whitney (Whitney cubes) {lean="none: Mathlib has no decomposition into Whitney cubes"}
Let $O \subset \mathbb{R}^n$ be open, not empty and not $\mathbb{R}^n$. There are disjoint dyadic cubes $Q_1, Q_2, \dots$ with the union $O$ and the following properties. Let $d_j$ be the diameter of $Q_j$ and $\ell_j$ its side.

1. For $x \in \frac54 Q_j$ the distance from $x$ to $\mathbb{R}^n \setminus O$ is between $3 d_j$ and $12 d_j$. Each $x \in O$ lies in at most $C_n$ of the cubes $\frac54 Q_j$.
2. There are functions $\eta_j \in C_c^\infty(\frac54 Q_j)$ with $0 \le \eta_j \le 1$, $\sum_j \eta_j = 1$ on $O$, $\int \eta_j \ge \frac{1}{C_n} |Q_j|$ and $|\partial^\gamma \eta_j| \le C_{n, \gamma} \, \ell_j^{-|\gamma|}$.
:::

::: proof
*Part 1.* Let $E = \mathbb{R}^n \setminus O$. We take the maximal dyadic cubes $Q$ in $O$ with $\operatorname{dist}(Q, E) \ge 4 \operatorname{diam} Q$. Each $x \in O$ lies in a small cube of this kind, and the diameters of such cubes at $x$ are at most $\frac14 \operatorname{dist}(x, E)$. So the maximal cubes exist, are disjoint and have the union $O$. The parent $Q'$ of $Q_j$ has the diameter $2 d_j$ and $\operatorname{dist}(Q', E) < 8 d_j$. So each point of $Q'$ has a distance below $10 d_j$ from $E$. A point $x \in \frac54 Q_j$ has a distance of at most $\frac18 d_j$ from $Q_j$, and its distance $D$ from $E$ is between $(4 - \frac18) d_j$ and $(10 + \frac18) d_j$.

If $x \in \frac54 Q_j$, then $\frac{D}{12} \le d_j \le \frac D3$. So $Q_j$ lies in the ball of radius $D$ around $x$, and $|Q_j| \ge c_n D^n$. The $Q_j$ are disjoint, so there are at most $C_n$ of them.

*Part 2.* Let $\theta \in C_c^\infty$ with $0 \le \theta \le 1$ be $1$ on the cube $q$ with the center $0$ and the side $1$, and $0$ outside $\frac65 q$. Let $\theta_j(x) = \theta((x - z_j) / \ell_j)$ with the center $z_j$ of $Q_j$, and $\eta_j = \theta_j / \sum_i \theta_i$ on $O$. By part 1, $1 \le \sum_i \theta_i \le C_n$ on $O$. If $\frac54 Q_i$ and $\frac54 Q_j$ meet, then $d_i \le 4 d_j$ and $d_j \le 4 d_i$. So all terms have derivatives with the bound $C \ell_j^{-|\gamma|}$ on $\frac54 Q_j$, and the quotient has one too. On $Q_j$ we have $\eta_j \ge \frac{1}{C_n}$.
:::

::: proof (Proof of @thm:hhs-maximal)
*$3 \Rightarrow 1$.* Let $\mathcal{G} f \in L^1$. For $k \in \mathbb{Z}$ the set $O_k = \{\mathcal{G} f > 2^k\}$ is open with $|O_k| \le 2^{-k} \lVert \mathcal{G} f \rVert_1 < \infty$. If $O_k$ is not empty, let $Q_{k,j}$ and $\eta_{k,j}$ be its cubes and functions from @lem:hhs-whitney (@fig:hhs-levels).

*Means.* Let $\eta = \eta_{k,j}$, and let $\zeta$ be $1$ or a function $\eta_{k-1,i}$. Then
$$ \Big| \frac{\int f \eta \zeta \, dx}{\int \eta \, dx} \Big| \le C \, 2^k . $$ {#eq:hhs-means}
To see this, choose $x_0 \notin O_k$ with a distance of at most $12 d$ from $Q_{k,j}$, where $d$ is the diameter of $Q_{k,j}$ and $\ell$ is its side. The quotient is $f * \varphi_\ell(x_0)$ with $\varphi(v) = \ell^n \, (\eta \zeta)(x_0 - \ell v) / \int \eta$. This $\varphi$ is $0$ outside a ball whose radius depends only on $n$. If $\frac54 Q_{k,j}$ and $\frac54 Q_{k-1,i}$ meet at $x$, then $O_k \subseteq O_{k-1}$ gives
$$ 3 d \le \operatorname{dist}(x, \mathbb{R}^n \setminus O_k) \le \operatorname{dist}(x, \mathbb{R}^n \setminus O_{k-1}) \le 12 \operatorname{diam} Q_{k-1,i} . $$ {#eq:hhs-sizes}
So $\ell \le 4 \ell(Q_{k-1,i})$, and the derivatives of $\zeta$ are at most $C \ell^{-|\gamma|}$ too. Hence $\lVert \varphi \rVert_{(L)} \le C$, and the quotient is at most $C \mathcal{G} f(x_0) \le C 2^k$.

*Good parts.* Let $c_{k,j} = \int f \eta_{k,j} / \int \eta_{k,j}$ and $b_{k,j} = (f - c_{k,j}) \eta_{k,j}$, so $\int b_{k,j} = 0$. Let
$$ g_k = f - \sum_j b_{k,j} = f \, 1_{\mathbb{R}^n \setminus O_k} + \sum_j c_{k,j} \, \eta_{k,j} . $$ {#eq:hhs-good}
By @eq:hhs-below and @eq:hhs-means $|g_k| \le C 2^k$ almost everywhere. If $O_k$ is empty, then $g_k = f$. So $g_k \to 0$ uniformly for $k \to -\infty$. The $O_k$ decrease and $|O_k| \to 0$ for $k \to \infty$, so $g_k \to f$ almost everywhere. Hence $f = \sum_{k \in \mathbb{Z}} (g_{k+1} - g_k)$ almost everywhere.

*Division of the differences.* We have $g_{k+1} - g_k = \sum_j b_{k,j} - \sum_i b_{k+1,i}$. A piece $b_{k+1,i}$ can meet several cubes of the level $k$. As $\sum_j \eta_{k,j} = 1$ on $O_{k+1}$, it is $\sum_j b_{k+1,i} \eta_{k,j}$. These terms need not have the integral $0$, so we correct them with the numbers
$$ c_{k,j,i} = \frac{\int b_{k+1,i} \, \eta_{k,j} \, dx}{\int \eta_{k+1,i} \, dx} , \qquad \sum_j c_{k,j,i} = \frac{\int b_{k+1,i} \, dx}{\int \eta_{k+1,i} \, dx} = 0 . $$
Let
$$ A_{k,j} = b_{k,j} - \sum_i \big( b_{k+1,i} \, \eta_{k,j} - c_{k,j,i} \, \eta_{k+1,i} \big) . $$ {#eq:hhs-pieces}
Since $\sum_j |c_{k,j,i}| \int \eta_{k+1,i} \le \int |b_{k+1,i}|$ and $\sum_i \int |b_{k+1,i}| \, dx \le \int_{O_{k+1}} |f| \, dx + C 2^k |O_{k+1}| < \infty$, the double series over $i$ and $j$ converges absolutely in $L^1$. So $\int A_{k,j} = 0$, the corrections cancel in the sum over $j$ by $\sum_j c_{k,j,i} = 0$, and $\sum_j A_{k,j} = g_{k+1} - g_k$.

*Support and size.* The number $c_{k,j,i}$ is $0$ if $\frac54 Q_{k,j}$ and $\frac54 Q_{k+1,i}$ do not meet. If they meet, @eq:hhs-sizes shows that $Q_{k+1,i}$ has at most $4$ times the side of $Q_{k,j}$. So $A_{k,j} = 0$ outside $12 Q_{k,j}$. In $A_{k,j}$ all terms with $f$ inside $O_{k+1}$ cancel:
$$ A_{k,j} = f \, 1_{\mathbb{R}^n \setminus O_{k+1}} \, \eta_{k,j} - c_{k,j} \, \eta_{k,j} + \sum_i \big( c_{k+1,i} \, \eta_{k,j} + c_{k,j,i} \big) \, \eta_{k+1,i} . $$
Outside $O_{k+1}$ we have $|f| \le C 2^{k+1}$. By @eq:hhs-means for the level $k + 1$, $|c_{k+1,i}| \le C 2^k$ and $|c_{k,j,i}| \le C 2^k$. So $|A_{k,j}| \le C 2^k$.

*The sum.* Hence $A_{k,j}$ is $C 2^k |Q_{k,j}|$ times an atom on $12 Q_{k,j}$. The sum of the coefficients is
$$ C \sum_{k \in \mathbb{Z}} 2^k \sum_j |Q_{k,j}| = C \sum_{k \in \mathbb{Z}} 2^k |O_k| = C \int \sum_{k \, : \, 2^k < \mathcal{G} f(x)} 2^k \, dx \le 2C \, \lVert \mathcal{G} f \rVert_1 . $$
So the series of all $A_{k,j}$ converges in $L^1$. Its sum is $f$, and $\lVert f \rVert_{H^1} \le C \lVert \mathcal{G} f \rVert_1$.
:::

::: figure fig:hhs-levels {fig=n13-hhs-levels width=0.95}
A function $f$ on the plane, and the sets where a maximal function of $f$ is above $2^k$ and above $2^{k+1}$ for $k = -3$. A finite set of smooth kernels replaces all $\varphi_t$ in @eq:hhs-grand. The squares are the maximal dyadic squares with $\operatorname{dist}(Q, E) \ge \operatorname{diam} Q$, where $E$ is the complement, and with sides of at least $\frac{1}{16}$. With the factor $4$ of the proof they would be too small to see.
:::

::: check chk:hhs-maximal
1. How fast does $\mathcal{G} f(x)$ decay for $f = 1_{[0, 1]} - 1_{[1, 2]}$ and $|x| \to \infty$?
2. Where does the proof of @lem:hhs-one-kernel use $f \in L^1$?
3. Why do we need the numbers $c_{k,j,i}$ in @eq:hhs-pieces?
:::
