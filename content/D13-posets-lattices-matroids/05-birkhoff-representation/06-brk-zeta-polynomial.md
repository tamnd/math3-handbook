---
title: The zeta polynomial
---

The order polynomial of Chapter 2 counts the order-preserving maps from $P$ to the chain $[m]$. This section counts a second thing, the multichains of a poset, and shows that the two counts agree when the poset is $J(P)$. A *multichain* with $k$ terms in a poset is a sequence $x_1 \le x_2 \le \dots \le x_k$, in which repetitions are allowed, as in D2 Chapter 9.

::: definition def:brk-zeta-polynomial (Zeta polynomial) {lean="none: Mathlib has no zeta polynomial; planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset, and let $m \ge 2$ be an integer. Then $Z(P, m)$ is the number of multichains $x_1 \le x_2 \le \dots \le x_{m-1}$ in $P$. @prop:brk-zeta-values shows that there is exactly one polynomial that takes the value $Z(P, m)$ at each integer $m \ge 2$. This polynomial is the **zeta polynomial** of $P$, and we also write $Z(P, m)$ for its value at any number $m$.
:::

The shift by one in the number of terms is chosen so that the formulas below look simple. For $m = 2$ a multichain is one element, so $Z(P, 2) = \lvert P \rvert$. For $m = 3$ it is a pair $x_1 \le x_2$, so $Z(P, 3)$ is the number of pairs with $x_1 \le x_2$. The values at $m = 1$, $0$ and $-1$ are values of the polynomial, and they need not count anything.

## The polynomial and its values

For a finite poset $P$, let $a_i$ be the number of chains $y_1 < y_2 < \dots < y_i$ with $i$ elements, for $i \ge 1$. If $P$ has a least element $\hat{0}$ and a greatest element $\hat{1}$, let $b_i$ be the number of chains $\hat{0} = y_0 < y_1 < \dots < y_i = \hat{1}$ of length $i$, for $i \ge 0$. So $b_0 = 1$ when $\hat{0} = \hat{1}$, and $b_0 = 0$ otherwise. We use the binomial coefficient as a polynomial in $m$:
$$ \binom{m}{i} = \frac{m (m - 1) \cdots (m - i + 1)}{i!} , \qquad \binom{m}{0} = 1 . $$
At $m = -1$ this gives $\binom{-1}{i} = (-1)^i$, since the numerator is $(-1)(-2) \cdots (-i) = (-1)^i \, i!$.

::: proposition prop:brk-zeta-values (The polynomial and its values) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset.

1. For each integer $m \ge 2$,
$$ Z(P, m) = \sum_{i \ge 1} a_i \binom{m - 2}{i - 1} . $$
So the zeta polynomial exists and is unique. It is $0$ for $P = \varnothing$. For $P \ne \varnothing$ its degree is $h(P) - 1$, where $h(P)$ is the largest number of elements of a chain.
2. Let $P$ have a least element $\hat{0}$ and a greatest element $\hat{1}$. Then for each integer $m \ge 2$,
$$ Z(P, m) = \zeta^m(\hat{0}, \hat{1}) = \sum_{i \ge 0} b_i \binom{m}{i} . $$
3. In the case of Part 2, $Z(P, 1) = 1$ and $Z(P, -1) = \mu(\hat{0}, \hat{1})$. Also $Z(P, 0) = 0$ if $\hat{0} \ne \hat{1}$, and $Z(P, m) = 1$ for all $m$ if $P$ has one element.
:::

::: proof
Part 1. Let $m \ge 2$, and let $x_1 \le \dots \le x_{m-1}$ be a multichain. It has $m - 1 \ge 1$ terms. Its different values form a chain $y_1 < \dots < y_i$ with $i \ge 1$, and the multichain repeats $y_1$ some $n_1 \ge 1$ times, then $y_2$ some $n_2 \ge 1$ times, and so on. Conversely, a chain with $i$ elements and numbers $n_1, \dots, n_i \ge 1$ with the sum $m - 1$ give exactly one multichain. The number of such sequences $n_1, \dots, n_i$ is the number of ways to choose $i - 1$ cuts among the $m - 2$ gaps between $m - 1$ points in a row, that is, $\binom{m - 2}{i - 1}$. This proves the formula.

Each $\binom{m - 2}{i - 1}$ is a polynomial in $m$ of degree $i - 1$. So the sum is a polynomial. Its degree is the largest $i$ with $a_i > 0$, minus $1$, that is, $h(P) - 1$, and its leading coefficient is $a_{h(P)} / (h(P) - 1)! > 0$. Two polynomials that agree at the infinitely many integers $m \ge 2$ are equal. For $P = \varnothing$ each $a_i$ is $0$.

Part 2. Each multichain $x_1 \le \dots \le x_{m-1}$ of $P$ gives the multichain $\hat{0} = u_0 \le u_1 \le \dots \le u_m = \hat{1}$ with $u_j = x_j$ for $1 \le j \le m - 1$, and conversely. By Part 1 of @prop:mob-zeta-powers, their number is $\zeta^m(\hat{0}, \hat{1})$. Now count them in a second way. Call the step $j$, for $1 \le j \le m$, a step up when $u_{j-1} < u_j$. The different values of $u_0, \dots, u_m$ form a chain $\hat{0} = y_0 < \dots < y_i = \hat{1}$, and exactly $i$ of the $m$ steps go up. The multichain is fixed by this chain and by the set of the steps that go up. Each chain of length $i$ and each set of $i$ steps among $m$ arise. So the number is $\sum_i b_i \binom{m}{i}$. When $\hat{0} = \hat{1}$, the only multichain is constant, and the sum is $b_0 = 1$.

Part 3. By Part 2 the zeta polynomial is $\sum_i b_i \binom{m}{i}$. Let $\hat{0} \ne \hat{1}$. Then $b_0 = 0$, and $b_1 = 1$, since the only chain of length $1$ is $\hat{0} < \hat{1}$. At $m = 1$ only $\binom{1}{0}$ and $\binom{1}{1}$ are not $0$, so $Z(P, 1) = b_0 + b_1 = 1$. At $m = 0$ only $\binom{0}{0} = 1$ is not $0$, so $Z(P, 0) = b_0 = 0$. At $m = -1$,
$$ Z(P, -1) = \sum_{i \ge 1} (-1)^i b_i = \mu(\hat{0}, \hat{1}) $$
by @thm:mob-hall. If $P$ has one element, then each multichain is constant, $Z(P, m) = 1$ for each $m \ge 2$, and so the polynomial is the constant $1$. Then $Z(P, -1) = 1 = \mu(\hat{0}, \hat{0})$.
:::

These are the values in [@stanley2012, Proposition 3.12.1]. Part 2 also gives the degree in another form: if $\hat{0} \ne \hat{1}$, the degree is the length of the longest chain from $\hat{0}$ to $\hat{1}$. Part 3 needs $\hat{0}$ and $\hat{1}$. For $P = 2 + 1$, with $a < b$ and $c$ apart, we have $a_1 = 3$ and $a_2 = 1$. So $Z(2 + 1, m) = 3 + (m - 2) = m + 1$, and the value at $m = 1$ is $2$, not $1$.

## Down-sets and order-preserving maps

For the lattice $J(P)$, the zeta polynomial is a polynomial that we already know.

::: proposition prop:brk-zeta-order (The zeta polynomial of $J(P)$) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ be a finite poset. Then $Z(J(P), m) = \Omega(P, m)$ for each integer $m \ge 2$. So the zeta polynomial of $J(P)$ is the order polynomial of $P$.
:::

::: proof
Let $m \ge 2$. A multichain $D_1 \subseteq \dots \subseteq D_{m-1}$ in $J(P)$ is the same as a sequence of down-sets $D_1 \subseteq \dots \subseteq D_{m-1} \subseteq D_m$ with $D_m = P$. By @sec:lnx-order-polynomial, these sequences correspond one to one to the order-preserving maps $f : P \to [m]$, through $D_k = \{x : f(x) \le k\}$. So the two numbers are equal for each $m \ge 2$. By @thm:lnx-order-polynomial, $\Omega(P, m)$ is a polynomial in $m$ when $P \ne \varnothing$. For $P = \varnothing$, both sides are $1$ for each $m$. Two polynomials that agree at all integers $m \ge 2$ are equal.
:::

[@stanley2012, Section 3.12] states this as $\Omega_P(m) = Z(J(P), m)$. With @prop:brk-zeta-values it gives facts on the order polynomial for free. Let $P$ have $n \ge 1$ elements. The lattice $J(P)$ has $\hat{0} = \varnothing \ne P = \hat{1}$, so:

- $\Omega(P, 1) = 1$ and $\Omega(P, 0) = 0$;
- $\Omega(P, 2) = \lvert J(P) \rvert$, the number of down-sets;
- $\Omega(P, -1) = \mu(\varnothing, P)$, the Möbius function of the lattice $J(P)$;
- the degree of $\Omega(P, m)$ is the length $n$ of $J(P)$, and the leading coefficient is $b_n / n!$, where $b_n = e(P)$ is the number of maximal chains of $J(P)$, by @prop:brk-maximal-chains.

The first and second facts are easy to see directly. The last fact is part of @thm:lnx-order-polynomial. The third fact is new: it computes a Möbius function from a count of maps.

::: example ex:brk-zeta-two-one (The poset $2 + 1$)
By Chapter 2, $\Omega(2 + 1, m) = m^2 (m + 1) / 2$. Let us find it again from the lattice $J(2 + 1)$ of @fig:brk-down-sets. The chains from $\varnothing$ to $\{a, b, c\}$ are: one chain of length $1$; four chains of length $2$, one through each of the four middle elements; and the three maximal chains of length $3$. So $b_1 = 1$, $b_2 = 4$, $b_3 = 3$, and
$$ Z(J(2 + 1), m) = m + 4 \binom{m}{2} + 3 \binom{m}{3} = \frac{m^2 (m + 1)}{2} . $$
At $m = 2$ the value is $6$, the number of down-sets. At $m = 3$ it is $18$, the number of maps $f : 2 + 1 \to [3]$ with $f(a) \le f(b)$, which is $6 \cdot 3$. At $m = 1$ and $m = 0$ the values are $1$ and $0$.
:::

For the value at $-1$, take a chain $P$ with two elements $x < y$. Its down-sets $\varnothing \subset \{x\} \subset \{x, y\}$ form a chain with three elements, and $\Omega(P, m) = \binom{m + 1}{2}$ by Chapter 2. At $m = -1$ this is $\binom{0}{2} = 0$. Indeed, in a chain $s < u < t$ with three elements, $\mu(s, t) = -c_1 + c_2 = -1 + 1 = 0$ by @thm:mob-hall.

The tests of `examples/D13/downsets` count the multichains of $J(P)$ for all posets with at most $5$ elements and $m \le 5$. They compare the count with $\Omega(P, m)$, with a direct count of the maps, and with the polynomial of Part 2. They also check the values at $1$, $0$ and $-1$ against the Möbius function, computed by its recursion.

::: check chk:brk-zeta-polynomial

1. Compute $Z(P, m)$ for a chain $P$ with $3$ elements, first from the definition and then from Part 1 of @prop:brk-zeta-values.
2. Let $P$ be the poset with $a < c$ and $b < c$ only. Use $J(P)$ and @prop:brk-zeta-order to find $\Omega(P, 2)$.
3. Why does Part 3 of @prop:brk-zeta-values fail for $P = 2 + 1$, while Part 1 holds?
:::
