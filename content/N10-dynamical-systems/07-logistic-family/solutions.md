---
title: Solutions
---

## Check yourself

::: answer chk:logi-family
1. The fixed point $p_\mu$ attracts for $1 < \mu \le 3$, with a multiplier in $(-1, 1)$ for $\mu < 3$ and by @thm:logi-global at $\mu = 3$. With $\mu = 1 + hr$ this means $0 < h \le 2/r$.
2. For $\mu = 2.5$, $p_\mu = 0.6$ with the multiplier $2 - \mu = -0.5$. For $\mu = 4$, $p_\mu = \frac34$ with the multiplier $-2$.
3. On $I$ the map $f$ decreases, so its orbits jump from one side of $p_\mu$ to the other, and @lem:logi-monotone does not apply to it. The map $f^2$ increases on $I$, and the lemma applies.
:::

::: answer chk:logi-period-doubling
1. The cycle is $\{ \frac12, \frac{1 + \sqrt5}{4} \} = \{ 0.5, 0.809 \}$, and its multiplier is $5 - (\sqrt5)^2 = 0$.
2. The multiplier is $5 - 6 = -1$. The cycle stops attracting, and an attracting $4$-cycle is born near it.
3. Yes. Every $\mu > 3$ gives a $2$-cycle, here $\{ \frac37, \frac67 \}$, but its multiplier $-\frac54$ shows that it repels.
:::

::: answer chk:logi-sharkovskii
1. $7 \triangleright 10 \triangleright 12 \triangleright 24 \triangleright 96 \triangleright 64 \triangleright 1$, since $10 = 2 \cdot 5$, $12 = 4 \cdot 3$, $24 = 8 \cdot 3$ and $96 = 32 \cdot 3$.
2. Here $20 = 4 \cdot 5$. It forces $40 = 8 \cdot 5$, $28 = 4 \cdot 7$ and $16$. It does not force $3$ or $5$, which come before it.
3. No. $6 = 2 \cdot 3$ comes before $10 = 2 \cdot 5$, so a point of prime period $6$ forces one of prime period $10$.
:::

::: answer chk:logi-li-yorke
1. Since $3.835 > 1 + \sqrt8$, the map has a $3$-cycle and so every period. Only the $3$-cycle attracts, by @cor:logi-one-cycle.
2. No. The distance $|f^n(x) - f^n(y)|$ equals $q_2 - q_1$ for every $n$, so its lower limit is positive.
3. Not necessarily. The hypothesis asks for a point of period $3$, and a point of prime period $5$ does not force one (@exr:logi-period-five).
:::

::: answer chk:logi-schwarzian
1. For $e^x$ all derivatives are $e^x$, and $S f = 1 - \frac32 = -\frac12$. For $x^3$, $S f = 6/(3x^2) - \frac32 (6x/(3x^2))^2 = 2/x^2 - 6/x^2 = -4/x^2$.
2. Negative, by @prop:logi-schwarzian-composition applied twice.
3. The critical point $\frac12$, and with it the points of the cycle.
:::

::: answer chk:logi-feigenbaum
1. $\mu_5 \approx \mu_4 + (\mu_4 - \mu_3)/\delta = 3.564407 + 0.020317/4.669 = 3.568758$. The table gives $3.568759$.
2. $\mu_\infty \approx s_3 + (s_3 - s_2)/(\delta - 1) = 3.5546409 + 0.0560792/3.6692 = 3.569925$, which is $2 \cdot 10^{-5}$ below the true value.
3. The multiplier is $0$, by @prop:logi-superstable. No: the same proposition shows that the $4$-cycle is the only attracting cycle.
:::

::: answer chk:logi-kneading
1. $RRR\ldots$ is larger: the common part $RR$ has two letters $R$, and $L < R$. $RLLL\ldots$ is larger: the common part $RLL$ has one letter $R$, so the order of the fourth letters is reversed.
2. The proof of @thm:logi-global shows that $f_\mu$ maps $I = [\frac12, \frac{\mu}{4}]$ into itself, so $f_\mu^k(\frac12) \ge \frac12$ for all $k$. Equality for some $k \ge 1$ would put $\frac12$ on a cycle that is not a fixed point, since $f_\mu(\frac12) = \frac{\mu}{4} > \frac12$. For $\mu \le 3$ all orbits tend to fixed points, so there is no such cycle. So every letter is $R$.
3. $W_3 = RLRRRLR$ has five letters $R$, so $x = L$ and $W_4 = RLRRRLR\,L\,RLRRRLR$.
:::

