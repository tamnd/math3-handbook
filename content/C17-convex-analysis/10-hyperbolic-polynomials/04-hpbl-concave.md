---
title: Concave functions from roots
---

For $p = x_1 x_2$ and $e = (1, 1)$, take $x = (1, 4)$ and $y = (4, 1)$. Then $p(x)^{1/2} = p(y)^{1/2} = 2$ and $p(x + y)^{1/2} = 5 \ge 2 + 2$. For $\det$ on $\mathbb{S}^d_+$ the same shape of inequality is Minkowski's determinant inequality. This section proves it for every hyperbolic polynomial. Then it turns convex symmetric functions of the eigenvalues into convex functions on $\mathbb{R}^n$.

::: theorem thm:hpbl-root-concave (The m-th root is concave) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then $p \ge 0$ on $\Lambda_+$, and for all $x, y \in \Lambda_+$,
$$ p(x + y)^{1/m} \ge p(x)^{1/m} + p(y)^{1/m} . $$
So the function $x \mapsto p(x)^{1/m}$ is concave on $\Lambda_+$.
:::

::: proof
On $\Lambda_+$ all eigenvalues are $\ge 0$, so $p \ge 0$ by @eq:hpbl-factor. First let $x, y \in \Lambda_{++}$. By @thm:hpbl-garding, part 2, $p$ is hyperbolic in the direction $y$ with the same cones. So the eigenvalues $\mu_1, \dots, \mu_m$ of $x$ in the direction $y$ are positive. By @eq:hpbl-factor in the direction $y$, at $t = -1$ and at $t = 0$,
$$ p(x + y) = p(y) \prod_{i=1}^m (1 + \mu_i) , \qquad p(x) = p(y) \prod_{i=1}^m \mu_i . $$
Apply the inequality of the means (@prop:lag-am-gm) to the positive numbers $1/(1 + \mu_i)$, and then to the numbers $\mu_i / (1 + \mu_i)$, and add:
$$ \frac{1 + (\prod_i \mu_i)^{1/m}}{(\prod_i (1 + \mu_i))^{1/m}} \le \frac1m \sum_{i=1}^m \frac{1}{1 + \mu_i} + \frac1m \sum_{i=1}^m \frac{\mu_i}{1 + \mu_i} = 1 . $$
Multiply by $(\prod_i (1 + \mu_i))^{1/m}$ and by $p(y)^{1/m}$; this is the inequality. For $x, y \in \Lambda_+$, apply it to $x + e/k$ and $y + e/k$, which lie in $\Lambda_{++}$, and let $k \to \infty$. Finally let $g = p^{1/m}$ on $\Lambda_+$. Then $g(s x) = s g(x)$ for $s \ge 0$, and
$$ g\big( (1 - \tau) x + \tau y \big) \ge g\big( (1 - \tau) x \big) + g(\tau y) = (1 - \tau) g(x) + \tau g(y) . $$
:::

For $\det$ this gives $\det(X + Y)^{1/d} \ge \det(X)^{1/d} + \det(Y)^{1/d}$ for $X, Y \in \mathbb{S}^d_+$; @exr:hpbl-minkowski finds the case of equality. For $x_1 \cdots x_n$ it says that the geometric mean is concave on $\mathbb{R}^n_+$. Since $\log$ is concave and increasing, $\log p = m \log p^{1/m}$ is concave on $\Lambda_{++}$. So the function equal to $p$ on $\Lambda_{++}$ and to $0$ elsewhere is log-concave (@def:cvxf-log-concave). @exr:hpbl-mixed proves Gårding's stronger inequality for the polarized form of $p$.

## Sums of the largest eigenvalues

Let $\sigma_k(x) = \lambda_1(x) + \dots + \lambda_k(x)$, the sum of the $k$ largest eigenvalues. By @thm:hpbl-garding, part 4, $\sigma_1 = \lambda_1$ is convex. By @eq:hpbl-derivatives with $k = m - 1$, $\sigma_m(x) = E_1(\lambda(x)) = D_e^{m-1} p(x) / ((m-1)! \, p(e))$, a homogeneous polynomial of degree 1, so $\sigma_m$ is linear. To show that every $\sigma_k$ is convex, we build a new hyperbolic polynomial whose largest eigenvalue is $\sigma_k / k$. It needs the main fact on symmetric polynomials.

