---
title: Solutions
---

## Check yourself

::: answer chk:dlwt-opening
1. The product $\prod(x - \zeta y)$ over the cube roots of unity is $x^3 - y^3$. With $x = 1$ and $y = e$ we get $1 - e^3$.
2. No. Since $\sqrt8 = 2\sqrt2$, the exponents are linearly dependent over $\mathbb{Q}$, and $e^{\sqrt8} = (e^{\sqrt2})^2$.
3. The span has the basis $\gamma_1 = 1$, and the coordinates are $\frac12$ and $-\frac13$. With $d = 6$ we get $\delta_1 = \frac16$, $k_{11} = 3$ and $k_{21} = -2$. The least $M$ is $2$.
:::

::: answer chk:dlwt-ring
1. The mixed terms cancel, and the product is $[2\sqrt2] - [0]$. The values are $(e^{\sqrt2} - 1)(e^{\sqrt2} + 1)$ and $e^{2\sqrt2} - 1$. They are equal.
2. $1 - 5i \prec 1 + 5i \prec 2 - i \prec 2$. The numbers $1 \pm 5i$ have the smaller real part.
3. Let $\lambda, \lambda'$ be the largest and $\mu, \mu'$ the smallest exponents of $A$ and $A'$. The proof of @lem:dlwt-no-zero-divisors also works for the smallest exponents. So $\lambda + \lambda'$ and $\mu + \mu'$ are exponents of $[0]$, and both are $0$. As $\mu \preceq \lambda$ and $\mu' \preceq \lambda'$, @lem:dlwt-order gives $\mu = \lambda$. So $A$ has one term.
:::

::: answer chk:dlwt-reduction
1. The coefficients are integers, so $B = A$. Then $C = (2 - [\sqrt5])(2 - [-\sqrt5]) = 5 - 2[\sqrt5] - 2[-\sqrt5]$. So $n = 3$, with the coefficients $5$, $-2$, $-2$.
2. The first one is complete: $\frac12$ is its own conjugate, and $i$, $-i$ have the same coefficient. The second one lacks the other two conjugates of $\sqrt[3]{2}$. The third one has a coefficient that is not an integer.
3. It is used where the value of a product is zero because one factor has the value zero.
:::

::: answer chk:dlwt-integrals
1. The degree is $np - 1 = 14$. The zero at $\alpha_i$ has the order $4$, and the two other zeros have the order $5$.
2. It makes all coefficients of the expansion at $\alpha_k$ algebraic integers. There are $np - 1$ linear factors, and each of them gets one $l$.
3. $J_1 = 4(e^{\sqrt2} + e^{-\sqrt2}) - (20 + 4\sqrt2) = 17.4254\ldots - 25.6568\ldots = -8.2313\ldots$ This is not $-25.6568\ldots$, because the value of $C$ is not zero.
:::

::: answer chk:dlwt-proof
1. With $\alpha_1 = 0$, $\alpha_2 = 2$ and $l = 1$ we have $D_1 = -2$, $D_2 = 2$, $D = -4$ and $b = -2$. The proof avoids the prime $2$ only.
2. The exponent $\alpha_1 = 0$ is fixed by both automorphisms of $\mathbb{Q}(\sqrt2)$, so $J_1$ is. The other automorphism sends $\alpha_2$ to $\alpha_3$ and $J_2$ to $J_3 \neq J_2$.
3. In @eq:dlwt-permutation. There $\beta_k$ is replaced by $\beta_{\tau(k)}$, so that the sum for $J_i$ becomes the sum for $J_{\tau(i)}$.
:::

::: answer chk:dlwt-consequences
1. The first and the last one. The formal sum of the last one is $\frac{1}{4i}([2i] - [-2i])$. The second number is $1$ and the third one is $3$.
2. No. The number $\pi^2$ is transcendental, so the exponents $\pm i\pi^2$ are not algebraic.
3. The chord $1 = 2\sin\frac s2$ gives $s = \frac\pi3$ or $s = \frac{5\pi}{3}$. The radius and the chord are algebraic, so $s$ is transcendental by @prop:dlwt-arcs. This is Lindemann's theorem again.
:::

