---
title: Solutions
---

## Check yourself

::: answer chk:rec-first-examples
1. $2^{10} - 1 = 1023$ moves.
2. In both cases 6 regions, one less than the 7 of three lines in general position. Two parallel lines make 3 strips, and the third line crosses all three. Three lines through one point make 6 angles around it.
3. $1 + 1 + 1 + 1$, $1 + 1 + 2$, $1 + 2 + 1$, $2 + 1 + 1$ and $2 + 2$.
:::

::: answer chk:rec-distinct
1. $x^2 - 7x + 12 = (x - 3)(x - 4)$, with the roots 3 and 4.
2. $a_n = b_1 3^n + b_2 4^n$ with $b_1 + b_2 = 2$ and $3b_1 + 4b_2 = 7$, so $b_1 = b_2 = 1$ and $a_n = 3^n + 4^n$.
3. The characteristic polynomial is $x^2 - 4$, so $r = 2$ and $r = -2$.
:::

::: answer chk:rec-repeated
1. $a_n = (b_1 + b_2 n) 2^n$ with $b_1 = 0$ and $2b_2 = 2$, so $a_n = n 2^n$.
2. $a_n = b_1 + b_2 n + b_3 (-2)^n$.
3. No. The root 2 has multiplicity 2, so the polynomial in front of $2^n$ must have degree at most 1. Directly: $n^2 - 2(n-1)^2 + (n-2)^2 = 2$, so $a_n - 4a_{n-1} + 4a_{n-2} = 2 \cdot 2^n \ne 0$.
:::

::: answer chk:rec-inhomogeneous
1. The extra term is $3 = 3 \cdot 1^n$, and 1 is not a root of $x - 5$. So a constant $c$ works: $c = 5c + 3$ gives $c = -\frac34$.
2. The extra term is $n^2 \cdot 1^n$, and 1 is a root of $x - 1$ with $m = 1$. So the form is $n(\alpha n^2 + \beta n + \gamma)$. With a polynomial $u$ of degree 2, $u_n - u_{n-1}$ has degree at most 1 (@lem:rec-step), so it cannot be $n^2$.
3. A constant particular solution $c = 2c + 3$ gives $c = -3$. Then $a_n = b 2^n - 3$, and $a_0 = 1$ gives $b = 4$: $a_n = 2^{n+2} - 3$.
:::

::: answer chk:rec-binet
1. $\phi^3 = \phi^2 + \phi = 2\phi + 1$ and $\phi^4 = 2\phi^2 + \phi = 3\phi + 2$.
2. $122.99 / \sqrt{5} \approx 55.004$, so $F_{10} = 55$.
3. $F_{10} = 5(16 - 5) = 55$, $F_{11} = 25 + 64 = 89$, $F_{20} = 55(178 - 55) = 6765$ and $F_{21} = 55^2 + 89^2 = 10946$.
:::

::: answer chk:rec-nonlinear
1. With $b_n = \log_2 a_n$, $b_{n+1} = 3b_n$ and $b_0 = 1$, so $a_n = 2^{3^n}$.
2. $b_{n+1} = b_n + 2$ and $b_0 = 1$, so $b_n = 2n + 1$ and $a_n = \frac{1}{2n+1}$.
3. With $m_j = M(2^j)$, $m_j = 2m_{j-1} + 1$ and $m_0 = 0$, so $m_j = 2^j - 1$ and $M(n) = n - 1$.
:::

## Exercises

::: solution exr:rec-solve-distinct
1. The roots of $x^2 - 5x + 6$ are 2 and 3. From $b_1 + b_2 = 1$ and $2b_1 + 3b_2 = 4$ we get $b_2 = 2$ and $b_1 = -1$, so $a_n = 2 \cdot 3^n - 2^n$. Check: $a_2 = 20 - 6 = 14 = 18 - 4$ and $a_3 = 70 - 24 = 46 = 54 - 8$.
2. The roots of $x^2 - x - 2$ are 2 and $-1$. From $b_1 + b_2 = 2$ and $2b_1 - b_2 = 1$ we get $b_1 = b_2 = 1$, so $a_n = 2^n + (-1)^n$. Check: $a_2 = 1 + 4 = 5$ and $a_3 = 5 + 2 = 7 = 8 - 1$.
3. The roots of $x^2 - 9$ are 3 and $-3$. From $b_1 + b_2 = 0$ and $3b_1 - 3b_2 = 6$ we get $b_1 = 1$ and $b_2 = -1$, so $a_n = 3^n - (-3)^n$, which is 0 for even $n$ and $2 \cdot 3^n$ for odd $n$. Check: $a_2 = 0$ and $a_3 = 54 = 9 \cdot 6$.
:::