::: lemma lem:hpbl-symmetric (Symmetric polynomials) {lean="none: the chapter proves by hand the form for real coefficients that it uses"}
Let $s$ be a polynomial in $u_1, \dots, u_m$ with real coefficients, with $s(u_{\pi(1)}, \dots, u_{\pi(m)}) = s(u)$ for every permutation $\pi$. Then $s = r(E_1, \dots, E_m)$ for a polynomial $r$ with real coefficients.
:::

::: proof
It is enough to treat $s$ homogeneous of degree $d$, since each homogeneous part of $s$ is symmetric. We show that $r$ exists and can be taken *of weight $d$*: a sum of terms $E_1^{a_1} \cdots E_m^{a_m}$ with $a_1 + 2 a_2 + \dots + m a_m = d$. We use induction on $m$, and for fixed $m$ on $d$. For $m = 1$, $s = c u_1^d = c E_1^d$. For $d = 0$, $s$ is constant.

Let $m \ge 2$ and $d \ge 1$. The polynomial $s(u_1, \dots, u_{m-1}, 0)$ is symmetric and homogeneous of degree $d$ in $m - 1$ variables. By induction it equals $r_0(E'_1, \dots, E'_{m-1})$, with $r_0$ of weight $d$ and $E'_j$ the elementary symmetric functions of $u_1, \dots, u_{m-1}$. Let $t = s - r_0(E_1, \dots, E_{m-1})$. It is symmetric and homogeneous of degree $d$, or zero. Since $E_j(u_1, \dots, u_{m-1}, 0) = E'_j$, it vanishes when $u_m = 0$. So $u_m$ divides $t$, and by symmetry every $u_i$ divides $t$. The $u_i$ are distinct primes of the ring $\mathbb{R}[u_1, \dots, u_m]$, which has unique factorization, so $E_m = u_1 \cdots u_m$ divides $t$. Then $t = E_m t'$, where $t'$ is symmetric and either zero or homogeneous of degree $d - m$. By induction on $d$, $t'$ is a polynomial of weight $d - m$ in the $E_j$, and $s = r_0(E_1, \dots, E_{m-1}) + E_m t'$.
:::

Let $1 \le k \le m$ and $N = \binom{m}{k}$. Let
$$ Q(x) = \prod_{\lvert S \rvert = k} \sum_{i \in S} \lambda_i(x) , $$
the product over all sets $S \subseteq \{ 1, \dots, m \}$ with $k$ elements.

::: proposition prop:hpbl-sum-largest (Sums of the largest eigenvalues are convex) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$, and let $1 \le k \le m$. Then $Q$ is a homogeneous polynomial of degree $N$, hyperbolic in the direction $e$, and its largest eigenvalue is $\sigma_k / k$. So $\sigma_k$ is convex [@bauschkegulerlewissendov2001, Theorem 3.1 and Corollary 3.3].
:::

::: proof
The polynomial $\prod_{\lvert S \rvert = k} \big( \sum_{i \in S} u_i - k t \big)$ in $u$ and $t$ is symmetric in $u$, because a permutation of the $u_i$ permutes the sets $S$. By @lem:hpbl-symmetric each of its coefficients in $t$ is a polynomial in $E_1(u), \dots, E_m(u)$. At $u = \lambda(x)$, each $E_j(\lambda(x))$ is a polynomial in $x$, by @eq:hpbl-derivatives. By @lem:hpbl-scaling, $\sum_{i \in S} \lambda_i(x - t e) = \sum_{i \in S} \lambda_i(x) - k t$, so the product above at $u = \lambda(x)$ is $Q(x - t e)$. Hence $Q(x)$ is a polynomial in $x$, and $Q(s x) = s^N Q(x)$ for $s > 0$. Comparing the homogeneous parts of both sides, $Q$ is homogeneous of degree $N$. Also $Q(e) = k^N > 0$. The roots of $t \mapsto Q(x - t e)$ are the real numbers $\frac1k \sum_{i \in S} \lambda_i(x)$, and the largest of them is $\sigma_k(x) / k$. By @thm:hpbl-garding, part 4, for $Q$, $\sigma_k / k$ is convex.
:::

## Spectral functions

