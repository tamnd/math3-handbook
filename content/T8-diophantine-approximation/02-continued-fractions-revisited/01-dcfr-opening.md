---
title: Two numbers with the same tail
---

The numbers $\sqrt2$ and $\frac{3+\sqrt2}{7}$ have the partial quotients
$$ \sqrt2 = [1; 2, 2, 2, 2, \dots], \qquad \frac{3+\sqrt2}{7} = [0; 1, 1, 1, 2, 2, 2, \dots] . $$
From some place on the two lists are the same (@fig:dcfr-tails). How do we see this without the expansions? The answer is a relation between the two numbers with integer coefficients.

## Products of matrices

Let $\xi$ be irrational, with the partial quotients $a_0, a_1, \dots$, the convergents $p_n/q_n$ and the complete quotients $x_n = [a_n; a_{n+1}, \dots]$, so $x_0 = \xi$ (@sec:cfr-finite). The recurrence of T1 is a product of matrices of determinant $-1$ (@thm:cfr-recurrence):
$$ \begin{pmatrix} a_0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} a_1 & 1 \\ 1 & 0 \end{pmatrix}\cdots\begin{pmatrix} a_n & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} p_n & p_{n-1} \\ q_n & q_{n-1} \end{pmatrix}, \qquad \xi = \frac{p_n x_{n+1} + p_{n-1}}{q_n x_{n+1} + q_{n-1}} . $$ {#eq:dcfr-matrix}
A matrix with rows $(a, b)$ and $(c, d)$ acts on an irrational number $x$ by $x \mapsto \frac{ax+b}{cx+d}$. The denominator is not $0$, because $x$ is irrational and $(c, d) \neq (0, 0)$. A product of matrices acts as the composition.

::: definition def:dcfr-equivalent (Equivalent numbers)
Two irrational real numbers $\xi$ and $\eta$ are equivalent if $\eta = \frac{a\xi + b}{c\xi + d}$ for some integers $a, b, c, d$ with $ad - bc = \pm1$.
:::

The integer matrices of determinant $\pm1$ form a group, so this is an equivalence relation. By @eq:dcfr-matrix each $\xi$ is equivalent to all its complete quotients.

::: example ex:dcfr-root-two (A joining matrix)
We have $\frac{3+\sqrt2}{7} = [0; 1, 1, \sqrt2]$, and the product of the matrices for $0, 1, 1$ has the rows $(1, 1)$ and $(2, 1)$. So
$$ \frac{\sqrt2 + 1}{2\sqrt2 + 1} = \frac{(\sqrt2+1)(2\sqrt2-1)}{7} = \frac{3+\sqrt2}{7}, \qquad 1\cdot1 - 1\cdot2 = -1 . $$
The two numbers are equivalent.
:::

::: pitfall pit:dcfr-determinant
Integer coefficients are not enough. The matrix with rows $(2, 0)$ and $(0, 1)$ sends $\sqrt2$ to $2\sqrt2 = [2; 1, 4, 1, 4, \dots]$, but its determinant is $2$. By the next theorem the two numbers are not equivalent.
:::

## Serret's theorem

::: theorem thm:dcfr-serret (Serret) {lean="none: Mathlib has no theorem about two numbers with the same tail"}
Let $\xi$ and $\eta$ be irrational real numbers with the complete quotients $x_n$ and $y_n$. They are equivalent if and only if $x_m = y_k$ for some $m, k \geq 0$, so that the partial quotients agree from some place on, after a shift.
:::

For the proof we must recognize a continued fraction in a matrix. The next lemma does this when the first column is larger than the second.

::: lemma lem:dcfr-tail (A complete quotient from a matrix) {lean="none: a step of the theorem of Serret, not in Mathlib"}
Let $P, P', Q, Q'$ be integers with $PQ' - P'Q = \pm1$ and $Q > Q' > 0$. Let $x > 1$ be irrational and $\eta = \frac{Px + P'}{Qx + Q'}$. Then $x$ is a complete quotient of $\eta$.
:::

::: proof
The numbers $P$ and $Q$ have no common factor, and $Q \geq 2$. So $P/Q$ is not an integer. By @prop:cfr-rational-finite it has exactly two finite expansions, and their lengths differ by one. Hence we can write $P/Q = [b_0; b_1, \dots, b_m]$ with $m \geq 1$ and with $(-1)^{m-1} = PQ' - P'Q$. The integer $b_0$ may be negative, and $b_i \geq 1$ for $i \geq 1$.

Let $p_i/q_i$ be the convergents of this expansion. Then $p_m = P$ and $q_m = Q$, because both fractions are in lowest terms with a positive denominator. By @prop:cfr-determinant, $Pq_{m-1} - p_{m-1}Q = (-1)^{m-1} = PQ' - P'Q$. Therefore $P(Q' - q_{m-1}) = Q(P' - p_{m-1})$, and $Q$ divides $Q' - q_{m-1}$. Here $0 < Q' < Q$ and $0 < q_{m-1} \leq q_m = Q$, so $\lvert Q' - q_{m-1}\rvert < Q$. The difference is $0$, and then $P' = p_{m-1}$ too. By @thm:cfr-recurrence $\eta = \frac{p_m x + p_{m-1}}{q_m x + q_{m-1}} = [b_0; b_1, \dots, b_m, x]$. Replace $x > 1$ by its own infinite expansion, whose first partial quotient is at least $1$. This is an infinite expansion of $\eta$, and an irrational number has only one (@sec:cfr-infinite). So $x$ is the complete quotient of $\eta$ with the index $m + 1$.
:::

We now prove @thm:dcfr-serret. The plan is this. Write $\eta$ with a complete quotient $x_{n+1}$ of $\xi$, look at the new matrix for large $n$, and see that its first column is larger than the second.

::: proof
Suppose first that $x_m = y_k$. By @eq:dcfr-matrix $\xi$ is equivalent to $x_m$ and $\eta$ is equivalent to $y_k$. So $\xi$ and $\eta$ are equivalent. (For $m = 0$ there is nothing to prove, because $x_0 = \xi$.)

Now let $\eta = \frac{a\xi+b}{c\xi+d}$ with $ad - bc = \pm1$. If $c\xi + d < 0$, we change the sign of all four integers. So we may suppose $c\xi + d > 0$. For $n \geq 2$ insert @eq:dcfr-matrix:
$$ \eta = \frac{P x_{n+1} + P'}{Q x_{n+1} + Q'}, \qquad Q = cp_n + dq_n, \quad Q' = cp_{n-1} + dq_{n-1}, $$
with $P = ap_n + bq_n$ and $P' = ap_{n-1} + bq_{n-1}$. The determinant $PQ' - P'Q$ is the product of two determinants $\pm1$. We compare $Q$ and $Q'$. Since
$$ Q = q_n(c\xi + d) + c\,(p_n - q_n\xi), \qquad Q' = q_{n-1}(c\xi+d) + c\,(p_{n-1} - q_{n-1}\xi) $$
and $p_n - q_n\xi \to 0$ (@thm:cfr-error), we obtain $Q' \to \infty$. The difference $Q - Q'$ is $(q_n - q_{n-1})(c\xi + d)$ plus a term that tends to $0$. Since $q_n - q_{n-1} \geq q_{n-2}$, also $Q - Q' \to \infty$. For large $n$ we have $Q > Q' > 0$, and $x_{n+1} > 1$ is irrational. By @lem:dcfr-tail the number $x_{n+1}$ is a complete quotient of $\eta$.
:::

## The same picture in another basis

In T1 the convergents of $\xi$ are the corners of two polygons, the sails, on the two sides of the line $y = \xi x$ (@fig:cfr-lattice-sail). A matrix of determinant $\pm1$ sends the lattice $\mathbb{Z}^2$ to itself and the line of $\xi$ to the line of $\eta$ (@fig:dcfr-geodesic).

::: figure fig:dcfr-geodesic {fig=t8-dcfr-geodesic width=1.0}
The lines of slope $\sqrt2$ and $\frac{3+\sqrt2}{7}$, with the convergents as points $(q_n, p_n)$ and the two sails through them. The matrix of @ex:dcfr-root-two sends the marked corners on the left to the marked corners on the right. The corners $(0, 1)$ and $(1, 0)$ on the right are not images of corners.
:::

In the figure the map is $(q, p) \mapsto (2p + q, p + q)$. It sends the corners $(1, 1)$, $(2, 3)$, $(5, 7)$ of $\sqrt2$ to the corners $(3, 2)$, $(8, 5)$, $(19, 12)$ of $\frac{3+\sqrt2}{7}$. The beginning of a sail depends on the axes, and the map moves them. Far from $0$ the sail depends on the line only, and equivalent numbers share this part.

::: check chk:dcfr-opening
1. Find the first complete quotient that $\sqrt2$ and $1 + \sqrt2$ share, and a matrix that joins them.
2. Which matrix joins $\xi$ and $\xi + 5$? Which one joins $\xi$ and $1/\xi$?
3. Where does the proof of @lem:dcfr-tail use that a rational number has two expansions?
:::
