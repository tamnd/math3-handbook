---
title: Singularity analysis
---

## The standard scale {#sec:acf-singularity-link link=N1}

This section links the chapter to the [[binomial-series|binomial series]] and the [[gamma-function|gamma function]] of N1. The Catalan series has a square root at its dominant singularity $1/4$, and no pole. Its coefficients carry the factor $n^{-3/2}$, while a pole of order $m$ gives $n^{m-1}$. Both cases are members of one family, the powers $(1 - z)^{-\alpha}$. By the binomial series of N1 (@thm:binomial-series), for $\lvert z \rvert < 1$,
$$ (1 - z)^{-\alpha} = \sum_{n \ge 0} \binom{n + \alpha - 1}{n} z^n , \qquad \binom{n + \alpha - 1}{n} = \frac{\alpha (\alpha + 1) \cdots (\alpha + n - 1)}{n!} . $$ {#eq:acf-scale-coefficients}

::: theorem thm:acf-standard-scale (The standard scale)
Let $\alpha$ be a real number other than $0, -1, -2, \dots$. Then
$$ [z^n] \, (1 - z)^{-\alpha} \sim \frac{n^{\alpha - 1}}{\Gamma(\alpha)} . $$ {#eq:acf-standard-scale}
For $\alpha = 0, -1, -2, \dots$ the function is a polynomial, and its coefficients are 0 for $n > -\alpha$.
:::

::: proof
We prove the theorem for the integers and the halves of odd integers, the cases that this chapter uses. Let $c_n(\alpha)$ be the coefficient. From @eq:acf-scale-coefficients,
$$ \frac{c_n(\alpha + 1)}{c_n(\alpha)} = \frac{\alpha + n}{\alpha} \sim \frac{n}{\alpha} . $$
Since $\Gamma(\alpha + 1) = \alpha \Gamma(\alpha)$, if the theorem holds for $\alpha$, then it holds for $\alpha + 1$, and for $\alpha \ne 0$ also the other way round. For $\alpha = 1$ the coefficients are 1, and $\Gamma(1) = 1$. So the theorem holds for $\alpha = 1, 2, 3, \dots$. For $\alpha = \tfrac12$, the coefficient is $\binom{2n}{n}/4^n$, and Stirling's formula (@thm:stirling) gives
$$ \binom{2n}{n} = \frac{(2n)!}{(n!)^2} \sim \frac{\sqrt{4\pi n} \, (2n/e)^{2n}}{2\pi n \, (n/e)^{2n}} = \frac{4^n}{\sqrt{\pi n}} . $$
So $c_n(\tfrac12) \sim n^{-1/2}/\sqrt\pi$, and $\Gamma(\tfrac12) = \sqrt\pi$ by N1. Going up and down by 1 gives all $\alpha = \tfrac12 + k$ with $k$ an integer. The general case uses a property of the gamma function, $\Gamma(n + \alpha)/\Gamma(n + 1) \sim n^{\alpha - 1}$, with $c_n(\alpha) = \Gamma(n + \alpha)/\bigl(\Gamma(\alpha) \, \Gamma(n + 1)\bigr)$.
:::

::: lean thm:acf-standard-scale
:::

The most used case is $\alpha = -\tfrac12$. Here $\Gamma(-\tfrac12) = \Gamma(\tfrac12)/(-\tfrac12) = -2\sqrt\pi$, so
$$ [z^n] \sqrt{1 - z} \sim -\frac{1}{2\sqrt\pi \, n^{3/2}} . $$ {#eq:acf-sqrt}
@fig:acf-scale shows the scale. On a logarithmic scale in $n$ and in the coefficient, each $\alpha$ gives a line of slope $\alpha - 1$. A singularity at $\rho$ in place of 1 multiplies the coefficients by $\rho^{-n}$, since $[z^n] f(z/\rho) = \rho^{-n} [z^n] f(z)$.

::: figure fig:acf-scale {fig=d2-acf-scale width=0.9}
The absolute values of the coefficients of $(1 - z)^{-\alpha}$ for $\alpha = -\tfrac12, \tfrac12, 1, 2, 3$, for $n$ from 1 to 1000, on logarithmic scales. Each is close to a line of slope $\alpha - 1$, and the dashed lines are $n^{\alpha - 1}/\lvert \Gamma(\alpha) \rvert$. The coefficients for $\alpha = -\tfrac12$ are negative, and they fall like $n^{-3/2}$.
:::

::: proposition prop:acf-catalan (The Catalan numbers)
$C_n \sim 4^n / \bigl(\sqrt\pi \, n^{3/2}\bigr)$.
:::

::: proof
By D1, $C(z) = \bigl(1 - \sqrt{1 - 4z}\bigr)/(2z)$, so $C_n = -\tfrac12 [z^{n+1}] \sqrt{1 - 4z}$. By @eq:acf-sqrt with $z$ replaced by $4z$, this is
$$ C_n \sim \frac12 \cdot \frac{4^{n+1}}{2\sqrt\pi \, (n + 1)^{3/2}} \sim \frac{4^n}{\sqrt\pi \, n^{3/2}} . $$
:::

::: lean prop:acf-catalan
:::

The ratio of $C_n$ to the formula is $0.81$ for $n = 5$, $0.90$ for $n = 10$ and $0.99$ for $n = 100$, as @fig:acf-catalan shows. It approaches 1 like $1 - \frac{9}{8n}$, so the error is a relative $O(1/n)$, as for the binomial coefficients.

## Transfer

The Catalan function is an exact square root. The Motzkin function is not: $\sqrt{1 - 2z - 3z^2} = \sqrt{1 + z} \sqrt{1 - 3z}$, and the factor $\sqrt{1 + z}$ is analytic near $z = 1/3$ but is not a constant. Near the singularity a function of this kind has an expansion
$$ A(z) = c_0 + c_1 (1 - z/\rho)^{1/2} + c_2 (1 - z/\rho) + c_3 (1 - z/\rho)^{3/2} + \cdots , $$
and each term has its coefficients from @thm:acf-standard-scale. The integer powers are polynomials and add nothing for large $n$. The theorem that justifies this term by term reading is the **transfer theorem** of P. Flajolet and A. Odlyzko [@flajoletodlyzko1990]. It needs $A$ to be analytic on a region a little larger than the disc, a [Delta domain]{.idx}: a disc $\lvert z \rvert < R$ with $R > \rho$, without a thin wedge around the half line from $\rho$ outwards. In such a domain the square root has a single value.

::: theorem thm:acf-transfer (Transfer for square roots) {lean="none: Delta domains and Hankel contours, long"}
Let $A$ be analytic on a Delta domain at $\rho > 0$, and suppose that as $z \to \rho$ in this domain,
$$ A(z) = c_0 + c_1 \sqrt{1 - z/\rho} + O(1 - z/\rho) . $$
Then
$$ [z^n] A(z) = -\frac{c_1}{2\sqrt\pi} \, \rho^{-n} n^{-3/2} \bigl(1 + O(n^{-1/2})\bigr) . $$ {#eq:acf-transfer}
If the $O$ term has a further expansion in powers of $\sqrt{1 - z/\rho}$, the error is $O(1/n)$.
:::

We state the theorem without proof. It is the case $\alpha = -\tfrac12$ of the theorem of Flajolet and Odlyzko, which transfers each term of an expansion near $\rho$ in powers of $(1 - z/\rho)$ to a term of the expansion of the coefficients. Its proof integrates over a contour that follows the boundary of the Delta domain, and it belongs to complex analysis (N5). The method is **singularity analysis**: find the dominant singularities, expand the function near each of them, and read off the coefficients term by term with @thm:acf-standard-scale.

::: example ex:acf-motzkin (The Motzkin numbers)
By @eq:smb-motzkin, $M(z) = \bigl(1 - z - \sqrt{1 + z} \sqrt{1 - 3z}\bigr)/(2z^2)$. The singularities are $1/3$ and $-1$, so $\rho = 1/3$ and the growth rate is 3. Near $1/3$, $\sqrt{1 + z} \to 2/\sqrt3$ and $1/(2z^2) \to 9/2$, so
$$ M(z) = c_0 - 3\sqrt3 \, \sqrt{1 - 3z} + O(1 - 3z) , $$
and @thm:acf-transfer gives $M_n \sim \dfrac{3\sqrt3}{2\sqrt\pi} \, 3^n n^{-3/2}$. The ratio of $M_n$ to this form is $0.80$ at $n = 10$ and $0.98$ at $n = 100$.
:::

The same steps give the Schröder numbers of @eq:smb-schroeder, with $\rho = 3 - 2\sqrt2$ and the growth rate $3 + 2\sqrt2 \approx 5.83$, in @exr:acf-schroeder. @fig:acf-catalan compares the three sequences with their forms.

::: figure fig:acf-catalan {fig=d2-acf-catalan width=0.9}
The ratio of each count to its asymptotic form $C \rho^{-n} n^{-3/2}$, for the Catalan, Motzkin and Schröder numbers and $n$ up to 200, on a logarithmic scale in $n$. The three ratios, coloured, tend to 1 from below, with errors of the order $1/n$. The curves for the Catalan and Schröder numbers almost coincide.
:::

For the [[unlabelled-rooted-tree|unlabelled rooted trees]] of Chapter 7 there is no closed form. Their series $H(z)$ satisfies $H = z \exp\bigl(H(z) + \sum_{k \ge 2} H(z^k)/k\bigr)$ by @eq:smb-rooted-trees, and the terms with $k \ge 2$ are analytic on a larger disc. The singularity comes from the solution of an equation $H = z e^{H} \cdot E(z)$, which has a square root singularity at the point $\rho$ where the implicit function theorem fails. G. Pólya proved in 1937 that $h_n \sim C \rho^{-n} n^{-3/2}$ [@polya1937], and R. Otter found the constants in 1948 [@otter1948]:
$$ \frac1\rho \approx 2.955765 , \qquad C \approx 0.439924 . $$
The ratio of $h_n$ to the form is $1.015$ for $n = 10$ and $1.001$ for $n = 100$. Chapter 12 studies such equations with Lagrange inversion.

::: check chk:acf-singularity-link
1. Find the asymptotic form of $\binom{2n}{n}$ from $(1 - 4z)^{-1/2}$, and of $[z^n](1 - z)^{-3/2}$.
2. Find the asymptotic form of the coefficients of $\sqrt{1 - 2z}/(1 - z)$. Which singularity is dominant?
3. Show that $\Gamma(-\tfrac12) = -2\sqrt\pi$, and find $[z^n](1 - z)^{3/2}$ asymptotically.
:::
