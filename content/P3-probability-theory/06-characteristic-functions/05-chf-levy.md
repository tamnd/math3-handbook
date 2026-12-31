---
title: Lévy's continuity theorem
---

Let $X_n$ have the normal law $N(0, n)$. By @prop:chf-basic its characteristic function is $\varphi_n(t) = e^{-nt^2/2}$. The Go program lists some values:

| $n$ | $\varphi_n(0.1)$ | $\varphi_n(0.3)$ | $\varphi_n(1)$ |
| --- | --- | --- | --- |
| $1$ | $0.9950$ | $0.9560$ | $0.6065$ |
| $10$ | $0.9512$ | $0.6376$ | $0.0067$ |
| $100$ | $0.6065$ | $0.0111$ | $0.0000$ |

For each fixed $t \ne 0$, $\varphi_n(t) \to 0$, while $\varphi_n(0) = 1$ for all $n$. So the characteristic functions converge at every point, but the limit $g$, with $g(0) = 1$ and $g(t) = 0$ for $t \ne 0$, is not continuous at $0$. By part 3 of @prop:chf-basic, $g$ is not a characteristic function. In fact the laws $N(0, n)$ have no weakly convergent subsequence (@prop:wconv-escape): half of the mass escapes to $+\infty$ and half to $-\infty$. @fig:chf-not-continuous draws the functions $\varphi_n$ and the densities of the laws for three values of $n$.

::: figure fig:chf-not-continuous {fig=p3-chf-not-continuous width=1.0 panels=2}
(a) The characteristic functions $e^{-nt^2/2}$ of $N(0, n)$ for $n = 1$, $10$ and $100$. They tend to $1$ at $t = 0$ (dot) and to $0$ elsewhere (dashed). (b) The densities of the same laws, which flatten out as the mass escapes.
:::

This section shows that the escape of mass is the only thing that can go wrong. Mass that escapes far away makes $e^{itX_n}$ turn fast, so $\varphi_n$ falls quickly near $0$. If the limit is continuous at $0$, no mass escapes.

## The tails from the characteristic function

::: proposition prop:chf-tail-bound (The tail bound)
Let $X$ have the characteristic function $\varphi$, and let $u > 0$. Then $\frac{1}{u} \int_{-u}^{u} \big(1 - \varphi(t)\big) \, dt$ is real, and
$$ \mathbb{P}\big(\lvert X \rvert > 2/u\big) \le \frac{1}{u} \int_{-u}^{u} \big(1 - \varphi(t)\big) \, dt = 2 \, \mathbb{E}\Big[ 1 - \frac{\sin uX}{uX} \Big] , $$
where $\frac{\sin uX}{uX}$ is $1$ when $X = 0$.
:::

::: proof
For real $x \ne 0$, by @lem:chf-complex-exp,
$$ \frac{1}{u} \int_{-u}^{u} \big(1 - e^{itx}\big) \, dt = 2 - \frac{e^{iux} - e^{-iux}}{iux} = 2 - \frac{2 \sin ux}{ux} , $$
and for $x = 0$ both sides are $0$. The integrand $1 - e^{itx}$ is bounded by $2$ on $[-u, u] \times \mathbb{R}$, so Fubini's theorem (@thm:fub-fubini) gives the equality. Since $\lvert \sin y \rvert \le \lvert y \rvert$, the function $1 - \frac{\sin y}{y}$ is at least $0$. For $\lvert y \rvert > 2$ it is at least $1 - \frac{1}{\lvert y \rvert} > \frac12$. So
$$ 2 \, \mathbb{E}\Big[ 1 - \frac{\sin uX}{uX} \Big] \ge 2 \cdot \tfrac12 \, \mathbb{P}(\lvert uX \rvert > 2) = \mathbb{P}(\lvert X \rvert > 2/u) . $$
:::

::: lean prop:chf-tail-bound
:::

The bound is crude, but it needs only the values of $\varphi$ on $[-u, u]$. For the standard Cauchy law, $\frac{1}{u} \int_{-u}^{u} (1 - e^{-\lvert t \rvert}) \, dt = 2 - 2(1 - e^{-u})/u$, and the exact tail is $\mathbb{P}(\lvert X \rvert > 2/u) = 1 - \frac{2}{\pi} \arctan(2/u)$. The Go program checks the bound with Simpson's rule:

