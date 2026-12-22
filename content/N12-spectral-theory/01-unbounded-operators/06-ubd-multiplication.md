---
title: Multiplication operators
---

For bounded $g$, N7 found the spectrum of the multiplication on $L^2[0, 1]$ (@prop:sptr-multiplication): for continuous $g$ it is the range of $g$. For measurable $g$ the range is the wrong set, since the values of $g$ on a null set do not change $M_g$. The right set ignores null sets. In this section $(X, \mu)$ is a $\sigma$-finite measure space and $g \colon X \to \mathbb{C}$ is measurable.

## The essential range

::: definition def:ubd-essential-range (Essential range)
The **essential range** of $g$ is the set of the $z \in \mathbb{C}$ such that
$$ \mu \{ x \in X : |g(x) - z| < \varepsilon \} > 0 \qquad \text{for every } \varepsilon > 0 . $$ {#eq:ubd-essential-range}
We write it $\operatorname{ess\,ran} g$.
:::

If $g = h$ almost everywhere, the two have the same essential range (@fig:ubd-essential-range). For $\mu$ the Lebesgue measure and $g$ continuous on an interval, it is the closure of the range, since a continuous $g$ stays near $g(x_0)$ on a whole interval about $x_0$. In general it is a closed set: if $z$ is not in it, some disc $|w - z| < \varepsilon$ has a preimage of measure $0$. Then no $w$ in the disc of radius $\varepsilon / 2$ about $z$ is in it either. For real $g$ it lies in $\mathbb{R}$, and when $|g| \le C$ almost everywhere for some $C$, the essential supremum of $|g|$ is the largest $|z|$ with $z$ in it.

::: figure fig:ubd-essential-range {fig=n12-ubd-essential-range width=0.8}
The function $g(x) = x^2$ on $[0, 1]$, changed to the value $\frac32$ at the points $x = \frac1k$, a set of measure zero (hollow dots). The range of $g$ is $[0, 1] \cup \{ \frac32 \}$. The essential range, drawn on the vertical axis, is $[0, 1]$: the value $\frac32$ is taken only on a null set.
:::

The values of $g$ lie in its essential range almost everywhere. Every $z$ outside it has a disc with a rational center and a rational radius that contains $z$ and has a preimage of measure $0$. There are countably many such discs, and their union is the complement of $\operatorname{ess\,ran} g$. So $\mu \{ x : g(x) \notin \operatorname{ess\,ran} g \} = 0$. In particular the essential range is not empty when $\mu(X) > 0$.

## The spectrum of a multiplication operator

::: theorem thm:ubd-multiplication-spectrum (Spectrum of a multiplication operator)
Let $(X, \mu)$ be $\sigma$-finite and $g$ measurable. Then
$$ \sigma(M_g) = \operatorname{ess\,ran} g , $$ {#eq:ubd-multiplication-spectrum}
and $z$ is an eigenvalue of $M_g$ if and only if $\mu \{ g = z \} > 0$. The eigenspace is then $L^2$ of the set $\{ g = z \}$.
:::

::: proof
Let $z \notin \operatorname{ess\,ran} g$. There is an $\varepsilon > 0$ with $|g - z| \ge \varepsilon$ almost everywhere, so $h = 1/(z - g)$ has $|h| \le 1/\varepsilon$ almost everywhere. For $f \in L^2$ let $u = h f$. Then $u \in L^2$ and $g u = z u - f \in L^2$, so $u \in D(M_g)$ and $(z - M_g) u = f$. If $(z - M_g) u = 0$, then $(z - g) u = 0$ almost everywhere and $u = 0$, since $|z - g| \ge \varepsilon$. So $z - M_g$ is a bijection of $D(M_g)$ onto $L^2$, with the inverse $M_h$ of norm at most $1/\varepsilon$, and $z \in \rho(M_g)$.

Let $z \in \operatorname{ess\,ran} g$. For each $n$ the set $E_n = \{ |g - z| < \frac1n \}$ has positive measure, and since $\mu$ is $\sigma$-finite it contains a set $F_n$ with $0 < \mu(F_n) < \infty$. Let $f_n = \mu(F_n)^{-1/2} \mathbf{1}_{F_n}$. Then $\lVert f_n \rVert = 1$, $|g f_n| \le (|z| + 1) f_n$, so $f_n \in D(M_g)$, and $\lVert (z - M_g) f_n \rVert \le \frac1n$. If $z$ were in $\rho(M_g)$, then
$$ 1 = \lVert R(z) (z - M_g) f_n \rVert \le \frac{\lVert R(z) \rVert}{n} $$
for all $n$, which is false. So $z \in \sigma(M_g)$.

For the eigenvalues, $(z - M_g) f = 0$ means that $f = 0$ almost everywhere outside $\{ g = z \}$. If this set has measure $0$, then $f = 0$. If it has positive measure, every $f \in L^2$ that vanishes outside it is an eigenvector or $0$, and one of them is the indicator of a subset of finite positive measure.
:::

The second half of the proof shows that each point of the spectrum is an approximate eigenvalue, as in @def:sptr-approximate. Unlike the spectrum of $A_0$, the spectrum of $M_g$ is never empty when $L^2(X, \mu) \ne 0$, and for real $g$ it is real. Chapter 4 shows that every self-adjoint operator is unitarily equivalent to a multiplication by a real function, so the theorem describes the spectrum of every self-adjoint operator.

::: example ex:ubd-position-spectrum
The position operator $M_x$ on $L^2(\mathbb{R})$ has $\sigma(M_x) = \mathbb{R}$, since each interval has positive length. Each set $\{ x = z \}$ is one point, of measure $0$, so $M_x$ has no eigenvalues. The approximate eigenvectors $f_n$ of the proof are normalized indicators of short intervals about $z$, which in physics are states of a particle localized near the point $z$.
:::

::: example ex:ubd-step-multiplication
Let $g(x) = x$ on $[0, 1]$ and $g(x) = 2$ on $(1, 2]$, and let $M_g$ act on $L^2(0, 2)$. Here $g$ is bounded, so $M_g$ is bounded. Its spectrum is $\operatorname{ess\,ran} g = [0, 1] \cup \{ 2 \}$ (@fig:ubd-multiplication). The value $2$ is taken on $(1, 2]$, of length $1$, so it is an eigenvalue, and its eigenspace $L^2(1, 2)$ has infinite dimension. The points of $[0, 1]$ are approximate eigenvalues and not eigenvalues. So $2$ is an isolated point of the spectrum, an eigenvalue of infinite multiplicity, which no compact operator can have.
:::

::: figure fig:ubd-multiplication {fig=n12-ubd-multiplication width=0.8}
The function $g$ that is $x$ on $[0, 1]$ and $2$ on $(1, 2]$. On the vertical axis is the spectrum of $M_g$: the interval $[0, 1]$ of approximate eigenvalues and the isolated eigenvalue $2$, taken on the whole interval $(1, 2]$.
:::

::: example ex:ubd-inverse-multiplication
Let $g(x) = 1/x$ on $(0, 1)$. Then $D(M_g) = \{ f : f(x)/x \in L^2(0, 1) \}$, which is dense by @prop:ubd-multiplication-dense and not all of $L^2$. The essential range is $[1, \infty)$, so $\sigma(M_g) = [1, \infty)$, an unbounded closed set. For $z \notin [1, \infty)$ the resolvent is the multiplication by $x/(z x - 1)$.
:::

::: pitfall
The spectrum of $M_g$ is not the range of $g$, even for bounded $g$. Changing $g$ on a null set changes the range and leaves $M_g$, so also $\sigma(M_g)$, as it was. Conversely the range may miss points of the spectrum: for $g(x) = x$ on $(0, 1)$ the range is the open interval, and the spectrum is $[0, 1]$.
:::

::: check chk:ubd-multiplication
1. Find the spectrum and the eigenvalues of $M_g$ on $L^2(0, 3)$ for $g(x) = \lfloor x \rfloor$.
2. Is $0$ in the spectrum of $M_x$ on $L^2(0, 1)$? Is it an eigenvalue?
3. Let $g$ be measurable with values in $\{ z : \operatorname{Re} z > 0 \}$. Must $0 \notin \sigma(M_g)$?
:::
