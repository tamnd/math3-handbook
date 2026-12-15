---
title: Partial fractions
---

A rational function is a quotient $P/Q$ of two polynomials. At school you add fractions: $\frac{4/3}{x - 1} + \frac{5/3}{x + 2} = \frac{3x + 1}{(x - 1)(x + 2)}$. Partial fractions go the other way. They split a rational function into simple parts, and each simple part has an antiderivative from the table. @fig:tech-partial-fractions shows the split for this example.

::: figure fig:tech-partial-fractions {fig=n1-partial-fractions width=1}
The rational function $f(x) = \frac{3x + 1}{(x - 1)(x + 2)}$ (dark) and its two simple parts $\frac{4/3}{x - 1}$ and $\frac{5/3}{x + 2}$ (light and dashed). Each part has one pole, and $f$ has both. At each $x$ the height of $f$ is the sum of the two heights; at $x = 3$ it is $\frac23 + \frac13 = 1$.
:::

## The method on an example

To split $f(x) = \frac{3x + 1}{(x - 1)(x + 2)}$, we look for numbers $A$ and $B$ with
$$ \frac{3x + 1}{(x - 1)(x + 2)} = \frac{A}{x - 1} + \frac{B}{x + 2} \quad\text{for all } x \ne 1, -2 . $$
We multiply by $(x - 1)(x + 2)$ and get $3x + 1 = A(x + 2) + B(x - 1)$ for $x \ne 1, -2$. Both sides are polynomials, so they agree at all $x$, since two polynomials that agree at infinitely many points are equal. At $x = 1$ we get $4 = 3A$, and at $x = -2$ we get $-5 = -3B$. So $A = \tfrac43$ and $B = \tfrac53$. The trick has a name, the cover-up rule: $A$ is the value at 1 of $f$ with the factor $(x - 1)$ covered. Now the table gives, for example,
$$ \int_2^4 \frac{3x + 1}{(x - 1)(x + 2)} \, dx = \Big[ \tfrac43 \ln(x - 1) + \tfrac53 \ln(x + 2) \Big]_2^4 = \tfrac43 \ln 3 + \tfrac53 \ln \tfrac32 \approx 2.1406 . $$

## The theorem

A real quadratic polynomial $x^2 + px + q$ is irreducible when it has no real root, that is when $p^2 < 4q$. Completing the square gives $x^2 + px + q = (x + p/2)^2 + d^2$ with $d = \sqrt{q - p^2/4} > 0$. The quadratic has the two complex roots $z = -p/2 \pm i d$, which are not real.

