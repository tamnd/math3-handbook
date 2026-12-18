---
title: Exercises
---

::: exercise exr:chao-tripling-exponent {level=1}
Let $E(x) = 3x \bmod 1$ on the circle.

1. Show that every point has the Lyapunov exponent $\log 3$.
2. Adapt @ex:chao-doubling-entropy to show that $h(E) = \log 3$.
:::

::: exercise exr:chao-rotation-entropy {level=1}
1. Show that $f(x) = x/2$ on $[0, 1]$ has $d_n = d$, and deduce that $h(f) = 0$.
2. Show that a map $f$ of a compact metric space with $d(f(x), f(y)) \le d(x, y)$ for all $x, y$ has $h(f) = 0$.
:::

::: exercise exr:chao-identity {level=1}
Which of the three conditions of @def:chao-devaney hold for each map?

1. The identity of $[0, 1]$.
2. The rotation $R_{1/3}$ of the circle.
3. The map $x \mapsto 2x$ of $\mathbb{R}$.
:::

::: exercise exr:chao-exponent-periodic {level=1}
1. Find the Lyapunov exponent of each fixed point of the tent map and of $L(x) = 4x(1 - x)$.
2. Let $\mu = 3.2$. Find the exponent of the fixed point $p_\mu$, and say whether it attracts.
3. Show that a superstable cycle, one that contains the turning point $\frac12$ of $f_\mu$, has the exponent $-\infty$ in the sense of @eq:chao-mean-log.
:::

::: exercise exr:chao-doubling-devaney {level=2}
Let $D$ be the doubling map on the circle.

1. Show that $D^n$ maps each arc $[j 2^{-n}, (j + 1) 2^{-n}]$ onto the circle.
2. Deduce that $D$ is topologically transitive, and with @prop:orb-doubling-periodic that $D$ is chaotic in the sense of Devaney.
3. Find a $\delta$ that works in the definition of sensitive dependence for $D$.
:::

::: exercise exr:chao-tent-laps {level=2}
1. Show that $\ell(T^n) = 2^n$ for the tent map.
2. Let $f$ be unimodal with the turning point $c$ and $f(c) \le c$. Show that $\ell(f^n) = 2$ for all $n$, and deduce $h(f) = 0$. For which $\mu$ does this apply to $f_\mu$?
3. Run @alg:chao-laps by hand for $f_4$ for three steps.
:::

::: exercise exr:chao-two-cycle-exponent {level=2}
For $3 < \mu < 1 + \sqrt6$ the logistic map has an attracting $2$-cycle with the multiplier $5 - (\mu - 1)^2$ (@prop:logi-two-cycle).

1. Show that its Lyapunov exponent is $\frac12 \log |4 + 2\mu - \mu^2|$.
2. Find the parameters at which it is $0$ and the parameter at which it is $-\infty$.
3. Compare with @fig:chao-lyapunov-logistic.
:::

::: exercise exr:chao-middle-half {level=2}
Remove the open middle half of $[0, 1]$, keep $[0, \frac14]$ and $[\frac34, 1]$, and repeat on each piece. Let $C_{1/4}$ be the intersection of all stages.

1. Show that $C_{1/4}$ is the attractor of $f_1(x) = x/4$ and $f_2(x) = x/4 + \frac34$.
2. Adapt @prop:chao-box-cantor to show that $\dim_B C_{1/4} = \frac12$.
:::

::: exercise exr:chao-kaplan-yorke {level=2}
1. Compute $D_{KY}$ for the exponents of the cat map, of the Hénon map and of the Lorenz system given in @sec:chao-lyapunov.
2. Show that $j \le D_{KY} < j + 1$ in @eq:chao-kaplan-yorke.
3. A map of the plane has exponents $\lambda_1 > 0 > \lambda_2$ with $\lambda_1 + \lambda_2 < 0$. Show that $1 < D_{KY} < 2$. What does $\lambda_1 + \lambda_2 < 0$ say about areas?
:::

::: exercise exr:chao-henon-basics {level=2}
Let $H$ be the Hénon map @eq:chao-henon with $b \ne 0$.

1. Show that $H$ is a bijection of the plane with the inverse $(x, y) \mapsto (y/b, \, x - 1 + a y^2/b^2)$.
2. Show that $\det DH = -b$ everywhere, and deduce $\lambda_1 + \lambda_2 = \log |b|$ for every orbit with exponents.
3. Find the fixed points of $H$ for $a = 1.4$ and $b = 0.3$.
:::

::: exercise exr:chao-lyapunov-compute {level=2 compute=true}
Use the functions `Lyapunov`, `LyapunovFlow` and `KaplanYorke` of the package `chaos` (@alg:chao-lyapunov).

