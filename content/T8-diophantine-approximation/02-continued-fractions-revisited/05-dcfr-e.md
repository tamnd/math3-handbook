---
title: The fraction of e
---

T1 stated the **continued fraction of $e$** without a proof (@sec:cfr-famous). The proof in this section opens a method that runs through this volume: integrals that are small and are combinations of $1$ and $e$ with integer coefficients.

::: theorem thm:dcfr-e (The continued fraction of $e$) {lean="none: Mathlib has no continued fraction of e"}
We have $e = [2; 1, 2, 1, 1, 4, 1, 1, 6, 1, \dots]$. This means $a_0 = 2$, and $a_{3n-2} = a_{3n} = 1$, $a_{3n-1} = 2n$ for $n \geq 1$.
:::

## Three families of integrals

Let $p_j/q_j$ be the convergents of the fraction in the theorem, and let $\xi$ be its value. We do not know yet that $\xi = e$. Put $d_j = q_je - p_j$. The recurrence of the convergents holds for $d_j$ too, so $d_j = a_jd_{j-1} + d_{j-2}$ for $j \geq 1$, with $d_{-1} = -1$ and $d_0 = e - 2$. For $n \geq 0$ consider the integrals
$$ \begin{aligned} A_n &= \int_0^1 \frac{x^n(x-1)^n}{n!}\,e^x\,dx, \\ B_n &= \int_0^1 \frac{x^{n+1}(x-1)^n}{n!}\,e^x\,dx, \\ C_n &= \int_0^1 \frac{x^n(x-1)^{n+1}}{n!}\,e^x\,dx . \end{aligned} $$ {#eq:dcfr-integrals}

The plan of the proof has four lines.

1. The auxiliary functions are the three integrands (@fig:dcfr-e-integrals).
2. Integration by parts gives recurrences, and they are the recurrences of the $d_j$. So each $\pm d_j$ is one of the integrals.
3. The integrals are small, because $\lvert x(x-1)\rvert \leq \frac14$ on $[0, 1]$ and $n!$ is large.
4. So $q_je - p_j \to 0$, and $e$ is the limit of its convergents.

::: figure fig:dcfr-e-integrals {fig=t8-dcfr-e-integrals width=0.95}
The three integrands of @eq:dcfr-integrals for $n = 1$ and $n = 2$. The dashed lines mark the bound $e/(n!\,4^n)$ of their size. The two vertical scales are different.
:::

::: proof
*Recurrences.* We show for $n \geq 1$
$$ A_n = -B_{n-1} - C_{n-1}, \qquad B_n = -2nA_n + C_{n-1}, \qquad C_n = B_n - A_n . $$ {#eq:dcfr-e-recurrences}
The third is true for the integrands, because $x^n(x-1)^{n+1} = x^{n+1}(x-1)^n - x^n(x-1)^n$. For the first, the function $\frac{1}{n!}x^n(x-1)^ne^x$ is $0$ at $0$ and at $1$, so the integral of its derivative is $0$. The derivative is
$$ \frac{x^{n-1}(x-1)^n}{(n-1)!}e^x + \frac{x^n(x-1)^{n-1}}{(n-1)!}e^x + \frac{x^n(x-1)^n}{n!}e^x , $$
and the three parts have the integrals $C_{n-1}$, $B_{n-1}$ and $A_n$. For the second we do the same with $\frac{1}{n!}x^n(x-1)^{n+1}e^x$. In the first part, with $x^{n-1}(x-1)^{n+1}/(n-1)!$, write $(x-1)^{n+1} = x(x-1)^n - (x-1)^n$. Its integral is $nA_n - C_{n-1}$. The other two parts give $(n+1)A_n$ and $C_n = B_n - A_n$. The sum is $2nA_n - C_{n-1} + B_n = 0$.

*Comparison.* We claim that
$$ d_{3n-2} = A_n \ (n \geq 1), \qquad d_{3n-1} = -B_n, \qquad d_{3n} = -C_n \ (n \geq 0) . $$ {#eq:dcfr-e-errors}
For $n = 0$ this holds, because $B_0 = \int_0^1xe^x\,dx = 1 = -d_{-1}$ and $C_0 = \int_0^1(x-1)e^x\,dx = 2 - e = -d_0$. Let $n \geq 1$ and suppose the claim for $n - 1$. With @eq:dcfr-e-recurrences and the partial quotients of the theorem we get in turn
$$ \begin{aligned} d_{3n-2} &= d_{3n-3} + d_{3n-4} = -C_{n-1} - B_{n-1} = A_n, \\ d_{3n-1} &= 2n\,d_{3n-2} + d_{3n-3} = 2nA_n - C_{n-1} = -B_n, \\ d_{3n} &= d_{3n-1} + d_{3n-2} = -B_n + A_n = -C_n . \end{aligned} $$

*Limit.* On $[0, 1]$ we have $\lvert x(x-1)\rvert \leq \frac14$ and $e^x \leq e$. So each of the three integrals is at most $\frac{e}{n!\,4^n}$ in absolute value, and $d_j \to 0$. Since $q_j \geq 1$, $\lvert e - p_j/q_j\rvert = \lvert d_j\rvert/q_j \to 0$. So $e = \lim p_j/q_j = \xi$.
:::

The integrals $A_1 = e - 3$, $-B_1 = 3e - 8$ and $-C_1 = 4e - 11$ belong to the convergents $3$, $\frac83$ and $\frac{11}{4}$. The convergents before a large partial quotient are the best ones. They belong to $A_n$: $\frac{19}{7}$, $\frac{193}{71}$, $\frac{2721}{1001}$ for $n = 2, 3, 4$.

## How near fractions come to e

::: corollary cor:dcfr-e-error (The exact order of the error) {lean="none: Mathlib has no continued fraction of e"}
Let $\ell(q) = \log\log q/\log q$ for $q \geq 3$. There is a number $c > 0$ with $\lvert e - p/q\rvert > c\,\ell(q)/q^2$ for all integers $p$ and $q \geq 3$. The inequality $\lvert e - p/q\rvert < c'\ell(q)/q^2$ has infinitely many solutions if $c' > \frac12$, and finitely many if $c' < \frac12$.
:::

::: proof
Let $3m - 2 \leq j \leq 3m$. A step with the partial quotient $1$ multiplies the denominator by a factor between $1$ and $2$, and the step with $2i$ by a factor between $2i$ and $2i + 1$. So $\log q_j = \log m! + O(m) = m\log m + O(m)$, and $\log\log q_j = \log m + O(\log\log m)$. Hence $m\,\ell(q_j) \to 1$.

For $j = 3m - 2$ the next partial quotient is $2m$. By @thm:cfr-error $q_j^2\lvert e - p_j/q_j\rvert$ lies between $\frac{1}{2m+2}$ and $\frac{1}{2m}$. So its quotient by $\ell(q_j)$ tends to $\frac12$. This gives infinitely many fractions for each $c' > \frac12$. For the other $j$ the next partial quotient is $1$, and $q_j^2\lvert e - p_j/q_j\rvert > \frac13$, while $\ell(q_j) \to 0$.

Now let $c' < \frac12$ and $\lvert e - p/q\rvert < c'\ell(q)/q^2$ with $p/q$ in lowest terms. Since $\ell(q) \leq e^{-1} < 1$, the error is less than $\frac{1}{2q^2}$. By @thm:cfr-legendre-criterion $p/q$ is a convergent, and by the last paragraph there are finitely many such convergents. If $p/q = (sp_j)/(sq_j)$ with $s \geq 2$, then $q^2\lvert e - p/q\rvert = s^2q_j^2\lvert e - p_j/q_j\rvert$. The function $\ell$ decreases for $q \geq 16$, so $\ell(sq_j) \leq \ell(q_j)$ for large $q_j$. So again only finitely many $j$ are possible. For each of them $s^2q_j^2\lvert e - p_j/q_j\rvert < 1$ leaves finitely many $s$.

So the first inequality holds with $c = \frac14$, with finitely many exceptions. Their errors are positive, because $e$ is irrational. So a smaller $c > 0$ works for all.
:::

The limit is slow. For the good convergents $q^2\lvert e - p/q\rvert/\ell(q)$ is $0.572$ for $q = 7$, $0.415$ for $q = 71$ and $0.395$ for $q = 1001$.

## Padé approximants

If we replace $e^x$ by $e^{zx}$ in the integrals, we find rational functions near $e^z$.

::: definition def:dcfr-pade (Padé approximant)
Let $f(z) = \sum_{k \geq 0} c_kz^k$ be a power series, and let $m, n \geq 0$. A **Padé approximant** of $f$ of type $(m, n)$ is a quotient $P/Q$ of polynomials with $\deg P \leq m$, $\deg Q \leq n$, $Q \neq 0$, such that the power series $Q(z)f(z) - P(z)$ has no term $z^k$ with $k \leq m + n$.
:::

It exists: the conditions for $k > m$ are $n$ linear equations for the $n + 1$ coefficients of $Q$. They have a solution $Q \neq 0$, and $P$ is the part of $Qf$ up to $z^m$. It is unique: if $P_1/Q_1$ is another one, then $QP_1 - Q_1P = Q_1(Qf - P) - Q(Q_1f - P_1)$ has only terms above $z^{m+n}$. But its degree is at most $m + n$, so it is $0$.

::: proposition prop:dcfr-pade-exp (Padé approximants of the exponential function) {lean="none: Mathlib has no approximants of Padé"}
Let $m, n \geq 0$ and $g(x) = x^n(x-1)^m$. Put $N = m + n$ and
$$ Q(z) = \sum_{k=0}^{N}(-1)^kg^{(k)}(1)\,z^{N-k}, \qquad P(z) = \sum_{k=0}^{N}(-1)^kg^{(k)}(0)\,z^{N-k} . $$
Then $P/Q$ is the approximant of $e^z$ of type $(m, n)$, and
$$ Q(z)e^z - P(z) = z^{N+1}\int_0^1 g(x)\,e^{zx}\,dx . $$
:::

::: proof
Integrate by parts $N + 1$ times. For $z \neq 0$ this gives $\int_0^1ge^{zx}\,dx = \sum_{k=0}^{N}(-1)^kz^{-k-1}\bigl(g^{(k)}(1)e^z - g^{(k)}(0)\bigr)$, because $g^{(N+1)} = 0$. Multiply by $z^{N+1}$. The function $g$ has a zero of order $m$ at $1$, so only $k \geq m$ occurs in $Q$, and $\deg Q \leq N - m = n$. In the same way $\deg P \leq m$. The term with $k = N$ is $Q(0) = (-1)^NN! \neq 0$. The integral is a power series in $z$, so the right side starts with $z^{N+1}$ or later.
:::

For $z = 1$ the integrals $A_n$, $B_n$ and $C_n$ belong to the types $(n, n)$, $(n, n+1)$ and $(n+1, n)$. So the convergents of $e$ are the values at $1$ of the approximants of $e^z$ near the diagonal. Chapter 10 uses the approximants of $(1 - z)^{1/3}$ for a bound on $\sqrt[3]{2}$.

::: check chk:dcfr-e
1. Compute the convergents of $e$ up to $\frac{19}{7}$ from the theorem.
2. Compute the Padé approximant of $e^z$ of type $(1, 1)$, and put $z = 1$.
3. Why does the proof of @thm:dcfr-e not use that $e$ is irrational? What does the theorem say about it?
:::
