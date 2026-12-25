---
title: Solutions
---

## Check yourself

::: answer chk:dliu-opening
1. It is $\frac{110001}{10^6}$, the sum of the first three terms. The error is the rest of the series, $10^{-24} + 10^{-120} + \dots$, so it is a little larger than $10^{-24}$.
2. An irrational algebraic number of degree $d$ has $\mu(\xi) \leq d$ by the theorem. So the degree $2$ is excluded, and so is the degree $1$, because a rational number has $\mu = 1$. Nothing is said about the degrees from $3$ on.
3. Only for $(0, 0)$. If $a_0 + a_1\xi_1 = 0$ with $a_1 \neq 0$, then $\xi_1$ would be rational, and $a_1 = 0$ gives $a_0 = 0$.
:::

::: answer chk:dliu-set
1. The definition of a Liouville number asks for $0 < \lvert\xi - p/q\rvert$. With the centers each rational number would belong to all $U_n$.
2. An interval contains a rational number, and a rational number $a/b$ satisfies $\lvert\frac ab - \frac pq\rvert \geq \frac{1}{bq}$ for all $p/q \neq \frac ab$, so it is not a Liouville number. The second reason: an interval has positive measure.
3. Yes to both. For three numbers apply the theorem to $x - L$. For a difference write $x = u + v = u - (-v)$. If $v$ is a Liouville number, then $-v$ is one.
:::

::: answer chk:dliu-measure
1. It takes the least $n$ with $r^{n(1-\varepsilon)} \leq \frac{1}{2q}$. For large $q$ this $n$ is greater than $n_0$, and there the lower bound $r^{n(1+\varepsilon)}$ of $\lvert l_n\rvert$ is positive.
2. $\mu(\xi) \leq 1 + \frac{\log1000}{\log10} = 4$.
3. Let $\lvert\sqrt2 - p/q\rvert < 1$. Then $\lvert\sqrt2 + p/q\rvert < 2\sqrt2 + 1 < 4$. The product of the two numbers is $\lvert2q^2 - p^2\rvert/q^2 \geq 1/q^2$, because $\sqrt2$ is irrational. So the error is greater than $\frac{1}{4q^2}$. If the error is at least $1$, this is true too. So $c = \frac14$ works.
:::

::: answer chk:dliu-hermite
1. $F(x) = x^2 + 2x + 2$, and $I(t) = 2e^t - t^2 - 2t - 2$.
2. Here $f(x) = x - 1$ and $F(x) = x$. So $Q = 0$ and $P_1 = 1$, and $Qe - P_1 = -1$. The bound in part 3 is $e$. A small $s$ gives nothing useful.
3. For $m = 2$ we have $Q \equiv 2^s$ modulo $s$. So $s \nmid Q$ exactly if $s \nmid 2^s$, that is, if $s$ has an odd prime factor. If $s$ is a power of $2$, then $s \mid Q$.
:::

::: answer chk:dliu-e
1. The condition $p > m$ gives $p \nmid m!$, and $p > \lvert a_0\rvert$ gives $p \nmid a_0$. Both are used in "$N$ is not $0$".
2. Divide by $e$. The new relation $a_1 + a_2e + \dots + a_me^{m-1} = 0$ has the constant term $a_1 \neq 0$. If $m = 1$, then it says $a_1 = 0$, which is false.
3. Yes. A relation for $e^2$ is a relation for $e$ with only even powers. So $e^2$ is not algebraic.
:::

::: answer chk:dliu-pi
1. The empty subset has the sum $0$, so $A \geq 1$. The integer $J/(p-1)!$ is $-A\,l^{np-1}h(0)^p$ modulo $p$. For $A = 0$ this would be $0$, and nothing would follow.
2. Step 3. The number $F(i\pi)$ is only a polynomial in $i\pi$ with integer coefficients. It is in general not an integer. The symmetric sum over all $\beta_j$ is one.
3. Both are transcendental. If $\sqrt\pi$ is algebraic, then its square $\pi$ is. If $\pi^2 + \pi = a$ is algebraic, then $\pi$ is a root of $x^2 + x - a$. Its coefficients are algebraic, so its roots are algebraic.
:::