::: solution exr:rec-characteristic
1. $x^2 - 2x - 3 = (x - 3)(x + 1)$, with the simple roots 3 and $-1$. The solutions are $b_1 3^n + b_2 (-1)^n$.
2. $x^3 - 6x^2 + 11x - 6 = (x - 1)(x - 2)(x - 3)$, with three simple roots. The solutions are $b_1 + b_2 2^n + b_3 3^n$.
3. $x^2 - 2x + 1 = (x - 1)^2$, with the root 1 of multiplicity 2. The solutions are $b_1 + b_2 n$: the arithmetic progressions.
4. $x^3 - x^2 - x + 1 = (x - 1)^2 (x + 1)$. The solutions are $b_1 + b_2 n + b_3 (-1)^n$.
:::

::: solution exr:rec-first-order
1. A constant $c = 3c + 2$ gives $c = -1$, so $a_n = b 3^n - 1$, and $a_0 = 0$ gives $a_n = 3^n - 1$. The terms are 0, 2, 8.
2. The extra term $2n - 1$ is a polynomial of degree 1 times $1^n$, and 1 is a root of $x - 1$, so we try $n(\alpha n + \beta)$. The rule asks for $\alpha(2n - 1) + \beta = 2n - 1$, so $\alpha = 1$ and $\beta = 0$. With $a_0 = 0$, $a_n = n^2$. The terms are 0, 1, 4: the sum of the first $n$ odd numbers is $n^2$.
3. A constant $c = -c + 4$ gives $c = 2$, so $a_n = 2 + b(-1)^n$, and $a_0 = 1$ gives $b = -1$: $a_n = 2 - (-1)^n$. The terms are 1, 3, 1.
:::

::: solution exr:rec-hanoi-count
1. In the solution, disc $n$ moves once, in the middle. Every other move belongs to one of the two solutions for the top $n - 1$ discs. So if $c_j(n)$ is the number of moves of disc $j$, then $c_n(n) = 1$ and $c_j(n) = 2 c_j(n-1)$ for $j < n$. This gives $c_j(n) = 2^{n-j}$, and $2^{n-1} + 2^{n-2} + \dots + 1 = 2^n - 1$.
2. $2^{10} - 1 = 1023$ moves, of which $2^9 = 512$ move the smallest disc.
3. In the odd moves 1, 3, 5, and so on. The proof is by induction on $n$. The first block of $2^{n-1} - 1$ moves has the smallest disc in its odd moves. Move $2^{n-1}$ is the largest disc, an even move for $n \ge 2$. The second block is shifted by $2^{n-1}$, an even number. In @fig:rec-hanoi the smallest disc moves in moves 1, 3, 5 and 7.
:::

::: solution exr:rec-domino-strip
1. The top cell of the first column lies in an upright domino or in a flat one. If the domino is upright, it fills the first column, and the rest is a tiling of the $2 \times (n-1)$ strip. If it is flat, it fills the top of the first two columns, and the bottom cell of the first column must then lie in a flat domino under it. These two dominoes fill the first two columns, and the rest is a tiling of the $2 \times (n-2)$ strip. So $d_n = d_{n-1} + d_{n-2}$, with $d_0 = 1 = F_1$ and $d_1 = 1 = F_2$, and $d_n = F_{n+1}$ by strong induction.
2. Read the tiling from left to right. Replace each upright domino by a square, and each pair of flat dominoes on top of each other by a domino. By part 1, this is a bijection between the two kinds of tilings, since both are built in the same way from their first piece.
:::

