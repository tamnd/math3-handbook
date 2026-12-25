---
title: Recurrences with an extra term
---

The Hanoi rule $T_n = 2T_{n-1} + 1$ and the rule $L_n = L_{n-1} + n$ for lines have an extra term $f(n)$ that does not contain the sequence. Such a rule is inhomogeneous. The method of this section first finds one solution, and then all the others from the homogeneous rule.

## Particular solutions

Given a linear recurrence @eq:rec-linear, its homogeneous part is the same rule with $f(n)$ replaced by 0. It has the same characteristic polynomial.

::: theorem thm:inhomogeneous-solution (Inhomogeneous recurrences)
Let $(u_n)$ be one solution of a linear recurrence. Then a sequence $(a_n)$ is a solution if and only if $(a_n - u_n)$ is a solution of its homogeneous part.
:::

::: proof
Write the rule for $a_n$ and for $u_n$ and subtract. The terms $f(n)$ cancel, and what remains is the homogeneous rule for $a_n - u_n$. The same computation read backwards proves the converse: if $a_n - u_n$ obeys the homogeneous rule, then adding the rule for $u_n$ gives the full rule for $a_n$.
:::

::: lean thm:inhomogeneous-solution
:::

A single solution $(u_n)$ is called a particular solution. So the solutions are
$$ a_n = u_n + h_n , $$
where $(h_n)$ runs through the solutions of the homogeneous part, which Sections 2 and 3 describe. The start values fix the constants in $h_n$ at the end, after the particular solution is found.

How do we find a particular solution? For the common case where $f(n)$ is a polynomial times a power, the theory of Section 3 tells us what to try.

::: proposition prop:rec-particular (A particular solution)
Let the extra term be $f(n) = Q(n) s^n$, where $Q$ is a polynomial of degree $d$ and $s \ne 0$. Let $m$ be the multiplicity of $s$ as a root of the characteristic polynomial $p$, with $m = 0$ when $p(s) \ne 0$. Then the recurrence has a particular solution of the form $u_n = n^m q(n) s^n$, with a polynomial $q$ of degree at most $d$.
:::

::: proof
Let $(a_n)$ be any solution. The rule @eq:rec-linear for $n + k$ in place of $n$ says that $L_p a$ is the sequence $g$ with $g_n = f(n + k) = Q(n + k) s^k \cdot s^n$, a polynomial of degree $d$ times $s^n$. By part 2 of @lem:rec-step, applying $\Delta_s$ to $g$ lowers the degree of the polynomial, so $d + 1$ steps give the zero sequence. By @lem:rec-peel, used $d + 1$ times,
$$ L_{p(x)(x - s)^{d+1}} \, a = \Delta_s \bigl( \Delta_s ( \cdots \Delta_s (L_p a) \cdots ) \bigr) = 0 , $$
so $a$ obeys $p(x)(x - s)^{d+1}$, in which $s$ is a root of multiplicity $m + d + 1$. By @thm:repeated-roots-solution, $a_n$ is the sum of $q^*(n) s^n$, with $\deg q^* < m + d + 1$, and of terms $q_j(n) r_j^n$ for the other roots $r_j$ of $p$, with $\deg q_j$ less than their multiplicity in $p$. These terms, and the terms $c_i n^i s^n$ of $q^*(n) s^n$ with $i < m$, solve the homogeneous part, by @thm:repeated-roots-solution again. Remove them from $a_n$. What is left is still a solution, by @thm:inhomogeneous-solution, and it has the form $\sum_{i=m}^{m+d} c_i n^i s^n = n^m q(n) s^n$.
:::

::: lean prop:rec-particular
:::

In practice we put $n^m q(n) s^n$ with unknown coefficients in the rule, and compare the two sides. The proposition promises that the equations have a solution.

## Examples

::: example ex:rec-hanoi-again (Hanoi again)
For $T_n = 2T_{n-1} + 1$, the extra term is $1 = 1 \cdot 1^n$, with $d = 0$ and $s = 1$. The characteristic polynomial $x - 2$ does not vanish at 1, so we try a constant $u_n = c$. Then $c = 2c + 1$ gives $c = -1$. The homogeneous part $T_n = 2T_{n-1}$ has the solutions $b 2^n$, so $T_n = b 2^n - 1$, and $T_0 = 0$ gives $b = 1$. This is @prop:hanoi-moves again, now found without a guess.
:::

::: example ex:rec-lines-again (Lines again)
For $L_n = L_{n-1} + n$, the extra term is $n = n \cdot 1^n$, with $d = 1$ and $s = 1$. Now 1 is a root of $x - 1$ with $m = 1$, so we try $u_n = n(\alpha n + \beta)$. The rule asks for
$$ n(\alpha n + \beta) - (n - 1)\bigl(\alpha (n - 1) + \beta\bigr) = \alpha (2n - 1) + \beta = n , $$
so $2\alpha = 1$ and $\beta - \alpha = 0$, that is, $\alpha = \beta = \frac12$. The homogeneous solutions are the constants, so $L_n = b + \frac{n(n+1)}{2}$, and $L_0 = 1$ gives $b = 1$, as in @prop:lines-regions. If we had tried $u_n = \alpha n + \beta$ without the factor $n^m$, the equations would have had no solution.
:::

::: example ex:rec-exponential-term (A power as the extra term)
Solve $a_n = 3a_{n-1} + 2^n$ with $a_0 = 0$. Here $s = 2$ is not a root of $x - 3$, so we try $u_n = c 2^n$. The rule asks for $c 2^n = 3c 2^{n-1} + 2^n$, so $c = \frac32 c + 1$ and $c = -2$. Thus $a_n = b 3^n - 2^{n+1}$, and $a_0 = 0$ gives $b = 2$:
$$ a_n = 2 \cdot 3^n - 2^{n+1} . $$
Check: $a_1 = 0 + 2 = 2 = 6 - 4$, and $a_2 = 6 + 4 = 10 = 18 - 8$.
:::

The extra term $2^n$ in the last example is the case $m = 0$. With the rule $a_n = 2a_{n-1} + 2^n$, where 2 is a root, the trial $c 2^n$ fails, and $c n 2^n$ works (@exr:rec-inhomogeneous). When $f(n)$ is a sum of several terms of the form $Q(n) s^n$, find a particular solution for each term and add them, since the rule is linear.

::: pitfall pit:rec-constants-first
Fix the constants of the homogeneous solution only after you add the particular solution. In @ex:rec-hanoi-again, if you first fit $b 2^n$ to $T_0 = 0$, you get $b = 0$, and then $0 - 1$ is not the answer. The start values apply to the whole solution $u_n + h_n$, not to one part of it.
:::

::: check chk:rec-inhomogeneous
1. Which form of particular solution does @prop:rec-particular give for $a_n = 5a_{n-1} + 3$? Find it.
2. Which form does it give for $a_n = a_{n-1} + n^2$, and why does the trial $\alpha n^2 + \beta n + \gamma$ fail?
3. Solve $a_n = 2a_{n-1} + 3$ with $a_0 = 1$.
:::
