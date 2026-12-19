---
title: Solutions
---

## Check yourself

::: answer chk:jul-quadratic
1. Here $\alpha = 2$, $\beta = 4$, $\gamma = 1$, so $c = 2 + 2 - 4 = 0$, and $h(z) = 2z + 2$ gives $h(p(z)) = 4z^2 + 8z + 4 = h(z)^2$.
2. $R = 3$. Then $f(2.5) = 3.25 > R$, while $2 \mapsto 1 \mapsto -2 \mapsto 1$ is bounded.
3. $f(-z) = f(z)$, so the orbits of $z$ and $-z$ agree from the first step on.
:::

::: answer chk:jul-examples
1. For $z^2$: the roots of $z^3 = 1$ other than $1$, that is $e^{\pm 2\pi i/3}$. For $z^2 - 2$: the roots of $z^2 + z - 1$, that is $(-1 \pm \sqrt5)/2$.
2. $w^2 - 3w + 1 = 0$ gives $w = (3 + \sqrt5)/2$; the other root $(3 - \sqrt5)/2$ is its inverse.
3. $f^n(z) = h(w^{2^n})$ has modulus at least $|w|^{2^n} - |w|^{-2^n}$, which tends to $\infty$.
:::

::: answer chk:jul-basins
1. $f'(0) = 0$, and $\lambda = f'(0) f'(-1) = 0$. Both are superattracting.
2. The fixed points are the roots of $z^2 - z + c$, whose sum is $1$, so $2z_1 + 2z_2 = 2$.
3. Its orbit is constant, so it tends to an attracting cycle only if it lies on it, and then it would attract.
:::

::: answer chk:jul-properties
1. $f^{-1}(0) = \{0\}$ for $c = 0$. For $c = -1$, $f^{-1}(0) = \{1, -1\}$, and $1$ is not in the set.
2. $P'(0)$ is $0$ for $d \ge 2$, while the bound is $r^{d-1}$. For $d = 1$ both sides are $1$, so the bound is sharp.
3. $\beta = \frac12 + \sqrt{9/4} = 2$. If $z \in [-2, 2]$, then $z + 2 \in [0, 4]$ and $\pm\sqrt{z + 2} \in [-2, 2]$.
:::

::: answer chk:jul-mandelbrot
1. $c = -2$: $0, -2, 2, 2, \ldots$. $c = i$: $0, i, -1 + i, -i, -1 + i, \ldots$. Both are bounded.
2. For $c = 0$, $\lambda = 0$. For $c = -3/4$, $\lambda^2 - 2\lambda - 3 = 0$ gives $\lambda = -1$ (or $3$, the other fixed point).
3. No, since $\frac12 > \frac14$. The orbit $\frac12, 0.75, 1.0625, 1.6289, 3.1533$ leaves $D_2$ at step $5$.
:::

::: answer chk:jul-dichotomy
1. $c = i$ lies in $M$, so $K_i$ is connected. $c = 3i$ does not, so $K_{3i}$ is a Cantor set, and $|3i| = 3$ is in the range of the proof.
2. $V_0$ lies in the open half-plane $H$ and $V_1$ in $-H$.
3. The fixed point of $G_0$, which is the fixed point of $f$ in $V_0$.
:::

## Exercises

::: solution exr:jul-escape-3i
$R = 3$. Then $|f(0)| = |3i| = 3$, which is not more than $R$, and $f^2(0) = -9 + 3i$ has modulus $\sqrt{90} = 9.4868 > 3$. So $n = 2$ and $3i \notin M$. By @thm:jul-dichotomy, $K_{3i} = J_{3i}$ is a Cantor set, and since $3 \ge 2.7247$ the proof of @thm:jul-cantor covers it. For $c = -2.1$, $R = 2.1$, $|f(0)| = 2.1$ is not more than $R$, and $f^2(0) = 4.41 - 2.1 = 2.31 > 2.1$. So again $n = 2$, $-2.1 \notin M$ and $K_{-2.1}$ is a Cantor set. Here $2.1 < 2.368034$, so the proof of @thm:jul-cantor and its extension in @exr:jul-cantor-extend do not reach it, but @thm:jul-dichotomy does.
:::

::: solution exr:jul-orbit-i
$0 \mapsto i \mapsto -1 + i \mapsto -i \mapsto -1 + i$, since $(-1 + i)^2 = -2i$ and $(-i)^2 = -1$. The orbit is bounded, so $0 \in K_i$ and $i \in M$. The fixed points $z_\pm = \frac12 \pm \sqrt{\frac14 - i}$ have the multipliers $2z_\pm = 1 \pm \sqrt{1 - 4i}$. The Go package gives the moduli $2.885147$ and $1.386411$. Both exceed $1$, so both fixed points repel and lie in $J_i$ by @prop:jul-repelling.
:::

