---
title: Exercises
---

::: exercise exr:ps-radii {level=1}
Find the radius of convergence of each series.

1. $\sum_{n=1}^\infty \frac{x^n}{n \, 3^n}$.
2. $\sum_{n=1}^\infty \frac{n!}{n^n} x^n$. Use $(1 + 1/n)^n \to e$ (@def:euler-number).
3. $\sum_{n=0}^\infty \frac{x^{3n}}{8^n}$.
4. $\sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{(2n + 1)!}$.
:::

::: exercise exr:ps-interval-ends {level=1}
Find the interval of convergence, with both end points tested.

1. $\sum_{n=1}^\infty \frac{(x + 1)^n}{\sqrt n}$.
2. $\sum_{n=1}^\infty n x^n$.
3. $\sum_{n=1}^\infty \frac{x^n}{n^2 \, 4^n}$.
:::

::: exercise exr:ps-coefficients {level=1}
Use @eq:ps-coefficient and a known series, without computing derivatives.

1. Let $f(x) = \frac{1}{1 + x^2}$. Find $f'''(0)$ and $f^{(10)}(0)$.
2. Let $g(x) = \frac{x^2}{1 - x}$. Find $g^{(5)}(0)$.
:::

::: exercise exr:ps-differentiate-geometric {level=1}
1. Differentiate $\sum x^n = \frac{1}{1 - x}$ and multiply by $x$ to show that $\sum_{n=1}^\infty n x^n = \frac{x}{(1 - x)^2}$ for $|x| < 1$. Deduce $\sum_{n=1}^\infty \frac{n}{2^n} = 2$.
2. Repeat the step to show $\sum_{n=1}^\infty n^2 x^n = \frac{x(1 + x)}{(1 - x)^3}$, and find $\sum_{n=1}^\infty \frac{n^2}{2^n}$.
:::

::: exercise exr:ps-artanh {level=2 compute=true}
1. Use @eq:ps-log-series at $x$ and at $-x$ to show that, for $|x| < 1$,
$$ L(x) - L(-x) = 2 \sum_{n=0}^\infty \frac{x^{2n+1}}{2n + 1} . $$
2. With $L(x) = \ln(1 + x)$ from Chapter 16, put $x = \frac13$ to get $\ln 2 = 2 \sum_{n=0}^\infty \frac{1}{(2n + 1) \, 3^{2n+1}}$.
3. Show that the tail from the term $n = N$ on is at most $\frac98 \cdot \frac{2}{(2N + 1) \, 3^{2N+1}}$. How many terms give $\ln 2$ with an error below $10^{-10}$? Compute the sum with a program, and compare with the 20 terms of @ex:ps-ln2.
:::

::: exercise exr:ps-ratio-not-enough {level=2}
Let $c_n = (2 + (-1)^n)^n$, so that $c_n = 3^n$ for even $n$ and $c_n = 1$ for odd $n$.

1. Show that $c_{n+1}/c_n$ has no limit, so @prop:ps-ratio-radius does not apply.
2. Find the radius of $\sum c_n x^n$ with @thm:cauchy-hadamard.
3. Decide the convergence at both end points.
:::

::: exercise exr:ps-cube-root {level=2 compute=true}
1. Check that $2 = \bigl(\frac54\bigr)^3 \bigl(1 + \frac{3}{125}\bigr)$, so that $\sqrt[3]{2} = \frac54 \bigl(1 + \frac{3}{125}\bigr)^{1/3}$.
2. Write the first five coefficients $\binom{1/3}{n}$, and show that from $n = 1$ on the terms of the series at $x = \frac{3}{125}$ alternate in sign and decrease in absolute value.
3. Find the least number of terms that gives $\sqrt[3]{2}$ with a proved error below $10^{-11}$, and compute the value with exact fractions.
:::

::: exercise exr:ps-ode {level=2}
1. Find all power series $y(x) = \sum c_n x^n$ with $R > 0$ that satisfy $y' = y$ and $y(0) = 1$. Use @cor:ps-uniqueness.
2. Do the same for $y'' = -y$ with $y(0) = 0$ and $y'(0) = 1$, and for $y(0) = 1$ and $y'(0) = 0$. Chapter 16 names the three sums $\exp$, $\sin$ and $\cos$, and Chapter 17 proves that these equations have no other solutions.
:::

::: exercise exr:ps-machin {level=2 compute=true}
Run `Pi` of `examples/N1/machin`, or your own program for @alg:machin, for $n = 10$, $100$ and $1000$ digits.

1. Report $K_5$, $K_{239}$ and $E$. Show that $K_m \approx (n + g)/(2 \log_{10} m)$.
2. Explain why $g = 10$ is still enough for $n = 10^6$.
3. With only the series for $\arctan 1$, how many terms would $n = 1000$ digits need?
:::

::: exercise exr:ps-fibonacci {level=2}
Let $F_1 = F_2 = 1$ and $F_{n+2} = F_{n+1} + F_n$, and let $\varphi = (1 + \sqrt 5)/2$.

1. Use $F_{n+1}/F_n \to \varphi$ (@exr:seq-golden-ratio) to find the radius of $\sum F_{n+1} x^n$.
2. Show that $1/\varphi = (\sqrt 5 - 1)/2$ is the zero of $1 - x - x^2$ nearest to 0, and explain why the series of @ex:ps-fibonacci cannot converge at this point.
:::

::: exercise exr:ps-binomial-end {level=3}
Let $B(x) = \sum \binom{1/2}{n} x^n = \sqrt{1 + x}$ for $|x| < 1$.

1. Show that the series converges at $x = 1$, and that its sum is $\sqrt 2$.
2. Show that at $x = -1$ all terms after the first are negative. Prove that the series converges there and that
$$ 1 - \frac12 - \frac18 - \frac{1}{16} - \frac{5}{128} - \cdots = 0 . $$
:::

::: exercise exr:ps-log2-direct {level=3}
Prove $1 - \frac12 + \frac13 - \cdots = \ln 2$ without @thm:abel, from $\ln 2 = \int_0^1 \frac{dt}{1 + t}$ (Chapters 11 and 16). Write $\frac{1}{1 + t}$ as a finite geometric sum plus a remainder, integrate, and bound the integral of the remainder by $\frac{1}{n + 1}$.
:::

::: exercise exr:ps-recenter {level=3}
Let $f(x) = \sum c_n x^n$ have the radius $R > 0$, and let $|a| < R$. Prove that $f$ is analytic at $a$: for $|x - a| < R - |a|$,
$$ f(x) = \sum_{k=0}^\infty b_k (x - a)^k \qquad\text{with}\qquad b_k = \sum_{n=k}^\infty \binom{n}{k} c_n a^{n-k} . $$
Conclude with @cor:ps-smooth that $b_k = f^{(k)}(a)/k!$.
:::

::: exercise exr:ps-harmonic-product {level=3}
Let $H_n = 1 + \frac12 + \dots + \frac1n$.

1. Show that $\sum H_n x^n$ has the radius 1. Use $1 \le H_n \le n$.
2. Use @ex:ps-product-examples and $\sum_{n \ge 1} x^n/n = -\ln(1 - x)$ (Chapter 16) to find $\sum_{n=1}^\infty \frac{H_n}{2^n}$.
3. Differentiate $\sum H_n x^n \cdot (1 - x)$ and use @cor:ps-uniqueness to check the result of part 2 in another way.
:::

::: exercise exr:ps-tauber {level=4 source=tauber1897}
Let $f(x) = \sum c_n x^n$ converge for $|x| < 1$, let $f(x) \to s$ as $x \to 1^-$, and let $n c_n \to 0$. Prove that $\sum c_n$ converges with the sum $s$. Then find a series with $f(x) \to s$ and $n c_n \not\to 0$ that converges, so that the condition is sufficient but not necessary.
:::

## Talk about it

- The series $\sum (-1)^n x^{2n}$ stops at $|x| = 1$, but its sum $1/(1 + x^2)$ is smooth on $\mathbb{R}$. With a partner, list possible reasons, and test them on $1/(4 + x^2)$, whose series has the radius 2.
- Explain to a friend, with @fig:ps-abel, why $1 - \frac12 + \frac13 - \cdots = \ln 2$ needs Abel's theorem, and why $1 - 1 + 1 - \cdots$ is not equal to $\frac12$ although the sums $1/(1 + x)$ tend to $\frac12$.
- A small project: write a program that computes $\pi$ with @alg:machin and also with the Leibniz series $1 - \frac13 + \frac15 - \cdots$. Plot the correct digits against the terms for both.
