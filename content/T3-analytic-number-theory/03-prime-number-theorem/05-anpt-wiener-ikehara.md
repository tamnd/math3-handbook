---
title: Without the bound A(x) = O(x)
---

For the primes, Chebyshev's bound gives $A(x) = O(x)$ before the proof starts. For other sequences you may not have such a bound. Here is one.

Write $n$ as a product of factors $\ge 2$, where the order of the factors counts. For $n = 12$ the products are $12$, $2 \cdot 6$, $6 \cdot 2$, $3 \cdot 4$, $4 \cdot 3$, $2 \cdot 2 \cdot 3$, $2 \cdot 3 \cdot 2$ and $3 \cdot 2 \cdot 2$. There are 8. Let $h(n)$ be this number, with $h(1) = 1$ for the product without factors. The products with $k$ factors have the Dirichlet series $(\zeta(s) - 1)^k$, so
$$ \sum_{n = 1}^\infty \frac{h(n)}{n^s} = \sum_{k = 0}^\infty (\zeta(s) - 1)^k = \frac{1}{2 - \zeta(s)} , $$ {#eq:anpt-ordered-series}
as long as $\lvert \zeta(s) - 1 \rvert < 1$. The first pole on the real axis from the right is at the point $\rho = 1.728647\ldots$ with $\zeta(\rho) = 2$. So we expect sums of the size $x^\rho$. But how do you see in advance that $\sum_{n \le x} h(n) = O(x^\rho)$?

The theorem of Wiener and Ikehara needs no bound for $A(x)$, and it asks less of the function on the line.

::: theorem thm:anpt-wiener-ikehara (Wiener-Ikehara theorem)
Let $A \colon [1, \infty) \to [0, \infty)$ be a function that does not decrease. Suppose that the integral $F(s) = s \int_1^\infty A(x)\, x^{-s - 1}\, dx$ converges for $\sigma > 1$, and that there is a constant $c$ such that $F(s) - \frac{c}{s - 1}$ extends to a continuous function on the set of all $s$ with $\sigma \ge 1$. Then $\frac{A(x)}{x} \to c$ for $x \to \infty$.
:::

This is the **Wiener-Ikehara theorem** [@ikehara1931; @wiener1932]. If $A(x) = \sum_{n \le x} a_n$ with $a_n \ge 0$, then $F(s) = \sum a_n n^{-s}$ by @prop:ands-integral-formula. We state the theorem as a fact, and a proof is in [@montgomeryvaughan2007, Section 8.3]. We prove the case in which the continuation is smoother. This case is enough for all uses in this book.

::: proposition prop:anpt-ikehara-smooth (The smooth case)
Let $A$, $F$ and $c$ be as in @thm:anpt-wiener-ikehara, and let $G(s) = F(s) - \frac{c}{s - 1}$ for $\sigma > 1$. Suppose that $G$ is $C^1$ up to the line. This means that there are two continuous functions on the closed half-plane $\sigma \ge 1$, one equal to $G$ and one equal to $G'$ for $\sigma > 1$. Then $\frac{A(x)}{x} \to c$ for $x \to \infty$.
:::

If $G$ extends to a holomorphic function on an open set that contains the closed half-plane, then it is $C^1$ up to the line.

The proof has the following plan. We look at $B(u) = A(e^u)\, e^{-u}$ and take a weighted mean of $B$ near a point $y$. The weight is a narrow peak whose Fourier integral uses only the values $\lvert t \rvert \le 2\lambda$. Then the behavior of $G$ on a bounded piece of the line gives the limit of the mean. At the end $A$ does not decrease, so $B$ cannot differ much from its means.

::: proof
*The peak.* For $\lambda > 0$ and real $y$ let
$$ K_\lambda(y) = \frac12 \int_{-2\lambda}^{2\lambda} \Big( 1 - \frac{\lvert t \rvert}{2\lambda} \Big)\, e^{ity}\, dt = \frac{\sin^2(\lambda y)}{\lambda y^2} , \qquad K_\lambda(0) = \lambda . $$ {#eq:anpt-peak}
The second form follows by one integration by parts, and it shows that $K_\lambda(y) \ge 0$. With $w(v) = \frac{\sin^2 v}{v^2}$ the substitution $v = \lambda y$ gives $\int_{-\infty}^\infty K_\lambda(y)\, dy = \int_{-\infty}^\infty w(v)\, dv = I$, where $0 < I < \infty$. The value of $I$ will not matter.

*Step 1. A formula for $\delta > 0$.* First we need a weak bound for $A$. For $\eta > 0$ and $x \ge 1$
$$ F(1 + \eta) \ge (1 + \eta) \int_x^\infty A(v)\, v^{-2 - \eta}\, dv \ge A(x)\, x^{-1 - \eta} , $$
because $A(v) \ge A(x)$ for $v \ge x$. So $A(x) = O_\eta(x^{1 + \eta})$, and $B(u) = O_\eta(e^{\eta u})$ for $u \ge 0$. Let $\delta > 0$, let $t$ be real, and let $s = 1 + \delta + it$. The substitution $x = e^u$ gives
$$ g_\delta(t) = \int_0^\infty (B(u) - c)\, e^{-\delta u - itu}\, du = \frac{F(s)}{s} - \frac{c}{s - 1} = \frac{G(s) - c}{s} . $$ {#eq:anpt-g-delta}
Fix a real $y$. Multiply by $\frac12 \big( 1 - \frac{\lvert t \rvert}{2\lambda} \big)\, e^{ity}$ and integrate over $\lvert t \rvert \le 2\lambda$. For the part of the integral with $u \le U$ we may change the order of the two integrals (@thm:fubini-box). The part with $u > U$ is $O_\delta(e^{-\delta U/2})$ for all $t$, by the weak bound with $\eta = \frac\delta2$. So we can let $U \to \infty$, and
$$ \int_0^\infty (B(u) - c)\, e^{-\delta u}\, K_\lambda(y - u)\, du = \frac12 \int_{-2\lambda}^{2\lambda} \Big( 1 - \frac{\lvert t \rvert}{2\lambda} \Big)\, e^{ity}\, g_\delta(t)\, dt . $$ {#eq:anpt-smooth-delta}

*Step 2. The limit $\delta \to 0$.* We write $G(1 + it)$ for the continuous extension of $G$, and $g_0(t) = \frac{G(1 + it) - c}{1 + it}$. A continuous function on a compact rectangle is uniformly continuous. So $g_\delta \to g_0$ uniformly for $\lvert t \rvert \le 2\lambda$, and the right side of @eq:anpt-smooth-delta tends to the same integral with $g_0$. On the left $c \int_0^\infty e^{-\delta u} K_\lambda(y - u)\, du \to c \int_0^\infty K_\lambda(y - u)\, du$, since $K_\lambda$ has a finite integral. So $\int_0^\infty B(u)\, e^{-\delta u} K_\lambda(y - u)\, du$ has a finite limit $\ell$. Its integrand is $\ge 0$ and grows when $\delta$ decreases. So for each $U$ the integral of $B(u) K_\lambda(y - u)$ over $[0, U]$ is at most $\ell$, and the integral over $[0, \infty)$ converges and is equal to $\ell$. We have shown
$$ \int_0^\infty (B(u) - c)\, K_\lambda(y - u)\, du = \frac12 \int_{-2\lambda}^{2\lambda} \Big( 1 - \frac{\lvert t \rvert}{2\lambda} \Big)\, e^{ity}\, g_0(t)\, dt . $$ {#eq:anpt-smooth-zero}

*Step 3. The limit $y \to \infty$.* Let $k(t) = \big( 1 - \frac{\lvert t \rvert}{2\lambda} \big)\, g_0(t)$. This function is continuous and is 0 at $\pm 2\lambda$. By hypothesis $g_0$ has a continuous derivative, because $g_\delta'$ converges uniformly too. So $k$ has a continuous derivative on $[-2\lambda, 0]$ and on $[0, 2\lambda]$. We integrate by parts on both intervals. The terms at 0 cancel, and
$$ \Big\lvert \int_{-2\lambda}^{2\lambda} k(t)\, e^{ity}\, dt \Big\rvert = \Big\lvert \frac{1}{iy} \int_{-2\lambda}^{2\lambda} k'(t)\, e^{ity}\, dt \Big\rvert \le \frac1y \int_{-2\lambda}^{2\lambda} \lvert k'(t) \rvert\, dt \to 0 . $$
So the left side of @eq:anpt-smooth-zero tends to 0. Since $\int_0^\infty K_\lambda(y - u)\, du \to I$, we get with $v = \lambda(y - u)$ for every $\lambda > 0$
$$ \int_{-\infty}^{\lambda y} B\Big( y - \frac v\lambda \Big)\, w(v)\, dv \to cI \qquad (y \to \infty) . $$ {#eq:anpt-mean-limit}

*Step 4. From the mean to $B$, upper bound.* Let $V > 0$ and $\lvert v \rvert \le V$, and let $y$ be large. Since $A$ does not decrease,
$$ B\Big( y - \frac v\lambda \Big) \ge A(e^{y - V/\lambda})\, e^{-y - V/\lambda} = B\Big( y - \frac V\lambda \Big)\, e^{-2V/\lambda} . $$
We leave out the part $\lvert v \rvert > V$ in @eq:anpt-mean-limit, which is $\ge 0$. This gives
$$ \limsup_{y \to \infty} B(y) \cdot e^{-2V/\lambda} \int_{-V}^V w(v)\, dv \le cI . $$
Let $\lambda \to \infty$ and then $V \to \infty$. The result is $\limsup B(y) \le c$. In particular there is a number $b$ with $B(u) \le b$ for all $u \ge 0$.

*Step 5. Lower bound.* In the same way $B(y - \frac v\lambda) \le B(y + \frac V\lambda)\, e^{2V/\lambda}$ for $\lvert v \rvert \le V$. For $\lvert v \rvert > V$ we use $B \le b$. So
$$ cI \le \liminf_{y \to \infty} B(y) \cdot e^{2V/\lambda} \int_{-V}^V w(v)\, dv + b \int_{\lvert v \rvert > V} w(v)\, dv . $$
Let $\lambda \to \infty$ and then $V \to \infty$. The last term tends to 0, and $\liminf B(y) \ge c$. So $B(y) \to c$, and this is the claim.
:::

::: remark rem:anpt-continuous-case
Only Step 3 uses the derivative. If $G$ is only continuous up to the line, then $k$ is a continuous function on $[-2\lambda, 2\lambda]$ with the value 0 at the ends. For $\varepsilon > 0$ there is a continuous function $k_1$ whose graph has finitely many straight pieces, with the value 0 at the ends and $\lvert k - k_1 \rvert \le \varepsilon$. Step 3 holds for $k_1$, and the integral of $(k - k_1)\, e^{ity}$ is at most $4\lambda\varepsilon$ in absolute value. So the integral of $k(t)\, e^{ity}$ tends to 0 as well, and the other steps give @thm:anpt-wiener-ikehara in full.
:::

::: corollary cor:anpt-ikehara-power (Other exponents)
Let $\rho > 0$. Let $A \colon [1, \infty) \to [0, \infty)$ not decrease, let $F(s) = s \int_1^\infty A(x)\, x^{-s - 1}\, dx$ converge for $\sigma > \rho$, and suppose that $F(s) - \frac{c}{s - \rho}$ is $C^1$ up to the line $\sigma = \rho$. Then $\frac{A(x)}{x^\rho} \to \frac c\rho$ for $x \to \infty$.
:::

::: proof
Let $A_1(x) = A(x^{1/\rho})$. With $x = v^\rho$ we get $s \int_1^\infty A_1(x)\, x^{-s - 1}\, dx = \rho s \int_1^\infty A(v)\, v^{-\rho s - 1}\, dv = F(\rho s)$. Near $s = 1$ the pole of $F(\rho s)$ is $\frac{c}{\rho s - \rho} = \frac{c/\rho}{s - 1}$. By @prop:anpt-ikehara-smooth $\frac{A_1(x)}{x} \to \frac c\rho$. Put $x^\rho$ in place of $x$.
:::

For the ordered products, $\frac{1}{2 - \zeta(s)}$ has the residue $-\frac{1}{\zeta'(\rho)}$ at $\rho$. So $\sum_{n \le x} h(n) \sim C x^\rho$ with $C = -\frac{1}{\rho\, \zeta'(\rho)} = 0.318174$. For $x = 10^6$ the sum is $7\,509\,428\,756$, and the quotient with $Cx^\rho$ is $1.0024$. In @exr:anpt-ordered-products you check the hypothesis on the line $\sigma = \rho$.

## Where the sign enters

Both Tauberian theorems need that $A$ does not decrease. Can one do without it?

::: example ex:anpt-signs (A series with signs)
Let $a_n = (-1)^{n + 1} n$. The sums are $1, -1, 2, -2, 3, -3, \dots$. In general $A(N) = \frac{N + 1}{2}$ for odd $N$ and $A(N) = -\frac N2$ for even $N$. So $A(x) = O(x)$, but $\frac{A(x)}{x}$ comes back near $\frac12$ and near $-\frac12$ for ever.

The function is $F(s) = \sum \frac{(-1)^{n + 1}}{n^{s - 1}} = (1 - 2^{2 - s})\, \zeta(s - 1)$ for $\sigma > 1$. It is holomorphic on the whole plane: at $s = 2$ the first factor cancels the pole. So every hypothesis of @thm:anpt-tauberian holds with $c = 0$, apart from the sign, and the conclusion of (b) is false.

Part (a) is still true: $\int_1^\infty \frac{A(x)}{x^2}\, dx$ converges. By @eq:anpt-shift its value is $F(1) = -\zeta(0) = \frac12$. You can check it by hand. The interval from $N$ to $N + 1$ gives $\frac{A(N)}{N(N + 1)}$. This is $\frac{1}{2N}$ for odd $N$ and $-\frac{1}{2(N + 1)}$ for even $N$. So the sum is $\frac12 \big( 1 - \frac13 + \frac13 - \frac15 + \cdots \big) = \frac12$.
:::

The integral is content with a function that swings around 0 fast enough. A limit of $\frac{A(x)}{x}$ needs one more fact that forbids fast swings, and $a_n \ge 0$ is such a fact. A bound from one side is enough, for example $a_n \ge -1$ (@exr:anpt-one-sided).

::: check chk:anpt-wiener-ikehara
1. Compute $h(8)$ from its definition. Check it with the rule $h(n) = \sum_{d \mid n,\ d < n} h(d)$.
2. In which steps of the proof do we use that $A$ does not decrease?
3. Suppose that $F(s) - \frac{1}{(s - 1)^2}$ is holomorphic on the whole plane. Can the theorem apply to $F$ with some $c$?
:::