::: solution exr:jul-fixed-chebyshev
$z^2 - z - 2 = (z - 2)(z + 1)$. The multipliers are $f'(2) = 4$ and $f'(-1) = -2$, both of modulus greater than $1$, so both points repel and lie in $J_{-2}$ by @prop:jul-repelling. $2 = 2\cos 0$ and $-1 = 2\cos(2\pi/3)$; in angles, $t = 0$ and $t = 2\pi/3$ are fixed by $t \mapsto 2t$ up to sign.
:::

::: solution exr:jul-conjugacy
1. @prop:jul-normal-form with $\alpha = 1$, $\beta = a$, $\gamma = b$ gives $h(z) = z + a/2$ and $c = b + a/2 - a^2/4$.
2. $\mu x(1 - x) = -\mu x^2 + \mu x$, so $\alpha = -\mu$, $\beta = \mu$, $\gamma = 0$, and $c = \mu/2 - \mu^2/4$. Then $h(x) = -\mu x + \mu/2 = \mu(\frac12 - x)$.
3. $\mu$ and $2 - \mu$ give the same $c$. Then $f_\mu$ and $f_{2 - \mu}$ are both conjugate to $f_c$, so to each other, by the affine map $y = \frac12 - \mu(\frac12 - x)/(2 - \mu)$ for $\mu \ne 0, 2$.
4. $c = 1.6 - 2.56 = -0.96$, and $|c + 1| = 0.04 < 1/4$. So $f_c$ has an attracting cycle of period $2$, and by the conjugacy so has the logistic map with $\mu = 3.2$, which lies between $3$ and $1 + \sqrt6$.
:::

::: solution exr:jul-period-two
1. Both sides equal $z^4 + 2cz^2 - z + c^2 + c$.
2. $c = -1$: $z^2 + z = 0$, the cycle $0, -1$. $c = 0$: $z^2 + z + 1 = 0$, the cycle $e^{2\pi i/3}, e^{4\pi i/3}$.
3. A common root of the two factors is a root of their difference $2z + 1$, so $z = -\frac12$ and $c = z - z^2 = -3/4$. There the second factor is $(z + \frac12)^2$, and the fixed point $-\frac12$ has multiplier $2 \cdot (-\frac12) = -1$.
4. For $c = -2$ the second factor is $z^2 + z - 1$, with roots $(-1 \pm \sqrt5)/2$, about $0.618$ and $-1.618$. Both lie in $[-2, 2]$, as @thm:jul-chebyshev requires. In angles they are $2\cos(2\pi/5)$ and $2\cos(4\pi/5)$, swapped by $t \mapsto 2t$ up to sign.
:::

::: solution exr:jul-disc-boundary
The multiplier is $4z_1 z_2 = 4(c + 1) = e^{i\theta}$. The real points are $\theta = 0$, $c = -3/4$, where the multiplier is $1$ and the cycle merges with the fixed point $-\frac12$, and $\theta = \pi$, $c = -5/4$, where the multiplier is $-1$ and the cycle doubles to period $4$. These are $\mu = 3$ and $\mu = 1 + \sqrt6$ of the logistic family.
:::

::: solution exr:jul-real-steps
By the proof of @prop:jul-real-line, $x_n \ge n(c - \frac14)$, so $x_n > 2$ as soon as $n > 2/(c - \frac14)$. For $c = 0.26$ the bound is $201$ steps, while the orbit needs $30$. For $c = \frac14 + 10^{-4}$ the bound is $20001$ steps, against $312$. The bound grows like $1/\varepsilon$ and the true count like $\pi/\sqrt\varepsilon$. Most of the time is spent near $x = \frac12$, where the steps are close to $c - \frac14$.
:::

::: solution exr:jul-cardioid-third
With $\lambda = e^{2\pi i/3}$, $c = \lambda/2 - \lambda^2/4 = -\frac18 + \frac{3\sqrt3}{8} i = -0.1250 + 0.6495 i$. The rabbit lies above this point, in the part of $M$ attached to the cardioid there (@fig:jul-mandelbrot). Its fixed point $\alpha$ has lost its stability, but its multiplier still turns by $0.333176$ of a turn, close to $\frac13$. This fits the three parts of $K_c$ that meet at $\alpha$ and are permuted by $f$.
:::

