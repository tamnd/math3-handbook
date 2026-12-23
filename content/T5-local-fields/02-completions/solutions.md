---
title: Solutions
---

## Check yourself

::: answer chk:lcmp-opening
1. Let $y_4 = 1 + 4t + 6t^2 + 4t^3$. The coefficient of $t^4$ in $y_4^2$ is $2 \cdot 4 \cdot 4 + 6 \cdot 6 = 68 = 5$ in $\mathbb{F}_7$. So $2s = -5 = 2$ and $s = 1$.
2. The square of $(1 + t)^4$ is $(1 + t)^8 = (1 + t)(1 + t)^7 = (1 + t)(1 + t^7)$, since the seventh power is additive in characteristic 7. This is $1 + t$ modulo $t^7$. The coefficients of $(1 + t)^4$ are $1, 4, 6, 4, 1$, and then $0, 0$ up to $t^6$. Each step of the rule has exactly one solution. So these are the first seven coefficients of $\sqrt{1 + t}$.
3. At the first step already. The unknown $s$ occurs in the form $2s$, and $2 = 0$ in $\mathbb{F}_2$. The equation is $0 = c$, where $c$ is the coefficient of the error. For $1 + t$ it is $0 = 1$, with no solution. In general a square in $\mathbb{F}_2[[t]]$ contains only even powers of $t$.
:::

::: answer chk:lcmp-completion
1. $\lvert 50 \rvert = \frac{1}{25}$, and $\lvert x - 50 \rvert < \lvert 50 \rvert$. So $\lvert x \rvert = \frac{1}{25}$.
2. By @prop:lcmp-invariants with $c = 9$ the ring is isomorphic to $\mathbb{Z}_3/9\mathbb{Z}_3$. It has nine elements, the classes of $0, 1, \ldots, 8$.
3. Yes. Let $L$ be the completion. The closure of $\mathbb{Q}$ in $L$ is $\mathbb{Q}_7$, by @prop:lcmp-extension. The polynomial $x^2 - 2$ has two roots in $\mathbb{Q}_7$, so the root $\sqrt 2 \in L$ is one of them. Hence $\mathbb{Q}(\sqrt 2) \subseteq \mathbb{Q}_7$, and $\mathbb{Q}_7$ is complete, so it is closed in $L$. It contains a dense subfield of $L$, so $L = \mathbb{Q}_7$.
:::

::: answer chk:lcmp-series
1. The sum is $\frac{1}{1 - 5} = -\frac14$, and the digits are $1, 1, 1, 1$.
2. Yes. Take $a_0 = 1$, $a_1 = 2$ and all other terms 0. The sum is 3. The formula for the absolute value of the sum needs that the largest term occurs once.
3. Use @cor:lcmp-product with $a_n = b_n = x^n$. The inner sum has $n + 1$ terms $x^n$, so the right side is $\sum_{n \geq 0} (n + 1)x^n$. The left side is $\frac{1}{(1 - x)^2}$ by @eq:lcmp-geometric.
:::

::: answer chk:lcmp-expansion
1. For $S = \{0, 1, 2, 3, 4\}$ the first digit is 3, and $x_1 = \frac15(-2 - 3) = -1$. The digit of $-1$ is 4, and the next element is $\frac15(-1 - 4) = -1$ again. So the digits are $3, 4, 4, 4, \ldots$ For $S = \{-2, -1, 0, 1, 2\}$ they are $-2, 0, 0, \ldots$
2. In $S = \{1, 2, 3, 4, 5\}$ the class 0 has the representative 5. The element 5 is $1 \cdot 5 + 0$, and $0 = 5 + 4 \cdot 5 + 4 \cdot 5^2 + \cdots$ So 5 has the expansion $1 \cdot 5 + 5 \cdot 5^2 + 4 \cdot 5^3 + 4 \cdot 5^4 + \cdots$ with $m = 1$. It has another one with $m = 0$, namely $5 + 5 \cdot 5 + 4 \cdot 5^2 + 4 \cdot 5^3 + \cdots$ Two expansions belong to one element, and $m$ is not determined by $x$.
3. $t^3 = t \cdot t^2 = t(P - 1) = -t + tP$. The digits are $2t$, $t$ and then 0.
:::

