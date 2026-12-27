---
title: Uniform limits of continuous functions
---

The powers $x^n$ are continuous on $[0, 1]$, and their pointwise limit is not. By @ex:fs-uniform the convergence there is not uniform. This is no accident: a uniform limit cannot jump, because near the jump some $f_n$ would have to follow the jump, and $f_n$ is continuous.

::: theorem thm:uniform-limit-continuous (Uniform limits of continuous functions)
Let $f_n \to f$ uniformly on $D$, and let each $f_n$ be continuous at $a \in D$. Then $f$ is continuous at $a$. In particular, a uniform limit of continuous functions on $D$ is continuous on $D$.
:::

::: proof
Let $\varepsilon > 0$. Choose $n$ with $|f_n(x) - f(x)| < \varepsilon/3$ for all $x \in D$. Since $f_n$ is continuous at $a$ (@def:continuous-at), there is a $\delta > 0$ with $|f_n(x) - f_n(a)| < \varepsilon/3$ for all $x \in D$ with $|x - a| < \delta$. For such $x$,
$$ |f(x) - f(a)| \le |f(x) - f_n(x)| + |f_n(x) - f_n(a)| + |f_n(a) - f(a)| < \tfrac{\varepsilon}{3} + \tfrac{\varepsilon}{3} + \tfrac{\varepsilon}{3} = \varepsilon . $$
:::

::: lean thm:uniform-limit-continuous
:::

The proof uses one function $f_n$ that is close to $f$ at $x$ and at $a$ at the same time. Pointwise convergence gives an $n$ for $x$ and maybe another $n$ for $a$, and the step fails. In the language of @eq:fs-two-orders, uniform convergence lets us exchange $\lim_{x \to a}$ and $\lim_{n \to \infty}$: both orders give $f(a)$.

::: corollary cor:fs-jump-not-uniform (A test for non-uniform convergence)
If continuous functions $f_n$ on $D$ converge pointwise to a function that is not continuous on $D$, then the convergence is not uniform.
:::

::: proof
If it were uniform, the limit would be continuous by @thm:uniform-limit-continuous.
:::

::: lean cor:fs-jump-not-uniform
:::

For example, $f_n(x) = 1/(1 + nx^2)$ on $[-1, 1]$ tends to 1 at 0 and to 0 elsewhere, so the convergence is not uniform. The converse of the corollary is false. The humps $h_n$ of @ex:fs-uniform are continuous with the continuous limit 0, and the convergence is not uniform.