::: answer chk:dlwt-e-functions
1. Here $a_{2k} = (-1)^k$ and $a_{2k+1} = 0$. All $a_n$ are integers of absolute value at most $1$, and $\cos'' + \cos = 0$.
2. For $k = 2$ we get $a_4 = \frac{1}{16}\binom42 = \frac38$. Test: $\frac38 \cdot \frac{1}{4!} = \frac{1}{64} = \frac{1}{(2!)^2 2^4}$.
3. The value of each $f_i$ at $0$ is the algebraic number $a_0$. So the values at $0$ are never algebraically independent.
:::

::: answer chk:dlwt-schanuel
1. Two of $1$, $\sqrt2$, $e$, $e^{\sqrt2}$ are algebraically independent. The first two are algebraic, so these two are $e$ and $e^{\sqrt2}$. This is known, by @thm:dlwt-independence.
2. The numbers $i\pi$, $2i\pi$, $-1$, $1$ are all algebraic over $\mathbb{Q}(\pi)$. So no two of them are algebraically independent, and the conjecture without this condition is false.
3. The number $\log\pi$ is real and not $0$, so $i\pi$ and $\log\pi$ are linearly independent. Two of $i\pi$, $\log\pi$, $-1$, $\pi$ are algebraically independent. So $\pi$ and $\log\pi$ are, and in particular $\log\pi$ is transcendental.
:::

## Exercises

::: solution exr:dlwt-cube-root
The conjugates are the roots of $x^3 - 2$. From $\prod(x - \gamma) = x^3 - 2$ we get $\prod(1 + \gamma e) = 1 + e\sum\gamma + e^2(\gamma_1\gamma_2 + \gamma_1\gamma_3 + \gamma_2\gamma_3) + e^3\gamma_1\gamma_2\gamma_3$, where $\gamma_1, \gamma_2, \gamma_3$ are the three roots. The sum and the sum of the products of two roots are $0$, and the product of all three is $2$. So the result is $1 + 2e^3$.
:::

::: solution exr:dlwt-log-two
Let $w = \log2$, so $w \neq 0$ and $e^w - 2e^0 = 0$. If $w$ is algebraic, then the exponents $w$ and $0$ are distinct algebraic numbers, and the coefficients $1$ and $-2$ are not zero. This contradicts @thm:dlwt-linear.
:::

::: solution exr:dlwt-arctan
Let $\alpha = \arctan2$. Then $\alpha \neq 0$ and $\tan\alpha = 2$. If $\alpha$ is algebraic, then $\tan\alpha$ is transcendental by @cor:dlwt-functions, but $2$ is not.
:::

::: solution exr:dlwt-formal-product
The six terms are $[0] - [1] + [2]$ and $[1] - [2] + [3]$. The terms with the exponents $1$ and $2$ cancel, and the product is $[0] + [3]$. This is the identity $(1 + y)(1 - y + y^2) = 1 + y^3$ with $y = [1]$.
:::

::: solution exr:dlwt-pi-twice
If $\pi$ is algebraic, then so are $i\pi$ and $-i\pi$. First, $e^{i\pi} + e^0 = 0$ is a relation with the distinct exponents $i\pi$ and $0$. Second, $\sin\pi = 0$ gives $e^{i\pi} - e^{-i\pi} = 0$, a relation with the distinct exponents $i\pi$ and $-i\pi$. Each one contradicts the theorem.
:::

::: solution exr:dlwt-pairs
If $a + b\sqrt2 = 0$ with rational $a$, $b$, then $a = b = 0$, because $\sqrt2$ is irrational. So $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$, and @thm:dlwt-independence applies. The three numbers are not algebraically independent. The square of the last one is $e \cdot e^{\sqrt2}$, so they satisfy $x_3^2 - x_1x_2 = 0$.
:::