## Exercises

::: solution exr:logi-fixed-multipliers
1. The multiplier $2 - \mu$ vanishes at $\mu = 2$, where $p_2 = \frac12$, and equals $-\frac12$ at $\mu = \frac52$.
2. The fixed points of $f_\mu$ are fixed points of $f_\mu^2$, so $f_\mu(x) - x = -x (\mu x - \mu + 1)$ divides $f_\mu^2(x) - x$. Expanding,
$$ f_\mu^2(x) - x = -x (\mu x - \mu + 1) \bigl( \mu^2 x^2 - \mu (\mu + 1) x + \mu + 1 \bigr) . $$
At $\mu = 3$ the quadratic factor is $9x^2 - 12x + 4 = (3x - 2)^2$, and $\mu x - \mu + 1 = 3x - 2$.
3. By the mean value theorem, $f_\mu(x) - p_\mu = f_\mu'(\xi)(x - p_\mu)$ with $\xi$ between $x$ and $p_\mu$. Near $p_\mu$, $f_\mu'(\xi)$ is close to $2 - \mu$, so it is positive for $\mu < 2$ and negative for $\mu > 2$. In the first case $f_\mu(x) - p_\mu$ has the sign of $x - p_\mu$, in the second the opposite sign. The orbit stays near $p_\mu$, since $p_\mu$ attracts.
:::

::: solution exr:logi-seven-halves
1. $f(\frac37) = \frac72 \cdot \frac37 \cdot \frac47 = \frac67$ and $f(\frac67) = \frac72 \cdot \frac67 \cdot \frac17 = \frac37$. In the formula, $(\mu + 1)(\mu - 3) = \frac92 \cdot \frac12 = \frac94$, and $q_{1,2} = (\frac92 \mp \frac32)/7 = \frac37, \frac67$.
2. $f'(x) = \frac72 (1 - 2x)$ gives $f'(\frac37) = \frac12$ and $f'(\frac67) = -\frac52$, with the product $-\frac54 = 5 - (\frac52)^2$. The fixed point $p_\mu = \frac57$ has the multiplier $2 - \frac72 = -\frac32$. Neither attracts.
3. $\mu_2 = 3.449 < 3.5 < \mu_3 = 3.544$, so the attracting cycle has period $4$. Numerically it is $0.38282$, $0.50088$, $0.82694$, $0.87500$.
:::

::: solution exr:logi-order
1. The order begins $3, 5, 7, 9, 11, 13, 15, 17$ and ends $16, 8, 4, 2, 1$.
2. Period $6 = 2 \cdot 3$ forces every number except the odd numbers $m \ge 3$. Period $9$ forces every number except $3$, $5$ and $7$. Period $16$ forces $8$, $4$, $2$ and $1$.
3. Let $n = 2^a m$ with $m \ge 3$ odd be a period. Then $n \triangleright 2^a (m + 2) \triangleright 2^a (m + 4) \triangleright \cdots$, so by @thm:logi-sharkovskii all these are periods. If all periods are powers of $2$ and $2^a$ is a period, then so are all smaller powers of $2$. So the set is $\{ 1, 2, \ldots, 2^a \}$ for the largest period $2^a$, or all the powers of $2$ if there is no largest.
:::

