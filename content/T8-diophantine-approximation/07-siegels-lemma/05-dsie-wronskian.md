---
title: A value that is not zero
---

The third step of Thue's plan can fail. Take $P = 2x^3 + 2 - 3x^2y$ from @ex:dsie-cube-root and the first two fractions of this chapter. Since Newton's method sends $\frac54$ to $\frac{63}{50}$, we have
$$ P\bigl(\tfrac54, \tfrac{63}{50}\bigr) = 0 . $$
So two good fractions can lie on the curve $P = 0$. The derivative in $x$ helps. We have $\partial_{10}P = 6x(x - y)$, and its value at this point is $-\frac3{40}$. @fig:dsie-wronskian shows what happens near $\alpha$.

::: figure fig:dsie-wronskian {fig=t8-dsie-wronskian width=0.85}
Two graphs for $P = 2x^3 + 2 - 3x^2y$. The polynomial $P(x, \alpha)$, dashed, has a double zero at $\alpha = \sqrt[3]{2}$. The polynomial $P(x, \frac{63}{50})$ has two simple zeros near it, and one of them is $\frac54$. The vertical scale is enlarged.
:::

We know $P$ only from Siegel's lemma. How many derivatives do we need until one is not zero? The answer comes from the determinant
$$ W = P_0P_1' - P_0'P_1 . $$ {#eq:dsie-wronskian}
It is the *Wronskian* of $P_0$ and $P_1$. It does not contain $y$, and as a fixed integer polynomial it cannot vanish to a high order at a fraction with a large denominator.

::: lemma lem:dsie-determinant (The determinant) {lean="none: Mathlib has Polynomial.wronskian, but not this bound for its coefficients"}
Let $P_0$, $P_1$, $k$ and $c$ be as in @prop:dsie-thue-polynomial. Then $W \in \mathbb{Z}[x]$ is not $0$, and $H(W) \leq c^{3m}$.
:::

::: proof
By property 4, $P_1 \neq 0$. If $W = 0$, then $P_0/P_1$ has the derivative $-W/P_1^2 = 0$. So it is a rational constant, and this contradicts property 4.

The coefficient of $x^l$ in $W$ is $\sum(i' - i)g_ih_{i'}$ over the pairs with $i + i' = l + 1$. There are at most $k + 1$ such pairs, and $\lvert i' - i\rvert \leq k$. As $k + 1 \leq nm \leq 2^{nm}$, we get
$$ H(W) \leq (k+1)k\,c^{2m} \leq 4^{nm}c^{2m} \leq c^{3m} , $$
because $c \geq 8^n$.
:::

::: lemma lem:dsie-nonvanishing (A derivative that does not vanish) {lean="none: Mathlib has Gauss's lemma and Polynomial.wronskian, but no auxiliary polynomials in two variables"}
Let $P = P_0 - yP_1$ and $c$ be as in @prop:dsie-thue-polynomial. Let $p_1/q_1$ be a fraction in lowest terms with $q_1 \geq 2$, and let $p_2/q_2$ be any fraction. Then there is an integer $j$ with
$$ 0 \leq j \leq 1 + \frac{3\log c}{\log q_1}\,m \qquad\text{and}\qquad \partial_{j0}P\Bigl(\frac{p_1}{q_1}, \frac{p_2}{q_2}\Bigr) \neq 0 . $$ {#eq:dsie-order}
:::

::: proof
*The order of $W$.* Let $t \geq 0$ be the order of the zero of $W$ at $p_1/q_1$. Then $(q_1x - p_1)^t$ divides $W$ in $\mathbb{Q}[x]$. The polynomial $q_1x - p_1$ is primitive, and so is its power, by Gauss's lemma (A4, @thm:pring-gauss-lemma). Hence $(q_1x - p_1)^t$ divides $W$ in $\mathbb{Z}[x]$ (@lem:pring-divides-primitive). Compare the leading coefficients: $q_1^t$ divides a nonzero integer of absolute value at most $H(W)$. So
$$ q_1^t \leq c^{3m}, \qquad t \leq \frac{3\log c}{\log q_1}\,m . $$ {#eq:dsie-gauss}

*From $W$ to $P$.* Let $\eta = p_2/q_2$ and $R(x) = P(x, \eta) = P_0(x) - \eta P_1(x)$. Then
$$ RP_1' - R'P_1 = P_0P_1' - P_0'P_1 = W , $$
since the terms with $\eta$ cancel. Suppose that $\partial_{j0}P(p_1/q_1, \eta) = 0$ for all $j \leq t + 1$. Then $R$ has a zero of order at least $t + 2$ at $p_1/q_1$, and $R'$ has one of order at least $t + 1$. So $W$ has a zero of order at least $t + 1$ there, against the choice of $t$. Hence there is $j \leq t + 1$ with $\partial_{j0}P(p_1/q_1, \eta) \neq 0$.
:::

The bound for $j$ is a small part of $m$ if $\log q_1$ is large compared with $\log c$.

::: example ex:dsie-determinant (The determinant for the cube root of 2)
For $P_0 = 2x^3 + 2$ and $P_1 = 3x^2$ we get
$$ W = (2x^3 + 2)6x - 6x^2 \cdot 3x^2 = -6x(x^3 - 2) . $$
Its only rational zero is $0$, and it is simple. So at a point with $p_1 \neq 0$ the polynomial $P$ or $\partial_{10}P$ is not zero, whatever $p_2/q_2$ is. For $p_1 = 0$ we have $P(0, y) = 2$.
:::

The factor $x^3 - 2$ is no accident. With $\alpha$ in place of $\eta$ the proof gives $W = RP_1' - R'P_1$ for $R = P_0 - \alpha P_1$, so $f^{m-1}$ divides $W$, and the order of $W$ at $p_1/q_1$ is at most $\deg W - n(m - 1)$. Such a degree count fails in many variables, but Gauss's lemma still works there, and Chapter 8 needs it.

::: check chk:dsie-wronskian
1. Compute $W$ for $P_0 = x^4 + 4x$ and $P_1 = 2x^3 + 2$, and factor it.
2. Where does the proof use that $p_1/q_1$ is in lowest terms?
3. Let $q_1 \geq c^{30}$. How large can $j$ be for $m = 100$?
:::
