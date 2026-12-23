---
title: Convergents by matrices
---

The numbers with given first $n$ digits form an interval. This section finds its ends, its length, and what $G^n$ does on it. Products of matrices give short proofs.

By @eq:gkm-map, the point $x$ with the first digit $a$ and $Gx = t$ is $\frac{1}{a + t}$. Write such a map of $t$ as a matrix with the rows $(0, 1)$ and $(1, a)$, so that a matrix with the rows $(\alpha, \beta)$ and $(\gamma, \delta)$ stands for $t \mapsto \frac{\alpha t + \beta}{\gamma t + \delta}$. Products of matrices stand for compositions. For digits $a_1, \dots, a_n$ put
$$ \begin{pmatrix} 0 & 1 \\ 1 & a_1 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & a_2 \end{pmatrix} \cdots \begin{pmatrix} 0 & 1 \\ 1 & a_n \end{pmatrix} = \begin{pmatrix} p_{n-1} & p_n \\ q_{n-1} & q_n \end{pmatrix} . $$ {#eq:gkm-matrix}
For $n = 0$ this is the unit matrix: $p_{-1} = 1$, $q_{-1} = 0$, $p_0 = 0$ and $q_0 = 1$. One more factor on the right gives
$$ p_n = a_n p_{n-1} + p_{n-2} , \qquad q_n = a_n q_{n-1} + q_{n-2} . $$ {#eq:gkm-recurrence}
The product stands for the $n$ maps one after the other, and $t = 0$ gives $\frac{p_n}{q_n} = [0; a_1, \dots, a_n]$. This is the convergent number $n$ of $x$.

::: proposition prop:gkm-convergents (Convergents)
Let $x \in X$ and $n \ge 0$.

1. We have $p_{n-1} q_n - p_n q_{n-1} = (-1)^n$, so $\frac{p_n}{q_n}$ is in lowest terms.
2. We have $x = \dfrac{p_n + p_{n-1} \, G^n x}{q_n + q_{n-1} \, G^n x}$.
3. For $n \ge 1$ we have $q_n \ge F_{n+1}$, $p_n \ge F_n$ and $p_n(x) = q_{n-1}(Gx)$.
4. The sign of $x - \frac{p_n}{q_n}$ is $(-1)^n$, and
$$ \frac{1}{(a_{n+1} + 2) \, q_n^2} \le \frac{1}{q_n (q_n + q_{n+1})} < \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{a_{n+1} q_n^2} . $$ {#eq:gkm-error}
:::

::: proof
1. Each factor in @eq:gkm-matrix has the determinant $-1$, and the determinant of a product is the product of the determinants. A common divisor of $p_n$ and $q_n$ divides $(-1)^n$.
2. Apply the $n$ maps to $t = G^n x$. This is @eq:gkm-expansion.
3. We have $q_1 = a_1 \ge 1 = F_2$ and $q_0 = F_1$, and $p_1 = 1 = F_1$ and $p_2 = a_2 \ge F_2$. So @eq:gkm-recurrence gives the two bounds by induction. In @eq:gkm-matrix the factors after the first one give the matrix of $Gx$ for $n - 1$ digits. The first factor copies the second row of that matrix into the first row. So $p_n(x) = q_{n-1}(Gx)$.
4. Let $t = G^n x$ and $t' = G^{n+1}x$, so $\frac1t = a_{n+1} + t'$ with $0 < t' < 1$. By 2 and 1
$$ x - \frac{p_n}{q_n} = \frac{(p_{n-1} q_n - p_n q_{n-1}) \, t}{q_n (q_n + q_{n-1} t)} = \frac{(-1)^n}{q_n \big( \frac{q_n}{t} + q_{n-1} \big)} = \frac{(-1)^n}{q_n (q_{n+1} + q_n t')} . $$
This gives the sign and the two inner bounds. The outer ones follow from $a_{n+1} q_n \le q_{n+1} \le (a_{n+1} + 1) q_n$.
:::

The proof of 1 and of the two bounds in 3 uses only the digits. So these facts hold for each word $a_1, \dots, a_n$ of positive integers.

## The interval of the first digits

::: definition def:gkm-cylinder (Interval of rank n)
Let $w = (a_1, \dots, a_n)$ be a word of positive integers. Its interval $I(w)$, an *interval of rank* $n$, is the set of the $x \in (0, 1)$ whose first $n$ digits exist and are $a_1, \dots, a_n$. For $x \in X$ we write $I_n(x)$ for the interval of rank $n$ with $x$ in it. By convention the only interval of rank $0$ is $[0, 1)$.
:::

Let $\psi_w(t) = \dfrac{p_n + p_{n-1} t}{q_n + q_{n-1} t}$ for $0 \le t \le 1$. This is the inverse branch of $G^n$ for the word $w$.

::: proposition prop:gkm-cylinder (The interval of n digits)
Let $w = (a_1, \dots, a_n)$ with $n \ge 1$.

1. The map $\psi_w$ sends $(0, 1)$ one-to-one onto the interior of $I(w)$, and $G^n(\psi_w(t)) = t$. It is increasing for even $n$ and decreasing for odd $n$, with
$$ \psi_w'(t) = \frac{(-1)^n}{(q_n + q_{n-1} t)^2} . $$ {#eq:gkm-derivative}
2. The ends of $I(w)$ are $\frac{p_n}{q_n}$ and $\frac{p_n + p_{n-1}}{q_n + q_{n-1}}$. The first is the left end exactly if $n$ is even. It belongs to $I(w)$ exactly if $a_n \ge 2$. The second never belongs to $I(w)$.
3. The length is
$$ m(I(w)) = \frac{1}{q_n (q_n + q_{n-1})} , \qquad \text{so} \qquad \frac{1}{2 q_n^2} \le m(I(w)) \le \frac{1}{q_n^2} . $$ {#eq:gkm-length}
:::

::: proof
Let $0 < t < 1$. The point $\frac{1}{a_n + t}$ is in $(0, 1)$, its first digit is $a_n$, and $G$ sends it to $t$. Repeat this with $a_{n-1}, \dots, a_1$. So $\psi_w(t)$ is in $I(w)$ and $G^n(\psi_w(t)) = t$. In the same way $\psi_w(0) \in I(w)$ if $a_n \ge 2$. Conversely let $x \in I(w)$ and $t = G^n x \in [0, 1)$. Then $x = \frac{1}{a_1 + Gx}$ and so on, and $x = \psi_w(t)$. If $a_n = 1$, then $t \ne 0$, since $t = 0$ gives $G^{n-1}x = \frac{1}{a_n} = 1$, which is not in $[0, 1)$.

The derivative of $\psi_w$ has the numerator $p_{n-1} q_n - p_n q_{n-1} = (-1)^n$, which gives @eq:gkm-derivative. So $\psi_w$ is monotone, and $I(w)$ is $\psi_w((0, 1))$ with or without the end $\psi_w(0) = \frac{p_n}{q_n}$. The other end is $\psi_w(1)$. The difference of the two ends has the numerator $p_{n-1} q_n - p_n q_{n-1}$ and the denominator $q_n (q_n + q_{n-1})$. Last, $0 \le q_{n-1} \le q_n$.
:::

::: proposition prop:gkm-expansion (Numbers and sequences)
Each $x \in X$ is the limit of its convergents $\frac{p_n}{q_n}$. Each sequence $a_1, a_2, \dots$ of positive integers is the sequence of the digits of exactly one $x \in X$.
:::

::: proof
By @eq:gkm-error $\lvert x - \frac{p_n}{q_n} \rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{F_{n+1} F_{n+2}} \to 0$. The convergents depend only on the digits, so two numbers of $X$ with the same digits are equal.

Now let a sequence be given. The intervals $\psi_{(a_1, \dots, a_n)}([0, 1])$ are closed and nested, and their lengths tend to $0$ by @eq:gkm-length. So they have exactly one common point $x$. Let $y$ be the point for the sequence $a_2, a_3, \dots$ and $z$ the one for $a_3, a_4, \dots$ Then $x = \frac{1}{a_1 + y}$ and $y = \frac{1}{a_2 + z}$ with $0 \le y, z \le 1$. So $y > 0$, and in the same way $z > 0$. This gives $y < 1$. So $a_1$ is the first digit of $x$, and $Gx = y$. We repeat this with $y$. So $x$ has the digits $a_1, a_2, \dots$ They do not stop, and $x$ is irrational.
:::

::: example ex:gkm-interval (The digits 1 and 2)
For $w = (1, 2)$ we have $p_1 = 1$, $q_1 = 1$, $p_2 = 2$, $q_2 = 3$. So $I(1, 2) = \big[ \frac23, \frac34 \big)$, with the length $\frac{1}{3 \cdot 4} = \frac{1}{12}$. For $w = (1, 1)$ we have $p_2 = 1$ and $q_2 = 2$, and $I(1, 1) = \big( \frac12, \frac23 \big)$. The end $\frac12$ is missing, since its only digit is $2$.
:::

@fig:gkm-cylinders shows the intervals of rank $1$ and $2$.

::: figure fig:gkm-cylinders {fig=n16-gkm-cylinders width=0.95}
The intervals $I(a_1)$ of rank $1$ and, below, the intervals $I(a_1, a_2)$ of rank $2$. At rank $1$ the digit grows from right to left, and inside each interval the second digit grows from left to right.
:::

Any two of the intervals of all ranks are nested or disjoint. So together with $\emptyset$ they form a π-system. By @eq:gkm-length and @prop:gkm-convergents an interval of rank $n$ has at most the length $F_{n+1}^{-2}$, which tends to $0$. If $U$ is an open set, then each $x \in U \cap X$ is an inner point of all $I_n(x)$, so there is a first $n$ with $I_n(x) \subseteq U$. These first intervals are disjoint and countable in number, and
$$ U \cap X = \bigcup_j \big( I(w_j) \cap X \big) . $$ {#eq:gkm-open}
So the intervals of all ranks generate the Borel sets of $X$.

::: check chk:gkm-convergents
1. Compute $p_n$ and $q_n$ for the digits $7, 15, 1$. Which well-known fraction do you get after you add $3$?
2. Find $I(2, 1)$ and its length. Does one of its ends belong to it?
:::