::: solution exr:logi-euler
1. $y_{n+1} = (1 + hr) y_n - hr \, y_n^2/K = \mu y_n \bigl( 1 - hr \, y_n/(\mu K) \bigr)$. Multiplying by $hr/(\mu K)$ gives $x_{n+1} = \mu x_n (1 - x_n)$.
2. The map $f_\mu$ sends $[0, 1]$ into itself exactly when $\mu/4 \le 1$, that is, $h \le 3/r$. For $h > 3/r$ the point $x_0 = \frac12$ gives $x_1 = \mu/4 > 1$ and $x_2 < 0$. For $x < 0$ we have $f_\mu(x) = \mu x (1 - x) < \mu x < x$, so $x_n$ decreases, and it tends to $-\infty$, since there is no fixed point below $0$. The population $y_n$ becomes negative.
3. Here $\mu = 3.2$, and the scheme tends to the $2$-cycle $q_1 = 0.51304$, $q_2 = 0.79946$ (@exr:logi-two-cycle-global). With $y = \mu K x/(hr) = 1.4545 x$ the values are $0.7462$ and $1.1628$, on both sides of the capacity $1$.
:::

::: solution exr:logi-superstable-two
1. $f_\mu(\frac12) = \frac{\mu}{4}$ and $f_\mu(\frac{\mu}{4}) = \mu^2 (4 - \mu)/16$. This equals $\frac12$ when $\mu^2 (4 - \mu) = 8$, that is, $\mu^3 - 4\mu^2 + 8 = 0$, and $(\mu - 2)(\mu^2 - 2\mu - 4) = \mu^3 - 4\mu^2 + 8$.
2. The roots are $2$ and $1 \pm \sqrt5$. Only $1 + \sqrt5 = 3.236$ lies in $(2, 4]$, and there $f_\mu(\frac12) = \frac{1 + \sqrt5}{4} \ne \frac12$, so the prime period is $2$. Also $3 < 3.236 < 3.449$.
3. At $\mu = 1 + \sqrt5$, $(\mu + 1)(\mu - 3) = (2 + \sqrt5)(\sqrt5 - 2) = 1$, so $q_{1,2} = (2 + \sqrt5 \mp 1)/(2 + 2\sqrt5)$. This gives $q_1 = \frac12$ and $q_2 = (3 + \sqrt5)/(2 + 2\sqrt5) = \frac{1 + \sqrt5}{4}$. The multiplier is $5 - (\sqrt5)^2 = 0$.
:::

::: solution exr:logi-schwarzian-examples
1. $f' = \mu (1 - 2x)$, $f'' = -2\mu$ and $f''' = 0$, so $S f = -\frac32 \bigl( 2/(1 - 2x) \bigr)^2 = -6/(1 - 2x)^2$.
2. $f' = 3(x^2 - 1)$, $f'' = 6x$, $f''' = 6$, and
$$ S f = \frac{2}{x^2 - 1} - \frac32 \cdot \frac{4x^2}{(x^2 - 1)^2} = -\frac{2(2x^2 + 1)}{(x^2 - 1)^2} < 0 . $$
3. With $\Delta = ad - bc$, $f' = \Delta/(cx + d)^2$, $f''/f' = -2c/(cx + d)$ and $f'''/f' = 6c^2/(cx + d)^2$. So $S f = 6c^2/(cx + d)^2 - \frac32 \cdot 4c^2/(cx + d)^2 = 0$.
4. Write $f'(x) = a \prod_i (x - a_i)$ with real $a_i$, at least one of them. Then $N = f''/f' = \sum_i 1/(x - a_i)$ and $N' = -\sum_i 1/(x - a_i)^2 < 0$, so $S f = N' - \frac12 N^2 < 0$.
5. $f' = 3x^2 + 1$, $f'' = 6x$, $f''' = 6$, so $S f(0) = 6 > 0$. The roots of $f'$ are $\pm i/\sqrt3$, which are not real.
:::

::: solution exr:logi-period-three-hand
1. The values give the cycle $0 \mapsto \frac12 \mapsto 1 \mapsto 0$. On $[0, \frac12]$, $f(x) = \frac12 + x > x$, and on $[\frac12, 1]$, $f(x) = 2 - 2x$, with the fixed point $\frac23$.
2. $f(\frac13) = \frac56$ and $f(\frac56) = 2 - \frac53 = \frac13$.
3. $f(I) = J$ and $f(J) = [0, 1]$, so $I \to J$, $J \to I$ and $J \to J$. Let $x \in I$ follow the loop. Then $x_1 = \frac12 + x$, $x_2 = 2 - 2x_1 = 1 - 2x$, $x_3 = 2 - 2x_2 = 4x$ and $x_4 = 2 - 8x$. Setting $x_4 = x$ gives $x = \frac29$, and the orbit $\frac29, \frac{13}{18}, \frac59, \frac89$ follows the loop. The four points differ, so the prime period is $4$.
4. Every $n \ge 1$, by @thm:logi-period-three.
:::