::: answer chk:lcmp-laurent
1. At 0: $\frac{1}{t(t - 1)} = -\frac1t \cdot \frac{1}{1 - t} = -\sum_{i \geq -1} t^i$. At infinity put $u = \frac1t$. Then $\frac{1}{t^2(1 - u)} = \frac{u^2}{1 - u} = u^2 + u^3 + u^4 + \cdots$
2. No. The sequence has infinitely many entries 1, and the gaps between them are $1, 3, 5, 7, \ldots$ In a sequence that is periodic from some place on the gaps are bounded. By @prop:lcmp-rational the series is not in $\mathbb{F}_2(t)$.
3. In $\mathbb{F}_3$ the coefficients are $1, -1, 1, -1, \ldots$ So the element is $\frac{1}{1 + t}$.
:::

::: answer chk:lcmp-local-fields
1. The first is, since it is $\mathbb{F}_5((\frac1t))$. The second is $\mathbb{Q}((t))$. Its residue field $\mathbb{Q}$ is infinite, so it is not locally compact. The third is not complete: it is dense in $\mathbb{F}_5((t))$ and not equal to it. So it is not locally compact.
2. In the choice of $a \neq 0$ with $\lvert a \rvert \leq r$. For the trivial absolute value and $r < 1$ no such $a$ exists.
3. $\lvert 50 \rvert_K = \frac{1}{25}$. Since $t^3 - t = -t(1 - t^2)$ and $1 - t^2$ is a unit, $\lvert t^3 - t \rvert_K = \lvert t \rvert_K = \frac13$.
:::

::: answer chk:lcmp-units
1. $\frac{18}{25} = 3^2 \cdot \frac{2}{25} = (-3)^2 \cdot \frac{2}{25}$. The unit is the same for both, because the exponent is even.
2. It is $q - 1$, the number of elements of $k^\times$. The reduction $U_K \to k^\times$ is surjective with the kernel $U_K^{(1)}$.
3. It is closed: each of the open sets $5^nU_K$, which cover $\mathbb{Q}_5^\times$, contains exactly one element of the group. It is not open, since it contains no $U_K^{(n)}$.
:::

::: answer chk:lcmp-global
1. Let $a = \sqrt[3]{2}$. Then $\lvert a \rvert^3 = \lvert 2 \rvert$, and $\lvert 2 \rvert$ generates the value group of $\mathbb{Q}$. So the class of $\lvert a \rvert$ has the order 3 in the quotient of the value groups, and $e$ is divisible by 3. With $ef \leq 3$ we get $e = 3$ and $f = 1$.
2. It is not a finite extension of $\mathbb{Q}$, since $t$ is not algebraic over $\mathbb{Q}$. It has characteristic 0, so it is not an extension of $\mathbb{F}_q(t)$. The completion at $t$ is $\mathbb{Q}((t))$, and its residue field is infinite.
3. The absolute value of $K$ is trivial too. Both value groups are $\{1\}$, so $e = 1$. The residue fields are $L$ and $K$, so $f = n$.
:::

::: answer chk:lcmp-computing
1. Since $7 \equiv 1 \pmod 3$, we start with $w = 1$. For $n = 2$ we get $1 \cdot (2 - 7) = -5 \equiv 4 \pmod 9$. For $n = 4$ we get $4(2 - 28) = -104 \equiv 58 \pmod{81}$. Check: $7 \cdot 58 = 406 = 1 + 5 \cdot 81$. The digits of 58 are $1, 1, 0, 2$.
2. Six, since $2^5 < 50 \leq 2^6$.
3. Step 2 finds no $w$, because $uw \equiv 0$ for all $w$. The program returns an error.
:::

## Exercises

::: solution exr:lcmp-digits
Use the rule @eq:lcmp-digit-step. For $x_0 = \frac17$ the digit $s$ satisfies $7s \equiv 1 \pmod 5$, so $s = 3$ and $x_1 = \frac15\bigl(\frac17 - 3\bigr) = -\frac47$. All further elements are $\frac a7$ with an integer $a$, and the digit is the $s$ with $7s \equiv a \pmod 5$. The numerators and digits are
$$ \begin{array}{c|cccccc} a & 1 & -4 & -5 & -1 & -3 & -2 \\ \hline s & 3 & 3 & 0 & 2 & 1 & 4 \end{array} $$
where the next numerator is $\frac15(a - 7s)$. The first six digits of $\frac17$ are $3, 3, 0, 2, 1, 4$. For $-1$ the digit is 4, and $\frac15(-1 - 4) = -1$ again. So all digits are 4.
:::

