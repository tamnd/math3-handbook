---
title: Exercises
---

Unless an exercise says otherwise, $\dot{\mathfrak{g}}$ is a simple Lie algebra with the normalized form, the notation is that of @sec:macd-affine, and $\varphi(q) = \prod_{n \ge 1}(1 - q^n)$.

::: exercise exr:macd-pentagonal-exponents {level=1}
Compute the exponents $j(3j - 1)/2$ of @eq:macd-euler for $j = \pm 1, \pm 2, \pm 3, \pm 4$, with their signs. Compare them with @eq:macd-euler-expansion.
:::

::: exercise exr:macd-theta-four {level=1}
Put $u = q$ and $v = q^3$ in @eq:macd-triple. Show that
$$ \prod_{n \ge 1} (1 - q^{4n-3})(1 - q^{4n-1})(1 - q^{4n}) = \sum_{j \in \mathbb{Z}} (-1)^j q^{j(2j - 1)} , $$
and write both sides up to $q^{15}$.
:::

::: exercise exr:macd-partition-numbers {level=1}
Let $p(n)$ be the number of partitions of $n$, with $p(0) = 1$. Show that $\varphi(q) \sum_{n \ge 0} p(n) q^n = 1$. Deduce from @eq:macd-euler that for $n \ge 1$
$$ p(n) = p(n - 1) + p(n - 2) - p(n - 5) - p(n - 7) + p(n - 12) + p(n - 15) - \cdots , $$
with $p(m) = 0$ for $m < 0$, and compute $p(n)$ for $n \le 12$.
:::

::: exercise exr:macd-rho-sln {level=1}
For $\mathfrak{sl}_n$ take the roots $\varepsilon_i - \varepsilon_j$ in the subspace $\sum_i y_i = 0$ of $\mathbb{R}^n$, with the standard inner product. Find $\dot\rho$, and check that $|\dot\rho|^2 = n(n^2 - 1)/12$, as the table of @sec:macd-strange says.
:::

::: exercise exr:macd-triangular-sum {level=2}
Show that
$$ \sum_{j \ge 0} q^{j(j+1)/2} = \prod_{n \ge 1} \frac{1 - q^{2n}}{1 - q^{2n-1}} . $$
Put $v = -1$ and $u = -q$ in the identity $G = H$ of the proof of @cor:macd-jacobi.
:::

::: exercise exr:macd-cube-derivative {level=2}
Put $u = q/z$ and $v = z$ in @eq:macd-triple, and write the result as $(1 - z)\,G(z)$. Differentiate with respect to $z$ and put $z = 1$, and so prove @eq:macd-cube again. Say in which ring each step takes place.
:::

::: exercise exr:macd-phi8-pairs {level=2}
Write @eq:macd-eta for $\mathfrak{sl}_3$ as a sum over the pairs $(a, b) \in \mathbb{Z}^2$, with $\beta = a\alpha_1 + b\alpha_2$. Show that the exponent is $a + b + 3(a^2 - ab + b^2)$, and write the coefficient as a polynomial in $a$ and $b$.
:::

::: exercise exr:macd-phi8-zeros {level=2}
Find all $n \le 30$ for which the coefficient of $q^n$ in $\varphi^8$ is $0$. Show that for each of them no $\beta$ has $n(\beta) = n$. For the $n$ that are not $\equiv 3 \pmod 4$, look at the numbers $9n + 3$ modulo $5$. One $n$ is left over, and there $9n + 3$ is divisible by $4$.
:::

::: exercise exr:macd-dimensions {level=2}
List the dimensions at most $80$ of the simple Lie algebras over $\mathbb{C}$. These are the powers $\varphi^m$ with $m \le 80$ that @thm:macd-eta covers. Which $m \le 80$ occur for two different types?
:::

::: exercise exr:macd-trace-sln {level=2}
For $\mathfrak{sl}_n$, in the coordinates of @exr:macd-rho-sln, show that $\sum_{i < j} (\lambda_i - \lambda_j)^2 = n|\lambda|^2$ for every $\lambda$ with $\sum_i \lambda_i = 0$. Explain why this is @eq:macd-trace for $\mathfrak{sl}_n$.
:::

::: exercise exr:macd-triangular {level=2}
Show that the coefficient of $q^n$ in $\varphi^3$ is not $0$ exactly when $n$ is a triangular number $j(j + 1)/2$, and that it is then $\pm(2j + 1)$.
:::

::: exercise exr:macd-eta-check {level=2 compute=true}
Write a program that computes the right side of @eq:macd-eta up to $q^{20}$ for every simple type of rank at most $4$, and compare it with the power of $\varphi$. Use the bound that @eq:macd-exponent gives for $|\dot\rho + h^\vee\beta|$, and compare your result with the test `TestEta`.
:::

::: exercise exr:macd-b2 {level=3}
Take $B_2$ with the roots $\pm\varepsilon_1 \pm \varepsilon_2$, $\pm\varepsilon_1$, $\pm\varepsilon_2$, as in @chk:macd-strange. Put $X = 3 + 6a$ and $Y = 1 + 6b$. Show that
$$ \varphi(q)^{10} = \sum \frac{XY(X^2 - Y^2)}{24}\, q^{(X^2 + Y^2 - 10)/24} , $$
where the sum runs over the pairs $(a, b) \in \mathbb{Z}^2$ with $a + b$ even. Compute the first five coefficients.
:::

::: exercise exr:macd-cube-root {level=3}
Let $\omega$ be a primitive cube root of unity. For $\mathfrak{sl}_3$ apply to @eq:macd-identity the homomorphism $e^\lambda \mapsto \omega^{(\lambda \mid \dot\rho)}$. Show that the left side becomes $\varphi(q^3)^3/\varphi(q)$, and that
$$ \frac{\varphi(q^3)^3}{\varphi(q)} = \sum_{a, b \in \mathbb{Z}} q^{3(a^2 - ab + b^2) + a + b} . $$
:::

::: exercise exr:macd-quintuple-triple {level=3}
Prove @eq:macd-quintuple from the triple product. Multiply the left side by $\prod_{n \ge 1}(1 - q^{2n})$, and write the result as the product of the two sums that @eq:macd-triple and @eq:macd-jacobi-form give. Then compute the coefficient of each power of $z$ with @eq:macd-triple once more.
:::

::: exercise exr:macd-lean-euler {level=2 lean=true}
Mathlib proves Euler's pentagonal number theorem as `PowerSeries.WithPiTopology.tprod_one_sub_X_pow`, with the coefficients given by `PowerSeries.coeff_pentagonalSeries_pentagonal`. Use them to prove in Lean that the coefficient of $X^5$ in $\prod_{n \ge 1}(1 - X^n)$ is $1$ and the coefficient of $X^2$ is $-1$, as @eq:macd-euler says.
:::