1. Compute the exponents of the Hénon map for $n = 10^3, 10^4, 10^5, 10^6$ steps. How fast do they settle, and how close is $\lambda_1 + \lambda_2$ to $\log 0.3$?
2. Compute the exponents of the Lorenz system with the steps $h = 0.01$ and $0.005$ and the times $1000$ and $4000$. Which digits are stable?
3. Compute $D_{KY}$ for both, and compare the value for the Hénon map with the box count of @fig:chao-box-counting.
:::

::: exercise exr:chao-lean {level=2 lean=true}
In Lean, define the map $x \mapsto 2x$ of $\mathbb{R}$ by `def dbl (x : ℝ) : ℝ := 2 * x`. Prove that the $n$-th iterate has the derivative $2^n$ at the fixed point $0$, that is, `HasDerivAt dbl^[n] (2 ^ n) 0`, with `HasDerivAt.iterate`. Then prove that `dbl^[n] = fun x => 2 ^ n * x`, and deduce the same derivative at every point. So the Lyapunov exponent is $\log 2$ everywhere.
:::

::: exercise exr:chao-banks-finite {level=3}
1. Let $X$ be a finite set with the discrete metric, and let $f$ permute it in one cycle. Show that $f$ is transitive with dense periodic points but has no sensitive dependence. Which step of the proof of @thm:chao-banks fails?
2. Show that $x \mapsto 2x$ on $(0, \infty)$ has sensitive dependence, and that it is conjugate to a map of $\mathbb{R}$ without it.
3. Show that a conjugacy between maps of compact metric spaces keeps sensitive dependence.
:::

::: exercise exr:chao-entropy-power {level=3}
1. Let $(a_n)$ be real numbers with $a_{m+n} \le a_m + a_n$. Show that $a_n/n \to \inf_n a_n/n$, which may be $-\infty$.
2. Let $f$ be a continuous map of a compact metric space and $k \ge 1$. Show that $h(f^k) = k \, h(f)$.
3. Deduce that the logistic map $f_\mu$ has $h(f_\mu^2) = 2 h(f_\mu)$, and find $h(L^3)$.
:::

::: exercise exr:chao-doubling-shadowing {level=3}
Let $D$ be the doubling map on the circle.

1. Let $(y_k)_{0 \le k \le N}$ be a $\delta$-pseudo-orbit with $\delta < \frac18$. Write $\tilde y_{k+1} = 2 \tilde y_k + e_k$ with $|e_k| \le \delta$, and show that $u_k = \sum_{j \ge 0} 2^{-(j+1)} e_{k+j}$ gives a true orbit $\tilde y_k + u_k$ that $\delta$-shadows it.
2. Explain why the shadowing orbit need not be unique for a finite pseudo-orbit, and why it is unique for a pseudo-orbit indexed by $k \ge 0$ when $\delta$ is small.
3. A program computes $D$ in binary floating point. What does it compute, and what true orbit shadows it?
:::

::: exercise exr:chao-entropy-factor {level=3}
1. Show that the tent map satisfies $T \circ T = T \circ D$, so that $T$, as a map of the circle onto $[0, 1]$, is a semiconjugacy from $D$ to $T$.
2. Show that $h(T) \le \log 2$ with @thm:chao-entropy-conjugacy.
3. Show that the binary digits give a semiconjugacy from the full shift on two symbols onto $D$. Is it a conjugacy?
:::

::: exercise exr:chao-akm {level=4 source=adler1965}
Adler, Konheim and McAndrew defined the entropy by open covers. For a finite open cover $\mathcal{U}$ of a compact space $X$, let $N(\mathcal{U})$ be the least number of its sets that cover $X$, and let $\mathcal{U}_n$ be the cover by the sets $U_0 \cap f^{-1}(U_1) \cap \cdots \cap f^{-(n-1)}(U_{n-1})$ with $U_i \in \mathcal{U}$.

1. Show that $\lim \frac1n \log N(\mathcal{U}_n)$ exists, with @exr:chao-entropy-power.
2. Let $h_{AKM}(f)$ be the supremum of these limits over all finite open covers. Show that it agrees with @def:chao-entropy on a compact metric space, using covers by balls and a Lebesgue number.
3. Deduce @thm:chao-entropy-conjugacy for conjugacies again, without metrics.
:::

::: exercise exr:chao-lorenz-paper {level=4 source=lorenz1963}
Read Lorenz's paper of 1963.

1. Lorenz plotted successive maxima of $z$, as in @fig:chao-lorenz-map. Show that a continuous map of an interval with $|g'| > 1$ wherever it is differentiable, and finitely many corners, has no attracting cycle. What does this suggest about the Lorenz system?
2. Lorenz computed with the step $0.01$ by a method of order two. Repeat @fig:chao-opening with the Euler method and the step $0.01$. How long do the two methods agree from the same start?
3. Explain with @thm:chao-shadowing why his pictures could be trustworthy even so, and why the theorem does not apply to the Lorenz system directly.
:::