::: solution exr:logi-newton-superstable
1. $G$ follows from part 1 of @exr:logi-superstable-two. In @eq:logi-parameter-derivative, $x_1 = \frac{\mu}{4}$ and $x_1' = \frac14$, and $x_2' = \frac{\mu}{4}(1 - \frac{\mu}{4}) + \mu (1 - \frac{\mu}{2}) \frac14 = \frac{\mu}{2} - \frac{3\mu^2}{16}$, which is $G'(\mu)$.
2. $G(3.2) = 0.012$ and $G'(3.2) = -0.32$, so the step gives $3.2375$, with an error of $1.4 \cdot 10^{-3}$. The next two steps give $3.2360701$ and $3.2360679775$, with errors $2 \cdot 10^{-6}$ and $5 \cdot 10^{-12}$.
3. $G'$ vanishes at $\mu = \frac83$, where $G$ has its maximum $\frac{16}{27} - \frac12 > 0$. Near this point the step $G/G'$ is huge: from $2.7$ it leads to $8.17$, outside $[0, 4]$.
:::

::: solution exr:logi-doubling-operator
1. $D(\mathrm{id})(x) = \frac23 + x$ on $[0, \frac13]$, $2 - 3x$ on $[\frac13, \frac23]$ and $x - \frac23$ on $[\frac23, 1]$. The fixed point is $\frac12$. A point $x \in [0, \frac13]$ goes to $\frac23 + x$ and back to $x$, so it has prime period $2$. The prime periods are $\{ 1, 2 \} = \{ 1 \} \cup 2 \{ 1 \}$.
2. Here $S$ contains every number except $3$, and the periods of $D g$ are $1$ and the numbers $2k$ with $k \ne 3$. So $10$, $12$ and $20$ are periods, and $3$ and $6$ are not.
3. The proof shows that every periodic point other than $z$ lies in the outer thirds and has an even prime period. The outer thirds contain no fixed point, since $F$ exchanges them. So $z$ is the only fixed point, and there is no other odd period.
:::

::: solution exr:logi-kneading-word
1. The orbit is $0.87464$, $0.38360$, $0.82724$, $0.5$, so $K = RLRC$.
2. Below $s_1$ it is $RRR\ldots$ and above it is $RLRL\ldots$. The second point $f_\mu^2(\frac12)$ crosses $\frac12$ at $s_1$, and the orbit follows the $2$-cycle, whose point $q_1$ lies above $\frac12$ before $s_1$ and below it after.
3. The length $\ell_n$ satisfies $\ell_1 = 1$ and $\ell_{n+1} = 2 \ell_n + 1$, so $\ell_n = 2^n - 1$. Let $r_n$ be the number of letters $R$ in $W_n$, with $r_1 = 1$. If $r_n$ is odd, then $x = L$ and $r_{n+1} = 2 r_n$ is even. If $r_n$ is even, then $x = R$ and $r_{n+1} = 2 r_n + 1$ is odd. So $r_n$ is odd exactly for odd $n$, and $x$ is $L$ for odd $n$ and $R$ for even $n$.
:::

