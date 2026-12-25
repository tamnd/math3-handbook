---
title: Power series and an equation
---

## Convergence of series

::: lemma lem:padl-terms (Terms that tend to 0)
A series $a_0 + a_1 + a_2 + \cdots$ in $\mathbb{Q}_p$ converges exactly when $a_n \to 0$. Then $\bigl\lvert \sum a_n \bigr\rvert_p \leq \max_n \lvert a_n \rvert_p$. If the numbers $b_{kj}$ for $k, j \geq 0$ satisfy $\lvert b_{kj} \rvert_p \leq \varepsilon_{\max(k, j)}$ with $\varepsilon_n \to 0$, then $\sum_k\sum_j b_{kj} = \sum_j\sum_k b_{kj}$.
:::

::: proof
If the series converges, the differences $a_n$ of the partial sums tend to $0$. Conversely $\lvert a_m + \dots + a_n \rvert \leq \max(\lvert a_m \rvert, \dots, \lvert a_n \rvert)$, so the partial sums are a Cauchy sequence. The bound for the sum follows in the same way. For the last claim, both double sums differ from the finite sum over $k, j < n$ by at most $\max_{m \geq n}\varepsilon_m$, and this tends to $0$.
:::

::: lean lem:padl-terms
:::

Over the real numbers the harmonic series shows that this is false. So a power series $a_0 + a_1x + a_2x^2 + \cdots$ with $a_n \to 0$ converges for every $x \in \mathbb{Z}_p$. It converges uniformly, so it is a continuous function on $\mathbb{Z}_p$. How many zeros can it have? A polynomial of degree $N$ has at most $N$. For a power series the largest coefficients take the place of the degree.

::: theorem thm:padl-strassmann (Strassmann) {lean="none: Mathlib does not have the theorem of Strassmann, whose proof needs Weierstrass preparation for power series"}
Let $f(x) = a_0 + a_1x + a_2x^2 + \cdots$ with $a_n \in \mathbb{Q}_p$, $a_n \to 0$, and not all $a_n = 0$. Let $N$ be the last index with $\lvert a_N \rvert_p = \max_n \lvert a_n \rvert_p$. Then $f(x)$ has at most $N$ zeros in $\mathbb{Z}_p$.
:::

This is **Strassmann's theorem**. The maximum exists and $N$ is finite, because $a_n \to 0$. The proof divides by $x - c$ for each zero $c$, as for polynomials.

::: proof
We use induction on $N$. If $N = 0$, then $\lvert a_0 \rvert > \lvert a_nx^n \rvert$ for all $n \geq 1$ and $x \in \mathbb{Z}_p$. By @eq:padl-isosceles $\lvert f(x) \rvert = \lvert a_0 \rvert \neq 0$, so there is no zero.