::: answer chk:dliu-zeta-two
1. In Case 2 of the proof of @lem:dliu-sequence the fraction $p/q$ is equal to $a_n/b_n$. Then only a lower bound of the form keeps $\zeta(2)$ away from $p/q$. The limit gives a lower and an upper bound with the same base $\delta$.
2. We expand $(1-2x)(1-y) = 1 - y - 2x + 2xy$. The integrals of $1$, $y$, $x$ and $xy$, each divided by $1 - xy$, are $\zeta(2)$, $1$, $1$ and $\zeta(2) - 1$. So $I_1 = \zeta(2) - 1 - 2 + 2(\zeta(2) - 1) = 3\zeta(2) - 5$.
3. The integer forms have the size $e^{-(\Lambda-D)n(1+o(1))}$ with $D = 2 \cdot 1.1056$. They tend to $0$ only if $D < \Lambda = 2.4060\ldots$
:::

::: answer chk:dliu-classes
1. It is an A-number. Liouville's theorem gives $\mu(\xi) \leq 2$, and $\mu(\xi) \geq 2$ holds for each irrational number. So $w_1(\xi) = 2 - 1 = 1$.
2. No. We have $w_1(\pi) = \mu(\pi) - 1 \leq 48.4$. This says nothing about the polynomials of higher degree.
3. No. If $L + e$ were a root of $R \neq 0$ with integer coefficients, then $P(x, y) = R(x + y)$ would be a polynomial equation between $L$ and $e$. Then both would be in the same class. But $L$ is a U-number and $e$ is an S-number.
:::

## Exercises

::: solution exr:dliu-digits
Take $2L = \sum_{k \geq 1}2 \cdot 10^{-k!}$. Cut the sum after $k = n$. This gives a fraction with the denominator $q = 10^{n!}$. The error is positive and less than $3 \cdot 10^{-(n+1)!}$. Since $(n+1)! = n \cdot n! + n!$, this is $3 \cdot 10^{-n!}q^{-n} < q^{-n}$. This holds for each $n \geq 1$, so $2L$ is a Liouville number.
:::

::: solution exr:dliu-linear
With the identity: $F(x) = x + 1$, so $I(t) = e^tF(0) - F(t) = e^t - t - 1$. Directly, by parts:
$$ \int_0^te^{t-u}u\,du = \bigl[-e^{t-u}u\bigr]_0^t + \int_0^te^{t-u}\,du = -t + (e^t - 1) . $$
:::

::: solution exr:dliu-e-squared
Suppose that $e^2 = a/b$ with positive integers $a$ and $b$. Take $m = 2$ and a prime $s = p$ with $p > 2$ and $p > a$. Let $N = bP_2 - aQ$. By part 1 of the proposition $p \mid P_2$, and by part 2 $Q \equiv 2^p$ modulo $p$. So $N \equiv -a2^p \not\equiv 0$, and $N \neq 0$. But $N = b(P_2 - Qe^2)$, because $a = be^2$. By part 3 this tends to $0$ for $p \to \infty$. For a large $p$ we get $0 < \lvert N\rvert < 1$, a contradiction.
:::

::: solution exr:dliu-shift
Let $\xi \in \mathcal{L}$, and let $a$ and $b \geq 1$ be integers. Let $N \geq 1$. Choose $n \geq N + N\log_2b$ and a fraction with $q \geq 2$ and $0 < \lvert\xi - p/q\rvert < q^{-n}$. Then
$$ \Bigl\lvert\Bigl(\xi + \frac ab\Bigr) - \frac{bp + aq}{bq}\Bigr\rvert = \Bigl\lvert\xi - \frac pq\Bigr\rvert < q^{-n} \leq (bq)^{-N} , $$
because $q^{n-N} \geq 2^{N\log_2b} = b^N$. The denominator $bq$ is at least $2$, and the error is not $0$. So $\xi + \frac ab$ is a Liouville number.
:::

