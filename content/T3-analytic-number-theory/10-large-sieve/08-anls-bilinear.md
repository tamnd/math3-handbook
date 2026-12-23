---
title: A bilinear form with a maximum
---

Chapter 11 needs sums over products $mn$, with a condition $mn \le u$ and with the worst $u$ for each character. The condition ties $m$ and $n$ together. We show that this costs only a logarithm.

## Without the condition

Let $a_1, \dots, a_M$ and $b_1, \dots, b_N$ be complex numbers, and put $A^2 = \sum_m |a_m|^2$ and $B^2 = \sum_n |b_n|^2$ with $A, B \ge 0$. Since $\chi(mn) = \chi(m) \chi(n)$, a sum over all pairs is a product. By the inequality of Cauchy and Schwarz and two uses of @thm:anls-multiplicative
$$ \sum_{q \le Q} \frac q{\varphi(q)} {\sum_{\chi \bmod q}}^{\!\!*} \, \Big| \sum_{m \le M} \sum_{n \le N} a_m b_n \chi(mn) \Big| \le \sqrt{M + Q^2} \, \sqrt{N + Q^2} \, A B . $$ {#eq:anls-product}
For $M$ and $N$ near $Q^2$ this is about $Q^2 A B$. The trivial bound is about $Q^2 \sqrt{MN} \, A B$. So each of the two variables saves a square root, and this is why a sum over products is so useful.

## Separating the variables

We write the condition $mn \le u$ as an integral of a product. The integral of Dirichlet does this (@prop:res-dirichlet-integral).

::: lemma lem:anls-separation
Let $T > 0$, $\beta > 0$ and let $\alpha \ne \pm\beta$ be real. Put $\kappa = 1$ if $|\alpha| < \beta$ and $\kappa = 0$ if $|\alpha| > \beta$. Then
$$ \Big| \frac1\pi \int_{-T}^T e^{i\alpha t} \, \frac{\sin \beta t}t \, dt - \kappa \Big| \le \frac2{T \, \big| |\alpha| - \beta \big|} . $$
:::

::: proof
Only the even part $\cos \alpha t$ of $e^{i\alpha t}$ counts, so we may take $\alpha \ge 0$. With $2 \cos \alpha t \, \sin \beta t = \sin (\beta + \alpha)t + \sin (\beta - \alpha)t$ the first term is
$$ \frac1\pi \int_0^T \frac{\sin (\beta + \alpha)t}t \, dt + \frac1\pi \int_0^T \frac{\sin (\beta - \alpha)t}t \, dt . $$
For $c > 0$ we have $\int_0^T \frac{\sin ct}t \, dt = \frac\pi2 - \int_{cT}^\infty \frac{\sin t}t \, dt$. One integration by parts bounds the last integral by $\frac2{cT}$. For $c < 0$ the sign changes. So the two terms are $\frac12$ and $\pm\frac12$ with a total error of at most $\frac1\pi \cdot \frac4{T|\beta - \alpha|}$, and $\frac4\pi < 2$.
:::

We use it with $\alpha = \log mn$ and $\beta = \log u$. Then $e^{i\alpha t} = m^{it} n^{it}$ is a product, and $|m^{it}| = |n^{it}| = 1$. So the coefficients change, but their absolute values do not.

::: theorem thm:anls-bilinear (Bilinear large sieve with a maximum)
There is an absolute constant $C$ such that for all integers $M, N, Q \ge 1$ and all complex $a_m$ and $b_n$
$$ \sum_{q \le Q} \frac q{\varphi(q)} {\sum_{\chi \bmod q}}^{\!\!*} \, \max_u \Big| \sum_{\substack{m \le M, \, n \le N \\ mn \le u}} a_m b_n \chi(mn) \Big| \le C \sqrt{M + Q^2} \, \sqrt{N + Q^2} \, A B \log(2MN) . $$ {#eq:anls-bilinear}
The maximum is over all real $u$, and it is inside the sum over the characters.
:::

::: proof
*The values of $u$.* The inner sum is 0 for $u < 1$. It changes only when $u$ passes an integer up to $MN$. So we may take $u = k + \frac12$ with an integer $1 \le k \le MN$. For every integer $j$ with $1 \le j \le MN$ we then have $j \ne u$ and
$$ \Big| \log \frac ju \Big| \ge \log \frac{k + 1}{k + \frac12} \ge \frac{1/2}{k + 1} \ge \frac1{4MN} , $$
because $\log \frac{k + 1/2}k$, the value for $j = k$, is greater than $\log \frac{k + 1}{k + 1/2}$.

*The integral.* Let $T = (MN)^{3/2}$, and for a character $\chi$ let
$$ F(t) = \sum_{m \le M} a_m m^{it} \chi(m) , \qquad G(t) = \sum_{n \le N} b_n n^{it} \chi(n) . $$
By @lem:anls-separation with $\alpha = \log mn \ge 0$ and $\beta = \log u > 0$, multiplied by $a_m b_n \chi(mn)$ and summed,
$$ \sum_{mn \le u} a_m b_n \chi(mn) = \frac1\pi \int_{-T}^T F(t) \, G(t) \, \frac{\sin(t \log u)}t \, dt + E , $$
$$ |E| \le \sum_{m, n} |a_m b_n| \, \frac{8MN}T \le \sqrt M A \cdot \sqrt N B \cdot \frac{8MN}T = 8AB . $$

*The maximum disappears.* Put $\ell = \log(2MN)$. Since $1 < u \le 2MN$, we have $\big| \frac{\sin(t \log u)}t \big| \le \min\big(\ell, \frac1{|t|}\big)$ for all these $u$. So for each character the maximum over $u$ is at most
$$ \frac1\pi \int_{-T}^T |F(t) \, G(t)| \min\Big(\ell, \frac1{|t|}\Big) \, dt + 8AB . $$
The left side of @eq:anls-bilinear is a finite sum of these, and we may sum under the integral. For each $t$ the sum of $\frac q{\varphi(q)} |F(t) G(t)|$ is at most $\sqrt{M + Q^2} \sqrt{N + Q^2} \, AB$, by @eq:anls-product for the coefficients $a_m m^{it}$ and $b_n n^{it}$. The integral of the minimum is at most
$$ 2 \int_0^1 \ell \, dt + 2 \int_1^T \frac{dt}t = 2\ell + 3 \log(MN) \le 5\ell . $$
There are at most $\varphi(q)$ primitive characters modulo $q$, so the terms $8AB$ add up to at most $8AB \sum_{q \le Q} q \le 8Q^2 AB$. This is at most $8 \sqrt{M + Q^2} \sqrt{N + Q^2} \, AB$, and $8 \le 12\ell$. Together we may take $C = \frac5\pi + 12 < 14$.
:::

The constant 14 is not important. The logarithm is: it comes from the integral of $\frac1{|t|}$, and Chapter 11 loses it once. As a test take random signs $a_m$ and $b_n$ with $M = 30$, $N = 50$ and $Q = 10$. The sum in @eq:anls-product is 392.9, and with the maximum it is 610.2. The right side of @eq:anls-product is $\sqrt{130 \cdot 150 \cdot 30 \cdot 50} = 5408.3$.

::: check chk:anls-bilinear
1. The maximum over $u$ could stand outside the sum over $\chi$. Which of the two statements is stronger?
2. Let $N = 1$. What does @thm:anls-bilinear say about sums $\sum_{m \le u} a_m \chi(m)$?
:::
