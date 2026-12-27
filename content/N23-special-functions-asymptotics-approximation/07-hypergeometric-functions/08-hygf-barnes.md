---
title: Integrals of Mellin and Barnes
---

## The integral of Barnes

Euler's integral needs conditions on the parameters. There is another integral for $F$ that needs almost none. Its integrand is a product of gamma functions, and its path is a vertical line. The poles of the gamma functions give the terms of the series as residues. An integral of a quotient of products of gamma functions times $x^s$ along such a path is a **Mellin-Barnes integral**.

Let none of $a$, $b$, $c$ be in $\{0, -1, -2, \dots\}$, and let
$$ \Phi(s) = \frac{\Gamma(a + s) \, \Gamma(b + s) \, \Gamma(-s)}{\Gamma(c + s)} \, (-z)^s , \qquad z \in \mathbb{C} \setminus [0, \infty) . $$ {#eq:hygf-barnes-integrand}
The poles of $\Gamma(a + s) \Gamma(b + s)$ are in the two rows $-a - n$ and $-b - n$ with $n \ge 0$, which go to the left. The poles of $\Gamma(-s)$ are $0, 1, 2, \dots$. No number is in both sets. @fig:hygf-poles shows them for one choice of $a$ and $b$. The path $L$ goes from $-i\infty$ to $i\infty$. It leaves the first set on its left and the second set on its right.

To be exact, we choose $\delta \in (0, 1)$ so that no pole has the real part $-\delta$. Only finitely many poles $p$ of the first set have $\operatorname{Re} p > -\delta$. The path $L$ is the line $\operatorname{Re} s = -\delta$ upward, together with a small positive circle around each of these $p$. By the residue theorem any other path that separates the two sets, and that is a vertical line outside a bounded set, gives the same integral. If $\operatorname{Re} a > 0$ and $\operatorname{Re} b > 0$, then the line is enough for small $\delta$.

::: figure fig:hygf-poles {fig=n23-hygf-poles width=0.85}
The path of Barnes for $a = \frac12 + \frac{3i}{10}$ and $b = -\frac{7}{10} - \frac{3i}{10}$. The filled dots are the poles of $\Gamma(a + s) \Gamma(b + s)$, and the open dots are the poles of $\Gamma(-s)$. The pole $-b$ is to the right of 0, and the path passes on its right side. The dashed line is $\operatorname{Re} s = N + \frac12$ with $N = 3$ in the proof.
:::

::: theorem thm:hygf-barnes (Integral of Barnes) {lean="none: Mathlib has no integrals of this kind"}
Let none of $a$, $b$, $c$ be in $\{0, -1, -2, \dots\}$. The integral of $\Phi$ along $L$ converges absolutely for $z \in \mathbb{C} \setminus [0, \infty)$, and
$$ \frac{\Gamma(a) \, \Gamma(b)}{\Gamma(c)} \, F(a, b; c; z) = \frac{1}{2\pi i} \int_L \frac{\Gamma(a + s) \, \Gamma(b + s) \, \Gamma(-s)}{\Gamma(c + s)} \, (-z)^s \, ds . $$ {#eq:hygf-barnes}
:::

::: proof
For $|z| < 1$ we move the path to the right across the poles $0, 1, \dots, N$ and let $N \to \infty$. The residues are the terms of the series. For other $z$ we use holomorphic continuation.

*The size of $\Phi$.* By the reflection formula $\Gamma(-s) = -\frac{\pi}{\sin(\pi s) \, \Gamma(1 + s)}$, so
$$ \Phi(s) = -\frac{\pi}{\sin \pi s} \, Q(s) \, (-z)^s , \qquad Q(s) = \frac{\Gamma(a + s) \, \Gamma(b + s)}{\Gamma(c + s) \, \Gamma(1 + s)} . $$
By @cor:eums-ratio there are $r_0$ and $C$ with $|Q(s)| \le C |s|^\kappa$ for $|s| \ge r_0$ and $|\operatorname{Arg} s| \le \frac{3\pi}{4}$, where $\kappa = \operatorname{Re}(a + b - c) - 1$. Let $s = \sigma + it$ and $\omega = |\operatorname{Arg}(-z)| < \pi$. Then
$$ |\sin \pi s| \ge \sinh \pi |t| , \qquad |(-z)^s| = |z|^\sigma e^{-t \operatorname{Arg}(-z)} \le |z|^\sigma e^{\omega |t|} . $$
On a vertical line, for large $|t|$, this gives
$$ |\Phi(\sigma + it)| \le C_1 \, |z|^\sigma \, |t|^{\kappa} \, e^{-(\pi - \omega) |t|} , $$ {#eq:hygf-barnes-bound}
and $C_1$ can be the same for all $\sigma$ in a bounded interval. So the integral converges absolutely. For $z$ in a compact subset of $\mathbb{C} \setminus [0, \infty)$ the bound is uniform, and by @lem:gmfn-parameter the integral along the line is holomorphic in $z$. The integrals along the small circles are holomorphic too.

*The path moves to the right.* Let $0 < |z| < 1$, and let $N \ge 0$ be so large that $\operatorname{Re} p < N + \frac12$ for each of the poles $p$ with a circle. By @eq:hygf-barnes-bound the integrals along horizontal segments between $\operatorname{Re} s = -\delta$ and $\operatorname{Re} s = N + \frac12$ tend to 0 as $|t| \to \infty$. The residue theorem gives
$$ \frac{1}{2\pi i} \int_L \Phi(s) \, ds = -\sum_{n=0}^{N} \operatorname{Res}_{s=n} \Phi + \frac{1}{2\pi i} \int_{N + 1/2 - i\infty}^{N + 1/2 + i\infty} \Phi(s) \, ds , $$
because the circles around the poles $p$ take away exactly the residues at these $p$. The residue of $\Gamma$ at $-n$ is $\frac{(-1)^n}{n!}$ (@prop:gz-gamma-residues), so the residue of $\Gamma(-s)$ at $s = n$ is $-\frac{(-1)^n}{n!}$, and
$$ -\operatorname{Res}_{s=n} \Phi = \frac{\Gamma(a + n) \, \Gamma(b + n)}{\Gamma(c + n)} \cdot \frac{(-1)^n}{n!} \, (-z)^n = \frac{\Gamma(a) \, \Gamma(b)}{\Gamma(c)} \cdot \frac{(a)_n (b)_n}{(c)_n \, n!} \, z^n . $$

*The rest tends to 0.* On the line $\operatorname{Re} s = N + \frac12$ we have $|\sin \pi s| = \cosh \pi t \ge \frac12 e^{\pi |t|}$. So for large $N$ the last integral is at most
$$ C_2 \, |z|^{N + 1/2} \int_{-\infty}^{\infty} (N + 1 + |t|)^{|\kappa|} \, e^{-(\pi - \omega) |t|} \, dt \le C_3 \, |z|^{N + 1/2} (N + 1)^{|\kappa|} . $$
In the last step we used $N + 1 + |t| \le (N + 1)(1 + |t|)$. The bound tends to 0, since $|z| < 1$.

This proves @eq:hygf-barnes for $0 < |z| < 1$, $z \notin [0, 1)$. Both sides are holomorphic on the connected set $\mathbb{C} \setminus [0, \infty)$, and the identity theorem completes the proof.
:::

For $|z| > 1$ one can move the path to the left. If $a - b$ is not an integer, the poles $-a - n$ and $-b - n$ are simple, and the residues give the two series of @eq:hygf-connection-infinity in $\frac1z$. So one integral contains both expansions, and the connection between them needs no further work. If $a - b$ is an integer, some poles are double. The derivative of $(-z)^s$ in the residue is the source of the logarithm.

## Barnes's first lemma

The next theorem is an analog of Gauss's theorem for integrals.

::: theorem thm:hygf-barnes-lemma (Barnes's first lemma) {lean="none: Mathlib has no integrals of this kind"}
Let $a$, $b$, $c$, $d$ have positive real parts. Then
$$ \frac{1}{2\pi i} \int_{-i\infty}^{i\infty} \Gamma(a + s) \Gamma(b + s) \Gamma(c - s) \Gamma(d - s) \, ds = \frac{\Gamma(a + c) \, \Gamma(a + d) \, \Gamma(b + c) \, \Gamma(b + d)}{\Gamma(a + b + c + d)} . $$ {#eq:hygf-barnes-lemma}
:::

::: proof
We write one pair of gamma functions as a Beta integral. The other pair then gives a power, by the integral of Barnes. All integrals over $s$ are along the imaginary axis.

*Two gamma functions.* Let $x > 0$. We use @eq:hygf-barnes with the parameters $b + d$, $1$, $1$ and with $z = -x$. There $F(b + d, 1; 1; -x) = (1 + x)^{-b-d}$. The line $\operatorname{Re} s = -\operatorname{Re} d$ separates the poles of $\Gamma(b + d + s)$ from those of $\Gamma(-s)$. The factors $\Gamma(1 + s)$ in the numerator and in the denominator cancel, so their poles do not matter. We replace $s$ by $s - d$ and get
$$ \frac{1}{2\pi i} \int_{-i\infty}^{i\infty} \Gamma(b + s) \, \Gamma(d - s) \, x^s \, ds = \Gamma(b + d) \, x^d (1 + x)^{-b-d} . $$ {#eq:hygf-barnes-two}

*The other two.* For $\operatorname{Re} s = 0$, the substitution $t = \frac{x}{1 + x}$ in the Beta integral gives
$$ \Gamma(a + s) \, \Gamma(c - s) = \Gamma(a + c) \int_0^\infty x^{a + s - 1} (1 + x)^{-a-c} \, dx . $$
We put this into the left side of @eq:hygf-barnes-lemma. The double integral converges absolutely, because $|x^s| = 1$ and $|\Gamma(b + s) \Gamma(d - s)|$ is integrable on the axis by @cor:eums-vertical. So we can change the order (@thm:fub-fubini), and by @eq:hygf-barnes-two the left side is
$$ \Gamma(a + c) \, \Gamma(b + d) \int_0^\infty x^{a + d - 1} (1 + x)^{-a-b-c-d} \, dx = \Gamma(a + c) \, \Gamma(b + d) \, \frac{\Gamma(a + d) \, \Gamma(b + c)}{\Gamma(a + b + c + d)} . $$
:::

::: example ex:hygf-barnes-integral (An integral of a product of four gamma functions)
Let $a = b = c = d = 1$ and $s = it$. By the reflection formula $\Gamma(1 + it) \Gamma(1 - it) = \frac{\pi t}{\sinh \pi t}$. The lemma gives $\frac{1}{2\pi} \int (\frac{\pi t}{\sinh \pi t})^2 \, dt = \frac{1}{\Gamma(4)}$, that is
$$ \int_{-\infty}^{\infty} \Big( \frac{\pi t}{\sinh \pi t} \Big)^2 dt = \frac\pi3 . $$
With all four parameters equal to $\frac12$ we have $\Gamma(\frac12 + it) \Gamma(\frac12 - it) = \frac{\pi}{\cosh \pi t}$. Then the lemma says $\int \frac{dt}{\cosh^2 \pi t} = \frac2\pi$. This agrees with the antiderivative $\frac1\pi \tanh \pi t$.
:::

::: check chk:hygf-barnes
1. For $a = 2$ and $b = 3$, in which interval can $\delta$ be so that the line $\operatorname{Re} s = -\delta$ separates the poles?
2. The function $e^{-x}$ has the form $\frac{1}{2\pi i} \int \Gamma(-s) \, x^s \, ds$ for $x > 0$. Where does the path go, and what are the residues?
3. Compute $\int_{-\infty}^{\infty} |\Gamma(1 + it)|^2 \, |\Gamma(2 + it)|^2 \, dt$.
:::