| $u$ | $0.1$ | $0.5$ | $1$ | $2$ |
| --- | --- | --- | --- | --- |
| Cauchy tail | $0.0318$ | $0.1560$ | $0.2952$ | $0.5000$ |
| Cauchy bound | $0.0967$ | $0.4261$ | $0.7358$ | $1.1353$ |
| normal tail | $0.0000$ | $0.0001$ | $0.0455$ | $0.3173$ |
| normal bound | $0.0033$ | $0.0803$ | $0.2888$ | $0.8037$ |

The bound is about three times the Cauchy tail for small $u$. The normal tails fall much faster than the bound shows, but the bound still tends to $0$ as $u \to 0$, and that is all the next proof needs. @fig:chf-tail-bound shows the area that gives the bound, and compares the Cauchy tail with its bound.

::: figure fig:chf-tail-bound {fig=p3-chf-tail-bound width=1.0 panels=2}
(a) The function $1 - e^{-\lvert t \rvert}$ for the standard Cauchy law, with the area over $[-1, 1]$ shaded. Divided by $u = 1$, the area is $2/e = 0.7358$. (b) The Cauchy tail $\mathbb{P}(\lvert X \rvert > 2/u)$ (solid) and its bound (dashed), for $0 < u \le 2$.
:::

## The continuity theorem

