---
title: Exercises
---

::: exercise exr:irrt-cubic {level=1}
Let $f = x^3 - 2x + 7$.

1. List the candidates for a rational root, and show that none of them is a root. Conclude that $f$ is irreducible over $\mathbb{Q}$.
2. Show again that $f$ is irreducible, by reduction modulo 5.
3. Show that $f$ has a root modulo 2 and modulo 3, so these primes do not help.
:::

::: exercise exr:irrt-eisenstein-check {level=1}
Show that $3x^5 + 15x + 10$ is an Eisenstein polynomial at 5. Explain why it is not one at 2 or at 3. Is it irreducible in $\mathbb{Z}[x]$?
:::

::: exercise exr:irrt-f2-quartic {level=1}
Over $\mathbb{F}_2$:

1. show that $x^4 + x + 1$ is irreducible;
2. factor $x^4 + x^2 + 1$;
3. factor $x^4 + x^3 + x + 1$.
:::

::: exercise exr:irrt-x4-plus-1-q {level=2}
Prove that $x^4 + 1$ is irreducible over $\mathbb{Q}$ without Eisenstein's criterion. Show that it has no rational root. Then suppose $x^4 + 1 = (x^2 + ax + b)(x^2 + cx + d)$ with integers $a, b, c, d$, compare coefficients, and reach a contradiction. Why may you assume integer coefficients?
:::

::: exercise exr:irrt-artin-schreier-root {level=2}
Let $p$ be a prime and $a \in \mathbb{F}_p$ with $a \neq 0$. Show that $x^p - x - a$ has no root in $\mathbb{F}_p$. Conclude that $x^2 + x + 1$ is irreducible over $\mathbb{F}_2$ and $x^3 - x - 1$ over $\mathbb{F}_3$.
:::

::: exercise exr:irrt-cubics-f3 {level=2}
List the monic irreducible cubics over $\mathbb{F}_3$, by a search for roots. Check that there are $N_3(3) = 8$ of them. By @prop:irrt-frobenius-product their product is $(x^{27} - x)/(x^3 - x)$. Check that the degrees agree.
:::

::: exercise exr:irrt-quintic {level=2 compute=true}
Let $f = x^5 - 5x + 12$.

1. Show that $f$ has no rational root.
2. Show that $f$ is not an Eisenstein polynomial at any prime.
3. Reduce $f$ modulo 3, and factor the result. Explain why the prime 3 does not prove irreducibility.
4. Use the function `FactorDegrees` of the package to show that $f$ is irreducible modulo 7, and conclude that $f$ is irreducible over $\mathbb{Q}$.
:::

::: exercise exr:irrt-phi9 {level=2}
Let $\Phi_9(x) = x^6 + x^3 + 1 = \Phi_3(x^3)$.

1. Compute $\Phi_9(x + 1)$, and show that it is an Eisenstein polynomial at 3.
2. Show that $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$ for every prime $p$ and $k \geq 1$, and that $\Phi_{p^k}(x + 1) \equiv x^{\varphi(p^k)}$ modulo $p$.
3. Show that $\Phi_{p^k}(1) = p$, and conclude that $\Phi_{p^k}$ is irreducible over $\mathbb{Q}$.
:::

::: exercise exr:irrt-non-monic-mod-p {level=2}
1. Show that $5x^3 + 8x^2 + 3x + 15$ is irreducible over $\mathbb{Q}$, by reduction modulo 2.
2. The polynomial $3x^2 + 7x + 2$ is reducible. Factor it, reduce it modulo 3, and explain why @thm:irrt-mod-p does not apply.
3. Let $f$ be primitive, and suppose that $p$ divides the leading coefficient of $f$ and $\overline{f}$ is irreducible of degree $\deg f - 1$. Show that $f$ is irreducible or has a factor of degree 1.
:::

::: exercise exr:irrt-degree-patterns {level=2}
A monic polynomial $f$ of degree 7 in $\mathbb{Z}[x]$ has the factor degrees $3, 4$ modulo 2, the degrees $1, 6$ modulo 3, and the degrees $1, 2, 4$ modulo 5.

1. Show that $f$ is irreducible.
2. Which degrees can a factor of $f$ have if you know only the data modulo 2 and modulo 5?
3. Give the factor degrees of a monic polynomial of degree 4 modulo two primes that together prove irreducibility, although neither prime by itself does.
:::

::: exercise exr:irrt-eisenstein-domain {level=3}
Let $R$ be a UFD with field of fractions $K$, and let $\pi$ be a prime element of $R$.

1. State Eisenstein's criterion for $f = a_n x^n + \dots + a_0$ in $R[x]$ at $\pi$, and prove it. Use the domain $R/(\pi)$ in place of $\mathbb{F}_p$.
2. Let $F$ be a field. Show that $x^n - y$ is irreducible in $F[x, y] = (F[y])[x]$ for every $n \geq 1$.
3. Show that $x^2 + y^2 - 1$ is irreducible in $\mathbb{Q}[x, y]$. Use the prime element $y - 1$ of $\mathbb{Q}[y]$.
:::

::: exercise exr:irrt-count-formula {level=3}
The Möbius function is $\mu(1) = 1$, $\mu(d) = (-1)^k$ when $d$ is a product of $k$ distinct primes, and $\mu(d) = 0$ otherwise. Möbius inversion says: if $g(n) = \sum_{d \mid n} h(d)$ for all $n \geq 1$, then $h(n) = \sum_{d \mid n} \mu(d) g(n/d)$.

