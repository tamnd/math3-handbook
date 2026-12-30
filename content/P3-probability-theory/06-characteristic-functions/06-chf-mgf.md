---
title: The two promises about moment generating functions
---

Volume P1 used two facts about moment generating functions and left their proofs to this chapter: the mgf fixes the law (@thm:mgf-uniqueness), and the convergence of mgfs gives convergence in law (@thm:mgf-continuity). This section proves both with characteristic functions. First an example shows why the mgf must be finite near $0$ and why the moments by themselves are not enough.

## Twins with the same moments

::: example ex:chf-lognormal-twins (Two laws with the same moments)
Let $f(x) = \frac{1}{x \sqrt{2\pi}} e^{-(\log x)^2/2}$ for $x > 0$ be the lognormal density, and let $a = \frac12$. By the argument of @ex:gf-lognormal, the function
$$ g(x) = f(x) \big( 1 + a \sin(2\pi \log x) \big) $$
is also a density, and it has the same moments $\mathbb{E} X^k = e^{k^2/2}$ for $k = 0, 1, 2, \ldots$ The Go program computes the moments of $g$ by the midpoint rule in $y = \log x$, with $200000$ steps on $[-30, 30]$. For $k = 0, \ldots, 4$ it gets $1$, $1.648721$, $7.389056$, $90.017131$ and $2980.957987$, which are $e^{k^2/2}$ to six decimal places. Yet $f \ne g$.
:::

@fig:chf-lognormal draws the two densities.

::: figure fig:chf-lognormal {fig=p3-chf-lognormal width=1.0 panels=2}
(a) The lognormal density $f$ and its twin $g = f \cdot (1 + \frac12 \sin(2\pi \log x))$, which has the same moments. (b) The same two laws for $Y = \log X$: the standard normal density and the same density times $1 + \frac12 \sin(2\pi y)$.
:::

The lognormal law has $M(t) = \infty$ for every $t > 0$, since $e^{tx}$ grows faster than $f(x)$ falls. So @thm:mgf-uniqueness does not apply. The characteristic function shows what goes wrong. Its Taylor series at $0$ is $\sum_k (it)^k e^{k^2/2} / k!$, and its terms do not tend to $0$ for any $t \ne 0$, because $e^{k^2/2}$ grows faster than $k!$. The series has the radius of convergence $0$, so the moments cannot rebuild $\varphi$. The two laws have different characteristic functions, by @thm:chf-uniqueness, with the same derivatives at $0$.

## Uniqueness

::: proposition prop:chf-mgf-uniqueness (The mgf fixes the law)
Let $h > 0$, and let $M_X(t) = \mathbb{E} e^{tX} < \infty$ for $\lvert t \rvert < h$. Then:

1. at every real $t_0$, $\varphi_X$ is the sum of its Taylor series, $\varphi_X(t_0 + y) = \sum_{k=0}^{\infty} \varphi_X^{(k)}(t_0) \, y^k / k!$ for $\lvert y \rvert < h$;
2. if also $M_Y = M_X$ on $(-h, h)$, then $X$ and $Y$ have the same law.

Part 2 proves @thm:mgf-uniqueness.
:::

::: proof
1. For $0 \le s < h$, $e^{s \lvert X \rvert} \le e^{sX} + e^{-sX}$, so $\mathbb{E} e^{s \lvert X \rvert} \le M_X(s) + M_X(-s) < \infty$. Since $\lvert x \rvert^k \le k! \, s^{-k} e^{s \lvert x \rvert}$, all the moments of $X$ are finite, and @thm:chf-moments gives $\varphi_X^{(k)}(t_0) = \mathbb{E}[(iX)^k e^{it_0 X}]$. Fix $y$ with $\lvert y \rvert < h$. By @eq:chf-exp-series and @lem:chf-complex-exp,
$$ e^{i(t_0 + y)X} = \sum_{k=0}^{\infty} e^{it_0 X} \frac{(iyX)^k}{k!} , $$
and each partial sum has the modulus at most $\sum_k \lvert yX \rvert^k / k! = e^{\lvert y \rvert \lvert X \rvert}$, which is integrable. By the dominated convergence theorem (@thm:mct-dominated), applied to the real and imaginary parts, we may take the mean term by term:
$$ \varphi_X(t_0 + y) = \sum_{k=0}^{\infty} \frac{y^k}{k!} \mathbb{E}\big[(iX)^k e^{it_0 X}\big] = \sum_{k=0}^{\infty} \frac{\varphi_X^{(k)}(t_0)}{k!} y^k . $$

