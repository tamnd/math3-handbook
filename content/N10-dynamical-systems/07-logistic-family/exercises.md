---
title: Exercises
---

::: exercise exr:logi-fixed-multipliers {level=1}
1. For which $\mu$ is the fixed point $p_\mu$ of $f_\mu$ superstable, and for which $\mu$ is its multiplier $-\frac12$?
2. Show that $(f_\mu^2(x) - x)/(f_\mu(x) - x) = \mu^2 x^2 - \mu (\mu + 1) x + (\mu + 1)$, and deduce that $f_3^2(x) - x = -x (3x - 2)^3$.
3. Let $1 < \mu < 3$ and let $x$ be close to $p_\mu$. Show that the orbit of $x$ approaches $p_\mu$ from one side for $\mu < 2$, and from alternate sides for $\mu > 2$.
:::

::: exercise exr:logi-seven-halves {level=1}
Let $\mu = \frac72$.

1. Check that $\{ \frac37, \frac67 \}$ is a $2$-cycle of $f_\mu$, and compare it with the formula of @prop:logi-two-cycle.
2. Show that the multiplier of the cycle is $-\frac54$, and find the multiplier of $p_\mu$. Which of the two attracts?
3. Use the table of @sec:logi-period-doubling to find the period of the attracting cycle of $f_\mu$.
:::

::: exercise exr:logi-order {level=1}
1. Write down the first eight numbers of the Sharkovskii order and the last five.
2. Which prime periods must a continuous map of an interval have if it has a point of prime period $6$? Of prime period $9$? Of prime period $16$?
3. Let $f$ be a continuous map of an interval. Show that if $f$ has a cycle whose period is not a power of $2$, then it has cycles of infinitely many periods. Show that if all its periods are powers of $2$, then they are $1, 2, \ldots, 2^a$ for some $a$, or all the powers of $2$.
:::

::: exercise exr:logi-euler {level=1}
Let $y' = r y (1 - y/K)$ with $r, K > 0$, and let $h > 0$ be a step.

1. Write down the Euler step $y_{n+1} = y_n + h r y_n (1 - y_n/K)$, and show that $x_n = hr \, y_n/(\mu K)$ with $\mu = 1 + hr$ satisfies @eq:logi-euler.
2. For which $h$ does every $y_0$ with $0 < x_0 < 1$ give $0 \le x_n \le 1$ for all $n$? What happens to some $y_0$ for larger $h$?
3. Let $r = K = 1$ and $h = 2.2$. Find the values between which the Euler scheme oscillates in the long run.
:::

::: exercise exr:logi-superstable-two {level=2}
1. Show that $f_\mu^2(\frac12) = \frac12$ if and only if $\mu^3 - 4\mu^2 + 8 = 0$, and factor this as $(\mu - 2)(\mu^2 - 2\mu - 4)$.
2. Deduce that $s_1 = 1 + \sqrt5$ is the only parameter in $(2, 4]$ at which $\frac12$ has prime period $2$, and check that $\mu_1 < s_1 < \mu_2$.
3. Check that the $2$-cycle $\{ \frac12, \frac{1 + \sqrt5}{4} \}$ agrees with @prop:logi-two-cycle, and that the multiplier $5 - (\mu - 1)^2$ vanishes at $s_1$.
:::

::: exercise exr:logi-schwarzian-examples {level=2}
1. Show that $S f_\mu(x) = -6/(1 - 2x)^2$.
2. Compute $S f$ for $f(x) = x^3 - 3x$, and show that it is negative wherever $f'(x) \ne 0$.
3. Show that a Möbius map $f(x) = (ax + b)/(cx + d)$ with $ad - bc \ne 0$ has $S f = 0$.
4. Let $f$ be a polynomial of degree at least $2$ whose derivative has only real roots. Show with @eq:logi-schwarzian-n that $S f < 0$ wherever $f' \ne 0$.
5. Show that $f(x) = x^3 + x$ has $S f(0) > 0$. Which hypothesis of part 4 fails?
:::