::: solution exr:logi-tent-periods
1. For $n = 1$ this is the definition. The map $T$ sends each interval $[k 2^{-n}, (k + 1) 2^{-n}]$ linearly, with slope $\pm 2$, onto an interval $[k' 2^{-(n-1)}, (k' + 1) 2^{-(n-1)}]$, and $T^{n-1}$ maps that onto $[0, 1]$ with slope $\pm 2^{n-1}$, by induction. On each of the $2^n$ intervals, $T^n(x) - x$ is strictly monotone and changes sign, so it vanishes once. A common endpoint $j 2^{-n}$ with $0 < j < 2^n$ is not fixed, since $T^n$ sends it to $0$ or $1$. So there are $2^n$ fixed points, and the conjugacy $h$ carries them to the fixed points of $f_4^n$.
2. $T^3$ has $8$ fixed points, the fixed points $0$ and $\frac23$ of $T$ and two $3$-cycles, $\frac27 \mapsto \frac47 \mapsto \frac67$ and $\frac29 \mapsto \frac49 \mapsto \frac89$. With $h(x) = \sin^2(\pi x/2)$ they become $\sin^2(\pi/7), \sin^2(2\pi/7), \sin^2(3\pi/7) = 0.1883, 0.6113, 0.9505$ and $\sin^2(\pi/9), \sin^2(2\pi/9), \sin^2(4\pi/9) = 0.1170, 0.4132, 0.9698$.
3. The fixed point $0$ has the multiplier $4$. A cycle of $f_4$ in $(0, 1)$ comes from a cycle of $T$ in $(0, 1)$ that avoids $\frac12$, since $\frac12 \mapsto 1 \mapsto 0$. There $h$ is differentiable with $h' \ne 0$, and the chain rule applied to $f_4^n \circ h = h \circ T^n$ shows that the multiplier is $(T^n)' = \pm 2^n$. So every cycle repels.
:::

::: solution exr:logi-feigenbaum-compute
1. `Superstable(15)` returns $s_0, \ldots, s_{11}$ and the error of `Newton` at $n = 12$. The gap $s_{12} - s_{11}$ is about $5 \cdot 10^{-8}$, and $G$ is computed along an orbit of $4096$ steps. Near the root its rounding error exceeds what a step of size $10^{-15} \mu$ can resolve, so the steps never fall below the tolerance. The ratios are $\delta_9 = 4.669201157$ and $\delta_{10} = 4.669201190$, so they give $\delta$ to about seven digits.
2. The ratios are $-2.6547$, $-2.5318$, $-2.5087$, $-2.5041$, $-2.5032$, $-2.50296$, $-2.50292$, $-2.502910$, $-2.5029084$, $-2.5029079$. The last one agrees with $-\alpha = -2.5029078750$ to seven digits.
3. The sine family gives $s_1 = 0.7777338$, $s_2 = 0.8463822$, $s_3 = 0.8614504$, $s_4 = 0.8646942$, and the ratios $4.0457$, $4.5559$, $4.6452$, $4.6641$, $4.6681$, $4.66897$, $4.66915$, $4.66919$, $4.669199$. They approach the same $\delta$, as @thm:logi-feigenbaum states, although the first ratios differ from those of the logistic family.
:::

::: solution exr:logi-lean
```lean
import Mathlib.Dynamics.PeriodicPts.Lemmas
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.NormNum

/-- The logistic map with `μ = 7/2`, on the rationals. -/
def logi (x : ℚ) : ℚ := 7 / 2 * x * (1 - x)

theorem logi_three : logi (3 / 7) = 6 / 7 := by
  norm_num [logi]

theorem logi_six : logi (6 / 7) = 3 / 7 := by
  norm_num [logi]

theorem logi_isPeriodicPt : Function.IsPeriodicPt logi 2 (3 / 7) := by
  show logi^[2] (3 / 7) = 3 / 7
  rw [Function.iterate_succ_apply', Function.iterate_one, logi_three, logi_six]

theorem logi_not_fixed : ¬ Function.IsFixedPt logi (3 / 7) := by
  intro h
  have h' : logi (3 / 7) = 3 / 7 := h
  rw [logi_three] at h'
  norm_num at h'

theorem logi_minimalPeriod : Function.minimalPeriod logi (3 / 7) = 2 :=
  Function.minimalPeriod_eq_prime logi_isPeriodicPt logi_not_fixed
```

The file was checked against Mathlib.
:::