2. By @thm:mgf-moments, $\mathbb{E} X^k = M_X^{(k)}(0) = M_Y^{(k)}(0) = \mathbb{E} Y^k$ for all $k$. So $\varphi_X^{(k)}(0) = i^k \mathbb{E} X^k = \varphi_Y^{(k)}(0)$, and part 1 at $t_0 = 0$ gives $\varphi_X = \varphi_Y$ on $(-h, h)$. Suppose now that $\varphi_X = \varphi_Y$ on an open interval $J$. At each $t_0 \in J$ all the derivatives agree, so part 1 at $t_0$ gives $\varphi_X = \varphi_Y$ on $(t_0 - h, t_0 + h)$. Taking $t_0$ at the distance $h/2$ inside the ends of $J$ makes the interval longer by $h/2$ at each end. Repeat this, and $\varphi_X = \varphi_Y$ on all of $\mathbb{R}$. By @thm:chf-uniqueness, $X$ and $Y$ have the same law.
:::

::: lean prop:chf-mgf-uniqueness
:::

The step of the proof is a form of analytic continuation: the values on a small interval fix all the derivatives, and the series carries them further. For the lognormal law part 1 fails at $t_0 = 0$, as the example showed.

## Continuity

::: proposition prop:chf-mgf-continuity (The continuity theorem for mgfs)
Let $t_0 > 0$, and let $Z, Z_1, Z_2, \ldots$ have mgfs that are finite on $(-t_0, t_0)$, with $M_{Z_n}(t) \to M_Z(t)$ for each $t \in (-t_0, t_0)$. Then $Z_n \Rightarrow Z$. This proves @thm:mgf-continuity.
:::

::: proof
Fix $s$ with $0 < s < t_0$. The sequences $M_{Z_n}(s)$ and $M_{Z_n}(-s)$ converge, so they are bounded by some $C$.

Step 1: tightness. By Markov's inequality (@thm:markov-inequality) applied to $e^{sZ_n}$ and to $e^{-sZ_n}$,
$$ \mathbb{P}(\lvert Z_n \rvert > a) \le \mathbb{P}(e^{sZ_n} > e^{sa}) + \mathbb{P}(e^{-sZ_n} > e^{sa}) \le 2C e^{-sa} , $$
which tends to $0$ as $a \to \infty$, uniformly in $n$.

Step 2: the limit. Let $Z_{n_k} \Rightarrow W$ along a subsequence. Fix $t$ with $0 < \lvert t \rvert < s$, and let $p = s / \lvert t \rvert > 1$. Then $\mathbb{E}\big[(e^{tZ_n})^p\big] = M_{Z_n}(\pm s) \le C$, with the sign of $t$. By @prop:pexp-bounded-lp-ui, the variables $e^{tZ_n}$ are uniformly integrable. By the continuous mapping theorem (@thm:wconv-mapping), $e^{tZ_{n_k}} \Rightarrow e^{tW}$, and by @prop:wconv-ui-means,
$$ M_W(t) = \lim_k \mathbb{E} e^{tZ_{n_k}} = \lim_k M_{Z_{n_k}}(t) = M_Z(t) . $$
So $M_W = M_Z$ on $(-s, s)$, and by @prop:chf-mgf-uniqueness, $W$ has the law of $Z$. Every weakly convergent subsequence has the same limit, so @prop:wconv-tight-real gives $Z_n \Rightarrow Z$.
:::

::: lean prop:chf-mgf-continuity
:::

So the moment generating function proofs of the central limit theorem in P1 are complete. They need $M$ to be finite near $0$. The characteristic function needs no such condition, and the next section proves the central limit theorem with only a finite variance.

::: check chk:chf-mgf
1. Why does $e^{k^2/2}/k!$ not tend to $0$?
2. In the proof of @prop:chf-mgf-continuity, why must $\lvert t \rvert$ be less than $s$?
3. The exponential law has $M(t) = 1/(1 - t)$ for $t < 1$. Find $h$ for @prop:chf-mgf-uniqueness, and the radius of the Taylor series of $\varphi(t) = 1/(1 - it)$ at $t_0 = 0$.
:::