::: solution exr:lcmp-series-coefficients
The coefficients satisfy $a_n = a_{n - 1} + a_{n - 3}$ in $\mathbb{F}_2$, with $a_0 = 1$ and $a_n = 0$ for $n < 0$. So $a_1 = 1$, $a_2 = 1$, $a_3 = a_2 + a_0 = 0$, $a_4 = a_3 + a_1 = 1$, $a_5 = a_4 + a_2 = 0$. The first six are $1, 1, 1, 0, 1, 0$. Then $a_6 = a_5 + a_3 = 0$, $a_7 = a_6 + a_4 = 1$, $a_8 = a_7 + a_5 = 1$ and $a_9 = a_8 + a_6 = 1$. The three coefficients $a_7, a_8, a_9$ are equal to $a_0, a_1, a_2$, and three coefficients determine all later ones. So 7 is a period. The smallest period divides 7, and it is not 1. So the period is 7.
:::

::: solution exr:lcmp-residue-field
The polynomial $P$ has no root in $\mathbb{F}_2$, so it is irreducible. By @prop:lcmp-invariants the residue field is $\mathbb{F}_2[t]/(P)$, a field with four elements. The polynomials $0, 1, t, t + 1$ are a set of representatives. Division by $P$ gives $t^3 = (t + 1)P + 1$, since $(t + 1)(t^2 + t + 1) = t^3 + 1$. The digits of $t^3$ are $1, t + 1$ and then 0. By @def:lcmp-normalized with $q = 4$ we have $\lvert P \rvert_K = \frac14$.
:::

::: solution exr:lcmp-which-converge
By @prop:lcmp-series only the terms count.

(a) The valuation of $\frac{3^n}{n^2}$ is $n - 2v_3(n)$, and $v_3(n) \leq \log_3 n$. It goes to infinity, and the series converges.

(b) We show $2^{3^n} = -1 + 3^{n + 1}u_n$ with an integer $u_n$. For $n = 0$ take $u_0 = 1$. If it holds for $n$, then with $h = 3^{n + 1}u_n$ the cube is $(-1 + h)^3 = -1 + 3h - 3h^2 + h^3$, and $3h$, $3h^2$ and $h^3$ are divisible by $3^{n + 2}$. So the terms go to 0, and the series converges.

(c) The absolute value of $\frac{1}{n(n + 1)}$ is at least 1, so the series diverges. In $\mathbb{R}$ the same series converges, with the sum 1.
:::

::: solution exr:lcmp-exponential
By Legendre's formula (@thm:cheb-legendre-formula) $v_p(n!) = \frac{n - s_p(n)}{p - 1}$, where $s_p(n)$ is the sum of the digits of $n$ in base $p$. So for $n \geq 1$
$$ v_p\Bigl( \frac{p^n}{n!} \Bigr) = n - \frac{n - s_p(n)}{p - 1} > n \cdot \frac{p - 2}{p - 1} . $$
For odd $p$ this goes to infinity, so the terms go to 0 and the series converges. For $p = 2$ the valuation is $s_2(n)$. It is 1 for all $n = 2^j$. So the terms do not go to 0, and the series diverges.
:::

::: solution exr:lcmp-product
Let $a_n \to 0$. There is $N$ with $\lvert a_n \rvert < 1$ for $n > N$. Then $\lvert 1 + a_n \rvert = 1$, so $\lvert P_n \rvert = \lvert P_N \rvert$ for all $n \geq N$. Now $P_n - P_{n - 1} = P_{n - 1}a_n$ has the absolute value $\lvert P_N \rvert \lvert a_n \rvert$ for $n > N$, which goes to 0. By @prop:lcmp-series the series $P_0 + \sum_{n \geq 1} (P_n - P_{n - 1})$ converges, and its partial sums are the $P_n$. The limit $P$ has $\lvert P \rvert = \lvert P_N \rvert \neq 0$.

Conversely let $P_n \to P \neq 0$. Then $1 + a_n = \frac{P_n}{P_{n - 1}} \to \frac PP = 1$, and $a_n \to 0$.
:::

