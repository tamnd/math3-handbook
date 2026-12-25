---
title: Recurrences and partial fractions
---

Chapter 6 solved linear recurrences by a guess of the form $r^n$ and a theorem that all solutions are sums of such terms. Generating functions find the same solutions with no guess. The method has four steps, and the towers of Hanoi show them.

::: example ex:gf-hanoi (The towers of Hanoi again)
The numbers of moves satisfy $T_0 = 0$ and $T_n = 2T_{n-1} + 1$ for $n \ge 1$. Let $T(x) = \sum_{n \ge 0} T_n x^n$.

1. Multiply the rule for $n$ by $x^n$ and add over all $n \ge 1$: $\sum_{n \ge 1} T_n x^n = 2x \sum_{n \ge 1} T_{n-1} x^{n-1} + \sum_{n \ge 1} x^n$.
2. Write each sum with $T(x)$ and known series: $T(x) - T_0 = 2x T(x) + \frac{x}{1 - x}$.
3. Solve for $T(x)$: $T(x) = \frac{x}{(1 - x)(1 - 2x)}$.
4. Split the fraction into simple fractions and read off the coefficients. Here $x = (1 - x) - (1 - 2x)$, so
$$ T(x) = \frac{1}{1 - 2x} - \frac{1}{1 - x} = \sum_{n \ge 0} (2^n - 1) x^n , $$
and $T_n = 2^n - 1$, as in Chapter 6.
:::

## Rational generating functions

Step 2 works for each linear recurrence with constant coefficients, and it always gives a fraction of two polynomials.

::: theorem thm:gf-rational (Recurrences and fractions)
Let $k \ge 1$, let $c_1, \dots, c_k$ be numbers, and let $Q(x) = 1 - c_1 x - c_2 x^2 - \dots - c_k x^k$. A sequence $(a_n)$ satisfies
$$ a_n = c_1 a_{n-1} + c_2 a_{n-2} + \dots + c_k a_{n-k} \qquad \text{for each } n \ge k $$
exactly when $A(x) Q(x)$ is a polynomial $P(x)$ of degree less than $k$. Then $A(x) = \frac{P(x)}{Q(x)}$, and the coefficients of $P$ come from $a_0, \dots, a_{k-1}$.
:::

::: proof
Set $a_m = 0$ for $m < 0$. By @eq:gf-convolution, the coefficient of $x^n$ in $A(x) Q(x)$ is $a_n - c_1 a_{n-1} - \dots - c_k a_{n-k}$. This coefficient is 0 for each $n \ge k$ exactly when the rule holds for each $n \ge k$, and this is what it means for $A(x)Q(x)$ to be a polynomial of degree less than $k$. Since $Q$ has the constant term 1, it has an inverse (@prop:gf-inverse), and $A = P/Q$. The coefficients of $P$ are the coefficients of $x^n$ in $AQ$ for $n < k$, and they use $a_0, \dots, a_{n}$ only.
:::

::: lean thm:gf-rational
:::

The polynomial $Q$ is the characteristic polynomial of Chapter 6 written backwards. The characteristic polynomial of the rule is $\chi(x) = x^k - c_1 x^{k-1} - \dots - c_k$ (@def:recurrence-characteristic-polynomial), and $Q(x) = x^k \chi(1/x)$. If $\chi(x) = (x - r_1)^{m_1} \cdots (x - r_s)^{m_s}$ with distinct roots $r_i$, then
$$ Q(x) = x^{m_1}\Bigl(\frac{1}{x} - r_1\Bigr)^{m_1} \cdots \, x^{m_s} \Bigl(\frac{1}{x} - r_s\Bigr)^{m_s} = (1 - r_1 x)^{m_1} \cdots (1 - r_s x)^{m_s} , $$
since $m_1 + \dots + m_s = k$. So the roots of $\chi$ appear in $Q$ as factors $1 - r x$. If $c_k \ne 0$, no root is 0.

## Partial fractions

Step 4 uses a fact from the algebra of polynomials. We use it without proof here; the proof needs the division of polynomials with remainder.

::: remark rem:gf-partial-fractions (Partial fractions)
Let $Q(x) = (1 - r_1 x)^{m_1} \cdots (1 - r_s x)^{m_s}$ with distinct nonzero numbers $r_i$, and let $P$ be a polynomial of degree less than $m_1 + \dots + m_s$. Then there are numbers $b_{ij}$ with
$$ \frac{P(x)}{Q(x)} = \sum_{i=1}^{s} \sum_{j=1}^{m_i} \frac{b_{ij}}{(1 - r_i x)^j} . $$
:::

To find the numbers $b_{ij}$, multiply both sides by $Q(x)$ and compare coefficients, or put suitable values for $x$ into the polynomial identity that results. By @eq:gf-negative-powers each simple fraction has a known series:
$$ [x^n] \frac{1}{(1 - r x)^j} = \binom{n + j - 1}{j - 1} r^n , $$
and $\binom{n + j - 1}{j - 1}$ is a polynomial in $n$ of degree $j - 1$. So $a_n$ is a sum of terms $q_i(n) r_i^n$, where $q_i$ is a polynomial of degree less than $m_i$. This is again @thm:distinct-roots-solution and @thm:repeated-roots-solution of Chapter 6, now with no guess and no separate treatment of repeated roots.

