---
title: The irrationality exponent
---

For $\xi = e$ the error of the best fractions is a little smaller than $1/q^2$. For Liouville's numbers it is smaller than every power of $1/q$ (@def:aclo-liouville). We now measure approximation on the scale of powers of $q$. Constants and logarithms disappear on this scale.

::: definition def:dcfr-irrationality-exponent (Irrationality exponent)
The **irrationality exponent** $\mu(\xi)$ of a real number $\xi$ is the least upper bound in $[0, \infty]$ of the real numbers $\nu$ for which $0 < \lvert\xi - p/q\rvert < q^{-\nu}$ has infinitely many solutions $p/q$ in lowest terms with $q \geq 1$.
:::

So for $\nu < \mu(\xi)$ there are infinitely many solutions, and for $\nu > \mu(\xi)$ finitely many. For $\nu = \mu(\xi)$ both can happen.

A rational number has $\mu(\xi) = 1$. Let $\xi = a/b$ in lowest terms with $b \geq 1$. Then $\lvert\xi - p/q\rvert \geq \frac{1}{bq}$ if it is not $0$. For $\nu > 1$ this leaves finitely many $q$. For $\nu < 1$, Bézout's identity gives infinitely many $p/q$ in lowest terms with $aq - bp = 1$, and they have the error $\frac{1}{bq} < \frac{1}{q^{\nu}}$ for large $q$. An irrational number has $\mu(\xi) \geq 2$ by Dirichlet's theorem (@prop:cfr-dirichlet).

::: pitfall pit:dcfr-exponent
The inequality $\lVert q\xi\rVert < q^{-\nu}$ has the exponent $\nu + 1$ in the sense of the definition, because $\lvert\xi - p/q\rvert = \lVert q\xi\rVert/q$. Some books define the exponent with $\lVert q\xi\rVert$. Then the typical value is $1$ in place of $2$.
:::

## The exponent from the partial quotients

::: theorem thm:dcfr-exponent (The exponent from the partial quotients) {lean="none: Mathlib has LiouvilleWith, but no irrationality exponent"}
Let $\xi$ be irrational with the partial quotients $a_n$ and the convergents $p_n/q_n$. Then
$$ \mu(\xi) = 2 + \limsup_{n\to\infty}\frac{\log a_{n+1}}{\log q_n} = 1 + \limsup_{n\to\infty}\frac{\log q_{n+1}}{\log q_n} . $$
:::

The plan of the proof: give each convergent its own exponent $\mu_n$, compute it with the exact error, and use Legendre's criterion to see that no other fraction matters.