::: solution exr:lcmp-density
Cut the expansion of $y$ after the digit of $2^{N - 1}$. This gives a rational number $y'$ with $\lvert y - y' \rvert_2 \leq 2^{-N}$. Choose $M$ with $\frac{2^N}{3^M} < \varepsilon$. For integers $j$ the numbers $y' + \frac{2^Nj}{3^M}$ are equally spaced on the real line, with a distance less than $\varepsilon$. So one of them, $r$, has $\lvert r - x \rvert < \varepsilon$. Since 3 is a unit in $\mathbb{Z}_2$, we have $\lvert r - y' \rvert_2 \leq 2^{-N}$, and $\lvert r - y \rvert_2 \leq 2^{-N}$ follows.

For the numbers in the exercise take $y' = 0$ and $M = 4$. With $j = 10$ we get $r = \frac{80}{81}$. Then $\lvert r - 1 \rvert = \frac{1}{81} < \frac{1}{10}$, and $\lvert r \rvert_2 = \frac{1}{16} \leq \frac18$.
:::

::: solution exr:lcmp-compact-subgroup
The function $\lvert x \rvert$ is continuous on $H$, so it is bounded on this compact set. Suppose that $x \in H$ has $\lvert x \rvert \neq 1$. Then $\lvert x \rvert > 1$ or $\lvert x^{-1} \rvert > 1$, and $x^{-1} \in H$. The powers of this element are in $H$, and their absolute values are not bounded. This is a contradiction. So $\lvert x \rvert = 1$ for all $x \in H$, and $H \subseteq U_K$. For a local field $U_K$ itself is compact by @prop:lcmp-units.
:::

::: solution exr:lcmp-index
Let $S$ be a set of representatives with $0 \in S$. It has $q$ elements. The sums $s_0 + s_1\pi + \cdots + s_{n - 1}\pi^{n - 1}$ with $s_i \in S$ represent each class modulo $\pi^n$ exactly once. To see this, let $x \in \mathcal{O}_K$. The digits from @eq:lcmp-digit-step give such a sum in the class of $x$, by @eq:lcmp-digits. Part 3 of @thm:lcmp-expansion, applied in $\hat K$, shows that different sums are in different classes. So there are $q^n$ classes.

Let $K$ be a local field and $x = \pi^nu$ with $n \geq 0$ and a unit $u$. Then $x\mathcal{O}_K = \pi^n\mathcal{O}_K$, and the index is $q^n = \lvert x \rvert_K^{-1}$.
:::

::: solution exr:lcmp-not-isomorphic
1. Let $\zeta \in \mathbb{Q}_p$ be a root of unity. Then $\lvert \zeta \rvert_p = 1$. The class of $\zeta$ modulo $p$ has an order that divides $p - 1$, so $\eta = \zeta^{p - 1}$ is in $U_K^{(1)}$ for $K = \mathbb{Q}_p$. We show $\eta = 1$. Otherwise a power of $\eta$ has a prime order $r$. Write it as $1 + h$ with $0 < \lvert h \rvert_p \leq \frac1p$. Then
$$ 0 = (1 + h)^r - 1 = rh + \binom r2h^2 + \cdots + h^r . $$
If $r \neq p$, the first term has the absolute value $\lvert h \rvert_p$, and all others have at most $\lvert h \rvert_p^2 < \lvert h \rvert_p$. If $r = p$, the first term has $\frac1p\lvert h \rvert_p$. The middle terms have a factor $p$ in the binomial coefficient, so they have at most $\frac1p\lvert h \rvert_p^2$. The last one has $\lvert h \rvert_p^p \leq p^{-(p - 1)}\lvert h \rvert_p < \frac1p\lvert h \rvert_p$, since $p \geq 3$. In both cases exactly one term is the largest, so the sum is not 0. This is a contradiction.

2. Let both primes be odd, and suppose that the fields are isomorphic. By @prop:padl-roots-of-unity the solutions of $x^{l - 1} = 1$ in $\mathbb{Q}_l$ are a group with $l - 1$ elements. A finite subgroup of the multiplicative group of a field is cyclic. So $\mathbb{Q}_l$, and also $\mathbb{Q}_p$, contains a root of unity of order $l - 1$. By part 1, $l - 1$ divides $p - 1$. In the same way $p - 1$ divides $l - 1$, so $p = l$, a contradiction.