::: exercise exr:logi-period-three-hand {level=2}
Let $f \colon [0, 1] \to [0, 1]$ be linear on $[0, \frac12]$ and on $[\frac12, 1]$, with $f(0) = \frac12$, $f(\frac12) = 1$ and $f(1) = 0$.

1. Check that $0, \frac12, 1$ is a $3$-cycle, and find the fixed point of $f$.
2. Show that $\{ \frac13, \frac56 \}$ is a $2$-cycle.
3. Let $I = [0, \frac12]$ and $J = [\frac12, 1]$. Draw the covering graph of @prop:logi-covering, and use the loop $I \to J \to J \to J \to I$ to find a cycle of prime period $4$ by solving linear equations.
4. Which prime periods does $f$ have?
:::

::: exercise exr:logi-newton-superstable {level=2}
Let $G(\mu) = f_\mu^2(\frac12) - \frac12$.

1. Show that $G(\mu) = \mu^2 (4 - \mu)/16 - \frac12$, and that @eq:logi-parameter-derivative gives $G'(\mu) = \mu (8 - 3\mu)/16$.
2. Take one step of Newton's method from $\mu = 3.2$, and compare the result with $s_1 = 1 + \sqrt5$.
3. Where does $G'$ vanish? Explain why Newton's method from a start near that point does not find $s_1$.
:::

::: exercise exr:logi-doubling-operator {level=2}
Let $D$ be the operator of @eq:logi-doubling.

1. Write down $D(\mathrm{id})$ on the three thirds of $[0, 1]$. Find its fixed point, and show that every other point of $[0, \frac13]$ has prime period $2$.
2. Let $g$ have the prime periods of the tail of $5$, as the map of @exr:logi-period-five does after a change of scale. Which of $3$, $6$, $10$, $12$ and $20$ are prime periods of $D g$?
3. Show directly from the proof of @prop:logi-tails that $D g$ has exactly one fixed point and no other odd prime period.
:::

::: exercise exr:logi-kneading-word {level=2}
1. At $\mu = s_2 = 3.4985617$, compute $f_\mu^k(\frac12)$ for $k = 1, \ldots, 4$, and read off the kneading sequence.
2. What are the kneading sequences for $\mu$ a little below and a little above $s_1$?
3. Show that the word $W_n$ of @eq:logi-doubling-word has $2^n - 1$ letters, and that the letter $x$ is $L$ for odd $n$ and $R$ for even $n$.
:::

::: exercise exr:logi-tent-periods {level=2}
Let $T(x) = 1 - |1 - 2x|$ be the tent map, and $f_4$ the logistic map with $\mu = 4$.

1. Show that $T^n$ is linear with slope $\pm 2^n$ on each of the intervals $[j 2^{-n}, (j + 1) 2^{-n}]$ and maps each of them onto $[0, 1]$. Deduce that $T^n$, and so $f_4^n$, has exactly $2^n$ fixed points.
2. Find the two $3$-cycles of $T$, and carry them to $f_4$ with the conjugacy of @prop:orb-tent-logistic.
3. Show that every cycle of $f_4$ repels, in agreement with @cor:logi-one-cycle.
:::

::: exercise exr:logi-feigenbaum-compute {level=2 compute=true}
Use the functions `Superstable`, `Deltas` and `Newton` of the package `logistic` (@alg:logi-superstable).

1. Compute $s_n$ for $n$ up to $15$. Where does Newton's method stop meeting its tolerance, and why? How many digits of $\delta$ do the ratios give?
2. Compute $d_n = f_{s_n}^{2^{n-1}}(\frac12) - \frac12$ and the ratios $d_n/d_{n+1}$ for $n \le 11$, and compare them with $-\alpha$.
3. Change the code for the family $g_\mu(x) = \mu \sin(\pi x)$, with the critical point $\frac12$, the start $s_0 = \frac12$ and the derivative $x_{k+1}' = \sin(\pi x_k) + \mu \pi \cos(\pi x_k) \, x_k'$. Find $s_1$ near $0.78$, compute the ratios of the gaps, and compare them with $\delta$.
:::

