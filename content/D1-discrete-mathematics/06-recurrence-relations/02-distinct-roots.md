---
title: Linear recurrences and distinct roots
---

The recurrences $T_n = 2T_{n-1} + 1$, $L_n = L_{n-1} + n$ and $F_n = F_{n-1} + F_{n-2}$ of Section 1 have one thing in common. Each gives a term as a sum of fixed multiples of the terms before it, plus maybe a term that depends only on $n$. This section and the next two solve all recurrences of this kind.

## Linear recurrences

::: definition def:linear-recurrence (Linear recurrence)
Let $k \ge 1$, let $c_1, \dots, c_k$ be numbers with $c_k \ne 0$, and let $(f(n))_{n \ge k}$ be a sequence. The rule
$$ a_n = c_1 a_{n-1} + c_2 a_{n-2} + \dots + c_k a_{n-k} + f(n) \qquad \text{for } n \ge k $$ {#eq:rec-linear}
is a **linear recurrence** of order $k$ with constant coefficients. It is homogeneous when $f(n) = 0$ for each $n$. A solution is a [[sequence]] $(a_n)_{n \ge 0}$ that obeys the rule for each $n \ge k$.
:::

::: lean def:linear-recurrence
:::

The Fibonacci rule is homogeneous of order 2 with $c_1 = c_2 = 1$. The Hanoi rule has order 1, with $c_1 = 2$ and $f(n) = 1$. The rule $D_n = n D_{n-1} + (-1)^n$ of Chapter 5 is linear, but its coefficient $n$ is not constant, so the methods of this chapter do not apply to it. The rule $a_n = a_{n-1}^2$ is not linear. The condition $c_k \ne 0$ says that the rule reaches back exactly $k$ places.

::: proposition prop:rec-solutions (Solutions of a linear recurrence)
Take a linear recurrence of order $k$.

1. For any numbers $u_0, \dots, u_{k-1}$, the recurrence has exactly one solution with $a_i = u_i$ for $i = 0, \dots, k - 1$.
2. If the recurrence is homogeneous, $(a_n)$ and $(b_n)$ are solutions, and $s$ and $t$ are numbers, then $(s a_n + t b_n)$ is a solution.
:::

::: proof
Part 1 is a [[recursive-definition|recursive definition]] with $k$ start values: the rule gives each term from earlier ones, so there is exactly one such sequence (@prop:recursion-unique). For part 2, multiply the rule for $a_n$ by $s$ and the rule for $b_n$ by $t$, and add.
:::

::: lean prop:rec-solutions
:::

So a solution is fixed by its first $k$ terms, and to solve a recurrence means to find a formula for the solution with given first terms. Part 2 lets us build solutions from simple ones.

## Geometric solutions

Which geometric sequences $a_n = r^n$, with $r \ne 0$, solve a homogeneous linear recurrence? Put $r^n$ in @eq:rec-linear with $f = 0$:
$$ r^n - c_1 r^{n-1} - \dots - c_k r^{n-k} = r^{n-k} \left( r^k - c_1 r^{k-1} - \dots - c_{k-1} r - c_k \right) . $$
This is zero for each $n \ge k$ exactly when the polynomial in the brackets is zero at $r$.

::: definition def:recurrence-characteristic-polynomial (Characteristic polynomial)
The **characteristic polynomial of a recurrence** @eq:rec-linear is
$$ p(x) = x^k - c_1 x^{k-1} - c_2 x^{k-2} - \dots - c_{k-1} x - c_k . $$
:::

::: lean def:recurrence-characteristic-polynomial
:::

The constant term of $p$ is $-c_k \ne 0$, so 0 is not a root of $p$. The rule $F_n = F_{n-1} + F_{n-2}$ has the characteristic polynomial $x^2 - x - 1$, and $a_n = 5a_{n-1} - 6a_{n-2}$ has $x^2 - 5x + 6 = (x - 2)(x - 3)$. To write down $p$, move all terms of the rule to the left, and replace $a_{n-i}$ by $x^{k-i}$.

::: proposition prop:rec-geometric-solution (Geometric solutions)
Let $r \ne 0$. The sequence $(r^n)$ solves the homogeneous recurrence with characteristic polynomial $p$ if and only if $p(r) = 0$.
:::

::: proof
By the computation above, the rule fails at $n$ by $r^{n-k} p(r)$, and $r^{n-k} \ne 0$.
:::

::: lean prop:rec-geometric-solution
:::

So $2^n$ and $3^n$ solve $a_n = 5a_{n-1} - 6a_{n-2}$, and by @prop:rec-solutions, so does $b_1 2^n + b_2 3^n$ for any numbers $b_1$ and $b_2$. Are these all the solutions? Yes, and the reason is that there are enough of them to fit any two start values.

## The theorem

::: theorem thm:distinct-roots-solution (Distinct roots)
Take a homogeneous linear recurrence of order $k$ whose characteristic polynomial has $k$ distinct roots $r_1, \dots, r_k$, real or complex. Then a sequence $(a_n)$ is a solution if and only if there are numbers $b_1, \dots, b_k$ with
$$ a_n = b_1 r_1^n + b_2 r_2^n + \dots + b_k r_k^n \qquad \text{for each } n \ge 0 . $$
:::

::: proof
The sequences of this form are solutions, by @prop:rec-geometric-solution and part 2 of @prop:rec-solutions. We prove the converse here for $k = 2$, and for all $k$ in Section 3, as a case of @thm:repeated-roots-solution.

Let $k = 2$, with roots $r_1 \ne r_2$, and let $(a_n)$ be a solution. We look for $b_1$ and $b_2$ with
$$ b_1 + b_2 = a_0 , \qquad b_1 r_1 + b_2 r_2 = a_1 . $$
Subtract $r_1$ times the first equation from the second: $b_2 (r_2 - r_1) = a_1 - r_1 a_0$. Since $r_2 \ne r_1$, this gives $b_2$, and then $b_1 = a_0 - b_2$. With these numbers the sequence $b_1 r_1^n + b_2 r_2^n$ is a solution with the same first two terms as $(a_n)$. By part 1 of @prop:rec-solutions the two sequences are equal.
:::

::: lean thm:distinct-roots-solution
:::

The proof is also the method. To solve a homogeneous recurrence:

1. write down the characteristic polynomial and find its roots;
2. if the roots are distinct, write the solution as $b_1 r_1^n + \dots + b_k r_k^n$ with unknown $b_i$;
3. find the $b_i$ from the start values, which give $k$ linear equations.

::: example ex:rec-two-roots (Two roots)
Solve $a_n = a_{n-1} + 6 a_{n-2}$ for $n \ge 2$, with $a_0 = 1$ and $a_1 = 8$. The characteristic polynomial is $x^2 - x - 6 = (x - 3)(x + 2)$, with the roots 3 and $-2$. So $a_n = b_1 3^n + b_2 (-2)^n$, and the start values give $b_1 + b_2 = 1$ and $3b_1 - 2b_2 = 8$. Then $5b_1 = 10$, so $b_1 = 2$, $b_2 = -1$ and
$$ a_n = 2 \cdot 3^n - (-2)^n . $$
Check: the rule gives $a_2 = 8 + 6 = 14$, and the formula gives $18 - 4 = 14$. For large $n$ the term $2 \cdot 3^n$ is much larger than the other, so $a_n$ grows like $3^n$.
:::

The root of largest absolute value decides how fast a solution grows, unless its coefficient is zero. A negative root makes the signs of its term alternate.

## Complex roots

The roots of the characteristic polynomial can be complex numbers, even when the coefficients are real. The theorem and its proof still hold, since the proof uses only the rules of arithmetic, which complex numbers obey. The solution of a recurrence with real start values is real, even when the formula uses complex numbers.

::: example ex:rec-complex-roots (A rule with period 6)
Let $a_n = a_{n-1} - a_{n-2}$, with $a_0 = 0$ and $a_1 = 1$. The terms are
$$ 0, 1, 1, 0, -1, -1, 0, 1, 1, 0, \dots , $$
and they repeat after six steps: $a_{n+3} = a_{n+2} - a_{n+1} = -a_n$, so $a_{n+6} = a_n$. The characteristic polynomial $x^2 - x + 1$ has the roots $\omega = \frac{1 + i\sqrt{3}}{2}$ and $\bar\omega = \frac{1 - i\sqrt{3}}{2}$. The start values give $b_1 + b_2 = 0$ and $b_1 \omega + b_2 \bar\omega = 1$, so $b_1 = 1/(\omega - \bar\omega) = 1/(i\sqrt{3})$ and $b_2 = -b_1$. Thus
$$ a_n = \frac{\omega^n - \bar\omega^n}{i \sqrt{3}} . $$
The roots lie on the unit circle, and $\omega^3 = -1$, so $\omega^6 = 1$, which explains the period.
:::

@fig:rec-roots shows the roots of three rules. The roots of the Fibonacci rule are real and distinct; we study them in Section 5. The rule in the middle has a double root, and @thm:distinct-roots-solution does not apply to it. The next section treats this case.

::: figure fig:rec-roots {fig=d1-characteristic-roots width=0.9}
The roots of three characteristic polynomials as points of the plane. Left: $\phi$ and $\psi$ for the Fibonacci rule, as in Section 5. Middle: the double root 2 of $x^2 - 4x + 4$, drawn with a ring. Right: the roots $\omega$ and $\bar\omega$ of $x^2 - x + 1$ on the unit circle, for the rule of @ex:rec-complex-roots.
:::

::: check chk:rec-distinct
1. Write down the characteristic polynomial of $a_n = 7a_{n-1} - 12a_{n-2}$ and its roots.
2. Solve this recurrence with $a_0 = 2$ and $a_1 = 7$.
3. Which geometric sequences $r^n$ solve $a_n = 4a_{n-2}$?
:::
