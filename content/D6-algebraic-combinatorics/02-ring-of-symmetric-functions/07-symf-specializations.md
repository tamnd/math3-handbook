---
title: Specializations
---

In this section $q$ is a variable, not a prime as in @sec:symf-power-sums. We put numbers or powers of $q$ into the variables of a symmetric function. Such a substitution is a specialization. Two of them connect $\Lambda$ with the $q$-analogues of D2 and with exponential generating functions.

## Powers of q

Let $f \in \Lambda$ and $n \ge 1$. Put $x_i = q^{i-1}$ for $i \le n$ and $x_i = 0$ for $i > n$. The result $f(1, q, \dots, q^{n-1})$ is $\pi_n(f)$ at these values, a polynomial in $q$.

We can also put $x_i = q^{i-1}$ for all $i$. The result is a formal power series in $q$. Its coefficient at $q^m$ is a finite sum. Indeed, let $f$ have degree at most $d$. A monomial $x^\alpha$ becomes $q^{\sum_i (i-1) \alpha_i}$. For this to be $q^m$ we need $\alpha_i = 0$ for $i > m + 1$, and $\alpha_1 \le d$. So only finitely many $\alpha$ contribute. Bounded degree is necessary here: the sum $\sum_k h_k$, which is not in $\Lambda$, would give the coefficient $1 + 1 + 1 + \cdots$ at $q^0$, one $1$ from each $x_1^k$.

::: definition def:symf-principal (Principal specialization) {lean="none: no ring of symmetric functions in Mathlib"}
The **principal specialization** of $f \in \Lambda$ is the power series $f(1, q, q^2, \dots) \in \mathbb{Z}[\![q]\!]$. Its finite form in $n$ variables is the polynomial $f(1, q, \dots, q^{n-1})$.
:::

The variables $x_i$ with $i > m + 1$ change only the coefficients at $q^{m+1}$ and beyond. So the coefficient of $q^m$ in $f(1, q, \dots, q^{n-1})$ is the same for all $n \ge m + 1$, and it equals the coefficient in $f(1, q, q^2, \dots)$. Both specializations are ring homomorphisms. For the finite one this holds because $\pi_n$ and a substitution are ring homomorphisms. The infinite one inherits it in each coefficient from the finite ones.

::: proposition prop:symf-specializations (Principal specializations of e and h) {lean="none: no ring of symmetric functions in Mathlib"}
For $n \ge 1$ and $k \ge 0$,

$$ e_k(1, q, \dots, q^{n-1}) = q^{\binom{k}{2}} \binom{n}{k}_q , \qquad h_k(1, q, \dots, q^{n-1}) = \binom{n + k - 1}{k}_q . $$

As power series in $q$, for all $k \ge 0$,

$$ h_k(1, q, q^2, \dots) = \frac{1}{(q)_k} , \qquad e_k(1, q, q^2, \dots) = \frac{q^{\binom{k}{2}}}{(q)_k} . $$
:::

Here $\binom{n}{k}_q$ is the Gaussian binomial coefficient of @def:qan-gaussian-binomial, and $(q)_k = (1 - q) \cdots (1 - q^k)$ as in @def:ptid-q-pochhammer. For $k > n$ both sides of the first formula are $0$: D2 sets $\binom{n}{k}_q = 0$, and $e_k$ vanishes in $n$ variables. The second formula has no such case, since $h_k$ does not vanish in $n$ variables.

::: proof
In $n$ variables, $\prod_{i=1}^n (1 + x_i t) = \sum_k e_k t^k$, as in @eq:symf-vieta. Substitute $x_i = q^{i-1}$ in each coefficient. The left side becomes $\prod_{i=0}^{n-1} (1 + q^i t)$, and @thm:qan-q-binomial-theorem gives the first formula. In the same way $\prod_{i=1}^n (1 - x_i t)^{-1} = \sum_k h_k t^k$ in $\mathbb{Z}[x_1, \dots, x_n][\![t]\!]$, as in the proof of @thm:symf-omega. After the substitution, @prop:qan-negative-q-binomial gives the second formula.

For the limits, fix $m$ and take $n \ge m + 1$. Then the coefficients of $q^m$ agree in the finite and the infinite specialization. By @cor:qan-box-limit with $a = k$, the coefficient of $q^m$ in $\binom{k + b}{k}_q$ is the coefficient in $1/(q)_k$ for all $b \ge m$. For $h_k$ take $b = n - 1$, and for $e_k$ take $b = n - k$ and the coefficient of $q^{m - \binom{k}{2}}$. In both cases $b \ge m$ for large $n$.
:::