::: exercise exr:logi-lean {level=2 lean=true}
In Lean, define the logistic map with $\mu = \frac72$ on the rationals, `def logi (x : ℚ) : ℚ := 7 / 2 * x * (1 - x)`. Prove that $\frac37$ has minimal period $2$, that is, `Function.minimalPeriod logi (3 / 7) = 2`. Compute the two values with `norm_num`, and finish with `Function.minimalPeriod_eq_prime`.
:::

::: exercise exr:logi-two-cycle-global {level=3}
Let $3 < \mu \le 1 + \sqrt5$, and let $q_1 < q_2$ be the $2$-cycle of @prop:logi-two-cycle.

1. Show that $f_\mu$ maps $I = [\frac12, \frac{\mu}{4}]$ into itself, and that $f_\mu^2$ increases on $I$.
2. Show that $\frac12 \le q_1 < p_\mu < q_2 \le \frac{\mu}{4}$, and that $f_\mu^2$ has no other fixed points in $I$.
3. Show that the orbit under $f_\mu^2$ of every point of $I$ other than $p_\mu$ tends to $q_1$ or to $q_2$.
4. Deduce that the orbit of every $x \in (0, 1)$ tends to the $2$-cycle, unless it lands on $p_\mu$.
:::

::: exercise exr:logi-period-five {level=3}
Let $f \colon [1, 5] \to [1, 5]$ be linear on each interval $[i, i + 1]$, with $f(1) = 3$, $f(2) = 5$, $f(3) = 4$, $f(4) = 2$ and $f(5) = 1$.

1. Check that $1, 3, 4, 2, 5$ is a $5$-cycle.
2. Let $I_i = [i, i + 1]$. Find the covering graph of the four intervals.
3. Show that the graph has no loop of length $3$ other than $I_3 \to I_3 \to I_3$, and that the only point whose orbit stays in $I_3$ is the fixed point $\frac{10}{3}$.
4. Deduce that $f$ has no point of prime period $3$. Why does this show that $5$ does not force $3$?
:::

::: exercise exr:logi-convex {level=3}
Let $f$ have three continuous derivatives on an interval, with $f' \ne 0$, and let $u = |f'|^{-1/2}$.

1. Show that $S f = -2 u''/u$. So $S f < 0$ exactly when $u'' > 0$.
2. Deduce @lem:logi-minimum again: if $S f < 0$, then $|f'|$ has no positive local minimum.
3. Find $u$ for the logistic map and for a Möbius map, and check part 1 against @exr:logi-schwarzian-examples.
:::

::: exercise exr:logi-sharkovskii-full {level=4 source=sharkovskii1964}
Sharkovskii's paper [@sharkovskii1964] proves @thm:logi-sharkovskii in full.

1. Find the argument that a cycle of prime period $n \ge 2$ forces a cycle of prime period $2$. Write it out with the covering relation of @prop:logi-covering, and take care that the point it gives is not fixed.
2. Complete the odd case of the outline: show that the covering graph contains the loops it claims, and that each loop gives a point with the stated prime period.
3. Carry out the induction in the general case for $b = a$ and $m' > m$.
:::

::: exercise exr:logi-li-yorke-chaos {level=4 source=li1975}
Read the paper of Li and Yorke [@li1975].

1. Find the hypothesis of their main theorem: a point $a$ with $f^3(a) \le a < f(a) < f^2(a)$, or the reverse inequalities. Show that a $3$-cycle gives such a point, and that such a point need not be periodic.
2. Find their lemma on intervals, and compare it with @prop:logi-covering.
3. Follow their construction of the scrambled set. Which sequences of intervals do they use, and why do two points of the set satisfy both conditions of @def:logi-scrambled?
4. Show that the last condition of @thm:logi-li-yorke implies that no point of the set tends to a cycle.
:::