Now let $p = 2$ and let $l$ be odd. An isomorphism would give an isomorphism of $\mathbb{Q}_2^\times$ modulo squares to $\mathbb{Q}_l^\times$ modulo squares. By @prop:padl-squares these groups have 8 and 4 elements.
:::

::: solution exr:lcmp-infinite-algebraic
The absolute value of $L$ is nontrivial and nonarchimedean, so $L$ is a local field by @thm:lcmp-locally-compact. Let $\Pi$ be a uniformizer of $L$ and $\pi$ one of $K$. Then $\lvert \pi \rvert = \lvert \Pi \rvert^e$ with an integer $e \geq 1$. The residue field $\ell$ of $L$ is finite, so it has a finite degree $f$ over $k$. Let $x_1, \ldots, x_f \in \mathcal{O}_L$ represent a basis of $\ell$ over $k$, and let $S$ be a set of representatives for $K$ with $0 \in S$. Then the sums $\sum_i s_ix_i$ with $s_i \in S$ are a set $S'$ of representatives for $L$, and $0 \in S'$.

For $n \geq 0$ write $n = me + j$ with $0 \leq j < e$, and put $\Pi_n = \pi^m\Pi^j$. Then $\lvert \Pi_n \rvert = \lvert \Pi \rvert^n$. Let $z \in \mathcal{O}_L$. As in the proof of @thm:lcmp-expansion we find $c_n \in S'$ with $z - \sum_{n < N} c_n\Pi_n \in \Pi^N\mathcal{O}_L$ for all $N$: the class of the quotient of this difference by $\Pi_N$ gives the next $c_N$. So $z = \sum c_n\Pi_n$. Write $c_n = \sum_i s_{ni}x_i$. By @lem:lcmp-double-series we may change the order, and
$$ z = \sum_{i = 1}^f \sum_{j = 0}^{e - 1} \Bigl( \sum_{m \geq 0} s_{me + j, \, i} \, \pi^m \Bigr) x_i\Pi^j . $$
The inner series converge in $K$, since $K$ is complete. So the $ef$ elements $x_i\Pi^j$ generate the vector space $L$ over $K$: for $z \in L$ some $\pi^mz$ is in $\mathcal{O}_L$. Hence $L$ is a finite extension of $K$. An infinite algebraic extension is not finite, so it is not locally compact.
:::

::: solution exr:lcmp-transcendental
Suppose that $g(x) = 0$ with $g(Y) = \sum_{j = 0}^d c_jY^j$, where $d \geq 1$ and $c_d \neq 0$. We may take $c_j \in k[t]$, after multiplication by a common denominator. Let $C$ be the largest degree of the $c_j$. Let $x_n = \sum_{i = 1}^n t^{i!}$, a polynomial of degree $n!$. Then $g(x_n)$ is a polynomial in $t$ of degree at most $d \cdot n! + C$, or it is 0.

On the other side $x - x_n$ is divisible by $t^{(n + 1)!}$ in $k[[t]]$. The difference $g(x) - g(x_n) = -g(x_n)$ is divisible by $x - x_n$, so $t^{(n + 1)!}$ divides $g(x_n)$. For large $n$ we have $(n + 1)! = (n + 1) \cdot n! > d \cdot n! + C$. Then $g(x_n) = 0$. So $g$ has infinitely many different zeros $x_n$ in the field $k(t)$, and $g = 0$. This is a contradiction.

Let $k$ be finite or countable. Then $k(t)$ is countable, and so is the set of the polynomials over $k(t)$. Each of them that is not 0 has finitely many zeros. So only countably many elements of $k((t))$ are algebraic over $k(t)$. But $k((t))$ contains one element for each sequence of digits 0 and 1, and the set of these sequences is not countable.
:::

::: solution exr:lcmp-no-subsequence
1. Choose $x_1, x_2, \ldots \in \mathcal{O}_K$ in different residue classes. Then $\lvert x_i - x_j \rvert = 1$ for $i \neq j$, so no subsequence is a Cauchy sequence. Define $g(x) = n$ for $x \in x_n + \mathfrak{m}_K$, and $g(x) = 0$ for the other $x \in \mathcal{O}_K$. The classes modulo $\mathfrak{m}_K$ are open, and $g$ is constant on each of them. So $g$ is continuous, and it is not bounded.