The formula for $h_k(1, q, q^2, \dots)$ also has a direct proof. A monomial of degree $k$ is $x_{i_1} x_{i_2} \cdots x_{i_k}$ with $i_1 \le i_2 \le \dots \le i_k$. It becomes $q^{(i_1 - 1) + \dots + (i_k - 1)}$. The numbers $i_k - 1 \ge \dots \ge i_1 - 1$ form a partition with at most $k$ nonzero parts. So @prop:ptid-at-most-k-parts gives $1/(q)_k$ again.

::: example ex:symf-h2-q (Three variables) {lean="none: a worked example"}
The six monomials of degree $2$ in $1, q, q^2$ are $1, q, q^2, q^2, q^3, q^4$, from $x_1^2, x_1 x_2, x_1 x_3, x_2^2, x_2 x_3, x_3^2$. So $h_2(1, q, q^2) = 1 + q + 2q^2 + q^3 + q^4$. On the other side, $\binom{4}{2}_q = (1 + q^2)(1 + q + q^2)$, which is the same polynomial. At $q = 1$ both give $6$.
:::

## The exponential specialization

By @prop:symf-power-expansions, the $p_k$ are free generators of $\Lambda_{\mathbb{Q}}$. So we may send them anywhere.

::: definition def:symf-ex (Exponential specialization) {lean="none: no ring of symmetric functions in Mathlib"}
The **exponential specialization** is the ring homomorphism $\operatorname{ex} \colon \Lambda_{\mathbb{Q}} \to \mathbb{Q}[t]$ with $\operatorname{ex}(c) = c$ for $c \in \mathbb{Q}$, $\operatorname{ex}(p_1) = t$ and $\operatorname{ex}(p_k) = 0$ for $k \ge 2$.
:::

::: proposition prop:symf-exponential (The exponential specialization) {lean="none: no ring of symmetric functions in Mathlib"}
Let $f \in \Lambda_{\mathbb{Q}}^n$ with $n \ge 0$, and let $c$ be the coefficient of $x_1 x_2 \cdots x_n$ in $f$. Then $\operatorname{ex}(f) = c \, t^n / n!$. In particular $\operatorname{ex}(h_n) = \operatorname{ex}(e_n) = t^n / n!$.
:::

For $n = 0$ the monomial $x_1 \cdots x_n$ is the empty product $1$, and the statement says $\operatorname{ex}(c) = c$.

::: proof
Both sides are linear in $f$, so it is enough to check them on the basis $p_\lambda$ with $\lambda \vdash n$. If $\lambda = (1^n)$, then $\operatorname{ex}(p_1^n) = t^n$. The coefficient of $x_1 \cdots x_n$ in $p_1^n = (x_1 + x_2 + \cdots)^n$ is $n!$, one for each order of the $n$ variables, and $n! \, t^n / n! = t^n$. If $\lambda$ has a part $\lambda_i \ge 2$, then $\operatorname{ex}(p_\lambda) = 0$. Every monomial of $p_\lambda$ contains some $x_j^{\lambda_i}$, so the coefficient of $x_1 \cdots x_n$ is $0$ as well. For $n = 0$, $p_\emptyset = 1$ and both sides are $1$. Finally $x_1 \cdots x_n$ has the coefficient $1$ in $h_n$ and in $e_n$.
:::

So $\operatorname{ex}(h_\lambda) = \operatorname{ex}(e_\lambda) = t^n / (\lambda_1! \lambda_2! \cdots)$ for $\lambda \vdash n$, and $\operatorname{ex}(H(u)) = \sum_n t^n u^n / n! = e^{tu}$, which explains the name. There is also a limit. Put $x_1 = \dots = x_N = t/N$ and the other variables $0$. Then $p_k$ becomes $N (t/N)^k = t^k N^{1-k}$, which tends to $t$ for $k = 1$ and to $0$ for $k \ge 2$. A polynomial in the $p_k$ follows them, so $f(t/N, \dots, t/N, 0, \dots)$ tends to $\operatorname{ex}(f)$, coefficient by coefficient in $t$.

::: check chk:symf-specializations
1. Compute $e_2(1, q, q^2)$ directly and by @prop:symf-specializations.
2. Why is $p_1(1, 1, 1, \dots)$ not defined, although $p_1(1, q, q^2, \dots) = 1/(1 - q)$ is?
3. Show that $\operatorname{ex}(\omega f) = \operatorname{ex}(f)$ for all $f \in \Lambda_{\mathbb{Q}}$.
:::
