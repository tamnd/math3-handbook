---
title: Bounded oscillation
---

## What replaces a bound

For $p = \infty$ the inequality fails (@prop:ecz-endpoint), but $\partial_{12} u$ cannot be worse than a logarithm. To say this in a precise way, we need a quantity that is finite for $\log r$ and does not see the constants. It is the mean oscillation $\frac{1}{|Q|} \int_Q |w - w_Q| \, dx$ over cubes.

For $w = \log |x|$ it is bounded by one number for all cubes: a change of scale adds a constant to $w$, and constants do not count. On a cube far from $0$, compared with its side, $w$ is nearly constant. Here we need two facts. The operator $T$ maps bounded functions to functions of bounded mean oscillation. And such functions are integrable even after we take an exponential.

::: proposition prop:ecz-bounded-oscillation (Bounded right sides)
There is a constant $C$ that depends only on $n$ such that for $f \in L^2(\mathbb{R}^n) \cap L^\infty(\mathbb{R}^n)$ and every cube $Q$
$$ \frac{1}{|Q|} \int_Q |Tf - (Tf)_Q| \, dx \le C \, \lVert f \rVert_\infty . $$ {#eq:ecz-bounded-oscillation}
:::

::: proof
Let $y_Q$ be the center and $s$ the side of $Q$, and let $B$ be the ball around $y_Q$ with the radius $s \sqrt n$. Let $f = f_1 + f_2$ with $f_1 = f$ on $B$ and $f_1 = 0$ outside. For the near part use the Cauchy-Schwarz inequality and the bound in $L^2$:
$$ \frac{1}{|Q|} \int_Q |T f_1| \, dx \le \Big( \frac{1}{|Q|} \int |T f_1|^2 \, dx \Big)^{1/2} \le \Big( \frac{|B|}{|Q|} \Big)^{1/2} \lVert f \rVert_\infty . $$
For the far part let $m = \int_{\mathbb{R}^n \setminus B} K(y_Q - y) f(y) \, dy$. This is finite, because $K$ and $f$ are in $L^2$ there. By @eq:ecz-off-support and @eq:ecz-kernel-difference, with $x$ and $y$ in exchanged roles, for almost every $x \in Q$
$$ |T f_2(x) - m| \le \lVert f \rVert_\infty \int_{|y - y_Q| > s\sqrt n} \frac{C s}{|y - y_Q|^{n+1}} \, dy \le C \, \lVert f \rVert_\infty . $$
So the mean of $|Tf - m|$ over $Q$ is at most $C \lVert f \rVert_\infty$. For every constant $m$ the mean of $|w - w_Q|$ is at most twice the mean of $|w - m|$.
:::

## The exponential

@fig:ecz-oscillation shows the logarithm on the unit interval. The set where it is more than $s$ above its mean has a measure that decays like $e^{-s}$. The next lemma says that this is the worst case for all functions of bounded mean oscillation. The proof uses the stopping cubes again and again, each time inside the cubes of the time before.

::: figure fig:ecz-oscillation {fig=n11-ecz-oscillation width=0.95}
The function $w = \log \frac1x$ on $Q_0 = (0, 1)$. (a) $w$ with its mean $1$ over $Q_0$, and its means over $(0, \frac12)$ and $(0, \frac14)$, which grow by $\log 2$ in each step. (b) The measure of the set where $|w - 1| > s$, on a log scale. For $s \ge 1$ it is $e^{-1-s}$.
:::

::: lemma lem:ecz-exponential (Exponential integrability)
Let $Q_0$ be a cube and $w \in L^1(Q_0)$. Let $M > 0$ and $\frac{1}{|Q|} \int_Q |w - w_Q| \, dx \le M$ for every cube $Q \subseteq Q_0$. With $c_n = 2^{-n-1} \log 2$
$$ \big| \{ x \in Q_0 : |w - w_{Q_0}| > s \} \big| \le 2 e^{-c_n s / M} \, |Q_0| \qquad \text{for all } s \ge 0 , $$ {#eq:ecz-exponential}
$$ \frac{1}{|Q_0|} \int_{Q_0} e^{c \, |w - w_{Q_0}|} \, dx \le 3 \quad \text{and} \quad \frac{1}{|Q_0|} \int_{Q_0} e^{c w} \, dx \cdot \frac{1}{|Q_0|} \int_{Q_0} e^{-c w} \, dx \le 9 , \qquad c = \frac{c_n}{2M} . $$ {#eq:ecz-exponential-mean}
:::

::: proof
Divide $w$ by $M$, so that $M = 1$.

*One step.* Let $Q$ be a cube in $Q_0$, and take the stopping cubes $Q_k$ of $w - w_Q$ in $Q$ at the height $2$. This is allowed, because the mean of $|w - w_Q|$ is at most $1$. By @lem:ecz-stopping-cubes
$$ \sum_k |Q_k| \le \frac12 |Q| , \qquad |w_{Q_k} - w_Q| \le 2^{n+1} , \qquad |w - w_Q| \le 2 \ \text{ almost everywhere outside } \textstyle\bigcup_k Q_k . $$

*All steps.* Start with $Q_0$. Do the step in each of its stopping cubes, then in each of theirs, and so on. The cubes of the step $m$ have together at most the volume $2^{-m} |Q_0|$. Let $x \in Q_0$ be in no cube of the step $m$. Up to a null set there is a first step $j \le m$ such that $x$ is in no cube of this step. Going down from $Q_0$ we pass $j - 1$ cubes, and in the last one $w$ differs from its mean by at most $2$. So
$$ |w(x) - w_{Q_0}| \le (j - 1) \, 2^{n+1} + 2 \le m \, 2^{n+1} . $$
Hence $|\{ |w - w_{Q_0}| > m \, 2^{n+1} \}| \le 2^{-m} |Q_0|$ for $m = 0, 1, 2, \dots$ For $s \ge 0$ let $m$ be the integer part of $2^{-n-1} s$. Then $2^{-m} \le 2 \cdot 2^{-s / 2^{n+1}} = 2 e^{-c_n s}$.

*The integrals.* By the layer-cake formula, with $c = \frac12 c_n$,
$$ \frac{1}{|Q_0|} \int_{Q_0} e^{c \, |w - w_{Q_0}|} \, dx = 1 + \int_0^\infty c \, e^{cs} \, \frac{|\{ |w - w_{Q_0}| > s \}|}{|Q_0|} \, ds \le 1 + \int_0^\infty 2c \, e^{-cs} \, ds = 3 . $$
The two factors in the last claim are at most $3 e^{c w_{Q_0}}$ and $3 e^{-c w_{Q_0}}$.
:::

The last claim will be used in Chapter 9. If $w$ is the logarithm of a positive function $u$, it compares the mean of a small power of $u$ with the mean of the same power of $\frac1u$. This is the bridge from positive to negative powers in the proof of Harnack's inequality.

::: example ex:ecz-log (The logarithm)
Let $w = \log \frac1x$ on $(0, 1)$. Its mean is $1$, and
$$ \int_0^1 e^{c w} \, dx = \int_0^1 x^{-c} \, dx = \frac{1}{1 - c} \qquad \text{for } c < 1 , $$
while the integral is infinite for $c \ge 1$. So an exponent $c$ that depends on the size of the oscillation is needed. The mean oscillation of $w$ on $(0, 1)$ is $2 \int_0^{1/e} (\log \frac1x - 1) \, dx = \frac2e \approx 0.736$. By scaling it has the same value on each interval $(0, a)$.
:::

Together the two results say: if $|\Delta u| \le 1$ for a function $u \in C_c^\infty(\mathbb{R}^n)$, then $e^{c \, |D^2 u - (D^2 u)_Q|}$ has a bounded mean over every cube $Q$, where $c$ and the bound depend only on $n$. This is the correct end point of the Calderón-Zygmund inequality at $p = \infty$.

::: check chk:ecz-oscillation
1. Show that the mean of $|w - w_Q|$ over $Q$ is at most twice the mean of $|w - m|$ for each constant $m$.
2. Compute the mean oscillation of the indicator function of $(0, \frac12)$ on $(0, 1)$. What is the largest mean oscillation of an indicator function?
3. Does $\sqrt{\log \frac1x}$ have bounded mean oscillation on the intervals $(0, a)$ with $a \le 1$?
4. Which value does $c$ have in @eq:ecz-exponential-mean for $n = 1$ and $M = 1$?
:::