::: solution exr:dliu-tree
For a sequence $c = (c_1, c_2, \dots)$ of numbers $c_k \in \{1, 2\}$ let $\xi_c = \sum_kc_k10^{-k!}$. These sequences are the infinite paths of a tree: at the level $k$ each path goes left ($1$) or right ($2$). As in @exr:dliu-digits, the cut after $k = n$ has a positive error less than $3 \cdot 10^{-(n+1)!} < q^{-n}$. So each $\xi_c$ is a Liouville number.

Different paths give different numbers, because the decimals of $\xi_c$ are only $0, 1, 2$, and a number has at most one expansion without a tail of digits $9$. Suppose that $c^{(1)}, c^{(2)}, \dots$ is a list of all paths. Let $c_k = 3 - c^{(k)}_k$. This path differs from the $k$th path at the level $k$, so it is not in the list. Hence the set of paths is uncountable, and so is $\mathcal{L}$.
:::

::: solution exr:dliu-product
Let $x > 0$. The map $t \mapsto x/t$ is a homeomorphism of $(0, \infty)$. The set $G = \mathcal{L} \cap (0, \infty)$ is the intersection of the sets $U_n \cap (0, \infty)$, which are open and dense in $(0, \infty)$. The map sends them to dense open sets, so $\{x/t : t \in G\}$ is also a countable intersection of dense open subsets of $(0, \infty)$. By Baire's theorem for the open interval $(0, \infty)$, which is homeomorphic to $\mathbb{R}$, the two sets have a common point $u$. Then $u$ and $v = x/u$ are Liouville numbers, and $uv = x$.
:::

::: solution exr:dliu-rational-powers
Suppose that $e^{a/b}$ is rational. Then so is its $b$th power, and $e^a = C/D$ with positive integers $C$ and $D$. For a prime $p$ let $f(x) = x^{p-1}(x-a)^p$. By @lem:dliu-hermite-identity
$$ N = \frac{C\,F(0) - D\,F(a)}{(p-1)!} = \frac{D\,I(a)}{(p-1)!} . $$
By @lem:dliu-factorials $p!$ divides $F(a)$. Also $F(0)/(p-1)!$ is an integer that is $(-a)^p$ modulo $p$, as in the proof of @prop:dliu-hermite-fractions. So $N \equiv C(-a)^p$ modulo $p$, and $N \neq 0$ if $p > a$ and $p > C$. On $[0, a]$ we have $\lvert f\rvert \leq a^{2p-1}$, so $\lvert N\rvert \leq Da\,e^aa^{2p-1}/(p-1)!$. This tends to $0$ for $p \to \infty$, a contradiction.
:::

::: solution exr:dliu-degree-two
Let $g(x) = x(x-1)(x-2)$. With $x = 1 + y$ it is $y^3 - y$, and on $[-1, 1]$ its largest absolute value is at $y^2 = \frac13$. It is $M = \frac{2}{3\sqrt3} = 0.3849\ldots$ For $m = 2$ and $s = p$ the function is $f = g^{p-1} \cdot (x-1)(x-2)$, and $0 \leq \lvert(x-1)(x-2)\rvert \leq 2$ on $[0, 2]$. So $\lvert f\rvert \leq 2M^{p-1}$ there.

Let $N = a_0Q + a_1P_1 + a_2P_2$, and suppose that $a_0 + a_1e + a_2e^2 = 0$. As in @eq:dliu-e-small, but with this better bound of $\lvert f\rvert$,
$$ \lvert N\rvert \leq 10(e + 2e^2)\,\frac{2M^{p-1}}{(p-1)!} . $$
The first factor is less than $175$. The right side is less than $0.33$ for $p = 5$ and less than $0.002$ for $p = 7$. So $N = 0$ in both cases. But $N \equiv a_02^p$ modulo $p$, where $p > m = 2$. Since $0 < \lvert a_0\rvert \leq 10$, the number $a_0$ is not divisible by $35$. So one of the primes $5$ and $7$ does not divide $a_0$, and for this prime $N \neq 0$. This is a contradiction.
:::

