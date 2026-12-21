---
title: Convergence at a point
---

This section gives three facts about the sequence $S_N f(\theta)$ at one point $\theta$. The first says that only the values of $f$ near $\theta$ matter. The second and the third give conditions on $f$ near $\theta$ under which the sequence converges.

All three rest on the Riemann-Lebesgue lemma of Chapter 1: $\hat g(n) \to 0$ as $|n| \to \infty$ for every integrable $g$ on the circle. Taking the real and imaginary parts of $\hat g(\pm n)$, it gives $\int_{-\pi}^{\pi} g(t) \sin Nt \, dt \to 0$ and $\int_{-\pi}^{\pi} g(t) \cos Nt \, dt \to 0$ as $N \to \infty$.

## Localization

The closed form of $D_N$ has a factor $\frac{1}{\sin(t/2)}$, which is bounded away from $t = 0$. The addition formula for the sine splits the rest:
$$ D_N(t) = \frac{\sin Nt \cos \frac{t}{2} + \cos Nt \sin \frac{t}{2}}{\sin \frac{t}{2}} = \sin Nt \cot \frac{t}{2} + \cos Nt , \qquad 0 < |t| \le \pi . $$ {#eq:fejr-dirichlet-split}

::: proposition prop:fejr-localization (Localization)
1. Let $g$ be integrable on $[-\pi, \pi]$ and $0 < \delta \le \pi$. Then $\int_{\delta \le |t| \le \pi} g(t) D_N(t) \, dt \to 0$ as $N \to \infty$.
2. Let $f$ and $g$ be integrable on the circle and equal on an open interval that contains $\theta$. Then $S_N f(\theta) - S_N g(\theta) \to 0$ as $N \to \infty$.
:::

::: proof
Part 1. Let $G(t) = g(t) \cot \frac{t}{2}$ for $\delta \le |t| \le \pi$ and $G(t) = 0$ for $|t| < \delta$, and let $g_\delta$ be $g$ times the indicator of $\delta \le |t| \le \pi$. On that set $|\cot \frac{t}{2}| \le 1/\sin \frac{\delta}{2}$, so $G$ is integrable. By @eq:fejr-dirichlet-split,
$$ \int_{\delta \le |t| \le \pi} g(t) D_N(t) \, dt = \int_{-\pi}^{\pi} G(t) \sin Nt \, dt + \int_{-\pi}^{\pi} g_\delta(t) \cos Nt \, dt , $$
and both integrals tend to $0$ by the Riemann-Lebesgue lemma.

Part 2. Choose $\delta \in (0, \pi]$ with $f = g$ on $(\theta - \delta, \theta + \delta)$, and let $h = f - g$. By @prop:fejr-dirichlet-formula,
$$ S_N f(\theta) - S_N g(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} h(\theta - t) D_N(t) \, dt = \frac{1}{2\pi} \int_{\delta \le |t| \le \pi} h(\theta - t) D_N(t) \, dt , $$
since $h(\theta - t) = 0$ for $|t| < \delta$. Part 1, applied to $t \mapsto h(\theta - t)$, shows that this tends to $0$.
:::

Part 2 is the **Riemann localization principle**, from Riemann's memoir on trigonometric series [@riemann1867]. It is surprising, because each coefficient $\hat f(n)$ depends on all the values of $f$. Whether the series converges at $\theta$, and to what, depends only on $f$ near $\theta$. @fig:fejr-localization shows it for the square wave $w$ and the function $g$ that is $1$ on $(\frac{\pi}{4}, \frac{3\pi}{4})$ and $0$ elsewhere.

::: figure fig:fejr-localization {fig=n8-fejr-localization width=0.95}
(a) The square wave $w$ and the function $g$ equal to $1$ on $(\frac{\pi}{4}, \frac{3\pi}{4})$, with $S_{20} w$ and $S_{20} g$. Near $\frac{\pi}{2}$ the two functions agree. (b) The difference $S_N w - S_N g$ for $N = 20$ and $N = 80$. Near $\frac{\pi}{2}$ it tends to $0$; elsewhere it tends to $w - g$.
:::

## Dini's test

Since $D_N$ is even, the substitution $t \mapsto -t$ on $[-\pi, 0]$ folds the integral of @prop:fejr-dirichlet-formula onto $[0, \pi]$. With $\frac{1}{2\pi} \int_0^\pi D_N = \frac12$ this gives, for every number $c$,
$$ S_N f(\theta) - c = \frac{1}{2\pi} \int_0^\pi \varphi(t) D_N(t) \, dt , \qquad \varphi(t) = f(\theta + t) + f(\theta - t) - 2c . $$ {#eq:fejr-symmetric}

::: theorem thm:fejr-dini (Dini's test)
Let $f$ be integrable on the circle, let $\theta$ be a point and $c$ a number, and let $\varphi$ be as in @eq:fejr-symmetric. If
$$ \int_0^\pi \frac{|\varphi(t)|}{t} \, dt < \infty , $$
then $S_N f(\theta) \to c$ as $N \to \infty$.
:::

::: proof
On $(0, \pi]$, $\sin \frac{t}{2} \ge \frac{t}{\pi}$, so $|\cot \frac{t}{2}| \le \frac{\pi}{t}$. Let $G(t) = \varphi(t) \cot \frac{t}{2}$ for $0 < t \le \pi$ and $G = 0$ on $[-\pi, 0]$. By the hypothesis $\int |G| \le \pi \int_0^\pi |\varphi(t)|/t \, dt < \infty$, so $G$ is integrable. Let $\varphi_+$ be $\varphi$ on $(0, \pi]$ and $0$ on $[-\pi, 0]$; it is integrable, since $f$ is. By @eq:fejr-symmetric and @eq:fejr-dirichlet-split,
$$ S_N f(\theta) - c = \frac{1}{2\pi} \int_{-\pi}^{\pi} G(t) \sin Nt \, dt + \frac{1}{2\pi} \int_{-\pi}^{\pi} \varphi_+(t) \cos Nt \, dt , $$
and both integrals tend to $0$ by the Riemann-Lebesgue lemma.
:::

This is **Dini's test** [@dini1880]. The hypothesis asks that $f(\theta + t) + f(\theta - t)$ tend to $2c$ fast enough as $t \to 0$. For $c = f(\theta)$ it holds when $f$ is Lipschitz at $\theta$, that is $|f(\theta + t) - f(\theta)| \le K |t|$ for $|t| \le \eta$, with some $K$ and $\eta > 0$. Then $|\varphi(t)|/t \le 2K$ on $(0, \eta]$, and on $[\eta, \pi]$ the quotient is at most $|\varphi(t)|/\eta$, which is integrable. In particular the Fourier series converges to $f(\theta)$ at each point where $f$ is differentiable.

::: example ex:fejr-pointwise-waves (The square wave and the sawtooth)
At a point $\theta \in (0, \pi)$ the square wave $w$ is constant near $\theta$, so $\varphi = 0$ near $t = 0$ for $c = 1$, and Dini's test gives $S_N w(\theta) \to 1$. For $\theta \in (-\pi, 0)$ the limit is $-1$. At $\theta = 0$, $w(t) + w(-t) = 0$ for $0 < t < \pi$, so $\varphi = 0$ for $c = 0$. At $\theta = \pi$, $w(\pi + t) = -1$ and $w(\pi - t) = 1$ for $0 < t < \pi$, so again $c = 0$ works.

The sawtooth $v(\theta) = \theta$ on $(-\pi, \pi)$ is Lipschitz with $K = 1$ at each $\theta \in (-\pi, \pi)$, so $S_N v(\theta) \to \theta$. At $\theta = \pi$, $v(\pi + t) + v(\pi - t) = (t - \pi) + (\pi - t) = 0$ for $0 < t < \pi$. So both series converge at every point to the mean of the two one-sided limits, as Section 2.1 claimed. At $\theta = \frac{\pi}{2}$, @eq:fejr-sawtooth-sum gives Leibniz's series $2 (1 - \frac13 + \frac15 - \dots) = \frac{\pi}{2}$.
:::

## The test of Dirichlet and Jordan

A function of bounded variation can be far from Lipschitz, and Dini's test may fail for it. The second test asks for bounded variation near $\theta$ instead. Its proof needs a bound on the integrals of $D_N$ over intervals.

::: lemma lem:fejr-dirichlet-integrals (Integrals of the Dirichlet kernel are bounded)
The number $M = \sup \big\{ \big| \int_a^b D_N(t) \, dt \big| : N \ge 0, \ 0 \le a \le b \le \pi \big\}$ is finite.
:::

::: proof
First, $\big| \int_\alpha^\beta \frac{\sin u}{u} \, du \big| \le 3$ for $0 \le \alpha \le \beta$. The part of $[\alpha, \beta]$ in $[0, 1]$ contributes at most $1$, since $|\sin u| \le u$. On the part $[A, B]$ with $A \ge 1$, an integration by parts gives
$$ \int_A^B \frac{\sin u}{u} \, du = \frac{\cos A}{A} - \frac{\cos B}{B} - \int_A^B \frac{\cos u}{u^2} \, du , $$
whose absolute value is at most $\frac1A + \frac1B + (\frac1A - \frac1B) = \frac2A \le 2$.

Next, let $h(t) = \frac{1}{\sin(t/2)} - \frac{2}{t}$ on $(0, \pi]$. It is continuous, and $h(t) = \frac{t/2 - \sin(t/2)}{(t/2) \sin(t/2)} \to 0$ as $t \to 0$, because the numerator is at most $(t/2)^3/6$. So $|h| \le H$ on $(0, \pi]$ for some number $H$. Now $D_N(t) = \frac{2 \sin((N + \frac12) t)}{t} + h(t) \sin \big( (N + \frac12) t \big)$, and the change $u = (N + \frac12) t$ gives
$$ \Big| \int_a^b D_N(t) \, dt \Big| \le 2 \Big| \int_{(N + \frac12) a}^{(N + \frac12) b} \frac{\sin u}{u} \, du \Big| + \pi H \le 6 + \pi H . $$
:::

::: theorem thm:fejr-jordan (The test of Dirichlet and Jordan)
Let $f$ be real valued and integrable on the circle, and let $f$ have bounded variation on $[\theta - \eta, \theta + \eta]$ for some $\eta \in (0, \pi]$. Then the one-sided limits $f(\theta+)$ and $f(\theta-)$ exist, and
$$ S_N f(\theta) \to \tfrac12 \big( f(\theta+) + f(\theta-) \big) \qquad (N \to \infty) . $$
:::

::: proof
By @thm:bv-jordan, $f$ is a constant plus the difference of two increasing functions on $[\theta - \eta, \theta + \eta]$. Monotone functions have one-sided limits, so $f(\theta\pm)$ exist. Let $c = \frac12 (f(\theta+) + f(\theta-))$ and let $\varphi$ be as in @eq:fejr-symmetric.

Step 1: a splitting of $\varphi$. On $(0, \eta]$, $\varphi$ is the sum of $t \mapsto f(\theta + t)$ and $t \mapsto f(\theta - t)$, minus a constant, so it has bounded variation there, and $\varphi(t) \to 0$ as $t \to 0+$. Set $\varphi(0) = 0$; a change at one point keeps the variation finite and does not change the integral @eq:fejr-symmetric. By @thm:bv-jordan on $[0, \eta]$, $\varphi = p - n$ with $p$ and $n$ increasing and $p(0) = n(0) = 0$. The limits $p(0+)$ and $n(0+)$ exist and are equal, since $\varphi(0+) = 0$; call them $d$. Let $\psi_1 = p - d$ and $\psi_2 = n - d$ on $(0, \eta]$, and $\psi_1(0) = \psi_2(0) = 0$. Then $\psi_1$ and $\psi_2$ are increasing and nonnegative on $[0, \eta]$, they tend to $0$ as $t \to 0+$, and $\varphi = \psi_1 - \psi_2$.

Step 2: the integral near $0$. Let $\psi$ be increasing on $[0, \delta]$ with $0 \le \psi \le \varepsilon$. For $0 \le s < \varepsilon$ the set $E_s = \{ t \in [0, \delta] : \psi(t) > s \}$ is empty or an interval with the right end $\delta$, since $\psi$ is increasing. Write $\psi(t) = \int_0^\varepsilon \mathbf{1}_{E_s}(t) \, ds$. The integrand $\mathbf{1}_{E_s}(t) D_N(t)$ is measurable on $[0, \delta] \times [0, \varepsilon]$ and bounded by $2N + 1$, so Fubini's theorem gives
$$ \Big| \int_0^\delta \psi(t) D_N(t) \, dt \Big| = \Big| \int_0^\varepsilon \Big( \int_{E_s} D_N(t) \, dt \Big) ds \Big| \le \varepsilon M , $$
with $M$ from @lem:fejr-dirichlet-integrals.

Step 3: the limit. Let $\varepsilon > 0$. By Step 1 there is $\delta \in (0, \eta]$ with $\psi_1(\delta) \le \varepsilon$ and $\psi_2(\delta) \le \varepsilon$. Step 2, applied to $\psi_1$ and to $\psi_2$ on $[0, \delta]$, gives $\big| \frac{1}{2\pi} \int_0^\delta \varphi D_N \big| \le \frac{\varepsilon M}{\pi}$. Extend $\varphi$ to $[-\pi, 0)$ by $0$. Part 1 of @prop:fejr-localization gives $\int_\delta^\pi \varphi D_N \to 0$. So by @eq:fejr-symmetric, $\limsup_N |S_N f(\theta) - c| \le \frac{\varepsilon M}{\pi}$ for every $\varepsilon > 0$.
:::

This is the **Dirichlet-Jordan test**. Dirichlet proved it in 1829 for functions with finitely many maxima, minima and jumps [@dirichlet1829], and Jordan extended it to bounded variation in 1881, when he introduced the notion [@jordan1881]. For a complex valued $f$, apply the theorem to its real and imaginary parts. A function on the circle with bounded variation on $[-\pi, \pi]$ has bounded variation near every point, so its Fourier series converges everywhere to the mean of the two one-sided limits. The square wave and the sawtooth are of this kind.

::: remark rem:fejr-dini-jordan (Neither test contains the other)
Let $f(t) = 1/\log(2\pi/|t|)$ for $0 < |t| \le \pi$ and $f(0) = 0$. It is continuous, even, and increasing on $[0, \pi]$, so it has bounded variation, and the Dirichlet-Jordan test gives $S_N f(0) \to 0$. Dini's test fails at $0$ for every $c$: for $c = 0$, $\int_0 \frac{dt}{t \log(2\pi/t)}$ diverges like $\log \log \frac{2\pi}{t}$, and for $c \ne 0$ the quotient $|\varphi(t)|/t$ is near $2|c|/t$. In the other direction, $g(t) = t \sin \frac1t$ satisfies $|g(t)| \le |t|$, so Dini's test holds at $0$, but $g$ has unbounded variation on every interval $[0, \eta]$.
:::

::: check chk:fejr-pointwise
1. Let $f = 0$ on $(-1, 1)$, extended in any integrable way to the circle. What is $\lim_N S_N f(0)$?
2. In the proof of @thm:fejr-dini, where is the hypothesis used, and where only the integrability of $f$?
3. The function $f = 1$ on $[0, \pi)$ and $f = 0$ on $[-\pi, 0)$ has bounded variation. To what does its Fourier series converge at $0$, at $\frac{\pi}{2}$ and at $\pi$?
:::