::: theorem thm:partial-fractions (Partial fractions)
Let $P$ and $Q$ be real polynomials, with $\deg P < \deg Q$ and the leading coefficient of $Q$ equal to 1. Suppose that
$$ Q(x) = (x - a_1)^{m_1} \cdots (x - a_r)^{m_r} \, (x^2 + p_1 x + q_1)^{n_1} \cdots (x^2 + p_s x + q_s)^{n_s} , $$
with distinct real numbers $a_i$ and distinct irreducible quadratics $x^2 + p_j x + q_j$. Then there are real numbers $A_{ik}$, $B_{jk}$ and $C_{jk}$ with
$$ \frac{P(x)}{Q(x)} = \sum_{i=1}^{r} \sum_{k=1}^{m_i} \frac{A_{ik}}{(x - a_i)^k} + \sum_{j=1}^{s} \sum_{k=1}^{n_j} \frac{B_{jk} x + C_{jk}}{(x^2 + p_j x + q_j)^k} $$ {#eq:tech-partial-fractions}
for all $x$ with $Q(x) \ne 0$.
:::

::: lean thm:partial-fractions
:::

The proof splits off one simple part at a time. Each step is the cover-up rule.

::: proof
We use induction on the degree of $Q$. If $\deg Q = 0$, then $Q = 1$ and $P = 0$, and the empty sum works. Let $\deg Q \ge 1$, and suppose the claim for all denominators of smaller degree.

Case 1: $Q$ has a real factor. Write $Q = (x - a)^m R$, where $a = a_1$, $m = m_1$ and $R$ is the product of the other factors, so $R(a) \ne 0$. Let $A = P(a)/R(a)$. Then the polynomial $P - AR$ has a zero at $a$, so $P - AR = (x - a) P_1$ for a polynomial $P_1$, by the division of polynomials. Thus
$$ \frac{P}{Q} = \frac{A R}{(x - a)^m R} + \frac{P - A R}{(x - a)^m R} = \frac{A}{(x - a)^m} + \frac{P_1}{(x - a)^{m-1} R} . $$
Here $\deg(P - AR) \le \max(\deg P, \deg R) < \deg Q$, so $\deg P_1 < \deg Q - 1$, which is the degree of the new denominator $(x - a)^{m-1} R$. By the induction hypothesis the last fraction has the form @eq:tech-partial-fractions.

Case 2: $Q$ has only quadratic factors. Write $Q = S^n R$, where $S = x^2 + p_1 x + q_1$, $n = n_1$, and $R$ is the product of the other factors. Let $z = -p_1/2 + i d$ be a complex root of $S$, with $d > 0$. First, a real polynomial $T$ with $T(z) = 0$ is a multiple of $S$. Indeed, divide $T$ by $S$: $T = S U + \alpha x + \beta$ with real $\alpha$ and $\beta$. Then $\alpha z + \beta = 0$. The imaginary part gives $\alpha d = 0$, so $\alpha = 0$, and then $\beta = 0$. Next, $R(z) \ne 0$. Indeed, $R(z)$ is the product of the values $S_j(z)$ of the other quadratic factors $S_j$. If $S_j(z) = 0$, then $S_j$ is a multiple of $S$. Both have the degree 2 and the leading coefficient 1, so $S_j = S$, which is false. Let $w = P(z)/R(z)$, a complex number. Since the imaginary part of $z$ is $d \ne 0$, there are real numbers $B$ and $C$ with $B z + C = w$: take $B = \operatorname{Im} w / d$ and $C = \operatorname{Re} w - B \operatorname{Re} z$. Then the real polynomial $P - (Bx + C) R$ has a zero at $z$, so it is $S P_1$ for a real polynomial $P_1$. As in case 1,
$$ \frac{P}{Q} = \frac{B x + C}{S^n} + \frac{P_1}{S^{n-1} R} , $$
and $\deg P_1 < \deg Q - 2$, the degree of $S^{n-1} R$. The induction hypothesis finishes the proof.
:::

The numbers $A_{ik}$, $B_{jk}$ and $C_{jk}$ are unique, but we do not need this. In practice you find them with the cover-up rule, or by comparing coefficients, or by putting in values of $x$. If $\deg P \ge \deg Q$, first divide: $P = Q U + P_0$ with $\deg P_0 < \deg Q$, so $P/Q = U + P_0/Q$, and the polynomial $U$ has an antiderivative by the power rule. The theorem assumes that $Q$ is a product of real linear and irreducible quadratic factors. Each real polynomial has such a factorization. This follows from the fundamental theorem of algebra, which says that each nonconstant polynomial has a complex root. The volume on complex analysis proves it.

## Integrating the simple parts

There are two kinds of simple parts. For the first kind the table gives, on each interval without $a$,
$$ \int \frac{dx}{x - a} = \ln \lvert x - a \rvert , \qquad \int \frac{dx}{(x - a)^k} = -\frac{1}{(k - 1)(x - a)^{k-1}} \quad (k \ge 2) . $$
Here $\int f$ without limits means an antiderivative of $f$, as at school. For the second kind, write $S = x^2 + px + q = (x + p/2)^2 + d^2$, and split the numerator as $Bx + C = \tfrac B2 (2x + p) + (C - \tfrac{Bp}{2})$. Since $S' = 2x + p$, the first piece is $\tfrac B2 S'/S^k$, and rules 2 and 3 of @sec:tech-table integrate it: to $\tfrac B2 \ln S$ for $k = 1$, and to $\tfrac B2 S^{1-k}/(1 - k)$ for $k \ge 2$. For the second piece the substitution $u = (x + p/2)/d$ gives
$$ \int \frac{dx}{S^k} = \frac{1}{d^{2k-1}} \int \frac{du}{(1 + u^2)^k} . $$
For $k = 1$ this is $\frac1d \arctan \frac{x + p/2}{d}$. For $k \ge 2$, integration by parts lowers $k$ by one (@exr:tech-quadratic-recursion). The result is worth a name.

::: corollary cor:tech-rational-antiderivative (Antiderivatives of rational functions)
Let $P/Q$ be a rational function, with $Q$ as in @thm:partial-fractions. On each interval without a zero of $Q$, it has an antiderivative that is a sum of a rational function, of multiples of $\ln \lvert x - a \rvert$ and $\ln(x^2 + px + q)$, and of multiples of $\arctan$ of linear functions.
:::

::: example ex:tech-repeated-factor (A repeated factor)
Split $\frac{1}{x(x + 1)^2} = \frac{A}{x} + \frac{B}{x + 1} + \frac{C}{(x + 1)^2}$. The cover-up rule at 0 gives $A = 1/(0 + 1)^2 = 1$. At $-1$, cover $(x + 1)^2$ and get $C = 1/(-1) = -1$. For $B$, compare the coefficients of $x^2$ after you multiply by $x(x + 1)^2$: $0 = A + B$, so $B = -1$. Check at $x = 1$: $1 - \tfrac12 - \tfrac14 = \tfrac14 = \frac{1}{1 \cdot 4}$. So
$$ \int_1^2 \frac{dx}{x (x + 1)^2} = \Big[ \ln x - \ln(x + 1) + \frac{1}{x + 1} \Big]_1^2 = \ln \tfrac43 - \tfrac16 \approx 0.1210 . $$
:::

::: example ex:tech-quadratic-factor (An irreducible quadratic)
The quadratic $x^2 + 2x + 5 = (x + 1)^2 + 4$ has no real root. Split the numerator: $x + 3 = \tfrac12 (2x + 2) + 2$. Then
$$ \int_0^1 \frac{x + 3}{x^2 + 2x + 5} \, dx = \tfrac12 \big[ \ln(x^2 + 2x + 5) \big]_0^1 + 2 \Big[ \tfrac12 \arctan \frac{x + 1}{2} \Big]_0^1 = \tfrac12 \ln \tfrac85 + \frac\pi4 - \arctan \tfrac12 \approx 0.5568 . $$
Here $d = 2$, and the substitution $u = (x + 1)/2$ gave the factor $\tfrac12$. The value $\arctan \tfrac12 \approx 0.4636$ comes from Chapter 16.
:::

Some integrals become rational after a substitution. For $\int_0^4 \frac{dx}{1 + \sqrt x}$, put $x = u^2$ with $u \in [0, 2]$, so $dx = 2u \, du$ by @thm:substitution. The integral becomes
$$ \int_0^2 \frac{2u}{1 + u} \, du = \int_0^2 \Big( 2 - \frac{2}{1 + u} \Big) du = 4 - 2 \ln 3 \approx 1.8028 . $$

::: pitfall pit:tech-improper-fraction
The theorem needs $\deg P < \deg Q$. For $\frac{x^2}{x^2 - 1}$, the attempt $\frac{A}{x - 1} + \frac{B}{x + 1}$ fails, since that sum tends to 0 as $x \to \infty$ while $\frac{x^2}{x^2 - 1}$ tends to 1. First divide: $\frac{x^2}{x^2 - 1} = 1 + \frac{1}{x^2 - 1} = 1 + \frac{1/2}{x - 1} - \frac{1/2}{x + 1}$.
:::

::: check chk:tech-partial-fractions
1. Split $\frac{1}{x^2 - 4}$ into partial fractions.
2. Compute $\int_3^5 \frac{dx}{x^2 - 4}$.
3. Which form does @thm:partial-fractions give for $\frac{x}{(x^2 + 1)^2}$, and what is an antiderivative?
:::