A function $f$ on $\mathbb{R}^m$ is *symmetric* if $f(P u) = f(u)$ for every permutation matrix $P$. Write $u_{[1]} \ge \dots \ge u_{[m]}$ for the entries of $u$ in decreasing order. We say that $u$ is *majorized* by $v$, written $u \prec v$, if
$$ \sum_{i=1}^k u_{[i]} \le \sum_{i=1}^k v_{[i]} \quad (1 \le k < m) , \qquad \sum_{i=1}^m u_i = \sum_{i=1}^m v_i . $$

::: lemma lem:hpbl-majorization (Majorization) {lean="none: Mathlib has no majorization"}
If $u \prec v$ in $\mathbb{R}^m$, then $u$ is a convex combination of the vectors $P v$, $P$ a permutation matrix.
:::

::: proof
Let $K$ be the convex hull of the finitely many points $P v$. It is the image of a simplex under a linear map, so it is compact and convex. Suppose $u \notin K$. By @thm:cvxs-separation there is a $w$ with $\langle w, z \rangle < \langle w, u \rangle$ for all $z \in K$. For any $z$, $\langle w, z \rangle \le \sum_i w_{[i]} z_{[i]}$: if $w_i > w_j$ and $z_i < z_j$, swapping $z_i$ and $z_j$ changes the sum by $(w_i - w_j)(z_j - z_i) \ge 0$, and finitely many swaps sort $z$ in the order of $w$. Equality holds for a suitable $z = P v$. With $U_k = \sum_{i \le k} u_{[i]}$, $V_k = \sum_{i \le k} v_{[i]}$ and $U_0 = V_0 = 0$, Abel summation gives
$$ \sum_{i=1}^m w_{[i]} (u_{[i]} - v_{[i]}) = \sum_{k=1}^{m-1} (w_{[k]} - w_{[k+1]}) (U_k - V_k) + w_{[m]} (U_m - V_m) \le 0 . $$
So $\langle w, u \rangle \le \sum_i w_{[i]} u_{[i]} \le \sum_i w_{[i]} v_{[i]} = \max_P \langle w, P v \rangle$, a contradiction.
:::

::: theorem thm:hpbl-spectral-functions (Convex spectral functions) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Let $f : \mathbb{R}^m \to (-\infty, +\infty]$ be convex and symmetric. Then $f \circ \lambda$ is convex on $\mathbb{R}^n$ [@bauschkegulerlewissendov2001, Theorem 3.9]. If $f$ is lower semicontinuous, so is $f \circ \lambda$.
:::

::: proof
Let $x, y \in \mathbb{R}^n$, $0 < \tau < 1$, $z = (1 - \tau) x + \tau y$ and $v = (1 - \tau) \lambda(x) + \tau \lambda(y)$. The entries of $v$ are decreasing, so the sum of its $k$ largest entries is $(1 - \tau) \sigma_k(x) + \tau \sigma_k(y)$. By @prop:hpbl-sum-largest this is $\ge \sigma_k(z)$, with equality for $k = m$ since $\sigma_m$ is linear. So $\lambda(z) \prec v$. By @lem:hpbl-majorization, $\lambda(z) = \sum_P c_P P v$ with $c_P \ge 0$ and $\sum_P c_P = 1$. Jensen's inequality for $f$ and symmetry give
$$ f(\lambda(z)) \le \sum_P c_P f(P v) = f(v) \le (1 - \tau) f(\lambda(x)) + \tau f(\lambda(y)) . $$
The last claim holds because $\lambda$ is continuous.
:::

Three choices of $f$:

- $f(u) = \max_i u_i$ gives $\lambda_1$ again;
- $f(u) = -\sum_i \log u_i$ for $u > 0$, and $+\infty$ otherwise, gives $-\log (p(x)/p(e))$ on $\Lambda_{++}$ and $+\infty$ elsewhere, so $-\log p$ is convex on $\Lambda_{++}$;
- $f(u) = \sum_i u_i^2$ gives $\sum_i \lambda_i(x)^2 = E_1(\lambda(x))^2 - 2 E_2(\lambda(x))$, a quadratic form in $x$, which is therefore positive semidefinite.

::: check chk:hpbl-concave
(a) For $p = x_1 x_2 x_3$ and $e = \mathbf{1}$, show that $\lambda_2$ is neither convex nor concave. Try $(1, 0, 0)$, $(0, 0, 1)$, and then $(1, 1, 0)$, $(0, 1, 1)$. (b) Why is $x \mapsto e^{\lambda_1(x)} + \dots + e^{\lambda_m(x)}$ convex?
:::