::: proof
Let $n$ be so large that $q_n \geq 2$. Define $\mu_n$ by $\lvert\xi - p_n/q_n\rvert = q_n^{-\mu_n}$. By @thm:cfr-error the error is $\frac{1}{q_n^2S_n}$ with $S_n = x_{n+1} + q_{n-1}/q_n$, and $a_{n+1} < S_n < a_{n+1} + 2$. So
$$ \mu_n = 2 + \frac{\log S_n}{\log q_n}, \qquad 0 < \log S_n - \log a_{n+1} < \log\frac{a_{n+1}+2}{a_{n+1}} \leq \log3 . $$ {#eq:dcfr-local-exponent}
Since $\log q_n \to \infty$, $\limsup\mu_n = 2 + \limsup\frac{\log a_{n+1}}{\log q_n}$. Call this number $\theta \in [2, \infty]$. We show that $\mu(\xi) = \theta$.

Let $\nu < \theta$. Then $\mu_n > \nu$ for infinitely many $n$, and each such convergent satisfies $0 < \lvert\xi - p_n/q_n\rvert < q_n^{-\nu}$. So $\mu(\xi) \geq \nu$, and therefore $\mu(\xi) \geq \theta$.

Now let $\nu > 2$ be a number for which there are infinitely many $p/q$ as in the definition. For each $q$ there are finitely many $p$, so $q$ is unbounded among them. For $q^{\nu-2} \geq 2$ the error is less than $\frac{1}{2q^2}$, and by @thm:cfr-legendre-criterion $p/q = p_n/q_n$ with $q = q_n$. For these infinitely many $n$ we have $\mu_n > \nu$, so $\theta \geq \nu$. Hence $\mu(\xi) \leq \theta$.

For the second form use $a_{n+1}q_n \leq q_{n+1} \leq (a_{n+1}+1)q_n$ for $n \geq 0$. So $\frac{\log q_{n+1}}{\log q_n}$ differs from $1 + \frac{\log a_{n+1}}{\log q_n}$ by at most $\frac{\log2}{\log q_n}$.
:::

Thus a large partial quotient counts only in comparison with the denominator before it.

::: example ex:dcfr-exponent-e (The exponent of $e$)
By @thm:dcfr-e we have $a_{n+1} \leq n + 2$ for $n \geq 0$. The denominators grow at least like the Fibonacci numbers, $q_n \geq F_{n+1}$, so $\log q_n \geq cn$ for large $n$ with a constant $c > 0$. Hence $\log a_{n+1}/\log q_n \to 0$ and $\mu(e) = 2$. But the partial quotients are unbounded, so $k(e) = 0$. The exponents $\mu_n$ of single convergents come down slowly (@fig:dcfr-exponents). They are $2.838$, $2.459$ and $2.319$ for $\frac{19}{7}$, $\frac{193}{71}$ and $\frac{2721}{1001}$.
:::

::: figure fig:dcfr-exponents {fig=t8-dcfr-exponents width=0.95}
The exponents $\mu_n$ of the convergents of $e$ (left) and of $\pi$ (right) against $\log_{10}q_n$. For $e$ they tend to $2$. For $\pi$ Chapter 3 gives a bound for the upper limit, and a preprint of 2026 claims that the limit is $2$ [@openai2026h]. It is not refereed. The two high points are $\frac{22}{7}$ and $\frac{355}{113}$.
:::

## Every exponent occurs

::: corollary cor:dcfr-every-exponent (Every exponent from 2 on) {lean="none: Mathlib has LiouvilleWith, but no irrationality exponent"}
For each $\mu \in [2, \infty]$ there is an irrational number $\xi$ with $\mu(\xi) = \mu$.
:::

::: proof
For $\mu = 2$ take the golden ratio, or $e$. For $2 < \mu < \infty$ choose $a_0 = 0$, $a_1 = 2$, and then $a_{n+1} = \lfloor q_n^{\mu-2}\rfloor$ for $n \geq 1$. This is possible, because $q_n$ depends on $a_0, \dots, a_n$ only. We have $q_n \geq 2$, so $a_{n+1} \geq 1$ and $\frac12q_n^{\mu-2} < a_{n+1} \leq q_n^{\mu-2}$. So $\log a_{n+1}/\log q_n \to \mu - 2$, and $\mu(\xi) = \mu$ by @thm:dcfr-exponent. For $\mu = \infty$ take $a_{n+1} = q_n^n$. Then the quotient of the logarithms is $n$.
:::

For $\mu = 3$ the rule is $a_{n+1} = q_n$, and the fraction is $[0; 2, 2, 5, 27, 734, 538783, \dots]$. The denominators are $1, 2, 5, 27, 734, 538783, \dots$, and each is a little more than the square of the one before.

Which exponent does a given number have? For an algebraic number of degree $d$, Liouville's theorem gives $\mu(\xi) \leq d$ if $d \geq 2$ (@thm:aclo-liouville). The next chapters lower this bound, and Roth's theorem in Chapter 8 gives $\mu(\xi) = 2$.

::: check chk:dcfr-exponent
1. Let $a_n = n^2$ for $n \geq 1$. Find $\mu(\xi)$ and $k(\xi)$.
2. Compute $\mu_n$ for the convergent $\frac{355}{113}$ of $\pi$. The error is $2.668\cdot10^{-7}$.
3. Find $\mu(\xi)$ for $a_{n+1} = 2^{q_n}$.
:::