::: solution exr:logi-two-cycle-global
1. The map $f_\mu$ decreases on $I$, with $f_\mu(\frac12) = \frac{\mu}{4}$ and $f_\mu(\frac{\mu}{4}) = \mu^2 (4 - \mu)/16$. By @exr:logi-superstable-two, this is at least $\frac12$ exactly when $(\mu - 2)(\mu^2 - 2\mu - 4) \le 0$, which holds for $2 \le \mu \le 1 + \sqrt5$. So $f_\mu(I) \subseteq I$, and $f_\mu^2$, a composition of two decreasing maps of $I$, increases on $I$.
2. $q_1 \ge \frac12$ means $1 \ge \sqrt{(\mu + 1)(\mu - 3)}$, that is, $\mu^2 - 2\mu - 4 \le 0$. Also $q_2 = f_\mu(q_1) \le \frac{\mu}{4}$, and $q_1 < p_\mu < q_2$ by @prop:logi-two-cycle. The fixed points of $f_\mu^2$ are $0$, $p_\mu$, $q_1$ and $q_2$, and $0 \notin I$.
3. The four roots of $f_\mu^2(x) - x$ are distinct, so each is simple, and the sign changes at each. At $p_\mu$ the slope of $f_\mu^2$ is $(2 - \mu)^2 > 1$, so $f_\mu^2(x) - x$ goes from negative to positive there. So it is positive on $[\frac12, q_1)$, negative on $(q_1, p_\mu)$, positive on $(p_\mu, q_2)$ and negative on $(q_2, \frac{\mu}{4}]$. Since $f_\mu^2$ increases on $I$ and fixes $q_1$, $p_\mu$ and $q_2$, it maps each of $[\frac12, q_1]$, $[q_1, p_\mu]$, $[p_\mu, q_2]$ and $[q_2, \frac{\mu}{4}]$ into itself. By @lem:logi-monotone, applied on each of them, and by the signs above, the orbits of points of $[\frac12, p_\mu)$ tend to $q_1$ and those of $(p_\mu, \frac{\mu}{4}]$ to $q_2$.
4. For $x \in (0, 1)$, $f_\mu(x) \in (0, \frac{\mu}{4}]$. If it lies below $\frac12$, the orbit increases while it stays below $\frac12$, since $f_\mu(t) > t$ on $(0, p_\mu)$, and it cannot converge below $\frac12$, as there is no fixed point there. So some $f_\mu^k(x)$ lies in $I$. By part 3 the orbit of that point under $f_\mu^2$ tends to $q_1$ or to $q_2$, unless it is $p_\mu$, and then $f_\mu^{2n+1}$ of it tends to the other point of the cycle.
:::

::: solution exr:logi-period-five
1. $1 \mapsto 3 \mapsto 4 \mapsto 2 \mapsto 5 \mapsto 1$.
2. $f(I_1) = [3, 5] = I_3 \cup I_4$, $f(I_2) = [4, 5] = I_4$, $f(I_3) = [2, 4] = I_2 \cup I_3$ and $f(I_4) = [1, 2] = I_1$. So the edges are $I_1 \to I_3$, $I_1 \to I_4$, $I_2 \to I_4$, $I_3 \to I_2$, $I_3 \to I_3$ and $I_4 \to I_1$.
3. Only $I_4$ covers $I_1$, and only $I_1$ and $I_2$ cover $I_4$. So a loop $I_1 \to A \to B \to I_1$ needs $B = I_4$ and $A \in \{ I_1, I_2 \}$, but $I_1$ covers neither. A loop through $I_2$ is $I_2 \to I_4 \to I_1 \to I_2$, and $I_1$ does not cover $I_2$. A loop through $I_4$ passes through $I_1$. So a loop of length $3$ stays in $I_3$. On $I_3$, $f(x) = 10 - 2x$, with the fixed point $\frac{10}{3}$, and $|f(x) - \frac{10}{3}| = 2 |x - \frac{10}{3}|$. So every other point of $I_3$ leaves it.
4. The integers $1, \ldots, 5$ have period $5$, so a point of prime period $3$ and its images lie inside the intervals $I_i$. Each $f(I_i)$ is a union of whole intervals, so if $x \in I_i$ and $f(x)$ lies inside $I_j$, then $I_i \to I_j$. The orbit therefore follows a loop of length $3$, which by part 3 forces it to be the fixed point $\frac{10}{3}$. So there is no point of prime period $3$, although there is one of prime period $5$.
:::