2. The set of the values $\lvert x \rvert$ with $x \in \mathfrak{m}_K$ has no largest element. Otherwise the proof of @thm:lcmp-locally-compact shows that the valuation is discrete. Let $s \leq 1$ be the supremum of this set. Choose $x_n \in \mathfrak{m}_K$ with $0 < \lvert x_1 \rvert < \lvert x_2 \rvert < \cdots$ and $\lvert x_n \rvert \to s$. For $i < j$ we have $\lvert x_i - x_j \rvert = \lvert x_j \rvert \geq \lvert x_1 \rvert > 0$. So no subsequence is a Cauchy sequence. Let $g(x) = \lvert x \rvert$ for $x \in \mathfrak{m}_K$ and $g(x) = 0$ for $\lvert x \rvert = 1$. Since $\mathfrak{m}_K$ is open and closed, $g$ is continuous. Its supremum is $s$, and $s$ is not a value of $g$.
:::

::: solution exr:lcmp-finite-index
1. Let $H$ be a subgroup of finite index $m$. The group $K/H$ has $m$ elements, so $mx \in H$ for all $x \in K$, that is, $mK \subseteq H$. The characteristic is 0, so $m \neq 0$ in the field $K$ and $mK = K$. Hence $H = K$.

2. For $n \geq 1$ let $H_n$ be the set of the series $\sum a_it^i$ with $a_n = 0$. It is the kernel of the homomorphism $\sum a_it^i \mapsto a_n$ onto $\mathbb{F}_q$, so it has the index $q$. It contains the open subgroup $t^{n + 1}\mathbb{F}_q[[t]]$. So it is a union of cosets of an open subgroup, and it is open. The groups $H_n$ are different, since $t^n \in H_m$ for $m \neq n$ and $t^n \notin H_n$.
:::

::: solution exr:lcmp-closed-subgroups
Let $H$ be a closed subgroup of $\mathbb{Z}_p$, let $h \in H$ and $a \in \mathbb{Z}_p$. Choose integers $a_n \to a$. Then $a_nh \in H$, since $H$ is a group. Also $a_nh \to ah$, and $H$ is closed, so $ah \in H$. Hence $H$ is an ideal. If $H \neq 0$, let $h \in H$ have the smallest valuation $n$ in $H$. Then $h = p^nu$ with a unit $u$, and $H = p^n\mathbb{Z}_p$. So the closed subgroups are 0 and the groups $p^n\mathbb{Z}_p$ with $n \geq 0$. All of them are closed.

In $\mathbb{F}_p[[t]]$ the set $\mathbb{F}_p$ of the constants is a finite subgroup, so it is closed. It is not an ideal, since $t \cdot 1$ is not a constant. The integers are dense in $\mathbb{Z}_p$. In $\mathbb{F}_p[[t]]$ the multiples of 1 are only the $p$ constants, and the proof stops there.
:::

