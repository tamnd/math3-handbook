---
title: A quadratic form with no bound
---

In this section $\ell^2$ is the Hilbert space of the real sequences $x = (x_1, x_2, \dots)$ with $\lVert x \rVert^2 = \sum x_n^2 < \infty$, and $e_n$ is the $n$-th unit vector. Let
$$ f(x) = \sum_{n=1}^\infty n x_n^2 \in [0, +\infty] , $$ {#eq:lcvf-opening}
with the value $+\infty$ when the series diverges. Its domain $\operatorname{dom} f$ is the set where the series converges.

## The function

**Convexity.** Each partial sum $f_N(x) = \sum_{n \le N} n x_n^2$ is convex, and so is $f = \sup_N f_N$. The domain is a subspace: $f(tx) = t^2 f(x)$, and $f(x + z) \le 2 f(x) + 2 f(z)$.

**A dense domain with no interior point.** The domain holds the finite sequences, so it is dense. Now let $x \in \operatorname{dom} f$ and $\varepsilon > 0$, and let $w = (1, \frac12, \frac13, \dots)$. Then $w \in \ell^2$, but $f(w) = \sum 1/n = \infty$. If $x + \varepsilon w$ were in $\operatorname{dom} f$, then $w = \varepsilon^{-1}((x + \varepsilon w) - x)$ would be in the subspace $\operatorname{dom} f$ too. So $x + \varepsilon w \notin \operatorname{dom} f$, although its distance to $x$ is $\varepsilon \lVert w \rVert$. No ball around $x$ lies in $\operatorname{dom} f$.

**Lower semicontinuity.** Each $f_N$ is continuous, so each set $\{ f \le r \} = \bigcap_N \{ f_N \le r \}$ is closed, and $f$ is lower semicontinuous (@sec:lcvf-lsc).

**No point of continuity in the domain.** Let $x \in \operatorname{dom} f$, and put $t_n = n^{-1/4}$. Then $t_n e_n \to 0$, and
$$ f(x + t_n e_n) = f(x) + 2 n t_n x_n + n t_n^2 \ge f(x) + \sqrt{n} - 2 n^{3/4} \lvert x_n \rvert . $$
The terms $n x_n^2$ of a convergent series tend to $0$, so $\lvert x_n \rvert \le n^{-1/2}$ for all large $n$. Then $2 n^{3/4} \lvert x_n \rvert \le 2 n^{1/4}$, and $f(x + t_n e_n) \ge f(x) + \sqrt{n} - 2 n^{1/4} \to \infty$. So $f$ is not continuous at $x$. At a point outside $\operatorname{dom} f$, lower semicontinuity gives $f(z) \to +\infty$, so the failures are exactly at the points where $f$ is finite.

## The partner

**The conjugate.** For $y \in \ell^2$ let
$$ f^*(y) = \sup_{x \in \ell^2} \big( \langle x, y \rangle - f(x) \big) . $$
Only the points of $\operatorname{dom} f$ count. For them, completing the square term by term gives
$$ \langle x, y \rangle - f(x) = \sum_{n=1}^\infty \Big( \frac{y_n^2}{4n} - n \Big( x_n - \frac{y_n}{2n} \Big)^2 \Big) \le \sum_{n=1}^\infty \frac{y_n^2}{4n} . $$ {#eq:lcvf-opening-square}
The finite sequence $x^N$ with $x^N_n = y_n/(2n)$ for $n \le N$ and $0$ after gives the value $\sum_{n \le N} y_n^2/(4n)$. So
$$ f^*(y) = \sum_{n=1}^\infty \frac{y_n^2}{4n} \le \frac14 \lVert y \rVert^2 . $$ {#eq:lcvf-opening-conjugate}
It is finite and continuous: $f^*(y) = \langle T y, y \rangle$ for the bounded operator $T y = (y_n/(4n))$.

::: example ex:lcvf-opening-numbers (The conjugate at the harmonic sequence)
Take $y = (1, \frac12, \frac13, \dots)$. Then @eq:lcvf-opening-conjugate gives $f^*(y) = \sum 1/(4n^3)$, which is $\frac14 \zeta(3) \approx 0.300514$. The points $x^N$ give the lower bounds $0.25$, $0.28125$ and $0.290509$ for $N = 1, 2, 3$, and $0.299383$ for $N = 10$. The supremum is attained at $x_n = 1/(2n^2)$.
:::

::: example ex:lcvf-truncated (The conjugate of a truncated sum)
The partial sum $f_N$ is finite and continuous on $\ell^2$, and $f_N \le f$. Its conjugate is
$$ f_N^*(y) = \begin{cases} \sum_{n \le N} y_n^2/(4n) & \text{if } y_n = 0 \text{ for all } n > N , \\ +\infty & \text{otherwise} . \end{cases} $$
Indeed, if $y_m \ne 0$ with $m > N$, the points $t y_m e_m$ give $t y_m^2 \to \infty$. Otherwise @eq:lcvf-opening-square runs over $n \le N$. So the better function $f_N$ has the worse conjugate: at the harmonic $y$ every $f_N^*(y)$ is $+\infty$.
:::

**The conjugate of the conjugate.** The function $f^*$ is a bounded quadratic form, and the computation of @eq:lcvf-opening-square with the roles exchanged gives
$$ f^{**}(x) = \sup_{y \in \ell^2} \big( \langle x, y \rangle - f^*(y) \big) = \sum_{n=1}^\infty n x_n^2 = f(x) . $$
The truncations of $y_n = 2n x_n$ give the value, also when it is $+\infty$. So the good partner remembers the bad function completely. The Fenchel-Moreau theorem (@thm:lcvf-fenchel-moreau) says that this holds for every proper lower semicontinuous convex function.

## What the partner cannot see

::: example ex:lcvf-opening-not-lsc (A function the conjugate cannot tell from f)
Let $g(x) = f(x)$ when $x$ is a finite sequence, and $g(x) = +\infty$ otherwise. Then $g$ is convex, since the finite sequences form a subspace. The points $x^N$ in the computation of $f^*$ are finite sequences, so $g^* = f^*$, and $g^{**} = f^{**} = f$. But $g \ne f$: at $x = (2^{-1}, 2^{-2}, 2^{-3}, \dots)$ we have $g(x) = +\infty$ and $f(x) = \sum n 4^{-n} = \frac49$. The function $g$ is not lower semicontinuous: the truncations of $x$ tend to $x$ and have values below $\frac49$.
:::

So the conjugate sees only the largest lower semicontinuous convex function below a function, when the function has a continuous affine minorant (@cor:lcvf-closed-hull). The function $f$ of @eq:lcvf-opening is also $2$-strongly convex, and @sec:lcvf-strong-smooth explains why $f^*$ then has a gradient with the Lipschitz constant $\frac12$.

::: check chk:lcvf-opening
Let $a_n > 0$ and $h(x) = \sum a_n x_n^2$ on $\ell^2$. Find $h^*$. For $a_n = 2^{-n}$, where is $h$ finite, where is $h^*$ finite, and which of the two is continuous?
:::