::: solution exr:dliu-sine
Suppose that $\sin1$ is algebraic. Then $\cos1 = \sqrt{1 - \sin^21}$ is algebraic, and so is $e^i = \cos1 + i\sin1$. So there is a relation $\sum_{k=0}^{m}a_ke^{ik} = 0$ with integers $a_k$. We have $m \geq 1$, and as in the proof of @thm:dliu-e we may take $a_0 \neq 0$.

For a prime $p$ with $p > m$ and $p > \lvert a_0\rvert$ let
$$ f(x) = x^{p-1}\prod_{k=1}^{m}(x - ik)^p, \qquad Q = \frac{F(0)}{(p-1)!}, \qquad P_k = \frac{F(ik)}{(p-1)!} . $$
The coefficients of $f$ are Gaussian integers. The proof of @lem:dliu-factorials works for them and for the points $ik$. So $Q$ and $P_k$ are Gaussian integers, $p$ divides each $P_k$, and $Q$ is $\bigl((-i)^mm!\bigr)^p$ plus a multiple of $p$. Hence $N = a_0Q + \sum_ka_kP_k$ is $a_0(-i)^{mp}(m!)^p$ plus a multiple of $p$ in $\mathbb{Z}[i]$. If $p$ divided $N$, then $p$ would divide the integer $a_0(m!)^p$, because $(-i)^{mp}$ is a unit. This is false, so $N \neq 0$. The number $\lvert N\rvert^2$ is a positive integer, and so $\lvert N\rvert \geq 1$.

On the other side $N = \sum_ka_k(P_k - Qe^{ik}) = -\sum_ka_kI(ik)/(p-1)!$. On the segment from $0$ to $ik$ each linear factor of $f$ is at most $m$ in absolute value. By @lem:dliu-hermite-identity $\lvert I(ik)\rvert \leq ke^km^{(m+1)p-1}$. So $\lvert N\rvert$ is less than $1$ for a large prime $p$, a contradiction.
:::

::: solution exr:dliu-chebyshev-quotient
By @thm:cheb-legendre-formula the exponent of a prime $p$ in the quotient is $\sum_{k \geq 1}s(30n/p^k)$ with
$$ s(x) = \lfloor x\rfloor - \Bigl\lfloor\frac x2\Bigr\rfloor - \Bigl\lfloor\frac x3\Bigr\rfloor - \Bigl\lfloor\frac x5\Bigr\rfloor + \Bigl\lfloor\frac x{30}\Bigr\rfloor . $$
The number $\lfloor x/i\rfloor$ counts the multiples of $i$ up to $x$. So we get $s(x) = \sum_{j \leq x}\varepsilon_j$ with the signs of the proof of @lem:dliu-lcm. The nonzero signs alternate and start with $1$, and one period from $1$ to $30$ has the sum $0$. So $s(x)$ is $0$ or $1$ for each $x > 0$. All exponents are at least $0$, and the quotient is an integer.
:::

::: solution exr:dliu-maximum
Let $w$ be the function. It is positive in the open square. For $y < 1$ we have $1 - xy \geq 1 - y$, so $w \leq x(1-x)y \leq 1 - x$, and also $w \leq x$. By symmetry $w \leq 1 - y$ and $w \leq y$. So $w$ tends to $0$ at the boundary, also at the corner $(1, 1)$. Hence $w$ has a maximum in the open square, and it is a critical point.