::: example ex:gf-fibonacci (The Fibonacci numbers)
The rule $F_n = F_{n-1} + F_{n-2}$ with $F_0 = 0$ and $F_1 = 1$ gives $Q(x) = 1 - x - x^2$ and $P(x) = F_0 + (F_1 - F_0) x = x$, so
$$ F(x) = \sum_{n \ge 0} F_n x^n = \frac{x}{1 - x - x^2} . $$ {#eq:gf-fibonacci}
The characteristic polynomial $x^2 - x - 1$ has the roots $\phi$ and $\psi$ (@def:golden-ratio), so $1 - x - x^2 = (1 - \phi x)(1 - \psi x)$. Since $\phi - \psi = \sqrt{5}$,
$$ \frac{1}{1 - \phi x} - \frac{1}{1 - \psi x} = \frac{(\phi - \psi) x}{(1 - \phi x)(1 - \psi x)} = \sqrt{5} \, F(x) . $$
By @eq:gf-geometric, $F_n = (\phi^n - \psi^n)/\sqrt{5}$, which is Binet's formula (@thm:binet).
:::

::: example ex:gf-repeated-root (A repeated root)
Let $a_0 = 1$, $a_1 = 4$ and $a_n = 4a_{n-1} - 4a_{n-2}$ for $n \ge 2$. Here $Q(x) = 1 - 4x + 4x^2 = (1 - 2x)^2$ and $P(x) = a_0 + (a_1 - 4a_0) x = 1$. So $A(x) = \frac{1}{(1 - 2x)^2}$, and by @eq:gf-negative-powers $a_n = (n + 1) 2^n$. The first terms $1, 4, 12, 32$ agree with the rule.
:::

## Rules with an extra term

An extra term $f(n)$ in the rule adds the generating function of $f$ to the equation. If that series is a fraction, as for $f(n) = Q(n) s^n$ with a polynomial $Q$, the method goes through unchanged.

::: example ex:gf-extra-term (An extra term)
Let $a_0 = 1$ and $a_n = 2a_{n-1} + 3^n$ for $n \ge 1$. Steps 1 and 2 give $A(x) - 1 = 2x A(x) + \frac{1}{1 - 3x} - 1$, so
$$ A(x) = \frac{1}{(1 - 2x)(1 - 3x)} = \frac{3}{1 - 3x} - \frac{2}{1 - 2x} , $$
since $3(1 - 2x) - 2(1 - 3x) = 1$. So $a_n = 3^{n+1} - 2^{n+1}$. Check: $a_1 = 9 - 4 = 5 = 2 \cdot 1 + 3$.
:::

## Making change

Generating functions also count when no recurrence is in sight. In how many ways can you pay $n$ cents with coins of 1 cent and 2 cents, when the order of the coins does not matter? A way to pay is a pair $(e_1, e_2)$ of integers $e_1, e_2 \ge 0$ with $e_1 + 2e_2 = n$. The coins of 1 cent give the series $\sum_{e} x^{e} = \frac{1}{1 - x}$, the coins of 2 cents give $\sum_e x^{2e} = \frac{1}{1 - x^2}$, and by the counting meaning of the product the answer is
$$ [x^n] \frac{1}{(1 - x)(1 - x^2)} . $$
Here $(1 - x)(1 - x^2) = (1 - x)^2 (1 + x)$, and the partial fractions are
$$ \frac{1}{(1 - x)^2 (1 + x)} = \frac{1/2}{(1 - x)^2} + \frac{1/4}{1 - x} + \frac{1/4}{1 + x} . $$
So the number of ways is $\frac{n + 1}{2} + \frac14 + \frac{(-1)^n}{4}$, which is $\lfloor n/2 \rfloor + 1$. A direct count gives the same answer: the number $e_2$ of coins of 2 cents runs from 0 to $\lfloor n/2 \rfloor$.

::: proposition prop:gf-change (Making change)
Let $v_1, \dots, v_s$ be distinct positive integers. The number of ways to pay $n$ with coins of the values $v_1, \dots, v_s$, each used any number of times and the order ignored, is
$$ [x^n] \frac{1}{(1 - x^{v_1}) (1 - x^{v_2}) \cdots (1 - x^{v_s})} . $$
:::

::: proof
A way to pay is a tuple $(e_1, \dots, e_s)$ of integers $e_i \ge 0$, where $e_i$ is the number of coins of value $v_i$, with $e_1 v_1 + \dots + e_s v_s = n$. The factor $\frac{1}{1 - x^{v_i}} = \sum_{e \ge 0} x^{e v_i}$ is the generating function of the choices of $e_i$, counted by their value $e_i v_i$. By @prop:convolution-product the coefficient of $x^n$ in the product is the number of tuples whose values add up to $n$.
:::

::: lean prop:gf-change
:::

With the five coins of 1, 5, 10, 25 and 50 cents, a computer multiplies the five series up to $x^{100}$. It finds 292 ways to pay a dollar, and without the coin of 50 cents there are 242. The function `Change` of `examples/D1/partitions` does this, one factor at a time, as Section 5 explains for the partitions.

::: check chk:gf-recurrences
1. Find $Q(x)$ and $P(x)$ of @thm:gf-rational for $a_n = 3a_{n-1} - 2a_{n-2}$ with $a_0 = 2$ and $a_1 = 3$.
2. Split $\frac{1}{(1 - x)(1 - 2x)}$ into simple fractions and find its coefficients.
3. In how many ways can you pay 10 cents with coins of 1 and 2 cents?
:::