::: solution exr:dlwt-arc-end
The other end is $(\cos s, \sin s)$, or $(\cos s, -\sin s)$ if the arc runs in the negative direction. Since $s \neq 0$ is algebraic, $\cos s$ and $\sin s$ are transcendental by @cor:dlwt-functions. An arc with $s > 2\pi$ is allowed here, because the argument does not use an upper bound for $s$.
:::

::: solution exr:dlwt-hyperbolic
The numbers $\sinh\alpha$ and $\cosh\alpha$ are the values of $\frac12([\alpha] - [-\alpha])$ and $\frac12([\alpha] + [-\alpha])$. Since $\alpha \neq -\alpha$, these formal sums have nonzero exponents, and the values are transcendental by @prop:dlwt-decide. In particular $\cosh\alpha \neq 0$, so $\tanh\alpha$ is defined. If $\beta = \tanh\alpha$ is algebraic, then $(1 - \beta)e^\alpha - (1 + \beta)e^{-\alpha} = 0$. The coefficients have the difference $(1 - \beta) - (-(1 + \beta)) = 2$, so they are not both zero. This contradicts @thm:dlwt-linear.
:::

::: solution exr:dlwt-tan-fixed
Let $x \neq 0$ be a solution. If $x$ is algebraic, then $\tan x$ is transcendental by @cor:dlwt-functions. But $\tan x = x$ is algebraic, a contradiction.
:::

::: solution exr:dlwt-order-products
For real $r > 0$ the numbers $\operatorname{Re}(rz) = r\operatorname{Re}z$ and $\operatorname{Im}(rz) = r\operatorname{Im}z$ keep all comparisons. For the second claim add $-z - w$ to both sides of $z \prec w$ and use part 2 of @lem:dlwt-order.

Exactly the real $u > 0$ have the property. Suppose that $u$ has it. From $0 \prec i$ we get $0 \prec ui$, and from $-ni \prec 1$ for every integer $n$ we get $-nui \prec u$. Write $u = a + bi$. Then $ui = -b + ai$. The first condition says $b < 0$, or $b = 0$ and $a > 0$. The second one says that $nb \leq a$ for every integer $n$, so $b = 0$. Hence $u = a > 0$.
:::

::: solution exr:dlwt-pair-three
Here $f_1(x) = (x - \sqrt2)^2(x + \sqrt2)^3$. With $a = 2\sqrt2$ we have
$$ f_1(\sqrt2 + y) = y^2(a + y)^3 = a^3y^2 + 3a^2y^3 + 3ay^4 + y^5, \qquad f_1(-\sqrt2 + y) = y^3(y - a)^2 = a^2y^3 - 2ay^4 + y^5 . $$
As $a^2 = 8$ and $a^3 = 16\sqrt2$, this gives
$$ F_1(\sqrt2) = 2 \cdot 16\sqrt2 + 6 \cdot 24 + 24 \cdot 6\sqrt2 + 120 = 264 + 176\sqrt2, \qquad F_1(-\sqrt2) = 48 - 96\sqrt2 + 120 = 168 - 96\sqrt2 . $$
So $J_1 = -(432 + 80\sqrt2)$ and $J_2 = -(432 - 80\sqrt2)$. The product is $N = 432^2 - 2 \cdot 80^2 = 173824$, and $N/(2!)^2 = 43456 = 3 \cdot 14485 + 1$. On the other side $D_1 = 2\sqrt2$ and $D_2 = -2\sqrt2$, so $D = -8$, $b = 1$, and $(-1)^2 \cdot (-8)^3 = -512 = 3 \cdot (-171) + 1$. Both are $1$ modulo $3$.
:::