::: solution exr:rec-no-adjacent-ones
1. Take a word of length $n \ge 2$ with no two 1s together. If it ends with 0, then any good word of length $n - 1$ comes before it. If it ends with 1, then it ends with 01, and any good word of length $n - 2$ comes first. So $w_n = w_{n-1} + w_{n-2}$. Since $w_0 = 1 = F_2$ and $w_1 = 2 = F_3$, $w_n = F_{n+2}$ by strong induction.
2. A subset $S$ of $[n]$ corresponds to the word with a 1 at place $i$ exactly when $i \in S$ (Chapter 1). No two consecutive numbers means no two 1s together. So there are $F_{n+2}$ such subsets, and $F_{12} = 144$ for $n = 10$.
3. Let $v_n$ be the count. A good word ends with 0 after a good word of length $n - 1$, or with 01 or 02 after a good word of length $n - 2$. So $v_n = v_{n-1} + 2v_{n-2}$ with $v_0 = 1$ and $v_1 = 3$. The roots are 2 and $-1$, and $b_1 + b_2 = 1$, $2b_1 - b_2 = 3$ give $b_1 = \frac43$ and $b_2 = -\frac13$. So $v_n = \frac{2^{n+2} - (-1)^n}{3}$. Check: $v_2 = 5$, from 00, 01, 02, 10 and 20.
:::

::: solution exr:rec-hanoi-adjacent
1. The largest disc must go from peg 1 to peg 2 and then from peg 2 to peg 3. When it moves from 1 to 2, the other discs must all be on peg 3, and when it moves from 2 to 3, they must all be on peg 1. So a solution moves the top $n - 1$ discs from peg 1 to peg 3, then the largest disc, then the $n - 1$ discs back to peg 1. Then it moves the largest disc again and the $n - 1$ discs to peg 3. Each of the three transfers of $n - 1$ discs needs at least $a_{n-1}$ moves, by the same rules. So $a_n = 3a_{n-1} + 2$, and this many moves are enough.
2. A constant $c = 3c + 2$ gives $c = -1$, and $a_0 = 0$ gives $a_n = 3^n - 1$.
3. The solution passes through $3^n - 1 + 1 = 3^n$ arrangements, counting the start. They are distinct. By induction, the three transfers of the $n - 1$ smaller discs pass through distinct arrangements of those discs. In the three transfers the largest disc sits on peg 1, peg 2 and peg 3. So the solution visits $3^n$ distinct arrangements. An arrangement with no disc on a smaller one is fixed by the peg of each disc, so there are exactly $3^n$ of them, and the solution visits them all.
:::

::: solution exr:rec-inhomogeneous
1. Here $s = 1$ is not a root of $x - 2$, and $d = 1$, so try $u_n = \alpha n + \beta$. The rule asks for $\alpha n + \beta = 2\alpha(n - 1) + 2\beta + n$, so $\alpha = 2\alpha + 1$ and $\beta = -2\alpha + 2\beta$. Thus $\alpha = -1$, $\beta = -2$, and $a_n = b 2^n - n - 2$. With $a_0 = 0$, $b = 2$ and $a_n = 2^{n+1} - n - 2$. Check: $a_1 = 1$ and $a_2 = 4$.
2. Now $s = 2$ is a root of $x - 2$ with $m = 1$, so try $u_n = c n 2^n$. The rule asks for $c n = c(n - 1) + 1$, so $c = 1$. Then $a_n = (b + n) 2^n$, and $a_0 = 1$ gives $a_n = (n + 1) 2^n$. Check: $a_1 = 2 + 2 = 4$.
3. Now $s = 2$ is a root of $(x - 2)^2$ with $m = 2$, so try $u_n = c n^2 2^n$. After division by $2^n$ the rule asks for $c n^2 = 2c(n - 1)^2 - c(n - 2)^2 + 1 = c(n^2 - 2) + 1$, so $c = \frac12$. Then $a_n = (b_1 + b_2 n) 2^n + n^2 2^{n-1}$. From $a_0 = 0$, $b_1 = 0$, and from $a_1 = 0$, $2b_2 + 1 = 0$. So $a_n = (n^2 - n) 2^{n-1} = n(n-1) 2^{n-1}$. Check: $a_2 = 4$ and $a_3 = 4 \cdot 4 + 8 = 24 = 3 \cdot 2 \cdot 4$.
:::

