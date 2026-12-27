---
title: Each series is an expansion
---

## The theorem

The coefficients $(-1)^n n!$ of $S$ grow fast. Can they grow like $n^{n^2}$? Is there any condition on the numbers $a_n$ under which $\sum a_n z^n$ is the asymptotic expansion of some function? There is none, even for holomorphic functions.

::: theorem thm:asxp-borel-ritt (Borel-Ritt theorem) {lean="none: Mathlib has no asymptotic expansions"}
Let $a_0, a_1, a_2, \dots$ be any complex numbers. Then there is a function $F$, holomorphic for $0 < |z| < 1$ and $|\arg z| < \pi$, with
$$ F(z) \sim \sum_{n=0}^{\infty} a_n z^n \qquad (z \to 0) , $$
uniformly for $|\arg z| < \pi$. One such function is, with the principal power,
$$ F(z) = \sum_{n=0}^{\infty} a_n z^n \big( 1 - e^{-b_n z^{-1/3}} \big) , \qquad b_n = \frac{1}{1 + |a_n|} . $$ {#eq:asxp-ritt}
:::

This is the **Borel-Ritt theorem**. The idea is to multiply each term by a factor that does two things. For fixed $n$ and $z \to 0$ the factor is so close to 1 that no power of $z$ sees the difference. For fixed $z$ and $n \to \infty$ the factor is so small that the series converges, because $b_n$ is small when $a_n$ is large. @fig:asxp-ritt shows three factors.

::: figure fig:asxp-ritt {fig=n23-asxp-ritt width=0.75}
The factors $1 - e^{-b x^{-1/3}}$ for $0 < x < 1$ with $b = \frac12$, $\frac17$ and $\frac1{121}$ (from top to bottom). For $a_n = (-1)^n n!$ these are the numbers $b_n$ for $n = 1$, 3 and 5. Each factor tends to 1 as $x \to 0$, and the smaller $b$ is, the nearer to 0 this happens.
:::

::: proof
Let $z$ be in the domain, and let $u = z^{-1/3}$. Then $|\operatorname{Arg} u| < \frac\pi3$, so $\operatorname{Re} u \ge \frac12 |u| = \frac12 |z|^{-1/3} > 0$. We use two bounds for $w \in \mathbb{C}$ with $\operatorname{Re} w \ge 0$:
$$ |1 - e^{-w}| \le |w| , \qquad |1 - e^{-w}| \le 2 . $$ {#eq:asxp-ritt-factor}
The first one follows from $1 - e^{-w} = w \int_0^1 e^{-sw} \, ds$.

*The function $F$ is holomorphic.* By the first bound the term number $n$ is at most $|a_n| |z|^n \, b_n |z|^{-1/3} \le |z|^{n - 1/3}$. On a compact subset of the domain $0 < r_1 \le |z| \le r_2 < 1$, so the series converges uniformly there. By @thm:cif-weierstrass the sum is holomorphic.

*The expansion.* Fix $N \ge 0$ and let $|z| \le \frac12$. Then
$$ F(z) - \sum_{n=0}^{N-1} a_n z^n = - \sum_{n=0}^{N-1} a_n z^n e^{-b_n u} + a_N z^N \big( 1 - e^{-b_N u} \big) + \sum_{n=N+1}^{\infty} a_n z^n \big( 1 - e^{-b_n u} \big) . $$
We bound the three parts. In the first sum let $b$ be the least of $b_0, \dots, b_{N-1}$. The sum is at most $e^{-b |u| / 2} \sum_{n<N} |a_n|$. With $|z| = |u|^{-3}$ the quotient by $|z|^N$ is at most a constant times $|u|^{3N} e^{-b |u|/2}$, and this is a bounded function of $|u| > 0$. So the first part is $O(z^N)$. The second part is at most $2 |a_N| |z|^N$. The third part is at most
$$ \sum_{n=N+1}^{\infty} |z|^{n - 1/3} = \frac{|z|^{N + 2/3}}{1 - |z|} \le 2 |z|^{N} . $$
No constant depends on $\arg z$, so the expansion holds uniformly for $|\arg z| < \pi$.
:::

The power $\frac13$ has a reason. We need $\operatorname{Re} z^{-\kappa} \ge c |z|^{-\kappa}$ with some $c > 0$ in the whole sector, so $\kappa \pi$ must be less than $\frac\pi2$. Each $\kappa < \frac12$ is good. For a sector $|\arg z| < \theta$ of any opening, also on the surface of the logarithm, the same proof works with $0 < \kappa \le 1$ and $\kappa < \frac{\pi}{2\theta}$. By @prop:asxp-convergent, no such function is holomorphic in a full neighborhood of 0 without 0, unless $\sum a_n z^n$ converges there.

## What the theorem does not give

The function $F$ is one of many. We can add $e^{-z^{-1/3}}$ to it, or any multiple, and the expansion stays the same. If the series comes from a function that we know, $F$ is in general another function.

::: example ex:asxp-ritt (Two functions with one expansion)
Let $a_n = (-1)^n n!$, so $b_n = \frac{1}{1 + n!}$. The function $F$ of @eq:asxp-ritt and the integral $S$ have the same expansion as $x \to 0+$.

| $x$ | $F(x)$ | $S(x)$ |
| --- | --- | --- |
| $10^{-1}$ | $0.602348659$ | $0.915633339$ |
| $10^{-2}$ | $0.892940972$ | $0.990194229$ |
| $10^{-3}$ | $0.992270715$ | $0.999001994$ |
| $10^{-4}$ | $0.999879047$ | $0.999900020$ |
| $10^{-6}$ | $0.999999000$ | $0.999999000$ |

At $x = 10^{-6}$ the two functions differ by only $1.9 \cdot 10^{-22}$. At $x = 0.1$ they have little in common. The exponential $e^{-b_n x^{-1/3}}$ is beyond all orders, but for these $x$ it is not small.
:::

::: pitfall pit:asxp-constants (An expansion says nothing at one point)
The constants in $O(z^N)$ are a part of the information. If you know only the coefficients, you know nothing about the value of the function at $x = 0.1$. Every useful expansion needs a bound for its error, as in @eq:asxp-euler-remainder, or a second way to test the result.
:::

So the coefficients do not determine the function. Is there a condition on the size of the errors that does? For $S$ the error after $N$ terms is at most $N! \, |x|^N$ on the half-line. If a bound of the form $C A^N N! \, |z|^N$ holds in a sector that is larger than a half-plane, then the function is unique. This is a theorem of Watson. @exr:asxp-watson-unique proves it.

For real functions the theorem has a classical form: each sequence of numbers is the sequence of the derivatives at 0 of a smooth function on $\mathbb{R}$. This is the theorem of Borel, and @exr:asxp-borel derives it from @thm:asxp-borel-ritt.

::: check chk:asxp-borel-ritt
1. Let all $a_n = 0$. What is $F$ in @eq:asxp-ritt? Name a function $G \ne 0$ with the same expansion, uniformly for $|\arg z| < \pi$.
2. Let $a_n = 1$ for all $n$, so $\sum a_n z^n = \frac{1}{1 - z}$ for $|z| < 1$. Compute $F$. By which factor does it differ from $\frac{1}{1 - z}$?
3. Why does the proof fail with $z^{-1/2}$ in place of $z^{-1/3}$?
:::