Let $N \geq 1$, and let $c \in \mathbb{Z}_p$ be a zero. Then
$$ f(x) = f(x) - f(c) = \sum_{n \geq 1} a_n(x^n - c^n) = (x - c)\sum_{n \geq 1}\sum_{j = 0}^{n - 1} a_nc^{n - 1 - j}x^j . $$
By @lem:padl-terms we may sum over $n$ first. So $f(x) = (x - c)g(x)$ with $g(x) = b_0 + b_1x + \cdots$ and
$$ b_j = a_{j + 1} + a_{j + 2}c + a_{j + 3}c^2 + \cdots . $$ {#eq:padl-quotient}
Thus $\lvert b_j \rvert \leq \max_{n > j}\lvert a_n \rvert$, and $b_j \to 0$. For $j = N - 1$ the first term of @eq:padl-quotient is larger than all others, so $\lvert b_{N - 1} \rvert = \lvert a_N \rvert$. For $j \geq N$ we have $\lvert b_j \rvert < \lvert a_N \rvert$, and for $j < N$ we have $\lvert b_j \rvert \leq \lvert a_N \rvert$. So $N - 1$ is the last index with the largest coefficient of $g(x)$. By induction $g(x)$ has at most $N - 1$ zeros, and every zero of $f(x)$ is $c$ or a zero of $g(x)$.
:::

So a power series with infinitely many zeros in $\mathbb{Z}_p$ is $0$.

::: pitfall pit:padl-last-index
The word "last" is necessary. For $x - x^2$ the coefficients of $x$ and $x^2$ have the same absolute value $1$. So $N = 2$, and the zeros are $0$ and $1$.
:::

## The equation $x^2 + 7 = 2^n$

The numbers $1, 9, 25, 121$ and $32761 = 181^2$ are squares, and each of them is $7$ less than a power of $2$. Are there more?

::: theorem thm:padl-nagell (Ramanujan and Nagell) {lean="none: the proof uses the theorem of Strassmann, which Mathlib does not have"}
The equation $x^2 + 7 = 2^n$ has a solution in integers $x$ and $n$ exactly for $n = 3, 4, 5, 7, 15$. The solutions have $\lvert x \rvert = 1, 3, 5, 11, 181$.
:::

Arithmetic in $\mathbb{Q}(\sqrt{-7})$ turns the equation into a question on a sequence. Then a power series over $\mathbb{Q}_{11}$ counts the solutions.

::: proof
*Part 1: a sequence.* We need $2^n \geq 7$, so $n \geq 3$, and $x$ is odd. Let $m = n - 2 \geq 1$ and
$$ \alpha = \frac{1 + \sqrt{-7}}{2} , \quad \beta = \frac{1 - \sqrt{-7}}{2} , \quad \alpha + \beta = 1 , \quad \alpha\beta = 2 , \quad \alpha - \beta = \sqrt{-7} . $$ {#eq:padl-alpha}
Let $z = (x + \sqrt{-7})/2$, with conjugate $z'$. These are integers of $\mathbb{Q}(\sqrt{-7})$ with $zz' = 2^m = \alpha^m\beta^m$ and $z - z' = \alpha - \beta$. A prime ideal that divides $z$ and $z'$ contains $\sqrt{-7}$ and $2^m$, whose norms $7$ and $2^{2m}$ are coprime. So $z$ and $z'$ are coprime. The numbers $\alpha$ and $\beta$ have norm $2$, and they are coprime because $\alpha + \beta = 1$. So the ideal $(z)$ is $(\alpha)^m$ or $(\beta)^m$. The units are $\pm1$ (@sec:qfld-norm-euclidean), and $z = \pm\alpha^m$ or $z = \pm\beta^m$. Then $z' = \pm\beta^m$ or $\pm\alpha^m$. In all cases $\alpha^m - \beta^m = \pm(\alpha - \beta)$. So
$$ u_m = \pm1 , \qquad \text{where } u_m = \frac{\alpha^m - \beta^m}{\alpha - \beta} . $$ {#eq:padl-um}
The numbers $u_m$ satisfy $u_0 = 0$, $u_1 = 1$ and $u_{m + 2} = u_{m + 1} - 2u_m$, because $\alpha$ and $\beta$ are the roots of $x^2 - x + 2$. The sequence starts with
$$ 0, 1, 1, -1, -3, -1, 5, 7, -3, -17, -11, 23, 45, -1, -91, \dots . $$ {#eq:padl-u-list}
We see $\pm1$ for $m = 1, 2, 3, 5, 13$, that is, $n = 3, 4, 5, 7, 15$. We show that there are no others.

*Part 2: residues modulo $11$.* The polynomial $x^2 - x + 2$ has the roots $7$ and $5$ modulo $11$, and they are different. By @thm:padl-hensel it has two roots in $\mathbb{Z}_{11}$. We call them $\alpha$ and $\beta$ again, with $\alpha \equiv 7$ and $\beta \equiv 5 \pmod{11}$. The formula for $u_m$ holds for them too. By Fermat's little theorem $\alpha^{10} = 1 + A$ and $\beta^{10} = 1 + B$ with $A$ and $B$ divisible by $11$. So $u_m$ modulo $11$ depends only on $m$ modulo $10$. For $m = 0, \dots, 9$ it is $0, 1, 1, -1, -3, -1, 5, 7, -3, 5$. Hence $u_m = 1$ needs $m \equiv 1, 2 \pmod{10}$, and $u_m = -1$ needs $m \equiv 3, 5 \pmod{10}$.

*Part 3: a power series.* Let $r \in \{1, 2, 3, 5\}$, so that $u_r = \pm1$. For $m = r + 10s$ the equation $u_m = u_r$ is $f(s) = 0$ with
$$ f(s) = \alpha^r(1 + A)^s - \beta^r(1 + B)^s - (\alpha^r - \beta^r) = \sum_{k \geq 1} \binom sk\bigl(\alpha^rA^k - \beta^rB^k\bigr) . $$ {#eq:padl-fs}
Here $\binom sk = s(s - 1)\cdots(s - k + 1)/k!$ is a polynomial in $s$. By @thm:cheb-legendre-formula of T1, $v_{11}(k!) \leq (k - 1)/10$ for $k \geq 1$. So all coefficients of the $k$-th term in @eq:padl-fs are divisible by $11^{k - \lfloor (k - 1)/10 \rfloor}$. By @lem:padl-terms we can order the sum by powers of $s$. So $f(s) = c_1s + c_2s^2 + \cdots$ is a power series with $c_n \to 0$. The terms with $k \geq 2$ are divisible by $11^2$ and the terms with $k \geq 3$ by $11^3$. We write $A = 11a$ and $B = 11b$ and get
$$ c_1 \equiv 11(\alpha^ra - \beta^rb) \pmod{11^2} , \qquad c_2 \equiv \tfrac{11^2}{2}(\alpha^ra^2 - \beta^rb^2) \pmod{11^3} . $$ {#eq:padl-c}

*Part 4: the numbers.* Modulo $121$ the roots are $\alpha \equiv 106$ and $\beta \equiv 16$. This gives $\alpha^{10} \equiv 78$ and $\beta^{10} \equiv 100$, so $a \equiv 7$ and $b \equiv 9 \pmod{11}$. For $r = 1, 2, 3, 5$ the number $\alpha^ra - \beta^rb \equiv 7 \cdot 7^r - 9 \cdot 5^r$ is $4, 8, 0, 6$ modulo $11$.

For $r = 1, 2, 5$ the coefficient $c_1$ is not divisible by $11^2$, and all later ones are. So $N = 1$ in @thm:padl-strassmann, and $s = 0$ is the only zero. For $r = 3$ we have $c_1 \equiv 0 \pmod{11^2}$, and $\alpha^3a^2 - \beta^3b^2 \equiv 2 \cdot 5 - 4 \cdot 4 \equiv 5 \not\equiv 0 \pmod{11}$. So $c_2$ is not divisible by $11^3$, and all later coefficients are. Hence $N = 2$, and $f(s)$ has at most two zeros. They are $s = 0$ and $s = 1$, for $m = 3$ and $m = 13$.
:::

A sequence such as $u_m$ is, on each residue class, a power series over some $\mathbb{Q}_p$, and Strassmann's theorem bounds its zeros. @exr:padl-skolem takes this to all linear recurrences.

::: check chk:padl-series
1. Does the series $\sum n!$ converge in $\mathbb{Q}_p$? Does it converge in $\mathbb{R}$?
2. How many zeros in $\mathbb{Z}_3$ does @thm:padl-strassmann allow for $f(x) = 3 + x + 3x^2 + 9x^3 + 27x^4 + \cdots$? Is there a zero?
3. Use @eq:padl-u-list to find $x$ for $n = 15$ from $z = \pm\alpha^{13}$ or $\pm\beta^{13}$. Hint: $z + z' = x$.
:::