::: solution exr:rec-divide-conquer
With $n = 2^j$, $k_j = 3k_{j-1} + 2^j$ and $k_0 = 1$. Since 2 is not a root of $x - 3$, try $c 2^j$: $c = \frac32 c + 1$ gives $c = -2$. So $k_j = b 3^j - 2^{j+1}$, and $k_0 = 1$ gives $b = 3$: $k_j = 3^{j+1} - 2^{j+1}$. Check: $k_1 = 3 + 2 = 5 = 9 - 4$. In terms of $n$,
$$ K(n) = 3 n^{\log_2 3} - 2n , $$
with $\log_2 3 \approx 1.585$. For $n = 1024$ this is about $3 \cdot 59049 \approx 1.8 \cdot 10^5$ steps against $n^2 \approx 10^6$, and the gain grows with $n$. This is the method of A. Karatsuba.
:::

::: solution exr:rec-fibonacci-compute
The package `examples/D1/fibonacci` does parts 1 and 3. Its tests give the first floating point failure at $n = 76$, as Section 5 shows. The loop with `uint64` is correct up to $F_{93} = 12200160415121876738$, and $F_{94}$ overflows, as in F1 Chapter 7. For part 2, the loop with big integers makes $n$ additions of numbers of about $0.7n$ bits, so its time grows like $n^2$. Fast doubling makes about $\log_2 n$ rounds, and its time is ruled by the last few multiplications of numbers of about $0.7n$ bits. So for $n = 10^6$ the loop is far slower than fast doubling. Cassini's identity holds for each $n$, as the test `TestCassini` checks for $n \le 300$.
:::

::: solution exr:rec-binet-lean
One proof of parts 1 and 2 is the following.

```lean
import Mathlib

open Real
open scoped goldenRatio

example : (Nat.fib 10 : ℝ) = (φ ^ 10 - ψ ^ 10) / √5 :=
  Real.coe_fib_eq 10

example : φ ^ 3 = 2 * φ + 1 := by
  linear_combination (φ + 1) * Real.goldenRatio_sq
```

The second proof works since the two sides differ by $(\phi + 1)(\phi^2 - \phi - 1)$. For part 3, rewrite with `Nat.fib_add_two` ten times, from `Nat.fib 0 = 0` and `Nat.fib 1 = 1`, or let `simp [Nat.fib_add_two]` do it. The tactic `decide` evaluates `Nat.fib 12` directly. Both give 144.
:::

::: solution exr:rec-repeated-root
1. Hint: $a_n = (b_1 + b_2 n) 2^n$ with $b_1 = 1$ and $2(1 + b_2) = 4$. The answer is $a_n = (n + 1) 2^n$.
2. Hint: $(\Delta_1 s)_n = s_{n+1} - s_n = (n + 1)^2$, a polynomial of degree 2. By @lem:rec-step, three more steps $\Delta_1$ give zero, and by @lem:rec-peel, $L_{(x-1)^4} s = \Delta_1 \Delta_1 \Delta_1 \Delta_1 s = 0$. Then @thm:repeated-roots-solution gives a polynomial of degree at most 3. Fitting $0, 1, 5, 14$ gives $s_n = \frac{n(n+1)(2n+1)}{6}$.
3. Hint: by @lem:rec-peel, $L_{(x-r)^m} a$ is $\Delta_r$ applied $m$ times to $a$. By part 2 of @lem:rec-step each step lowers the degree of the polynomial in front of $r^n$.
:::

::: solution exr:rec-binet-identities
1. Hint: expand $(\phi^{n+1} - \psi^{n+1})(\phi^{n-1} - \psi^{n-1}) - (\phi^n - \psi^n)^2$. The terms $\phi^{2n}$ and $\psi^{2n}$ cancel, and what is left is $(\phi\psi)^{n-1} \bigl( 2\phi\psi - \phi^2 - \psi^2 \bigr) = -(\phi\psi)^{n-1} (\phi - \psi)^2 = (-1)^n \cdot 5$.
2. Hint: the mixed terms give $-2(\phi\psi)^n - 2(\phi\psi)^{n+1} = 0$. Then use $1 + \phi^2 = \phi(\phi - \psi) = \sqrt{5}\phi$ and $1 + \psi^2 = -\sqrt{5}\psi$.
3. Hint: $\phi^n + \psi^n$ obeys the Fibonacci rule by @prop:rec-geometric-solution, with $L_0 = 2$ and $L_1 = \phi + \psi = 1$. For $L_n = F_{n-1} + F_{n+1}$ use $\phi + \phi^{-1} = \phi - \psi = \sqrt{5}$ and $\psi + \psi^{-1} = -\sqrt{5}$. The last identity is $(\phi^n - \psi^n)(\phi^n + \psi^n) = \phi^{2n} - \psi^{2n}$.
:::

