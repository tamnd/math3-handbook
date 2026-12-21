---
title: The L-function of an elliptic curve
---

The factors of @eq:bsdm-np-over-p use the good primes. An L-function needs a factor at the bad primes too, and a measure of how bad each one is, the conductor.

## Reduction at the bad primes

Let $E$ be given by a minimal Weierstrass equation (@sec:tors-reduction), and let $p$ be a prime with $p \mid \Delta$. The reduced cubic $\tilde{E}$ has one singular point, a node with two tangents or a cusp with one, as in Chapter 1. There are three cases.

- *Split multiplicative reduction*: a node whose two tangents are defined over $\mathbb{F}_p$.
- *Nonsplit multiplicative reduction*: a node whose tangents are defined over $\mathbb{F}_{p^2}$ but not over $\mathbb{F}_p$.
- *Additive reduction*: a cusp.

For a minimal equation and $p \mid \Delta$, the reduction is multiplicative exactly when $p \nmid c_4$ [@silverman2009, Chapter VII]. At a bad prime we still write $a_p = p + 1 - \#\tilde{E}(\mathbb{F}_p)$, where the count includes the singular point and the point at infinity. The nonsingular points form a group [@silverman2009, Chapter III]. It is isomorphic to $\mathbb{F}_p^\times$ in the split case, to the elements of norm 1 in $\mathbb{F}_{p^2}^\times$ in the nonsplit case, and to $\mathbb{F}_p$ in the additive case. These groups have $p - 1$, $p + 1$ and $p$ elements. Adding the singular point gives
$$ a_p = 1 , \qquad a_p = -1 , \qquad a_p = 0 $$ {#eq:bsdm-bad-ap}
in the three cases.

For 37a and $p = 37$, complete the square with $v = 2y + 1$. The equation becomes $v^2 = 4x^3 - 4x + 1$, and modulo 37
$$ 4x^3 - 4x + 1 \equiv 4(x - 5)^2(x + 10) , $$
as expanding the right side shows, since $-300 \equiv -4$ and $1000 \equiv 1$. So the singular point is $(x, v) = (5, 0)$. With $u = x - 5$ the equation reads $v^2 = 4u^2(u + 15)$. Near the node $v^2 \approx 60u^2$, so the tangents are $v = \pm\sqrt{60}\,u$. Now $60 \equiv 23$, and $(23/37) = (37/23) = (14/23) = (2/23)(7/23) = 1 \cdot (-1) = -1$. The tangents are not defined over $\mathbb{F}_{37}$, the reduction is nonsplit, and $a_{37} = -1$.

For 11a3 and $p = 11$ the same steps give $v^2 = 4x^3 - 4x^2 + 1 \equiv 4(x - 8)^2(x - 7)$, and $v^2 = 4u^2(u + 1)$ with $u = x - 8$. The tangents $v = \pm 2u$ are defined over $\mathbb{F}_{11}$, so the reduction is split and $a_{11} = 1$.

For $y^2 = x^3 - x$ we have $\Delta = 64 = 2^6$. Since $v_2(\Delta) < 12$, the equation is minimal at 2. Modulo 2 the singular point is $(1, 0)$, and with $x = X + 1$ the equation becomes $y^2 = X^3 + 3X^2 + 2X \equiv X^3 + X^2$. In characteristic 2 this is $(y + X)^2 = X^3$, which has a cusp. So the reduction at 2 is additive. Its points over $\mathbb{F}_2$ are $(0, 0)$, $(1, 0)$ and $O$, and $a_2 = 2 + 1 - 3 = 0$.

## The conductor

::: definition def:bsdm-conductor (Conductor)
Let $E$ be an elliptic curve over $\mathbb{Q}$ with a minimal Weierstrass equation. For each prime $p$ let $f_p = 0$ if $E$ has good reduction at $p$, $f_p = 1$ if it has multiplicative reduction, and $f_p = 2$ if it has additive reduction and $p \ge 5$. For additive reduction at $p = 2$ or $p = 3$, $f_p \ge 2$ is the exponent given by Tate's algorithm [@cremona1997, Chapter 3]. The **conductor** of $E$ is
$$ N = \prod_p p^{f_p} . $$
:::

The primes that divide $N$ are the bad primes. The curve is *semistable* if it has no additive reduction, that is, if $N$ is squarefree. We use the case $p \in \{2, 3\}$ in one example only.

For 37a, $c_4 = 48$ and $37 \nmid 48$, so the reduction at 37 is multiplicative and $N = 37$. In the same way 11a3 has $c_4 = 16$ and $N = 11$, 389a has $c_4 = 112$ and $N = 389$, and 5077a has $c_4 = 336$ and $N = 5077$. These four curves are semistable. The curve $y^2 = x^3 - x$ has additive reduction at 2 only, and Tate's algorithm gives $f_2 = 5$, so its conductor is $N = 32$ [@cremona1997]. The functional equation below checks each conductor numerically.

## Local factors

::: proposition prop:bsdm-local-factor (Local factors)
Let $E$ be an elliptic curve over $\mathbb{Q}$ and $p$ a prime. Put $a_1 = 1$. If $E$ has good reduction at $p$, define $a_{p^{k + 1}} = a_p a_{p^k} - p\,a_{p^{k - 1}}$ for $k \ge 1$, and if it has bad reduction, define $a_{p^k} = a_p^k$. Then, as power series in $T$,
$$ \sum_{k \ge 0} a_{p^k} T^k = \frac{1}{1 - a_p T + pT^2} \quad (p \nmid N) , \qquad \sum_{k \ge 0} a_{p^k} T^k = \frac{1}{1 - a_p T} \quad (p \mid N) . $$ {#eq:bsdm-local-factor}
Moreover $|a_{p^k}| \le (k + 1)p^{k/2}$ at a good prime, and $|a_{p^k}| \le 1$ at a bad prime.
:::

::: proof
At a good prime, multiply the series by $1 - a_pT + pT^2$. The constant term is 1, the coefficient of $T$ is $a_p - a_p = 0$, and the coefficient of $T^{k + 1}$ for $k \ge 1$ is $a_{p^{k + 1}} - a_p a_{p^k} + p\,a_{p^{k - 1}} = 0$. At a bad prime the series is geometric, and $|a_p| \le 1$ by @eq:bsdm-bad-ap.

For the bound at a good prime put $u_k = a_{p^k}/p^{k/2}$ and $c = a_p/(2\sqrt{p})$. Then $u_0 = 1$, $u_1 = 2c$ and $u_{k + 1} = 2c\,u_k - u_{k - 1}$. By Hasse's bound $|c| \le 1$, and $|c| = 1$ would mean $a_p^2 = 4p$, which is impossible since $4p$ is not a square. So $c = \cos\theta$ with $0 < \theta < \pi$. The numbers $\sin((k + 1)\theta)/\sin\theta$ satisfy the same recursion, since $\sin((k + 2)\theta) + \sin(k\theta) = 2\sin((k + 1)\theta)\cos\theta$, and they agree with $u_0$ and $u_1$. Hence $u_k = \sin((k + 1)\theta)/\sin\theta$. From $\sin((m + 1)\theta) = \sin(m\theta)\cos\theta + \cos(m\theta)\sin\theta$ we get $|\sin((m + 1)\theta)| \le |\sin(m\theta)| + |\sin\theta|$, and by induction $|\sin((k + 1)\theta)| \le (k + 1)|\sin\theta|$. So $|u_k| \le k + 1$.
:::

@exr:bsdm-local-factor-roots gives a second proof of the bound, through the roots of $1 - a_pT + pT^2$.

## The L-function

::: definition def:bsdm-l-function (L-function of an elliptic curve)
Let $E$ be an elliptic curve over $\mathbb{Q}$ of conductor $N$. For $n = \prod p^{k_p}$ put $a_n = \prod a_{p^{k_p}}$, with $a_{p^k}$ as in @prop:bsdm-local-factor. The **L-function** of $E$ is
$$ L(E, s) = \sum_{n \ge 1} \frac{a_n}{n^s} = \prod_{p \nmid N} \frac{1}{1 - a_p p^{-s} + p^{1 - 2s}} \prod_{p \mid N} \frac{1}{1 - a_p p^{-s}} . $$ {#eq:bsdm-l-function}
:::

In this chapter $a_n$ always means a coefficient of $L(E, s)$, not of a Weierstrass equation. The coefficients are multiplicative: $a_{mn} = a_m a_n$ when $\gcd(m, n) = 1$. For 37a the first ten are $1, -2, -3, 2, -2, 6, -1, 0, 6, 4$, since $a_4 = a_2^2 - 2 = 2$, $a_8 = a_2a_4 - 2a_2 = 0$ and $a_9 = a_3^2 - 3 = 6$. With $T = p^{-s}$, @eq:bsdm-local-factor shows that the factor of the product at $p$ is the sum of $a_{p^k}p^{-ks}$. At $s = 1$ the factor at a good prime is $p/N_p$, by @eq:bsdm-np-over-p.

::: proposition prop:bsdm-convergence (Convergence of the L-function)
Let $E$ be an elliptic curve over $\mathbb{Q}$. The series in @eq:bsdm-l-function converges absolutely for $\operatorname{Re} s > 3/2$, and uniformly on each half-plane $\operatorname{Re} s \ge \sigma_0 > 3/2$. Its sum $L(E, s)$ is holomorphic on $\operatorname{Re} s > 3/2$, and there it is the limit of the partial products over the primes $p \le X$ as $X \to \infty$.
:::

::: proof
Let $d(n)$ be the number of divisors of $n$, so $d(p^k) = k + 1$ and $d$ is multiplicative. @prop:bsdm-local-factor gives $|a_{p^k}| \le d(p^k)p^{k/2}$ at every prime, so $|a_n| \le d(n)\sqrt{n}$ by multiplicativity. For real $t > 1$ we have $\zeta(t)^2 = \sum_{m, k} (mk)^{-t} = \sum_n d(n)n^{-t}$, since each $n$ arises once for each divisor $m$. Let $\operatorname{Re} s = \sigma \ge \sigma_0 > 3/2$. Then $|a_n n^{-s}| \le d(n) n^{1/2 - \sigma_0}$, and the sum of these bounds is $\zeta(\sigma_0 - 1/2)^2 < \infty$. By the M-test the series converges absolutely and uniformly on the half-plane. Each term is entire, so the sum is holomorphic, by Weierstrass's theorem on uniform limits as in N5.

For the product, fix a prime $p$. For $|T| < p^{-1/2}$ the series $\sum_k a_{p^k}T^k$ converges absolutely, by the bound $(k + 1)p^{k/2}|T|^k$. Its product with $1 - a_pT + pT^2$, or with $1 - a_pT$, is 1, as in the proof of @prop:bsdm-local-factor. So each factor of @eq:bsdm-l-function is the absolutely convergent sum $\sum_k a_{p^k}p^{-ks}$, since $|p^{-s}| = p^{-\sigma} < p^{-1/2}$. Multiply these sums for the primes $p \le X$ and expand, as in the proof of @thm:gz-euler-product. Each $n$ whose prime factors are all at most $X$ appears once, with the coefficient $a_n$ by multiplicativity. So the partial product is $\sum_{n \in S_X} a_n n^{-s}$, where $S_X$ is the set of such $n$. It differs from $L(E, s)$ by at most $\sum_{n > X} |a_n| n^{-\sigma}$, which tends to 0.
:::

@exr:bsdm-convergence-product gives a second proof that the product converges.

In @fig:bsdm-euler-product the products settle fast at $s = 2$. At $s = 1.5$ they still seem to converge, beyond what @prop:bsdm-convergence covers. At $s = 1$ they are the $1/P_E(X)$ of Section 12.1, apart from the bad factor, and drift toward 0.

::: figure fig:bsdm-euler-product {fig=t4-bsdm-euler-product width=0.85}
The partial Euler products of $L(E, s)$ for 37a over the primes $p \le X$, at $s = 2$, $s = 1.5$ and $s = 1$, against $\log_{10} X$ for 17 bounds $X = 10^{k/4}$ from $10$ to $10^5$. Dashed lines mark $L(E, 2) = 0.3816$ and $L(E, 1.5) = 0.1840$, found from the functional equation. At $s = 1$ the products fall toward $L(E, 1) = 0$, reaching $0.0106$ at $X = 10^5$.
:::

## The functional equation

To reach $s = 1$, a gamma factor completes $L(E, s)$, as for $\zeta$ in N5.

::: theorem thm:bsdm-continuation (Analytic continuation and functional equation)
Let $E$ be an elliptic curve over $\mathbb{Q}$ of conductor $N$. The function
$$ \Lambda(E, s) = \Bigl(\frac{\sqrt{N}}{2\pi}\Bigr)^s \Gamma(s) L(E, s) , \qquad \operatorname{Re} s > 3/2 , $$
extends to an entire function of $s$. There is a sign $w(E) \in \{1, -1\}$ with
$$ \Lambda(E, s) = w(E)\,\Lambda(E, 2 - s) \quad \text{for all } s \in \mathbb{C} . $$ {#eq:bsdm-functional-equation}
:::

We do not prove this theorem. It follows from the modularity theorem of Section 12.5, as Section 12.4 shows. The sign $w(E)$ is the **root number** of $E$. Since $\Gamma(s)$ has no zeros, $L(E, s)$ is entire as well.

The theorem has an equivalent form in terms of the theta series
$$ g(t) = \sum_{n \ge 1} a_n e^{-2\pi nt/\sqrt{N}} , \qquad t > 0 . $$
Since $|a_n| \le d(n)\sqrt{n} \le n^2$, the series converges, and $g(t) = e^{-2\pi t/\sqrt{N}} + O(e^{-4\pi t/\sqrt{N}})$ as $t \to \infty$. For $\operatorname{Re} s > 3/2$, the gamma integral gives $\int_0^\infty e^{-ct}t^{s - 1}\,dt = \Gamma(s)c^{-s}$ for $c > 0$. With $c = 2\pi n/\sqrt{N}$ and a sum over $n$,
$$ \Lambda(E, s) = \int_0^\infty g(t)\,t^{s - 1}\,dt , $$ {#eq:bsdm-mellin}
where sum and integral change places because $\sum_n |a_n|\Gamma(\sigma)(2\pi n/\sqrt{N})^{-\sigma}$ is finite. Now suppose that
$$ g(1/t) = w\,t^2 g(t) \quad \text{for all } t > 0 , $$ {#eq:bsdm-theta-identity}
with $w = \pm 1$. Put $t = 1/u$ in the part of @eq:bsdm-mellin over $(0, 1)$. Then $\int_0^1 g(t)t^{s - 1}\,dt = \int_1^\infty g(1/u)u^{-s - 1}\,du = w\int_1^\infty g(u)u^{1 - s}\,du$, and
$$ \Lambda(E, s) = \int_1^\infty g(t)\bigl(t^{s - 1} + w\,t^{1 - s}\bigr)\,dt . $$ {#eq:bsdm-lambda-integral}
Since $g$ decays exponentially, this integral converges for every $s$ and is entire. Replacing $s$ by $2 - s$ multiplies it by $w$, which is @eq:bsdm-functional-equation. So @eq:bsdm-theta-identity implies the theorem, with $w(E) = w$. Conversely the theorem, together with the boundedness of $\Lambda(E, s)$ in vertical strips, implies @eq:bsdm-theta-identity, by Mellin inversion [@diamond2005, Chapter 5].

The function `Residual` of `examples/T4/lseries` tests @eq:bsdm-theta-identity at $t = 1.2$. For the right conductor and sign, $|g(1/t) - w\,t^2 g(t)|/|g(1/t)|$ is below $10^{-10}$. For $N/2$ or $2N$ it is above $10^{-3}$ for both signs. This is consistent with the conductors (it rules out $N/2$ and $2N$) and gives the root numbers below.

| Curve | $N$ | $w(E)$ |
|---|---|---|
| 11a3, $y^2 + y = x^3 - x^2$ | 11 | $+1$ |
| $y^2 = x^3 - x$ | 32 | $+1$ |
| 37a, $y^2 + y = x^3 - x$ | 37 | $-1$ |
| 389a, $y^2 + y = x^3 + x^2 - 2x$ | 389 | $+1$ |
| 5077a, $y^2 + y = x^3 - 7x + 6$ | 5077 | $-1$ |

::: check chk:bsdm-l-function
1. Find $a_{25}$ and $a_{27}$ for 37a.
2. Is $y^2 + y = x^3 - x^2$ semistable? Is $y^2 = x^3 - x$?
3. Why does $g(t)$ behave like $e^{-2\pi t/\sqrt{N}}$ as $t \to \infty$, for every curve?
:::