The partial derivatives of $\log w$ are
$$ \frac1x - \frac{1}{1-x} + \frac{y}{1-xy}, \qquad \frac1y - \frac{1}{1-y} + \frac{x}{1-xy} . $$
Multiply the first one by $x(1-x)(1-xy)$. It is $0$ exactly if $(1-2x)(1-xy) + xy(1-x) = 0$, that is, $1 - 2x + x^2y = 0$. In the same way $1 - 2y + xy^2 = 0$. The difference is $(x-y)(xy - 2) = 0$, and $xy < 1$, so $x = y$. Then $x^3 - 2x + 1 = (x-1)(x^2 + x - 1) = 0$, and the only solution in $(0, 1)$ is $v_0 = \frac{\sqrt5-1}{2}$. With $1 - v_0 = v_0^2$ and $1 - v_0^2 = v_0$ the value is $v_0^2(1-v_0)^2/(1-v_0^2) = v_0^6/v_0 = v_0^5$.
:::

::: solution exr:dliu-binomial-sum
Let $c_j = (-1)^j\binom nj\binom{n+j}j$, so $P_n(x) = \sum_jc_jx^j$. By @eq:dliu-legendre $P_n(1-x) = (-1)^nP_n(x)$, because $x^n(1-x)^n$ does not change and each derivative brings a factor $-1$. The $j$th derivative at $x = 0$ gives $(-1)^jP_n^{(j)}(1) = (-1)^nj!\,c_j$. On the other hand $P_n^{(j)}(1)/j! = \sum_kc_k\binom kj$. So
$$ \sum_{k=0}^{n}(-1)^k\binom nk\binom{n+k}k\binom kj = (-1)^{n+j}c_j = (-1)^n\binom nj\binom{n+j}j . $$
Choose $k$ things from $n$ things of one kind and $k$ of another kind. This gives $\binom{n+k}k = \sum_j\binom nj\binom k{k-j} = \sum_j\binom nj\binom kj$. Hence
$$ \sum_{k=0}^{n}(-1)^{n+k}\binom nk\binom{n+k}k^2 = \sum_{j=0}^{n}\binom nj(-1)^n\sum_{k=0}^{n}(-1)^k\binom nk\binom{n+k}k\binom kj = \sum_{j=0}^{n}\binom nj^2\binom{n+j}j = b_n . $$
:::

::: solution exr:dliu-pi-and-e
Suppose that $\pi + e$ and $\pi e$ are both algebraic. The polynomial $x^2 - (\pi+e)x + \pi e = (x - \pi)(x - e)$ then has algebraic coefficients. So its roots are algebraic. But $\pi$ is transcendental by @thm:dliu-pi. Hence at least one of the two numbers is transcendental. The proof does not say which one.
:::

::: solution exr:dliu-two-bases
We change the proof of @lem:dliu-sequence. For a given $\varepsilon \in (0, \frac12)$ and $n \geq n_0$ we have $s^{n(1+\varepsilon)} \leq \lvert l_n\rvert \leq r^{n(1-\varepsilon)}$ and $\lvert b_n\rvert \leq R^{n(1+\varepsilon)}$. So $\xi$ is irrational as before. For a large $q$ let $n$ be the least integer with $r^{n(1-\varepsilon)} \leq \frac{1}{2q}$. In Case 1
$$ \lvert b_n\rvert\Bigl\lvert\xi - \frac pq\Bigr\rvert \geq \frac{1}{2q} \geq r^{n(1-\varepsilon)} \geq s^{n(1+\varepsilon)} , $$
and in Case 2 the left side is $\lvert l_n\rvert \geq s^{n(1+\varepsilon)}$. So in both cases $\lvert\xi - p/q\rvert \geq (s/R)^{n(1+\varepsilon)}$. Put $\lambda = \frac{\log R + \log(1/s)}{\log(1/r)}$, so that $s/R = r^{\lambda}$. By @eq:dliu-least-n $r^n > r(2q)^{-1/(1-\varepsilon)}$. Hence
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert \geq r^{n\lambda(1+\varepsilon)} > c\,q^{-\lambda(1+\varepsilon)/(1-\varepsilon)} $$
with $c > 0$ that does not depend on $p/q$. For $\varepsilon \to 0$ we get $\mu(\xi) \leq \lambda$. For $s = r$ this is the lemma.
:::