::: theorem thm:chf-levy-continuity (Lévy's continuity theorem)
Let $\mu_n$ be laws on $\mathbb{R}$ with the characteristic functions $\varphi_n$.

1. If $\mu_n \Rightarrow \mu$, then $\varphi_n(t) \to \varphi_\mu(t)$ for every real $t$.
2. If $\varphi_n(t)$ converges to a limit $g(t)$ for every real $t$, and $g$ is continuous at $0$, then $g$ is the characteristic function of a law $\mu$, and $\mu_n \Rightarrow \mu$.
:::

::: lean thm:chf-levy-continuity
:::

We call this result **Lévy's continuity theorem**. It turns weak convergence, a statement about all bounded continuous functions, into the convergence of one function of $t$.

::: proof
1. For fixed $t$, the functions $x \mapsto \cos tx$ and $x \mapsto \sin tx$ are bounded and continuous. By @def:wconv-weak their integrals converge, so $\varphi_n(t) \to \varphi_\mu(t)$.

2. Step 1: tightness. Since $\varphi_n(0) = 1$, $g(0) = 1$. Let $\varepsilon > 0$. Since $g$ is continuous at $0$, there is $u > 0$ with $\lvert 1 - g(t) \rvert \le \varepsilon/4$ for $\lvert t \rvert \le u$. Then $\frac{1}{u} \big\lvert \int_{-u}^{u} (1 - g) \big\rvert \le \frac{\varepsilon}{2}$. On $[-u, u]$, $\lvert 1 - \varphi_n \rvert \le 2$ and $1 - \varphi_n \to 1 - g$ at each point. By the bounded convergence theorem (@cor:mct-bounded), $\frac{1}{u} \int_{-u}^{u} (1 - \varphi_n) \to \frac{1}{u} \int_{-u}^{u} (1 - g)$. So there is $N$ such that, for $n \ge N$, by @prop:chf-tail-bound,
$$ \mu_n\big(\{ x : \lvert x \rvert > 2/u \}\big) \le \frac{1}{u} \int_{-u}^{u} (1 - \varphi_n) \le \varepsilon . $$
Each of the finitely many laws $\mu_1, \ldots, \mu_{N-1}$ has $\mu_n(\{ \lvert x \rvert > a \}) \to 0$ as $a \to \infty$. Choose $a \ge 2/u$ so large that $\mu_n(\{ \lvert x \rvert > a \}) \le \varepsilon$ for these $n$ too. Then $\mu_n([-a, a]) \ge 1 - \varepsilon$ for all $n$. As $\varepsilon$ is arbitrary, the sequence is tight (@def:wconv-tight).

Step 2: the limit. By @prop:wconv-tight-real, a subsequence $\mu_{n_k}$ converges weakly to a law $\mu$. By part 1, $\varphi_{n_k}(t) \to \varphi_\mu(t)$, so $\varphi_\mu = g$. If another subsequence converges weakly to a law $\nu$, then $\varphi_\nu = g$ in the same way. By @thm:chf-uniqueness, $\nu = \mu$. So every weakly convergent subsequence has the limit $\mu$, and the second half of @prop:wconv-tight-real gives $\mu_n \Rightarrow \mu$.
:::

::: pitfall pit:chf-limit-not-cf (A limit of characteristic functions need not be one)
The condition on $g$ at $0$ cannot be dropped. In the opening example, $\varphi_n \to g$ at every point, but $g$ is not continuous at $0$ and is not a characteristic function, and $\mu_n$ does not converge weakly. Continuity at the single point $0$ is enough: once it holds, the proof shows that $g$ is a characteristic function, and so continuous everywhere.
:::

## A first application: the weak law of large numbers

The proofs in this chapter compare products of complex numbers with the modulus at most $1$. One inequality does the work.

::: lemma lem:chf-power-gap (Products of numbers in the unit disc)
Let $a_1, \ldots, a_n$ and $b_1, \ldots, b_n$ be complex numbers with the modulus at most $1$. Then
$$ \Big\lvert \prod_{k=1}^{n} a_k - \prod_{k=1}^{n} b_k \Big\rvert \le \sum_{k=1}^{n} \lvert a_k - b_k \rvert . $$
In particular $\lvert a^n - b^n \rvert \le n \lvert a - b \rvert$ when $\lvert a \rvert, \lvert b \rvert \le 1$.
:::

::: proof
For $n = 1$ there is nothing to prove. Let $A = \prod_{k < n} a_k$ and $B = \prod_{k < n} b_k$, which have the modulus at most $1$. Then
$$ A a_n - B b_n = a_n (A - B) + B (a_n - b_n) , $$
so $\lvert A a_n - B b_n \rvert \le \lvert A - B \rvert + \lvert a_n - b_n \rvert$. Use induction on $n$.
:::

::: lean lem:chf-power-gap
:::

::: example ex:chf-wlln (The weak law from characteristic functions)
Let $X_1, X_2, \ldots$ be independent with the same law, with $\mathbb{E} \lvert X_1 \rvert < \infty$ and $\mathbb{E} X_1 = m$. Let $\bar X_n = (X_1 + \cdots + X_n)/n$. By @prop:chf-basic and @prop:chf-sum, $\bar X_n$ has the characteristic function $\varphi(t/n)^n$. Fix $t$. By @thm:chf-moments with $n = 1$, $\varphi(s) = 1 + ims + o(s)$, and by @prop:chf-taylor-bound, $e^{ims} = 1 + ims + O(s^2)$. So $\lvert \varphi(t/n) - e^{imt/n} \rvert = o(1/n)$, and @lem:chf-power-gap gives
$$ \big\lvert \varphi(t/n)^n - e^{imt} \big\rvert \le n \, \big\lvert \varphi(t/n) - e^{imt/n} \big\rvert \to 0 . $$
The limit $e^{imt}$ is the characteristic function of the point mass at $m$, and it is continuous. By @thm:chf-levy-continuity, $\bar X_n \Rightarrow m$. This is weaker than the strong law (@prop:slaw-iid-truncation), but the proof needs no truncation. For the Cauchy law of the opening example of the chapter, $\varphi(t/n)^n = e^{-\lvert t \rvert}$ for all $n$, and the means do not settle.
:::

::: check chk:chf-levy
1. Let $X_n$ be uniform on $[-n, n]$. Find $\lim \varphi_n(t)$ for each $t$. Does $X_n$ converge in law?
2. Let $X_n$ be the point mass at $1/n$. Show that $\varphi_n(t) \to 1$ for each $t$, and name the limit law.
3. In the proof of @thm:chf-levy-continuity, why is $\mu_n(\{ \lvert x \rvert > a \}) \to 0$ as $a \to \infty$ for a single law?
:::
