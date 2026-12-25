---
title: Gauss's multiplication formula
---

## The formula

Legendre's duplication formula (@thm:gz-duplication) writes the product $\Gamma(z) \Gamma(z + \frac12)$ with $\Gamma(2z)$. Gauss found the formula for $m$ factors at equal distances. The theorem of Bohr and Mollerup gives a short proof: we write down a function that satisfies its hypotheses, and then this function must be $\Gamma$.

::: theorem thm:gmfn-multiplication (Gauss's multiplication formula) {lean="none: Mathlib has the case of two factors as Complex.Gamma_mul_Gamma_add_half, and not the general formula"}
Let $m \ge 1$ be an integer, and let $z \in \mathbb{C}$ be such that $mz$ is not in $\{0, -1, -2, \dots\}$. Then
$$ \prod_{k=0}^{m-1} \Gamma \Big( z + \frac km \Big) = (2\pi)^{\frac{m-1}{2}} \, m^{\frac12 - mz} \, \Gamma(mz) . $$ {#eq:gmfn-multiplication}
:::

This is the **Gauss multiplication formula**. The number $z + \frac km$ is an integer $\le 0$ for some $k$ with $0 \le k < m$ exactly when $mz$ is an integer $\le 0$. So the theorem excludes exactly the poles of the factors on the left, and these are the poles of the right side.

The proof needs one constant, and we compute it first.

::: lemma lem:gmfn-sine-product (A product of sines) {lean="none: Mathlib has the factorization of the polynomial X ^ n - 1 over the roots of unity, and not this product of sines"}
For each integer $m \ge 1$, $\displaystyle \prod_{k=1}^{m-1} \sin \frac{\pi k}{m} = \frac{m}{2^{m-1}}$.
:::

::: proof
Let $\omega = e^{2\pi i/m}$. The roots of $w^m - 1$ are the $m$ different numbers $\omega^k$ with $0 \le k < m$. We divide $w^m - 1 = \prod_{k=0}^{m-1} (w - \omega^k)$ by $w - 1$ and get $1 + w + \dots + w^{m-1} = \prod_{k=1}^{m-1} (w - \omega^k)$. At $w = 1$ this says $m = \prod_{k=1}^{m-1} (1 - \omega^k)$. Since $|1 - e^{i\theta}| = 2 |\sin \frac\theta2|$, the modulus of the factor number $k$ is $2 \sin \frac{\pi k}{m} > 0$.
:::

::: proof (of @thm:gmfn-multiplication)
*The function.* For $x > 0$ let
$$ f(x) = (2\pi)^{\frac{1-m}{2}} \, m^{x - \frac12} \prod_{k=0}^{m-1} \Gamma \Big( \frac{x + k}{m} \Big) . $$
We show that $f = \Gamma$. For $x = mz$ this is @eq:gmfn-multiplication with $z > 0$.

*The rule.* In $f(x + 1)$ the arguments are $\frac{x + 1}{m}, \dots, \frac{x + m}{m}$. In comparison with $f(x)$, the argument $\frac xm$ is replaced by $\frac xm + 1$, and the other arguments are the same. So the product changes by the factor $\frac xm$, the power of $m$ changes by the factor $m$, and $f(x + 1) = x f(x)$.

*Convexity.* The function $\ln f$ is the sum of a constant, a linear function of $x$, and the functions $\ln \Gamma(\frac{x + k}{m})$. These are convex by @prop:gmfn-gamma-log-convex, since a convex function of a linear function is convex. So $f$ is log-convex.

*The value at 1.* We have $f(1) = (2\pi)^{(1-m)/2} m^{1/2} P$ with $P = \prod_{k=1}^{m} \Gamma(\frac km) = \prod_{k=1}^{m-1} \Gamma(\frac km)$. The numbers $\frac km$ and $1 - \frac km$ run through the same set. So the reflection formula and @lem:gmfn-sine-product give
$$ P^2 = \prod_{k=1}^{m-1} \Gamma \Big( \frac km \Big) \Gamma \Big( 1 - \frac km \Big) = \prod_{k=1}^{m-1} \frac{\pi}{\sin (\pi k/m)} = \frac{(2\pi)^{m-1}}{m} . $$ {#eq:gmfn-multiplication-constant}
Since $P > 0$, this is $f(1) = 1$. By @thm:gmfn-bohr-mollerup, $f = \Gamma$ on $(0, \infty)$.

*Complex numbers.* Both sides of @eq:gmfn-multiplication are holomorphic on the set of all $z$ with $mz \notin \{0, -1, -2, \dots\}$. This set is open and connected, and the two sides agree for $z > 0$. The identity theorem (@thm:cif-identity) gives the formula on the whole set.
:::

For $m = 1$ the formula says nothing, and for $m = 2$ it is the duplication formula. The logarithmic derivative of @eq:gmfn-multiplication is a formula for the [[digamma-function]]:
$$ \psi(mz) = \ln m + \frac1m \sum_{k=0}^{m-1} \psi \Big( z + \frac km \Big) , \qquad mz \notin \{0, -1, -2, \dots\} . $$ {#eq:gmfn-digamma-multiplication}

::: example ex:gmfn-multiplication-check (A test with three factors)
Let $m = 3$ and $z = 0.7$. The left side is $\Gamma(0.7) \, \Gamma(1.0333\ldots) \, \Gamma(1.3666\ldots) = 1.2980553 \cdot 0.9818260 \cdot 0.8895933$. The right side is $2\pi \cdot 3^{-1.6} \cdot \Gamma(2.1)$. A computation with 30 digits gives $1.1337550119$ for both sides. For $m = 3$ and $z = 1$ the formula says $\Gamma(\frac43) \, \Gamma(\frac53) = 2\pi \cdot 3^{-5/2} \cdot 2 = \frac{4\pi}{9 \sqrt3}$. This agrees with the reflection formula, because $\Gamma(\frac43) \Gamma(\frac53) = \frac13 \cdot \frac23 \cdot \Gamma(\frac13) \Gamma(\frac23)$ and $\Gamma(\frac13) \Gamma(\frac23) = \frac{2\pi}{\sqrt3}$.
:::

## Infinite products of rational functions

The product $\prod_{n \ge 1} \frac{4n^2}{4n^2 - 1} = \frac\pi2$ of Wallis has factors that are rational functions of $n$. The next theorem computes all products of this kind that converge absolutely. The function $1/\Gamma$ is entire, and its zeros are the points $0, -1, -2, \dots$. At these points we read $1/\Gamma$ as 0.

::: theorem thm:gmfn-rational-product (Products of rational functions) {lean="none: Mathlib has the limit formula of Gauss as Complex.GammaSeq_tendsto_Gamma, and no statement on products of rational functions"}
Let $a_1, \dots, a_r$ and $b_1, \dots, b_r$ be complex numbers with $\sum_i a_i = \sum_i b_i$, and let no $b_i$ be in $\{0, -1, -2, \dots\}$. Then
$$ \prod_{n=0}^{\infty} \, \prod_{i=1}^{r} \frac{n + a_i}{n + b_i} = \prod_{i=1}^{r} \frac{\Gamma(b_i)}{\Gamma(a_i)} , $$ {#eq:gmfn-rational-product}
and the infinite product over $n$ converges absolutely.
:::

::: proof
*Convergence.* The polynomials $\prod_i (n + a_i)$ and $\prod_i (n + b_i)$ in $n$ have the same coefficients of $n^r$ and of $n^{r-1}$. So their difference has a degree of at most $r - 2$ (it is 0 for $r = 1$), and the factor number $n$ is $1 + c_n$ with $|c_n| \le C/n^2$ for $n \ge 1$ and a constant $C$ that depends on the $a_i$ and $b_i$. The product converges absolutely (@thm:ent-product-convergence).

*The value.* For each $w \in \mathbb{C}$, the limit formula of Gauss (@eq:gz-gauss) gives
$$ \frac{1}{N! \, N^w} \prod_{n=0}^{N} (n + w) \longrightarrow \frac{1}{\Gamma(w)} \qquad (N \to \infty) . $$ {#eq:gmfn-gauss-inverse}
If $w$ is one of the points $0, -1, -2, \dots$, then the left side is 0 for $N \ge |w|$, and this agrees with the right side. We take the product of these quotients for $w = a_1, \dots, a_r$ and divide it by the product for $w = b_1, \dots, b_r$. The limits of the denominators are not 0. The factorials cancel, and the powers of $N$ cancel too, because $N^{\sum a_i} = N^{\sum b_i}$. What is left is the partial product of @eq:gmfn-rational-product, and its limit is $\prod_i \Gamma(b_i)/\Gamma(a_i)$.
:::

The hypothesis on the sums is necessary for a limit that is a number other than 0. If $s = \sum_i a_i - \sum_i b_i$, then the same proof shows that the partial products, divided by $N^s$, tend to the right side of @eq:gmfn-rational-product.

::: example ex:gmfn-rational-products (Three products)
1. Let $a = (\frac14, \frac34)$ and $b = (\frac12, \frac12)$. Both sums are 1. With the reflection formula,
$$ \prod_{n=0}^{\infty} \frac{(n + \frac14)(n + \frac34)}{(n + \frac12)^2} = \frac{\Gamma(\frac12)^2}{\Gamma(\frac14) \Gamma(\frac34)} = \frac{\pi}{\pi / \sin \frac\pi4} = \frac{1}{\sqrt2} . $$
2. Wallis's product is $\prod_{n \ge 0} \frac{(n + 1)^2}{(n + \frac12)(n + \frac32)} = \Gamma(\frac12) \Gamma(\frac32) = \frac\pi2$.
3. Let $a = (1 + i, 1 - i)$ and $b = (1, 1)$. Then $\prod_{n \ge 1} \big( 1 + \frac{1}{n^2} \big) = \frac{1}{\Gamma(1 + i) \Gamma(1 - i)}$. Since $\Gamma(1 + i) = i \, \Gamma(i)$, the reflection formula at $z = i$ gives the value $\frac{\sin \pi i}{\pi i} = \frac{\sinh \pi}{\pi} = 3.6760779$. This agrees with the sine product (@thm:ent-sine-product).
:::

::: check chk:gmfn-multiplication
1. Write the value of $\Gamma(\frac14) \Gamma(\frac12) \Gamma(\frac34)$ from @eq:gmfn-multiplication-constant and check it with the reflection formula.
2. Does $\prod_{n \ge 0} \frac{(n + 1)(n + 2)}{(n + \frac12)(n + \frac32)}$ converge to a number?
3. Find $\prod_{n \ge 0} \frac{(n - 2)(n + 5)}{(n + 1)(n + 2)}$ in two ways.
:::