::: solution exr:dliu-log-two
*The value.* Let $J_k = \int_0^1\frac{x^k}{1+x}\,dx$. Then $J_0 = \log2$ and $J_k = \frac1k - J_{k-1}$. So $(-1)^kJ_k$ is $\log2$ minus a sum of fractions $\pm\frac1i$ with $i \leq k$. Hence
$$ I_n = \int_0^1\frac{P_n(x)}{1+x}\,dx = B_n\log2 - A_n, \qquad B_n = \sum_{k=0}^{n}\binom nk\binom{n+k}k, \qquad d_nA_n \in \mathbb{Z} . $$

*The size.* Integrate by parts $n$ times. The boundary terms are $0$, and the $n$th derivative of $\frac{1}{1+x}$ is $(-1)^nn!\,(1+x)^{-n-1}$. The two signs cancel, and
$$ I_n = \int_0^1\Bigl(\frac{x(1-x)}{1+x}\Bigr)^n\frac{dx}{1+x} . $$
The function in parentheses has its maximum on $[0, 1]$ where $1 - 2x - x^2 = 0$, that is, at $x = \sqrt2 - 1$. Its value there is $(\sqrt2-1)^2 = 3 - 2\sqrt2$. As in the proof of @thm:dliu-beukers, $I_n^{1/n} \to 3 - 2\sqrt2$.

*The denominators.* For $t > 1$ we have
$$ B_n = \sum_{k=0}^{n}\binom nkt^k \cdot \binom{n+k}kt^{-k} \leq (1+t)^n\Bigl(1 - \frac1t\Bigr)^{-n-1} . $$
For $t = 1 + \sqrt2$ the quotient $\frac{t(1+t)}{t-1}$ is $(1+\sqrt2)^2 = 3 + 2\sqrt2$. So $B_n \leq 2(3 + 2\sqrt2)^n$, because $1 - \frac1t = 2 - \sqrt2 > \frac12$.

*The lemma.* Let $\Lambda_2 = \log(3+2\sqrt2) = 1.7627\ldots$ and $D_2 = 1.1056$. By @lem:dliu-lcm the integers $k_n = \lceil e^{D_2n}/d_n\rceil$ satisfy $k_nd_n = e^{D_2n(1+o(1))}$. The numbers $k_nd_nB_n$ and $k_nd_nA_n$ are integers. So @lem:dliu-sequence applies with $r = e^{-(\Lambda_2-D_2)}$ and $R = e^{\Lambda_2+D_2}$, and
$$ \mu(\log2) \leq 1 + \frac{\Lambda_2+D_2}{\Lambda_2-D_2} = 5.36\ldots < 5.37 . $$
:::

::: solution exr:dliu-e-not-liouville
Since $e$ is irrational, $\mu(e) \geq 2$. For $\mu(e) \leq 2$ we use the case $m = 1$ and write $Q_s$ and $P_s$ for the integers of the order $s$.

*The forms.* Let $l_s = Q_se - P_s = \frac{1}{(s-1)!}\int_0^1e^{1-u}u^{s-1}(u-1)^s\,du$. The integrand does not change its sign, and $1 \leq e^{1-u} \leq e$. The integral of $u^{s-1}(1-u)^s$ is $\frac{(s-1)!\,s!}{(2s)!}$. So with $\eta_s = \frac{s!}{(2s)!}$
$$ \eta_s \leq \lvert l_s\rvert \leq e\,\eta_s . $$

*The denominators.* We have $Q_s = \frac{1}{(s-1)!}\sum_{j=0}^{s}(s-1+j)!\binom sj(-1)^{s-j}$ by @lem:dliu-factorials. So $\lvert Q_s\rvert \leq 2^s\frac{(2s-1)!}{(s-1)!}$.

