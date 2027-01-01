---
title: The theorem of Bruck and Ryser
---

By @prop:fnpl-matrix the matrix $A$ of a plane of order $n$ satisfies $A^{\mathsf T} A = n I + J$. Read this as a statement about quadratic forms. For a column $x \in \mathbb{Q}^v$ let $y = A x$ and $w = x_1 + \dots + x_v$. Then $y^{\mathsf T} y = x^{\mathsf T} A^{\mathsf T} A x = n \, x^{\mathsf T} x + (\mathbf{1}^{\mathsf T} x)^2$, so
$$ y_1^2 + \dots + y_v^2 = n (x_1^2 + \dots + x_v^2) + w^2 . $$ {#eq:fnpl-forms}
The left side is a sum of squares of linear forms with integer coefficients. So $n$ times a sum of $v$ squares, plus one more square, is again a sum of $v$ squares. For most $n$ this is no restriction. For some $n$ it is impossible, and the reason is the arithmetic of sums of squares.

## Sums of squares

The first tool is an identity of Euler. For $a_1, \dots, a_4$ and $b_1, \dots, b_4$ in a commutative ring,
$$ \begin{aligned} (a_1^2 + a_2^2 + a_3^2 + a_4^2)(b_1^2 + b_2^2 + b_3^2 + b_4^2) = {} & (a_1 b_1 + a_2 b_2 + a_3 b_3 + a_4 b_4)^2 \\ & + (a_1 b_2 - a_2 b_1 + a_3 b_4 - a_4 b_3)^2 \\ & + (a_1 b_3 - a_3 b_1 + a_4 b_2 - a_2 b_4)^2 \\ & + (a_1 b_4 - a_4 b_1 + a_2 b_3 - a_3 b_2)^2 . \end{aligned} $$ {#eq:fnpl-euler}
To check it, expand the right side. Each of the $16$ products $a_i^2 b_j^2$ comes once. The $24$ other products cancel in pairs. The same computation with two terms gives $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$.

::: lemma lem:fnpl-four-squares (Lagrange's four squares) {lean="none: Mathlib has the statement as Nat.sum_four_squares; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Each nonnegative integer is a sum of four squares of integers.
:::

::: proof
We have $0 = 0^2 + 0^2 + 0^2 + 0^2$ and $1 = 1^2 + 0^2 + 0^2 + 0^2$. By @eq:fnpl-euler a product of two sums of four squares is again one. Each integer $N \ge 2$ is a product of primes, so it is enough to treat a prime $p$. For $p = 2$ we have $2 = 1^2 + 1^2 + 0^2 + 0^2$. Let $p$ be odd.

*A multiple of $p$.* The $(p + 1)/2$ numbers $x^2$ with $0 \le x \le (p - 1)/2$ are different modulo $p$. Indeed $x^2 \equiv x'^2$ gives $p \mid (x - x')(x + x')$, and $0 < x + x' < p$ unless $x = x' = 0$. In the same way the $(p + 1)/2$ numbers $-1 - y^2$ with $0 \le y \le (p - 1)/2$ are different modulo $p$. Together these are $p + 1$ numbers, so one $x^2$ and one $-1 - y^2$ are equal modulo $p$. So $x^2 + y^2 + 1^2 + 0^2 = m p$ for an integer $m \ge 1$. Since $x, y < p/2$, we have $m p < p^2/4 + p^2/4 + 1 < p^2$, so $m < p$.

*Descent.* Let $m$ be the smallest positive integer such that $m p$ is a sum of four squares, say $m p = x_1^2 + x_2^2 + x_3^2 + x_4^2$. Then $m < p$. Suppose that $m > 1$. If $m$ is even, then an even number of the $x_i$ are odd. Number them so that $x_1 \equiv x_2$ and $x_3 \equiv x_4$ modulo $2$. Then
$$ \frac{m}{2} p = \Big( \frac{x_1 + x_2}{2} \Big)^2 + \Big( \frac{x_1 - x_2}{2} \Big)^2 + \Big( \frac{x_3 + x_4}{2} \Big)^2 + \Big( \frac{x_3 - x_4}{2} \Big)^2 $$
is a sum of four squares of integers, against the choice of $m$. If $m$ is odd and $m \ge 3$, choose $y_i \equiv x_i \pmod m$ with $|y_i| < m/2$. Then $y_1^2 + \dots + y_4^2 \equiv x_1^2 + \dots + x_4^2 \equiv 0 \pmod m$, so $y_1^2 + \dots + y_4^2 = m r$ with $0 \le r < m$, since the sum is less than $4 \cdot m^2/4$. If $r = 0$, then all $y_i = 0$, so $m$ divides each $x_i$, and $m^2$ divides $m p$. Then $m$ divides $p$, which is false for $1 < m < p$. So $1 \le r < m$. By @eq:fnpl-euler, with $a = x$ and $b = y$,
$$ m^2 p r = (m p)(m r) = z_1^2 + z_2^2 + z_3^2 + z_4^2 . $$
Modulo $m$ we may replace each $y_i$ by $x_i$. Then $z_1 \equiv x_1^2 + \dots + x_4^2 \equiv 0$, and $z_2 \equiv x_1 x_2 - x_2 x_1 + x_3 x_4 - x_4 x_3 = 0$. In the same way $z_3 \equiv z_4 \equiv 0$. So $p r = (z_1/m)^2 + \dots + (z_4/m)^2$ is a sum of four squares of integers with $1 \le r < m$. This is against the choice of $m$. So $m = 1$.
:::

The second tool decides which integers are sums of two squares. Here "integer" and "positive integer" differ: $0 = 0^2 + 0^2$, but $0$ is not an order.

::: lemma lem:fnpl-two-squares (Two squares) {lean="none: this library has not stated it yet"}
1. A positive integer is a sum of two squares of integers if and only if each prime $p \equiv 3 \pmod 4$ divides it an even number of times.
2. A positive integer that is a sum of two squares of rational numbers is a sum of two squares of integers.
:::

::: proof
*A prime $p \equiv 3 \pmod 4$.* Let $p$ divide $a^2 + b^2$. Suppose that $p \nmid a$. Then $c = b/a$ in $\mathbb{F}_p$ satisfies $c^2 = -1$. So $c^4 = 1$ and $c^2 \ne 1$, and $c$ has order $4$ in the group $\mathbb{F}_p^\times$ of order $p - 1$. By Lagrange's theorem $4$ divides $p - 1$, which is false. So $p \mid a$, and in the same way $p \mid b$. Then $p^2$ divides $a^2 + b^2$, and $(a/p)^2 + (b/p)^2 = (a^2 + b^2)/p^2$. Repeat this until $p$ no longer divides the sum. So $p$ divides $a^2 + b^2$ an even number of times, if $a^2 + b^2 \ne 0$.

*Part 1.* One direction is the last paragraph. Conversely, let $N > 0$ have each prime $p \equiv 3 \pmod 4$ an even number of times. Then $N = k^2 p_1 \cdots p_r$, where the $p_i$ are different primes that are $2$ or $\equiv 1 \pmod 4$. Here $2 = 1^2 + 1^2$, and each prime $p \equiv 1 \pmod 4$ is a sum of two squares by @thm:ufd-two-squares. The identity $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$ makes the product $p_1 \cdots p_r$ a sum $a^2 + b^2$, with $1 = 1^2 + 0^2$ for $r = 0$. Then $N = (k a)^2 + (k b)^2$.

*Part 2.* Let $N = (a/c)^2 + (b/c)^2$ with integers $a, b$ and $c \ge 1$. Then $c^2 N = a^2 + b^2$. Each prime $p \equiv 3 \pmod 4$ divides $c^2 N$ an even number of times by the first paragraph, and $c^2$ also an even number of times. So it divides $N$ an even number of times, and $N$ is a sum of two squares of integers by part 1.
:::

## The theorem

Bruck and Ryser proved the next theorem in 1949 [@bruck1949]. In their paper it is Theorem 1, in this form. Let $n \equiv 1$ or $2 \pmod 4$, and let the square-free part of $n$ have a prime factor of the form $4 k + 3$. Then there is no projective plane of order $n$. By @lem:fnpl-two-squares this is the statement below. Their proof uses the theory of Minkowski and Hasse on rational quadratic forms. Moorhouse gives a proof in this spirit as Theorem 14.1 of his notes, and he says that more elementary proofs came later [@moorhouse2007]. The proof below is of the elementary kind: it needs only @lem:fnpl-four-squares and @lem:fnpl-two-squares.

Before the proof, here is its plan.

1. The identity @eq:fnpl-forms holds for all rational $x$, with $v = n^2 + n + 1$ variables.
2. For $n \equiv 1, 2 \pmod 4$ one more variable makes the number of variables a multiple of $4$, and @eq:fnpl-euler turns $n$ times a sum of squares into a sum of squares.
3. We give the variables rational values one after the other, so that the squares on the two sides cancel in pairs.
4. One equation $n \alpha^2 = 1 + \beta^2$ is left, and @lem:fnpl-two-squares makes $n$ a sum of two squares of integers.

::: theorem thm:fnpl-bruck-ryser (Bruck and Ryser) {lean="none: Mathlib has no theorem on the orders of planes; the tie waits for Math3/G25/Ch05FinitePlanes.lean"}
Let $n \equiv 1$ or $2 \pmod 4$. If there is a projective plane of order $n$, then $n$ is a sum of two squares of integers.
:::

This is the **Bruck-Ryser theorem**.

::: proof
*Step 1.* Let $A$ be the incidence matrix of the plane, and let $v = n^2 + n + 1$. For $n \equiv 1 \pmod 4$ we get $v \equiv 1 + 1 + 1 = 3$, and for $n \equiv 2 \pmod 4$ we get $v \equiv 4 + 2 + 1 \equiv 3 \pmod 4$. So $v + 1$ is divisible by $4$. We take $v + 1$ rational variables $x_1, \dots, x_{v+1}$. Let $y = A (x_1, \dots, x_v)^{\mathsf T}$ and $w = x_1 + \dots + x_v$. We add $n x_{v+1}^2$ to both sides of @eq:fnpl-forms and get
$$ y_1^2 + \dots + y_v^2 + n x_{v+1}^2 = n (x_1^2 + \dots + x_{v+1}^2) + w^2 . $$

*Step 2.* By @lem:fnpl-four-squares there are integers with $n = a_1^2 + a_2^2 + a_3^2 + a_4^2$. Split $x_1, \dots, x_{v+1}$ into $(v + 1)/4$ blocks of four. For the block $b = (x_1, x_2, x_3, x_4)$ let $z_1, \dots, z_4$ be the four linear forms in the squares on the right of @eq:fnpl-euler, and do the same for each block. Then $n (x_1^2 + \dots + x_{v+1}^2) = z_1^2 + \dots + z_{v+1}^2$. The map $x \mapsto z$ is linear, and it is injective, since $z = 0$ gives $n \, x^{\mathsf T} x = 0$. So it is a bijection of $\mathbb{Q}^{v+1}$, and we may take $z_1, \dots, z_{v+1}$ as the free rational variables. Then each $y_i$, $w$ and $x_{v+1}$ is a linear form in the $z_k$ with rational coefficients, and
$$ y_1^2 + \dots + y_v^2 + n x_{v+1}^2 = z_1^2 + \dots + z_{v+1}^2 + w^2 . $$ {#eq:fnpl-br-step}

*Step 3.* We remove one square on each side at a time. Write $y_1 = c z_1 + (\text{a form in } z_2, \dots, z_{v+1})$. Let $\varepsilon = 1$ if $c \ne 1$, and $\varepsilon = -1$ if $c = 1$. The condition $y_1 = \varepsilon z_1$ reads $(c - \varepsilon) z_1 = (\text{a form in } z_2, \dots, z_{v+1})$, with $c - \varepsilon \ne 0$. So it holds when $z_1$ is a certain rational linear form in $z_2, \dots, z_{v+1}$. We put this form in place of $z_1$ everywhere. Then $y_1^2 = z_1^2$, and @eq:fnpl-br-step becomes
$$ y_2^2 + \dots + y_v^2 + n x_{v+1}^2 = z_2^2 + \dots + z_{v+1}^2 + w^2 $$
for all rational $z_2, \dots, z_{v+1}$, where now all forms are in these variables. We repeat this for $y_2$ and $z_2$, and so on, up to $y_v$ and $z_v$. Each step works, since its coefficient $c - \varepsilon$ is not $0$.

*Step 4.* After $v$ steps only $z_{v+1}$ is free, and $x_{v+1} = \alpha z_{v+1}$ and $w = \beta z_{v+1}$ with rational $\alpha$ and $\beta$. The identity is $n x_{v+1}^2 = z_{v+1}^2 + w^2$. For $z_{v+1} = 1$ it gives $n \alpha^2 = 1 + \beta^2$. The right side is at least $1$, so $\alpha \ne 0$, and
$$ n = \Big( \frac{1}{\alpha} \Big)^2 + \Big( \frac{\beta}{\alpha} \Big)^2 . $$
So $n$ is a sum of two squares of rational numbers, and of two squares of integers by @lem:fnpl-two-squares.
:::

The proof never needs to know $A$. It uses only the existence of a matrix with $A^{\mathsf T} A = n I + J$. This is why it is short, and also why it cannot see more than the arithmetic of $n$.

::: example ex:fnpl-br-six (No plane of order 6)
Let $n = 6$. Then $v = 43$, and with $x_{44}$ there are $44 = 4 \cdot 11$ variables. The program writes $6 = 0^2 + 1^2 + 1^2 + 2^2$. With $a = (0, 1, 1, 2)$ the forms of the first block are
$$ \begin{aligned} z_1 &= x_2 + x_3 + 2 x_4, & z_2 &= -x_1 - 2 x_3 + x_4, \\ z_3 &= -x_1 + 2 x_2 - x_4, & z_4 &= -2 x_1 - x_2 + x_3 . \end{aligned} $$
You can check that $z_1^2 + z_2^2 + z_3^2 + z_4^2 = 6 (x_1^2 + x_2^2 + x_3^2 + x_4^2)$: each $x_i^2$ gets $1 + 1 + 4 = 6$, and the mixed terms cancel. The other ten blocks use the same forms. After the $43$ steps of the proof we would have $6 \alpha^2 = 1 + \beta^2$ with rational $\alpha$ and $\beta$. Then $6$ is a sum of two squares of rational numbers. But $6 = 2 \cdot 3$ contains the prime $3 \equiv 3 \pmod 4$ once, so by @lem:fnpl-two-squares it is not a sum of two squares of integers, nor of rational numbers. So there is no plane of order $6$.
:::

For $n = 10$ the same steps end with $10 = 3^2 + 1^2$, which is true. So the theorem gives no information on order $10$.

::: corollary cor:fnpl-excluded (Excluded orders) {lean="none: this library has not stated it yet"}
1. There is no projective plane of order $n$ for $n \equiv 6 \pmod 8$.
2. Among the orders $2 \le n \le 40$ the theorem of Bruck and Ryser excludes exactly $6$, $14$, $21$, $22$, $30$, $33$ and $38$.
:::

::: proof
*Part 1.* Let $n \equiv 6 \pmod 8$. Then $n \equiv 2 \pmod 4$. Each square is $0$, $1$ or $4$ modulo $8$, so a sum of two squares is $0$, $1$, $2$, $4$ or $5$ modulo $8$, never $6$. So $n$ is not a sum of two squares, and @thm:fnpl-bruck-ryser excludes it.

*Part 2.* The theorem speaks only about $n \equiv 1, 2 \pmod 4$. Between $2$ and $40$ these are $2$, $5$, $6$, $9$, $10$, $13$, $14$, $17$, $18$, $21$, $22$, $25$, $26$, $29$, $30$, $33$, $34$, $37$, $38$. Twelve of them are sums of two squares: $2 = 1 + 1$, $5 = 4 + 1$, $9 = 9 + 0$, $10 = 9 + 1$, $13 = 9 + 4$, $17 = 16 + 1$, $18 = 9 + 9$, $25 = 25 + 0$, $26 = 25 + 1$, $29 = 25 + 4$, $34 = 25 + 9$ and $37 = 36 + 1$. So the theorem does not exclude them. The others are $6 = 2 \cdot 3$, $14 = 2 \cdot 7$, $21 = 3 \cdot 7$, $22 = 2 \cdot 11$, $30 = 2 \cdot 3 \cdot 5$, $33 = 3 \cdot 11$ and $38 = 2 \cdot 19$. Each contains a prime $\equiv 3 \pmod 4$ exactly once, so it is not a sum of two squares by @lem:fnpl-two-squares, and the theorem excludes it. The program finds the same list, and up to $60$ it adds $42$, $46$, $54$ and $57$.
:::

@fig:fnpl-orders shows all orders up to $40$. The prime powers have planes. The theorem excludes seven orders. For $10$ the computer search of @sec:fnpl-ten shows that no plane exists. For the twelve orders $12, 15, 18, 20, 24, 26, 28, 34, 35, 36, 39, 40$ nobody knew on 2026-12-31 whether a plane exists. @sec:fnpl-small returns to these open questions.

::: figure fig:fnpl-orders {fig=g25-fnpl-orders width=0.95}
The orders $2$ to $40$. A filled square is a prime power, and its plane is $\mathbf{P}^2(\mathbb{F}_q)$. A cross marks an order that the theorem of Bruck and Ryser excludes. The order $10$, with a ring, is excluded by a computer search. The white squares are the orders for which the question was open on 2026-12-31.
:::

::: check chk:fnpl-bruck-ryser
1. Write $15$ and $28$ as sums of four squares.
2. Does the theorem exclude $n = 45$? And $n = 49$? And $n = 62$?
3. Where does the proof use that $n \equiv 1$ or $2 \pmod 4$?
:::