1. Prove that $N_p(n) = \frac{1}{n} \sum_{d \mid n} \mu(d) p^{n/d}$.
2. Compute $N_2(12)$ and $N_3(6)$ with the formula.
3. Deduce that $\sum_{d \mid n} \mu(d) p^{n/d}$ is divisible by $n$ for every prime $p$. What does this say for $n$ a prime?
:::

::: exercise exr:irrt-biquadratic {level=3}
Let $f = x^4 - 10x^2 + 1$, the polynomial with the root $\sqrt 2 + \sqrt 3$.

1. Show that $f$ is irreducible over $\mathbb{Q}$. First exclude rational roots, then factors $(x^2 + ax + b)(x^2 + cx + d)$ over $\mathbb{Z}$.
2. Show that $f = (x^2 - 1)^2 - 8x^2 = (x^2 + 1)^2 - 12x^2 = (x^2 - 5)^2 - 24$.
3. Prove that $f$ is reducible modulo every prime. Use @lem:irrt-squares for the numbers $2$, $3$ and $6$.
:::

::: exercise exr:irrt-artin-schreier {level=3}
Let $p$ be a prime, $a \neq 0$ in $\mathbb{F}_p$, and $f = x^p - x - a$.

1. Let $\alpha$ be a root of $f$ in a field $K$ that contains $\mathbb{F}_p$ (@cor:rquo-root-exists). Show that $\alpha + c$ is a root for every $c \in \mathbb{F}_p$, and that $f = \prod_{c \in \mathbb{F}_p} (x - \alpha - c)$ in $K[x]$.
2. Suppose $f = gh$ in $\mathbb{F}_p[x]$ with $g$ monic of degree $k$, $1 \leq k < p$. Look at the coefficient of $x^{k-1}$ in $g$, and show that $\alpha \in \mathbb{F}_p$.
3. Conclude with @exr:irrt-artin-schreier-root that $f$ is irreducible over $\mathbb{F}_p$. So $x^5 - x - 1$ is irreducible modulo 5.
:::

::: exercise exr:irrt-schonemann {level=4 source=schonemann1846}
Schönemann found the criterion four years before Eisenstein, in a study of congruences modulo prime powers.

1. Let $f \in \mathbb{Z}[x]$ be monic of degree $n$ with $f = (x - a)^n + pF$, where $\deg F < n$ and $p \nmid F(a)$. Show that $f(x + a)$ is an Eisenstein polynomial at $p$. Conversely, show that every monic Eisenstein polynomial has this form with $a = 0$.
2. Prove Schönemann's general form. Let $f \in \mathbb{Z}[x]$ be monic, and let $\varphi \in \mathbb{Z}[x]$ be monic with $\overline{\varphi}$ irreducible modulo $p$. Suppose $f = \varphi^n + pF$, where $\overline{\varphi}$ does not divide $\overline{F}$. Then $f$ is irreducible over $\mathbb{Q}$. Write a factor as $g = \varphi^s + pG$.
3. Apply part 2 to $f = (x^2 + 1)^2 + 3x$ with $p = 3$.
:::

::: exercise exr:irrt-lemniscate {level=4 source=eisenstein1850}
Eisenstein stated his criterion for the Gaussian integers $\mathbb{Z}[i]$ as well as for $\mathbb{Z}$, since he needed it for the equations that divide the lemniscate into equal arcs. Use the result of @exr:irrt-eisenstein-domain, and the fact that $\mathbb{Z}[i]$ is a UFD (Chapter 4).

1. Show that $x^n - (2 + i)$ is irreducible over $\mathbb{Q}(i)$ for every $n \geq 1$.
2. Show that $x^4 + 1$ is reducible over $\mathbb{Z}[i]$. Then check that the shifted polynomial $x^4 + 4x^3 + 6x^2 + 4x + 2$ is not an Eisenstein polynomial at the Gaussian prime $1 + i$, although it is one at $2$ over $\mathbb{Z}$.
3. Show that $x^2 - 3$ is irreducible over $\mathbb{Q}(i)$, with an Eisenstein argument at a Gaussian prime.
:::

::: exercise exr:irrt-count-compute {level=2 compute=true}
1. Use `CountIrreducible` and `GaussCount` to compute $N_2(n)$ for $n \leq 16$ and $N_3(n)$ for $n \leq 9$. Do the two functions agree?
2. For each case, compute $n N_p(n) / p^n$, and compare with the bounds of @cor:irrt-exists.
3. How does the running time of `CountIrreducible` grow with $n$? Estimate the time for $N_2(24)$.
:::

## Talk about it

- Reduction modulo $p$ turns a question about the infinite ring $\mathbb{Z}[x]$ into a finite question. Talk with a friend about other places where a problem over $\mathbb{Z}$ is solved by working modulo primes.
- Eisenstein's criterion looks like a trick. After the proof by reduction, explain to a friend why it is natural, and what the picture of @fig:irrt-eisenstein-newton says about it.
- The polynomial $x^4 + 1$ factors modulo every prime, but not over $\mathbb{Q}$. Discuss what this says about the limits of computation modulo primes, and how the factorization algorithm of Zassenhaus copes with it.
- A small project: compute the factor degrees of $x^5 - x - 1$, $x^5 - 5x + 12$ and $x^4 + 1$ modulo the primes up to 1000, and count how often each pattern occurs. Look for a rule in the frequencies.