*The argument of the lemma.* Let $p/q$ be a fraction, and let $s$ be the least integer with $s \geq 2$ and $e\,\eta_s \leq \frac{1}{2q}$. We consider $q$ so large that $s \geq 3$. Then $e\,\eta_{s-1} > \frac{1}{2q}$. Put $G = 1/\eta_{s-1} = \frac{(2s-2)!}{(s-1)!}$, so $G < 2eq$. We have $Q_s \neq 0$, because otherwise $P_s = -l_s$ would be an integer strictly between $-1$ and $1$ and not $0$. As in the proof of @lem:dliu-sequence, in both cases $\lvert Q_s\rvert\lvert e - p/q\rvert \geq \eta_s$: in Case 1 it is at least $\frac{1}{2q} \geq e\,\eta_s$, and in Case 2 it is $\lvert l_s\rvert$. Now
$$ \frac{1}{\eta_s} = \frac{(2s)!}{s!} = 2(2s-1)G, \qquad \lvert Q_s\rvert \leq 2^s(2s-1)G , $$
and therefore
$$ \Bigl\lvert e - \frac pq\Bigr\rvert \geq \frac{1}{2^{s+1}(2s-1)^2G^2} . $$
The number $G$ is the product of the $s - 1$ integers from $s$ to $2s - 2$, so $G \geq s^{s-1}$. For each $\varepsilon > 0$ the quotient $2^{s+1}(2s-1)^2/G^{\varepsilon}$ tends to $0$ for $s \to \infty$. So it is bounded, and with $G < 2eq$ the error is at least $c\,q^{-2-\varepsilon}$. Here $c > 0$ depends only on $\varepsilon$. By @prop:dliu-measure-exponent $\mu(e) \leq 2 + \varepsilon$ for each $\varepsilon > 0$.
:::

::: solution exr:dliu-least-prime
The function `LeastPrime` of the package `examples/T8/hermite` goes through the primes $p$ with $p > m$ and $p > \lvert a_0\rvert$. It takes the first one for which the right side of @eq:dliu-e-small is less than $1$. The factorial is computed through its logarithm.

| Polynomial | $m$ | Least prime |
| --- | --- | --- |
| $x^2 - 3x + 1$ | $2$ | $29$ |
| $3x - 8$ | $1$ | $11$ |
| $7x - 19$ | $1$ | $23$ |
| $x^2 - 2x - 2$ | $2$ | $29$ |

For $3x - 8$ and $7x - 19$ the bound is small much earlier. There the condition $p > \lvert a_0\rvert$ decides.
:::

::: solution exr:dliu-lean
The function $G(u) = -e^{t-u}F(u)$ has the derivative $e^{t-u}(F(u) - F'(u)) = e^{t-u}f(u)$, because $F = f + F'$. The fundamental theorem of calculus gives $G(t) - G(0)$.

```lean
import Mathlib.Algebra.Polynomial.SumIteratedDerivative
import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Topology.Algebra.Polynomial

example (f : Polynomial ℝ) (t : ℝ) :
    ∫ u in (0 : ℝ)..t, Real.exp (t - u) * f.eval u =
      Real.exp t * f.sumIDeriv.eval 0 - f.sumIDeriv.eval t := by
  have hF (u : ℝ) :
      f.sumIDeriv.eval u = f.eval u + f.sumIDeriv.derivative.eval u := by
    rw [← Polynomial.eval_add, ← Polynomial.sumIDeriv_eq_self_add]
  have hG : ∀ u ∈ Set.uIcc 0 t,
      HasDerivAt (fun u => -(Real.exp (t - u) * f.sumIDeriv.eval u))
        (Real.exp (t - u) * f.eval u) u := by
    intro u _
    have he : HasDerivAt (fun u => Real.exp (t - u)) (Real.exp (t - u) * -1) u :=
      ((hasDerivAt_id u).const_sub t).exp
    refine (he.mul (f.sumIDeriv.hasDerivAt u)).neg.congr_deriv ?_
    rw [hF u]
    ring
  have hc : Continuous fun u => Real.exp (t - u) * f.eval u :=
    (Real.continuous_exp.comp (continuous_const.sub continuous_id)).mul
      (Polynomial.continuous f)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hG (hc.intervalIntegrable 0 t)]
  simp
  ring
```
:::