::: solution exr:jul-misiurewicz
By @exr:jul-orbit-i the orbit of $0$ reaches $-1 + i$ at step $2$ and then alternates with $-i$. The multiplier of this cycle is $4(-1 + i)(-i) = 4(1 + i)$, of modulus $4\sqrt2 = 5.657$, so the cycle repels. If $f_i$ had an attracting cycle, the orbit of $0$ would tend to it by @rem:jul-one-cycle. But the orbit of $0$ stays on a repelling cycle.
:::

::: solution exr:jul-escape-sharp
1. Let $\varphi(s) = s^2 - s - |c|$, which is positive and increasing for $s > r_0$. If $|z| > r_0$, then $|f(z)| - |z| \ge |z|^2 - |c| - |z| = \varphi(|z|) > 0$. By induction the moduli increase by at least $\varphi(|z|)$ at each step, so they tend to $\infty$.
2. If $|c| \le 2$, then $r_0 \le \frac12 + \frac32 = 2$, with equality only for $|c| = 2$. If $|c| > 2$, then $r_0 < |c|$ is equivalent to $\frac14 + |c| < (|c| - \frac12)^2$, that is $|c| > 2$.
3. For $c = -|c|$ the point $r_0$ is a real fixed point, since $r_0^2 - r_0 = |c|$, so $r_0 \in K_c$.
4. For $c = i$, $r_0 = \frac12 + \sqrt{5/4} = (1 + \sqrt5)/2$, about $1.618$, well inside $R = 2$.
:::

::: solution exr:jul-chebyshev-cycles
With $z = 2\cos t$ and $t \in [0, \pi]$, $f^n(z) = z$ means $2^n t \equiv \pm t \pmod{2\pi}$, so $t = 2\pi k/(2^n - 1)$ or $t = 2\pi k/(2^n + 1)$. In $[0, \pi]$ there are $2^{n-1}$ values of the first kind and $2^{n-1} + 1$ of the second, and only $t = 0$ is of both kinds. So there are $2^n$ points, all the roots of $f^n(z) - z$, which has degree $2^n$. Differentiating $f^n(2\cos t) = 2\cos(2^n t)$ gives $(f^n)'(z) = 2^n \sin(2^n t)/\sin t = \pm 2^n$ when $\sin t \ne 0$. The point $z = -2$ is not periodic, and at $z = 2$ the derivative is $4^n$. So every cycle repels, and the angles $2\pi k/(2^n - 1)$ are dense in $[0, \pi]$.
:::

::: solution exr:jul-circle-two
Let $|c| = 2$, so $R = 2$. Then $|f^2(0)| = |c|\,|c + 1| = 2|c + 1|$, and $|c + 1| \ge |c| - 1 = 1$, with equality only when $c$ is a negative real, $c = -2$. For $c \ne -2$, $|f^2(0)| > 2$, and $c \notin M$ by @thm:jul-mandelbrot-disc. For $c = -2$ the orbit $0, -2, 2, 2, \ldots$ is bounded.
:::

::: solution exr:jul-cantor-extend
The least $r$ with $r^2 - r \ge |c|$ is $r_* = \frac12 + \sqrt{\frac14 + |c|}$. The condition $r_* < |c| - \frac14$ is $\frac14 + |c| < (|c| - \frac34)^2$, that is $|c|^2 - \frac52 |c| + \frac{5}{16} > 0$, which holds for $|c| > (5 + 2\sqrt5)/4$. Take any $r$ in $[r_*, |c| - \frac14)$. Step 1 of the proof used only $r^2 - r \ge |c|$, step 2 only $r < |c|$, and step 4 gives $\kappa = 1/(2\sqrt{|c| - r}) < 1$, so steps 5 to 7 hold. For $|c| = 2.5$, $r_* = 2.1583$, and $r = 2.2$ gives $r^2 - r = 2.64 \ge 2.5$ and $\kappa = 1/(2\sqrt{0.3}) = 0.9129$.
:::

::: solution exr:jul-area-compute
The Go package gives:

| $h$ | $n_{\max} = 100$ | $10^3$ | $10^4$ | border at $10^4$ |
|---|---|---|---|---|
| $0.01$ | $1.54580$ | $1.51120$ | $1.50660$ | $0.17820$ |
| $0.005$ | $1.54630$ | $1.51130$ | $1.50790$ | $0.11005$ |
| $0.0025$ | $1.54670$ | $1.51032$ | $1.50683$ | $0.06506$ |

