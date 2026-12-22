---
title: A line without zeros
---

For $\sigma > 1$ the series $\sum \Lambda(n) n^{-s}$ is $-\frac{\zeta'(s)}{\zeta(s)}$, by @eq:ands-mu-lambda. The question of this section is how far this function continues to the left. The function $\zeta'$ makes no trouble, but each zero of $\zeta$ is a pole of the quotient.

## The continuation

By @thm:gz-zeta-continuation the function $h(s) = \zeta(s) - \frac{1}{s - 1}$ is holomorphic for $\sigma > 0$. We need its value at 1. The formula @eq:gz-zeta-minus-pole at $s = 1$ gives
$$ h(1) = \sum_{n = 1}^\infty \int_n^{n + 1} \Big( \frac1n - \frac1x \Big)\, dx = \lim_{N \to \infty} \Big( \sum_{n = 1}^N \frac1n - \log(N + 1) \Big) = \gamma , $$ {#eq:anpt-zeta-gamma}
by @cor:euler-constant. For example $\zeta(1.01) = 100.5779\ldots$, and $100 + \gamma = 100.5772\ldots$

::: lemma lem:anpt-log-derivative (The logarithmic derivative on the line)
There is an open set $U$ that contains all $s$ with $\sigma \ge 1$, such that $\frac{\zeta'(s)}{\zeta(s)} + \frac{1}{s - 1}$ is holomorphic on $U$. Its value at $s = 1$ is $\gamma$. So $-\frac{\zeta'(s)}{\zeta(s)} - \zeta(s)$ is holomorphic on $U$ too, and its value at $s = 1$ is $-2\gamma$.
:::

::: proof
Let $g(s) = (s - 1)\, \zeta(s) = 1 + (s - 1)\, h(s)$. This is holomorphic for $\sigma > 0$. We have $g(1) = 1$. For $\sigma > 1$ the Euler product gives $\zeta(s) \ne 0$ (@prop:ands-first-series), and for $\sigma = 1$, $t \ne 0$ we have $\zeta(1 + it) \ne 0$ by @thm:gz-no-zeros-line. So $g$ has no zero with $\sigma \ge 1$. Let $U$ be the set of all $s$ with $\sigma > 0$ and $g(s) \ne 0$. It is open, because $g$ is continuous.

On $U$ the function $\frac{g'(s)}{g(s)}$ is holomorphic, and for $s \ne 1$ it is $\frac{1}{s - 1} + \frac{\zeta'(s)}{\zeta(s)}$. At $s = 1$ it is $g'(1) = h(1) = \gamma$. The last claim follows, since $-\frac{\zeta'(s)}{\zeta(s)} - \zeta(s) = -\frac{g'(s)}{g(s)} - h(s)$.
:::

The proof gives no width for the part of $U$ to the left of the line. As $\lvert t \rvert$ grows, zeros of $\zeta(s)$ could come nearer and nearer to the line. @fig:anpt-line shows what we know. The first zeros lie at $\frac12 \pm 14.13i$, $\frac12 \pm 21.02i$ and $\frac12 \pm 25.01i$, far from the line, but the lemma does not say so for all zeros. Chapter 6 gives a width that depends on $t$, and this turns into an error term for $\psi(x)$.

::: figure fig:anpt-line {fig=t3-anpt-line width=0.66}
The function $\frac{\zeta'(s)}{\zeta(s)}$ has its poles at the crosses. For $\sigma > 1$ (dark) the series gives it. The lemma continues it across the line $\sigma = 1$ (thick) to an open set (light), whose left border (dashed) is only a sketch. The cross on the line is the pole at $s = 1$, and the other crosses are zeros of $\zeta(s)$.
:::

## A zero would make a swing

The lemma uses that $\zeta(1 + it) \ne 0$. Is this an accident of the proof? No: the prime number theorem itself forbids a zero on the line.

::: proposition prop:anpt-converse (The converse)
Suppose that $\psi(x) \sim x$. Then $\zeta(1 + it) \ne 0$ for every real $t \ne 0$.
:::

::: proof
We do not use @thm:gz-no-zeros-line here. By @prop:ands-integral-formula, $-\frac{\zeta'(s)}{\zeta(s)} = s \int_1^\infty \psi(x)\, x^{-s - 1}\, dx$ for $\sigma > 1$. Also $s \int_1^\infty x \cdot x^{-s - 1}\, dx = \frac{s}{s - 1}$. Subtract:
$$ \Phi(s) = -\frac{\zeta'(s)}{\zeta(s)} - \frac{s}{s - 1} = s \int_1^\infty \frac{\psi(x) - x}{x^{s + 1}}\, dx . $$ {#eq:anpt-phi}
Let $\varepsilon > 0$, and choose $X \ge 1$ with $\lvert \psi(x) - x \rvert \le \varepsilon x$ for $x \ge X$. For $\sigma > 1$ the part of the integral up to $X$ is at most $C_X = \int_1^X \lvert \psi(x) - x \rvert\, x^{-2}\, dx$ in absolute value. The rest is at most $\varepsilon \int_X^\infty x^{-\sigma}\, dx \le \frac{\varepsilon}{\sigma - 1}$. So
$$ (\sigma - 1)\, \lvert \Phi(\sigma + it) \rvert \le \lvert \sigma + it \rvert\, \big( (\sigma - 1)\, C_X + \varepsilon \big) . $$
Keep $t$ fixed and let $\sigma \to 1$. The upper limit of the left side is at most $\varepsilon \lvert 1 + it \rvert$ for every $\varepsilon > 0$, so $(\sigma - 1)\, \Phi(\sigma + it) \to 0$.

Now let $t \ne 0$, and let $m \ge 0$ be the multiplicity of $1 + it$ as a zero of $\zeta$. We take $m = 0$ if it is not a zero. Near $1 + it$ the function $\frac{\zeta'(s)}{\zeta(s)}$ is $\frac{m}{s - 1 - it}$ plus a holomorphic function, and $\frac{s}{s - 1}$ is bounded. So $(\sigma - 1)\, \Phi(\sigma + it) \to -m$. The two limits are equal, and $m = 0$.
:::

So the prime number theorem and the line without zeros are equivalent, once we prove the other direction in the next section.

What would the primes look like if $1 + i\tau$ were a zero? The number $1 - i\tau$ would be a zero too, because $\zeta(\bar s) = \overline{\zeta(s)}$. For simple zeros the function $-\frac{\zeta'(s)}{\zeta(s)}$ would have the poles $\frac{1}{s - 1}$, $\frac{-1}{s - 1 - i\tau}$ and $\frac{-1}{s - 1 + i\tau}$. The formula $s \int_1^\infty \frac{x^{1 + i\tau}}{1 + i\tau}\, x^{-s - 1}\, dx = \frac{s}{(1 + i\tau)(s - 1 - i\tau)}$ shows which function of $x$ has such a pole with the residue 1. So we would expect
$$ \frac{\psi(x)}{x} \approx 1 - \frac{x^{i\tau}}{1 + i\tau} - \frac{x^{-i\tau}}{1 - i\tau} = 1 - 2 \operatorname{Re} \frac{x^{i\tau}}{1 + i\tau} . $$ {#eq:anpt-swing}
The right side has the period $\frac{2\pi}{\tau}$ in the variable $\log x$, and it never settles.

::: figure fig:anpt-swing {fig=t3-anpt-swing width=0.95}
The function of @eq:anpt-swing for $\tau = 5$ (thick) and the true $\frac{\psi(x)}{x}$ (thin), for $1 \le x \le 10^4$. The wave has the amplitude $\frac{2}{\sqrt{26}} = 0.392$ for all $x$. The horizontal axis is logarithmic.
:::

::: remark rem:anpt-why-no-zero
There is a quick way to feel why the zeros are not there. The derivative of $x - \frac{x^{1 + i\tau}}{1 + i\tau} - \frac{x^{1 - i\tau}}{1 - i\tau}$ is $1 - 2\cos(\tau \log x)$. This would be the density of the weights $\Lambda(n)$ near $x$. It is $-1$ at the points with $\tau \log x = 2\pi k$, but the weights are $\ge 0$. This is not a proof, because a sum is not a density. The proof of @thm:gz-no-zeros-line makes it exact with the inequality $3 + 4 \cos \alpha + \cos 2\alpha \ge 0$.
:::

::: check chk:anpt-line
1. What is the residue of $-\frac{\zeta'(s)}{\zeta(s)}$ at $s = 1$, and what is it at a zero of the multiplicity $m$?
2. Where in the proof of @prop:anpt-converse do we use that $t \ne 0$? What does the argument give for $t = 0$?
3. Suppose that only $\lvert \psi(x) - x \rvert \le \frac{x}{10}$ holds for large $x$. What does the proof say about a zero at $1 + it$ with $\lvert t \rvert < 9$?
:::