::: solution exr:dlwt-omega
For $x \leq 0$ the left side is at most $0$. On $x > 0$ the function $xe^x$ is increasing, with the limit $0$ at $0$ and the value $e > 1$ at $1$. So there is exactly one solution, $x = 0.5671\ldots$ If it is algebraic, then $xe^x - e^0 = 0$ is a relation with the distinct exponents $x$ and $0$ and with nonzero algebraic coefficients. This contradicts @thm:dlwt-linear.
:::

::: solution exr:dlwt-e-coefficients
For $\sin\beta z$ we have $a_{2k+1} = (-1)^k\beta^{2k+1}$ and $a_{2k} = 0$. If $l\beta$ is an algebraic integer and $h \geq 1$ is at least $\operatorname{house}(\beta)$, then the houses are at most $h^n$, and $l^n$ is a common denominator up to the index $n$. Both conditions hold.

For $\sum z^n$ we have $a_n = n!$. Since $n! \geq (n/e)^n$, this is greater than $n^{n/2}$ for large $n$, and condition 2 fails.

For $\sum z^n/(n!)^2$ we have $a_n = 1/n!$. Condition 2 holds. But if $da_n = d/n!$ is an integer, then $d \geq n!$, and this is greater than $n^{n/2}$ for large $n$. So condition 3 fails.
:::

::: solution exr:dlwt-log-independent
If $a\log2 + b\log3 = 0$ with rational $a$, $b$, multiply by a common denominator. Then $2^a3^b = 1$ with integers, so $a = b = 0$ by unique factorization. So $z_1 = \log2$ and $z_2 = \log3$ are linearly independent over $\mathbb{Q}$. By the conjecture two of $\log2$, $\log3$, $2$, $3$ are algebraically independent, and these must be $\log2$ and $\log3$.
:::

::: solution exr:dlwt-polynomial-value
Write $P(\alpha, y) = \sum_jp_jy^j$ with algebraic $p_j$, not all zero. Then $P(\alpha, e^\alpha)$ is the value of the formal sum $A = \sum_jp_j[j\alpha]$. The exponents $j\alpha$ are distinct, because $\alpha \neq 0$. So $A \neq 0$, and the value is not zero by @thm:dlwt-linear.

By @prop:dlwt-decide the value is algebraic exactly if only the exponent $0$ occurs, that is, if $p_j = 0$ for all $j \geq 1$. So it is algebraic exactly if the polynomial $P(\alpha, y)$ is constant.
:::

::: solution exr:dlwt-tower
Take $z_1 = 1$ and $z_2 = e$. They are linearly independent over $\mathbb{Q}$, because $e$ is irrational. Two of the numbers $1$, $e$, $e$, $e^e$ are algebraically independent, and all are in $\mathbb{Q}(e, e^e)$. So $e$ and $e^e$ are algebraically independent.

Now take $z_1 = 1$, $z_2 = e$, $z_3 = e^e$. A linear relation between them with rational coefficients is a polynomial relation between $e$ and $e^e$. By the first part it is zero, so they are linearly independent. Three of the numbers $1$, $e$, $e^e$, $e$, $e^e$, $e^{e^e}$ are algebraically independent, and all are in the field generated by $e$, $e^e$ and $e^{e^e}$. So these three are algebraically independent.
:::

::: solution exr:dlwt-linear-form
Let $\eta = a_0 + a_1e + a_2e^2$. We may suppose that $a_0 \neq 0$. If $a_0 = 0$, then $\lvert\eta\rvert \geq \lvert\eta\rvert/e = \lvert a_1 + a_2e\rvert$, and if also $a_1 = 0$, then $\lvert\eta\rvert \geq e^2$. So a bound for forms with first coefficient not $0$ gives a bound for all.