::: solution exr:logi-convex
1. Let $N = f''/f'$, so that $(\log |f'|)' = N$. Then $u' = -\frac12 u N$ and $u'' = -\frac12 (u' N + u N') = u \bigl( \frac14 N^2 - \frac12 N' \bigr)$. So $-2u''/u = N' - \frac12 N^2 = S f$ by @eq:logi-schwarzian-n.
2. A positive local minimum of $|f'|$ at $x$ is a local maximum of $u$, which needs $u''(x) \le 0$. But $S f < 0$ gives $u'' > 0$.
3. For $f_\mu$ on $x < \frac12$, $u = (\mu (1 - 2x))^{-1/2}$ and $u'' = 3\mu^2 (\mu (1 - 2x))^{-5/2}$, so $-2u''/u = -6/(1 - 2x)^2$. The case $x > \frac12$ is the same. For a Möbius map $u = |cx + d|/\sqrt{|ad - bc|}$, which is linear on each side of $-d/c$, so $S f = 0$.
:::

::: solution exr:logi-sharkovskii-full
1. Let $x_1 < \cdots < x_n$ be the cycle and $j$ the largest index with $f(x_j) > x_j$, so that $I = [x_j, x_{j+1}]$ covers itself. Sharkovskii's argument finds a second interval $K$ between points of the cycle with $I \to K \to I$. The loop gives $y \in I$ with $f(y) \in K$ and $f^2(y) = y$. If $y$ were fixed, it would lie in $I \cap K$, which is empty or a point of the cycle, and the points of the cycle have prime period $n \ge 2$. So $y$ has prime period $2$.
2. Take $m$ to be the least odd period greater than $1$. One shows by induction that the intervals covered from $I_1$ in $k$ steps grow by one at each step, which gives the loop $I_1 \to \cdots \to I_{m-1}$. One also shows that $I_{m-1}$ covers every $I_j$ with $j$ odd. Consider a loop of length $k$ that is not a repetition of a shorter loop and is not $I_1 \to I_1 \to \cdots$. As in the proof of @thm:logi-period-three, the point it gives does not lie on the cycle, and so it has prime period $k$.
3. For $b = a$ and $m' > m$, use $g = f^{2^a}$. Under $g$ the point has the prime period $m$, and the odd case gives a point of prime period $m'$ under $g$. By @lem:logi-iterate-period its prime period under $f$ is $2^c m'$ with $c \le a$. If $c < a$, then $f$ has the prime period $2^c m'$, and the case $b > a$, applied to $2^c m'$ and $2^a m'$, gives the prime period $2^a m'$.
:::

::: solution exr:logi-li-yorke-chaos
1. For a $3$-cycle $x < y < z$, either $f(x) = y$, $f(y) = z$, $f(z) = x$, and $a = x$ works with $f^3(a) = a$, or the cycle runs the other way and $a = z$ gives the reverse inequalities. A point with $f^3(a) < a$ satisfies the hypothesis and is not periodic with period $3$, and it need not be periodic at all.
2. Their lemmas say that if $f(I) \supseteq J$ for compact intervals, then $J = f(Q)$ for a compact interval $Q \subseteq I$, and that a sequence of intervals $I_n$ with $f(I_n) \supseteq I_{n+1}$ has a point $x$ with $f^n(x) \in I_n$ for all $n$. The first is part 2 of @prop:logi-covering, and the second is the version of part 3 for infinite sequences.
3. For each $r$ in an interval of parameters they choose a sequence of the two intervals $K = [b, c]$ and $L = [a, b]$ in which $L$ appears only at square times $n = k^2$, with a frequency set by $r$. The lemma gives a point that follows each sequence. Two different parameters give sequences that disagree at infinitely many square times, and they show that this keeps the upper limit positive. Between the squares both points run through $K$ together for longer and longer stretches, and they show that this brings the two orbits close, which gives the lower limit $0$.
4. If $x \in S$ tended to a cycle, there would be a point $p$ of the cycle with $f^n(x) - f^n(p) \to 0$. Then $\limsup |f^n(x) - f^n(p)| = 0$, which the theorem excludes.
:::