One extra condition gives the converse on a closed bounded interval: the sequence must be monotone at each point. As an example, define polynomials by
$$ p_0(x) = 0 , \qquad p_{n+1}(x) = p_n(x) + \tfrac12\big(x - p_n(x)^2\big) . $$ {#eq:fs-sqrt-iteration}
So $p_1(x) = x/2$ and $p_2(x) = x - x^2/8$. We claim $0 \le p_n(x) \le p_{n+1}(x) \le \sqrt x$ for $x \in [0, 1]$. Assume $0 \le p_n(x) \le \sqrt x$. Then $x - p_n(x)^2 \ge 0$, so $p_{n+1}(x) \ge p_n(x)$, and
$$ \sqrt x - p_{n+1}(x) = \big(\sqrt x - p_n(x)\big)\Big(1 - \tfrac12\big(\sqrt x + p_n(x)\big)\Big) \ge 0 , $$
since $\sqrt x + p_n(x) \le 2$. Induction from $p_0 = 0$ gives the claim. At each $x$ the sequence increases and is bounded, so it has a limit $L \ge 0$ by @thm:monotone-convergence, and @eq:fs-sqrt-iteration gives $L = L + \tfrac12(x - L^2)$, so $L = \sqrt x$. The convergence is monotone, and the limit $\sqrt x$ is continuous. @fig:fs-dini shows it, together with the humps $h_n$, which are not monotone in $n$.

::: figure fig:fs-dini {fig=n1-dini width=1}
(a) The polynomials $p_1$, $p_2$, $p_4$ and $p_8$ of @eq:fs-sqrt-iteration under $\sqrt x$ (solid grey). At each point they increase with $n$. The largest errors on $[0, 1]$ are $0.5$, $0.2590$, $0.1336$ and $0.0681$, so the convergence is uniform. (b) The humps $h_n(x) = nx/(1 + n^2x^2)$ for $n = 2$, $5$ and $20$. Each has the peak $\tfrac12$ at $1/n$. They tend to 0 at each point, but not monotonically, and not uniformly.
:::

::: proposition prop:fs-dini (Dini's theorem)
Let $f_n$ and $f$ be continuous on $[a, b]$, with $f_n(x) \le f_{n+1}(x)$ for all $n$ and all $x \in [a, b]$, and $f_n \to f$ pointwise on $[a, b]$. Then $f_n \to f$ uniformly on $[a, b]$. The same holds when $f_n(x) \ge f_{n+1}(x)$ for all $n$ and $x$.
:::

::: proof
Put $g_n = f - f_n$. Each $g_n$ is continuous, $g_n \ge g_{n+1}$, and $g_n(x) \to 0$ at each $x$. Also $g_n \ge 0$: for $m \ge n$ we have $f_n(x) \le f_m(x)$, and @prop:limit-preserves-le with $m \to \infty$ gives $f_n(x) \le f(x)$. By @thm:extreme-value each $g_n$ has a maximum $M_n = \lVert g_n \rVert$ at some point $x_n \in [a, b]$. The sequence $(M_n)$ decreases, since $g_{n+1} \le g_n$, and it is bounded below by 0. Suppose that $M_n \not\to 0$. Then there is an $\varepsilon > 0$ with $M_n \ge \varepsilon$ for all $n$. By @thm:bolzano-weierstrass a subsequence $(x_{n_k})$ converges to some $c$, and $c \in [a, b]$ by @prop:limit-preserves-le. Fix $m$. For all $k$ with $n_k \ge m$,
$$ g_m(x_{n_k}) \ge g_{n_k}(x_{n_k}) = M_{n_k} \ge \varepsilon . $$
Let $k \to \infty$. Since $g_m$ is continuous, $g_m(x_{n_k}) \to g_m(c)$ by @cor:cont-sequential, so $g_m(c) \ge \varepsilon$. This holds for every $m$, which contradicts $g_m(c) \to 0$. Hence $M_n \to 0$, and the convergence is uniform by @prop:fs-uniform-norm. For a decreasing sequence, apply this to $-f_n$.
:::

::: lean prop:fs-dini
:::

So $p_n \to \sqrt x$ uniformly on $[0, 1]$. There is a consequence for later. For $t \in [-1, 1]$ we have $t^2 \in [0, 1]$, so the polynomials $q_n(t) = p_n(t^2)$ satisfy $\lVert q_n - |t| \rVert_{[-1, 1]} = \lVert p_n - \sqrt x \rVert_{[0, 1]} \to 0$. The function $|t|$, which has a corner, is a uniform limit of polynomials. @sec:fs-approximation proves this for every continuous function.

::: pitfall pit:fs-dini-hypotheses
Each hypothesis of @prop:fs-dini is needed. The powers $x^n$ on $[0, 1]$ decrease at each point, but the limit is not continuous. On $[0, 1)$ the same powers decrease to the continuous limit 0, but the interval is not closed, and the convergence is not uniform. The humps $h_n$ on $[0, 1]$ have a continuous limit on a closed interval, but they are not monotone in $n$: $h_5(0.1) > h_2(0.1)$ and $h_5(0.5) < h_2(0.5)$.
:::

::: check chk:fs-continuity
1. Can a sequence of continuous functions on $[0, 1]$ converge uniformly to the function that is 0 on $[0, \tfrac12)$ and 1 on $[\tfrac12, 1]$?
2. Does $\dfrac{x^n}{1 + x^n}$ converge uniformly on $[0, 1]$?
3. Show with @prop:fs-dini that $f_n(x) = x/n$ tends to 0 uniformly on $[0, 1]$, and compute $\lVert f_n \rVert_{[0, 1]}$.
:::