::: solution exr:rec-fibonacci-gcd
1. Hint: a common divisor of $F_n$ and $F_{n+1}$ divides $F_{n-1} = F_{n+1} - F_n$; go down to $F_1 = 1$.
2. Hint: induction on $k$, with $F_{(k+1)m} = F_{km} F_{m+1} + F_{km-1} F_m$ from @prop:rec-doubling.
3. Hint: $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$, and $\gcd(F_m, F_{m-1}) = 1$ by part 1, so a number divides $F_{m+n}$ and $F_m$ exactly when it divides $F_n$ and $F_m$. So $\gcd(F_a, F_b)$ does not change when $a - b$ takes the place of $a$, as in the Euclidean algorithm of F1 Chapter 8, which ends at $\gcd(F_g, F_0) = F_g$ with $g = \gcd(m, n)$. In Mathlib this is `Nat.fib_gcd`.
:::

::: solution exr:rec-regions-space
1. Hint: the circle number $n$ meets the other $n - 1$ circles in $2(n - 1)$ points, which cut it into $2(n - 1)$ arcs for $n \ge 2$. Each arc cuts a region into two, so $c_n = c_{n-1} + 2(n - 1)$, with $c_1 = 2$.
2. Hint: the other $n - 1$ planes meet the last plane in $n - 1$ lines in general position in that plane, which cut it into $L_{n-1}$ regions. Each of them cuts a region of space into two. With $P_0 = 1$, $P_n = 1 + \sum_{j=0}^{n-1} \bigl( 1 + \binom{j+1}{2} \bigr) = 1 + n + \binom{n+1}{3}$, by the hockey stick identity of Chapter 3, and this equals $\frac{n^3 + 5n + 6}{6}$.
:::

::: solution exr:rec-squaring-lucas
1. $a_1 = 7$, $a_2 = 47$ and $a_3 = 2207$.
2. Hint: $1/\phi^2 = \psi^2$, since $\phi\psi = -1$, so $x + 1/x = \phi^2 + \psi^2 = (\phi + \psi)^2 - 2\phi\psi = 3$. For the step, $(y + 1/y)^2 - 2 = y^2 + 1/y^2$ with $y = x^{2^n}$.
3. Hint: $x^{2^n} = \phi^{2^{n+1}}$ and $x^{-2^n} = \psi^{2^{n+1}}$, which lies between 0 and $\frac12$.
:::

::: solution exr:rec-pisano
1. Hint: if the pairs at $i < j$ are equal, the rule forward gives $F_{n + (j - i)} \equiv F_n$ for $n \ge i$. The rule backwards, which also works modulo $m$, moves this down to $n \ge 0$.
2. Hint: list the remainders. Modulo 2 they are $0, 1, 1, 0, 1, 1, \dots$. Modulo 5 the list has 20 terms before $0, 1$ comes back; the zeros are at $n = 0, 5, 10, 15$.
3. Hint: $F_{n+p} \equiv F_n \pmod{10}$ for all $n$ if and only if the same holds modulo 2 and modulo 5, by the Chinese remainder theorem of F1 Chapter 9. The periods $p$ modulo $m$ are exactly the multiples of $\pi(m)$.
4. Hint: $F_{\pi(m)} \equiv F_0$ and $F_{\pi(m)+1} \equiv F_1$. The pair $(0, 0)$ never occurs, since then all terms would be $\equiv 0$, against $F_1 = 1$, so the period is at most $m^2 - 1$. Wall [@wall1960] also studies $\pi(m)$ for the powers of a prime and for products.
:::