::: solution exr:lcmp-rational-exponents
1. Let $x, y \in K$ be different from 0, with the smallest exponents $a = v(x)$ and $b = v(y)$. The coefficient of $t^s$ in $xy$ is the sum of the products for the pairs $(r, r')$ in the two supports with $r + r' = s$. Then $r \leq s - b$ and $r' \leq s - a$, so there are finitely many pairs. In the same way finitely many pairs have $r + r' < B$, so $xy \in K$. The rules of a commutative ring follow as for polynomials. The product of the lowest terms is not 0, so $v(xy) = v(x) + v(y)$, and $v(x + y) \geq \min(v(x), v(y))$.

*Complete.* Let $(x_n)$ be a Cauchy sequence. For each bound $B$ the coefficients of all $t^r$ with $r < B$ are the same in all $x_n$ with $n \geq N(B)$. Let $a_r$ be the final coefficient of $t^r$. Below $B$ the sum $x = \sum a_rt^r$ agrees with $x_{N(B)}$, so $x \in K$, and $x_n \to x$.

*Field.* Let $x \neq 0$. Then $x = at^r(1 - h)$ with $a \in k^\times$ and $\lvert h \rvert < 1$. The series $\sum h^n$ converges, since $K$ is complete, and its sum is $(1 - h)^{-1}$. So $x$ has an inverse.

The value group is the set of the $c^{-r}$ with $r \in \mathbb{Q}$, and it is dense. The elements with $v(x) \geq 0$ form $\mathcal{O}_K$, and $x \mapsto a_0$ is a homomorphism of $\mathcal{O}_K$ onto $k$ with the kernel $\mathfrak{m}_K$.

2. Take $x = \sum_{n \geq 1} t^{n + 1/n}$. The exponents go to infinity. The denominator of $n + \frac1n$ is $n$, and all exponents in $k((t^{1/m}))$ have denominators that divide $m$.

3. Let $A$ and $B$ be the supports. Suppose that infinitely many different pairs $(a_i, b_i)$ in $A \times B$ have the same sum $s$. Then the $a_i$ are different. The set of the $a_i$ has a smallest element, the rest of the set has one too, and so on. So we can choose infinitely many of the pairs and number them such that $a_1 < a_2 < \cdots$ Then the $b_i = s - a_i$ are strictly decreasing, and the set of them has no smallest element. This is a contradiction. So each coefficient of the product is a finite sum.

The support of the product lies in $A + B$. If this set were not well-ordered, there would be a strictly decreasing sequence $a_i + b_i$. The sequence $(a_i)$ has a subsequence with $a_{i_1} \leq a_{i_2} \leq \cdots$: take an index with the smallest value, then one with the smallest value among the later indices, and so on. Along it the $b_i$ are strictly decreasing, a contradiction.

4. The exponents $-\frac{1}{p^n}$ increase to 0, so the support is well-ordered. It has infinitely many elements below 0, so $y \notin K$. For $N \geq 1$ let $y = y_N + z_N$, where $y_N$ is the sum of the terms with $n \leq N$. Then $y^p = y_N^p + z_N^p$ in characteristic $p$, and $y_N^p = \sum_{n = 1}^N t^{-1/p^{n - 1}}$. The exponents in $z_N$ are at least $-\frac{1}{p^{N + 1}}$, so those in $z_N^p$ are at least $-\frac{1}{p^N}$. So for each exponent $s < 0$ the coefficient of $t^s$ in $y^p$ is the one in $\frac1t + y$, as a large $N$ shows. For $s \geq 0$ both coefficients are 0, since all exponents in $y$ and in $y^p$ are negative. Hence $y^p = \frac1t + y$.
:::

::: solution exr:lcmp-thousand-digits
The program `Inverse` of @sec:lcmp-computing needs 10 rounds. The test `TestThousandDigits` in `examples/T5/completion` checks these values and the products.

| | digits 0 to 9 | digits 995 to 999 | digits equal to 0 |
| --- | --- | --- | --- |
| $\frac1x$ in $\mathbb{Z}_7$ | 1, 6, 0, 6, 6, 0, 5, 2, 4, 0 | 6, 5, 6, 5, 5 | 135 |
| $\frac1y$ in $\mathbb{F}_7[[t]]$ | 1, 6, 1, 6, 0, 1, 5, 3, 4, 1 | 0, 3, 4, 0, 4 | 142 |

The first difference is at the place 2. Both inverses start with $1 - \pi + \pi^2$ modulo $\pi^3$. For $\pi = t$ this is $1 + 6t + t^2$. For $\pi = 7$ it is $1 + 6 \cdot 7$, since $-7 + 49 = 6 \cdot 7$. If each digit were equally likely, we would expect about $\frac{1000}{7} \approx 143$ zeros. Both counts are near this number.
:::

::: solution exr:lcmp-lean
Mathlib has the statement for sums in any order, `NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero`. It asks that the terms go to 0 along the filter `cofinite`: for each neighborhood of 0 only finitely many terms lie outside. On $\mathbb{N}$ this filter is `atTop`. The instances find that the additive group of $K$ is nonarchimedean and complete. A summable family has a sum, and the partial sums over `Finset.range n` go to it.

```lean
import Mathlib

open Filter Topology

example {K : Type*} [NormedField K] [IsUltrametricDist K] [CompleteSpace K]
    (a : ℕ → K) (h : Tendsto a atTop (𝓝 0)) :
    ∃ s, Tendsto (fun n => ∑ i ∈ Finset.range n, a i) atTop (𝓝 s) := by
  have hs : Summable a := by
    apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
    rwa [Nat.cofinite_eq_atTop]
  exact ⟨∑' i, a i, hs.hasSum.tendsto_sum_nat⟩
```
:::