A cell that passes the test with $n_{\max}$ steps may fail it with more, as in @pit:jul-slow, so the counts fall. The border term measures the cells cut by $\partial M$, which depends on $h$, not on $n_{\max}$. If it were proportional to $h$, $h = 0.0025 \cdot 0.065^{-1} \cdot 0.01 = 0.00038$ would do. The measured ratios $0.62$ and $0.59$ per halving of $h$ are larger than $\frac12$, so a smaller $h$ is needed.
:::

::: solution exr:jul-two-methods-compute
Escape time reaches every boundary cell of the grid, since it tests every cell, but it cannot tell a cell near $J_c$ from one that holds a point of it. Inverse iteration puts every point exactly on $J_c$ up to rounding, but its share of the boundary cells grows slowly with the number of points, as the program of @fig:jul-inverse checks. For both $c = -1$ and the rabbit it reaches last the narrow places where the parts of $K_c$ meet: the fixed point $\alpha$ where two or three parts touch, and its preimages. For $c = -1$ this is $\alpha = (1 - \sqrt5)/2$.
:::

::: solution exr:jul-lean
```lean
import Mathlib.Analysis.Complex.Norm
import Mathlib.Dynamics.FixedPoints.Basic

open Function

/-- The map `z ↦ z ^ 2 - 2` on `ℂ`. -/
def g (z : ℂ) : ℂ := z ^ 2 - 2

theorem fixed_two : IsFixedPt g 2 := by
  unfold IsFixedPt g
  norm_num

theorem orbit_bounded (n : ℕ) : ‖g^[n] 0‖ ≤ 2 := by
  rcases n with _ | _ | n
  · simp
  · show ‖g 0‖ ≤ 2
    norm_num [g]
  · show ‖g^[n + 2] 0‖ ≤ 2
    rw [iterate_add_apply]
    have h2 : g^[2] 0 = 2 := by
      show g (g 0) = 2
      norm_num [g]
    have h3 : g^[n] 2 = 2 := fixed_two.iterate n
    rw [h2, h3]
    norm_num
```
The orbit is $0, -2, 2, 2, \ldots$. After two steps it sits at the fixed point, and `IsFixedPt.iterate` keeps it there. The file checks with the Mathlib of the handbook.
:::

::: solution exr:jul-dense-cycles
1. $h_n(z) = 0$ means $f^n(z) = g_1(z)$, and $h_n(z) = 1$ means $f^n(z) = g_2(z)$.
2. The $h_n$ are holomorphic on $U$ and omit $0$ and $1$, so they form a normal family. Since $f^n = g_1 + (g_2 - g_1) h_n$ with $g_2 - g_1$ never $0$, a subsequence of $f^n$ converges locally uniformly, to a function or to $\infty$. So $U \subseteq F_c$, which contradicts $U \cap J_c \ne \emptyset$ and @prop:jul-fatou.
3. So $f^n(z) = g_i(z)$ for some $z \in U$ and $n \ge 1$, and then $f^{n+1}(z) = f(g_i(z)) = z$. Every open set that meets $J_c$ contains a smaller disc that meets $J_c$ and misses $c$, since $J_c$ has no isolated points (fact 1). So periodic points come arbitrarily close to each point of $J_c$. Only finitely many cycles do not repel, by @rem:jul-one-cycle for the attracting ones and a further argument of Fatou for the indifferent ones [@milnor2006], so the repelling cycles are dense too.
:::

::: solution exr:jul-full
1. Write $P(c_0 + u) = \sum_k a_k u^k$. As in the proof of @lem:jul-coefficient, the mean of $P(c_0 + re^{it})$ over $t$ is $a_0 = P(c_0)$, and the mean of $|P(c_0 + re^{it})|^2$ is $\sum_k |a_k|^2 r^{2k}$. If $|P|$ took its largest value $m$ on $\overline{W}$ at $c_0 \in W$, then for small $r$ we get $\sum_k |a_k|^2 r^{2k} \le m^2 = |a_0|^2$, so $a_k = 0$ for $k \ge 1$. Then $P$ is constant, and it takes the value $m$ on $\partial W$ as well.
2. $W$ is open, since $M$ is closed, and $\partial W \subseteq M$. On $M$, $|P_n| \le 2$ by @thm:jul-mandelbrot-disc, so $|P_n| \le 2$ on $W$ for all $n$, and $W \subseteq M$ by the same theorem. This contradicts $W \cap M = \emptyset$.
:::