*The fractions.* Let $p > 2$ be a prime with $p \nmid a_0$, and let $Q$, $P_1$, $P_2$ be the integers of @prop:dliu-hermite-fractions for $m = 2$ and $s = p$. Then
$$ Q\eta = (a_0Q + a_1P_1 + a_2P_2) + a_1(Qe - P_1) + a_2(Qe^2 - P_2) . $$
The number in the first bracket is an integer. Modulo $p$ it is $a_0Q \equiv a_02^p \not\equiv 0$. So its absolute value is at least $1$. By part 3 of the proposition the rest is at most
$$ H(e + 2e^2)\frac{2^{3p-1}}{(p-1)!} \leq \frac{9H \cdot 8^p}{(p-1)!} , $$
because $e + 2e^2 < 18$. Suppose that $18H \cdot 8^p \leq (p-1)!$. Then the rest is at most $\frac12$, and $\lvert\eta\rvert \geq 1/(2\lvert Q\rvert)$.

*The size of $Q$.* The polynomial $x^{p-1}(x-1)^p(x-2)^p$ has the degree $3p - 1$, and the sum of the absolute values of its coefficients is at most $2^p3^p$. So $\lvert Q\rvert \leq \lvert F(0)\rvert \leq (3p)!\,6^p \leq (3p)^{3p}6^p$.

*The choice of $p$.* Let $X = \max(\log H, 200)$. From $(p-1)! \geq \frac1p(p/e)^p$ we see that $18H \cdot 8^p \leq (p-1)!$ follows from
$$ p(\log p - 1 - \log8) \geq \log H + \log(18p) . $$
For $p \geq X$ we have $\log p > 5.29$ and $1 + \log8 < 3.08$. So the left side is at least $2.2p$. Also $\log(18p) \leq p$ and $\log H \leq p$, so the inequality holds. We need a prime $p > X$ that does not divide $a_0$. The product of the different primes that divide $a_0$ is at most $H$, so the sum of their logarithms is at most $\log H \leq X$. By @thm:cheb-bounds there are at least $c_1n/\log n$ primes up to $n$ with $c_1 > 0$. At least half of them are greater than $\sqrt n$ if $n$ is large, and then their logarithms have a sum of at least $\frac14c_1n$. By @prop:cheb-primorial the primes up to $X$ have logarithms with the sum at most $X\log4$. So there is an absolute constant $c_2$ such that the primes in $(X, c_2X]$ have logarithms with a sum greater than $X$. Not all of them divide $a_0$. Take such a prime $p$.

*The bound.* We have $p \leq c_2X$, so $\log(2\lvert Q\rvert) \leq 3p\log(3p) + p\log6 + \log2 \leq c_3X\log X$. The quotient of $X\log X$ and $\log H \cdot \log\log H$ is bounded for $H \geq 3$, because $\log\log 3 > 0$. So
$$ \lvert\eta\rvert \geq \frac{1}{2\lvert Q\rvert} \geq e^{-c\log H\log\log H} = H^{-c\log\log H} . $$
All constants can be computed. Popken proved a better bound, in which the exponent stays bounded for $H \to \infty$ [@popken1929].
:::

::: solution exr:dlwt-lean
The first claim is a lemma on products of monomials. The second one needs an instance: Mathlib knows that a vector space over $\mathbb{Q}$ has the property "some sum of two exponents is reached only once". This is what @lem:dlwt-no-zero-divisors proves with the order.

```lean
import Mathlib.Algebra.Group.UniqueProds.VectorSpace
import Mathlib.Algebra.MonoidAlgebra.NoZeroDivisors
import Mathlib.Analysis.Complex.Basic

open AddMonoidAlgebra in
example (z w : ℂ) :
    (single z 1 * single w 1 : AddMonoidAlgebra ℂ ℂ) = single (z + w) 1 := by
  rw [single_mul_single, one_mul]

example (a b : AddMonoidAlgebra ℂ ℂ) (ha : a ≠ 0) (hb : b ≠ 0) :
    a * b ≠ 0 :=
  mul_ne_zero ha hb
```
:::
