---
title: What no controller can do
---

The proofs of Section 1.5 let the gain grow as large as we like. A real motor has a largest force, and a real sensor reports late. Take $x' = x + u$ from $x(0) = 2$. Even the strongest control $u = -1$ gives $x' = x - 1 \ge 1$ at the start, and $x$ never comes back. Each of the two limits removes some starts or some laws, and we can say exactly which.

## A bound on the control

::: proposition prop:fbck-bounded (Bounded controls) {lean="none: no Lean tie is planned"}
Let $x' = a x + u$ with $a > 0$ and $U = [-1, 1]$, so that the controls are the measurable functions with $|u| \le 1$.

1. A start $x^0$ can be kept bounded on $[0, \infty)$ if and only if $|x^0| \le 1 / a$.
2. It can be brought to $0$ in a finite time if and only if $|x^0| < 1 / a$. For $0 \le x^0 < 1 / a$ the least time is $T = \frac{1}{a} \ln \frac{1}{1 - a x^0}$, and the control $u = -1$ reaches it.
3. For $|x^0| = 1 / a$, the only control that keeps $x$ bounded is $u = -a x^0$ almost everywhere, and then $x(t) = x^0$ for all $t$.
:::

::: proof
By @eq:fbck-variation with $\Phi(t, s) = e^{a (t - s)}$, $x(t) = e^{a t} w(t)$ with $w(t) = x^0 + \int_0^t e^{-a s} u(s) \, ds$. Since $|u| \le 1$,
$$ \Big| \int_0^t e^{-a s} u(s) \, ds \Big| \le \int_0^t e^{-a s} \, ds = \frac{1 - e^{-a t}}{a} . $$ {#eq:fbck-bounded-integral}
The map $x \mapsto -x$, $u \mapsto -u$ takes solutions to solutions. So we can assume $x^0 \ge 0$.

*Large starts.* Let $x^0 > 1 / a$. By @eq:fbck-bounded-integral, $w(t) \ge x^0 - 1 / a > 0$, so $x(t) \ge e^{a t} (x^0 - 1 / a)$. Thus $x$ is never $0$ and is not bounded.

*The border.* Let $x^0 = 1 / a$. Then
$$ x(t) = e^{a t} (\frac{e^{-a t}}{a} + \int_0^t e^{-a s} (1 + u(s)) \, ds) = \frac{1}{a} + e^{a t} \int_0^t e^{-a s} (1 + u(s)) \, ds . $$
The integrand is at least $0$, so $x(t) \ge 1 / a$, and $x$ never reaches $0$. If $1 + u$ is not $0$ almost everywhere, then the integral has a value $\eta > 0$ at some time $t_1$. For $t \ge t_1$ it is at least $\eta$, so $x(t) \ge 1 / a + e^{a t} \eta$, and $x$ is not bounded. If $u = -1$ almost everywhere, then $x(t) = 1 / a$ for all $t$. This proves part 3 and the border case of parts 1 and 2.

*Small starts.* Let $0 \le x^0 < 1 / a$. The control $u = -1$ gives $x(t) = 1 / a - e^{a t} (1 / a - x^0)$, which decreases and is $0$ at the time $T$. After $T$ the control $u = 0$ holds $x = 0$. So $x$ stays in $[0, x^0]$. For each control, @eq:fbck-bounded-integral gives $x(t) \ge e^{a t} (x^0 - (1 - e^{-a t}) / a)$, which is the solution for $u = -1$. That solution is positive before $T$, so no control reaches $0$ earlier.
:::

So the set $[-1 / a, 1 / a]$ of starts that we can hold shrinks as $a$ grows. A faster instability needs a stronger motor. For $a = 1$ and $x^0 = 0.6$ the least time is $T = \ln 2.5 = 0.91629$. @fig:fbck-bounded shows this solution and the two at the border and above it.

::: figure fig:fbck-bounded {fig=c24-fbck-bounded width=0.8}
The system $x' = x + u$ under the control $u = -1$ from the starts $0.6$, $1$ and $1.2$. The first solution reaches $0$ at $\ln 2.5$ and stays there under $u = 0$. The second stays at $1$, and the third grows. The band holds the starts $|x^0| \le 1$ that can be kept bounded.
:::

Without the bound, each start can be held. The law $u = -2 a x$ gives $x(t) = x^0 e^{-a t}$, and the open-loop control $u(t) = -a x^0 (1 - t / T) - x^0 / T$ gives $x(t) = x^0 (1 - t / T)$, which is $0$ at the time $T$. Both use controls of a size greater than $a |x^0|$ at the start, so they break the bound for large $x^0$.

## A delay in the loop

Let the controller see the state with the delay $\tau > 0$, and use the law $u(t) = -\kappa x(t - \tau)$. The closed loop is
$$ x'(t) = a x(t) - \kappa x(t - \tau) . $$ {#eq:fbck-delay}
The function $e^{\lambda t}$, with a complex $\lambda$, solves @eq:fbck-delay if and only if
$$ g(\lambda) = \lambda - a + \kappa e^{-\lambda \tau} = 0 . $$
We only ask whether the law leaves exponential solutions that do not decay. This section does not ask whether all solutions then decay.

::: proposition prop:fbck-delay (A delay limits the gain) {lean="none: no Lean tie is planned"}
Let $a > 0$ and $\tau > 0$. There is a real $\kappa$ for which @eq:fbck-delay has no solution $e^{\lambda t}$ with $\operatorname{Re} \lambda \ge 0$ if and only if $a \tau < 1$. If $a \tau < 1$, each $\kappa$ with $a < \kappa < 1 / \tau$ has this property.
:::

::: proof
Write $\lambda = \mu + i \omega$. The real and the imaginary parts of $g(\lambda) = 0$ are
$$ \mu - a + \kappa e^{-\mu \tau} \cos \omega \tau = 0 , \qquad \omega = \kappa e^{-\mu \tau} \sin \omega \tau . $$ {#eq:fbck-delay-parts}

*If $a \tau < 1$.* Take $a < \kappa < 1 / \tau$, and let $\mu \ge 0$. If $\omega \ne 0$, then $|\sin \omega \tau| < |\omega| \tau$, and the second equation gives $|\omega| < \kappa \tau |\omega|$, so $\kappa \tau > 1$. This is false, so $\omega = 0$. For real $\mu \ge 0$ we have $g(0) = \kappa - a > 0$ and $g'(\mu) = 1 - \kappa \tau e^{-\mu \tau} > 0$. So $g(\mu) > 0$, and there is no root with $\operatorname{Re} \lambda \ge 0$.

*If $a \tau \ge 1$ and $\kappa \tau \le e^{a \tau - 1}$.* Put $\mu_0 = a - 1 / \tau \ge 0$. Then $\tau g(\mu_0) = \kappa \tau e^{1 - a \tau} - 1 \le 0$, and $g(\mu) \to \infty$ as $\mu \to \infty$. The intermediate value theorem gives a real root $\mu \ge \mu_0 \ge 0$. This case contains all $\kappa \le 0$.

*If $a \tau \ge 1$ and $\kappa \tau > e^{a \tau - 1}$.* We look for a root with $\theta = \omega \tau \in (0, \pi)$. The second equation of @eq:fbck-delay-parts says $\kappa e^{-\mu \tau} = \omega / \sin \theta$, and then the first one says $\mu = a - \omega \cot \theta$. Both hold if and only if
$$ h(\theta) = \frac{\theta e^{a \tau - \theta \cot \theta}}{\sin \theta} = \kappa \tau , \qquad \mu = a - \frac{\theta \cot \theta}{\tau} . $$
The function $h$ is continuous on $(0, \pi)$. As $\theta \to 0$, $\theta / \sin \theta \to 1$ and $\theta \cot \theta \to 1$, so $h(\theta) \to e^{a \tau - 1}$. As $\theta \to \pi$, $\sin \theta \to 0$ from above and $\theta \cot \theta \to -\infty$, so $h(\theta) \to \infty$. So $h(\theta) = \kappa \tau$ for some $\theta$ in $(0, \pi)$. Also $\theta \cot \theta < 1$ on $(0, \pi)$, since $\tan \theta > \theta$ on $(0, \pi / 2)$ and $\cot \theta \le 0$ on $[\pi / 2, \pi)$. So $\mu > a - 1 / \tau \ge 0$.
:::

At the border $a \tau = 1$, the interval $a < \kappa < 1 / \tau$ is empty. The gain $\kappa = a$ gives $g(0) = 0$, so the constant $x = 1$ solves @eq:fbck-delay and does not decay. For $a = 1$ and $\tau = 0.5$ the proof allows $1 < \kappa < 2$. A computer finds the root with the largest real part: $-0.71557 \pm 1.28797 i$ for $\kappa = 1.5$, $-0.32582 \pm 1.94496 i$ for $\kappa = 2$, and $0.23217 \pm 2.55847 i$ for $\kappa = 3$. A root crosses the imaginary axis at $\omega = 2.331122$, where $\tan(\omega \tau) = \omega / a$ and $\kappa = (a^2 + \omega^2)^{1/2} = 2.536559$. More gain is not always better: in this example the gain $\kappa = 3$ gives roots with a positive real part, and the loop oscillates and grows.

::: check chk:fbck-limits
1. For $x' = 2 x + u$ with $|u| \le 1$, which starts can be brought to $0$? How long does $x^0 = 0.25$ take?
2. For $a = 2$ and $\tau = 1$, is there a $\kappa$ for which all exponential solutions of @eq:fbck-delay decay?
3. Show that for $\kappa = a$, the number $\lambda = 0$ is a root of $g$ for every $\tau$. Why does this not contradict the proposition when $a \tau < 1$?
:::
