---
title: Solutions
---

## Check yourself

::: answer chk:dcfr-opening
1. The complete quotient $x_1 = [2; 2, 2, \dots] = 1 + \sqrt2$ of $\sqrt2$ is the number $1 + \sqrt2$ itself. The matrix with rows $(1, 1)$ and $(0, 1)$ sends $\sqrt2$ to it.
2. The rows $(1, 5)$ and $(0, 1)$ give $\xi + 5$. The rows $(0, 1)$ and $(1, 0)$ give $1/\xi$, with determinant $-1$.
3. It needs an expansion of $P/Q$ with $(-1)^{m-1} = PQ' - P'Q$. The lengths of the two expansions differ by one, so exactly one of them has the right sign.
:::

::: answer chk:dcfr-constant
1. The tail is the tail of the golden ratio, so $k(\xi) = 1/\sqrt5$.
2. The upper limit does not depend on finitely many partial quotients, so again $k(\xi) = 1/\sqrt5$. The entry $100$ gives one good fraction and no more.
3. The partial quotients $2, 4, 6, \dots$ are unbounded. By @cor:dcfr-bounded the constant is $0$.
:::

::: answer chk:dcfr-spectrum
1. The first number is equivalent to $\varphi$, so the value is $\sqrt5$. The second one is a root of $(2X - 1)^2 = 8$. The form is $f(x, y) = 4x^2 - 4xy - 7y^2$ with $D = 128$. It takes the value $1$ at $(2, 1)$, so $m(f) = 1$ and $1/k(\xi) = \sqrt{128} = 11.31\ldots$. The number $\sqrt2 + \frac12$ is not equivalent to $\sqrt2$.
2. If $a_{n+1} \geq 4$ for infinitely many $n$, then $x_{n+1} > 4$ for these $n$, and $1/k(\xi) \geq 4$.
3. The bound $q_n/q_{n-1} < 3$ uses $a_n \leq 2$, and this holds only from some place on.
:::

::: answer chk:dcfr-markov
1. They are $(1, 2, 5)$, because $3\cdot2\cdot5 - 29 = 1$, then $(2, 29, 169)$, because $3\cdot2\cdot29 - 5 = 169$, and $(5, 29, 433)$, because $3\cdot5\cdot29 - 2 = 433$.
2. The path is $(5, 29, 433)$, $(2, 5, 29)$, $(1, 2, 5)$, $(1, 1, 2)$, $(1, 1, 1)$.
3. We have $9 - \frac{4}{25} = \frac{221}{25}$, so the number is $\frac{\sqrt{221}}{5}$. This is the value of the period $2, 2, 1, 1$.
4. The proof takes the largest height on the cycle and says that both neighbors are lower. With equal heights they would only be not higher, and there would be no contradiction.
:::

::: answer chk:dcfr-e
1. The partial quotients $2, 1, 2, 1, 1$ give $2$, $3$, $\frac83$, $\frac{11}{4}$, $\frac{19}{7}$.
2. With $g(x) = x(x-1)$ we get $g(0) = g(1) = 0$, $g'(0) = -1$, $g'(1) = 1$ and $g'' = 2$. So $Q = -z + 2$ and $P = z + 2$, and the approximant is $\frac{2+z}{2-z}$. At $z = 1$ it is $3$, the convergent that belongs to $A_1$.
3. The proof shows only that $q_je - p_j \to 0$. The value of an infinite continued fraction is irrational, so the theorem proves that $e$ is irrational.
:::

::: answer chk:dcfr-exponent
1. We have $\log a_{n+1} = 2\log(n+1)$, and $\log q_n \geq cn$ for large $n$ with some $c > 0$. So $\mu(\xi) = 2$. The partial quotients are unbounded, so $k(\xi) = 0$.
2. It is $-\log(2.668\cdot10^{-7})/\log113 = 15.137/4.727 = 3.202$.
3. The quotient $\log a_{n+1}/\log q_n = q_n\log2/\log q_n$ tends to $\infty$, so $\mu(\xi) = \infty$.
:::

::: answer chk:dcfr-three-distances
1. The points are $0$, $0.6180$, $0.2361$, $0.8541$, $0.4721$ for $k = 0, 1, 2, 3, 4$. So $r = 2$ and $s = 3$, with $\alpha = 0.2361$ and $\beta = 0.1459$. There are three arcs of length $\alpha$ and two of length $\beta$. Here $N = r + s$.
2. We have $r = 5$ and $s = 8$. Since $5 \leq 6 < 8$, the next index is $6 + 5 - 8 = 3$.
3. It is $n = 2$ and $j = 1$, because $\max(5,\ 2 + 5) < 10 \leq 2 + 2\cdot5$.
:::

::: answer chk:dcfr-small
1. We have $\frac38 = [0; 2, 1, 2]$, and $z(q) \geq 2$ always, because $a_n \geq 2$. So $z(8) = 2$. For $q = 10$ the fractions are $\frac1{10} = [0; 10]$, $\frac3{10} = [0; 3, 3]$, $\frac7{10} = [0; 1, 2, 3]$ and $\frac9{10} = [0; 1, 9]$. So $z(10) = 3$.
2. For $n = 3$ we have $\frac{F_2}{F_3} = \frac12 = [0; 2]$. From $\frac{F_n}{F_{n+1}} = \frac{1}{1 + F_{n-1}/F_n}$ we get $\frac{F_{n-1}}{F_n} = [0; 1, \dots, 1, 2]$ for all $n \geq 3$.
3. A continued fraction $[0; a_1, a_2, \dots]$ falls when $a_1$ grows, and it grows with $a_2$, and so on in turn. So the least element is $x = [0; 4, 1, 4, 1, \dots]$ and the largest is $y = [0; 1, 4, 1, 4, \dots]$. From $x = \frac{1+x}{5+4x}$ we get $4x^2 + 4x - 1 = 0$ and $x = \frac{\sqrt2-1}{2}$. Then $y = \frac{1}{1+x} = 2\sqrt2 - 2$.
:::

## Exercises

::: solution exr:dcfr-matrix-product
$$ \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 3 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 4 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 7 & 2 \\ 3 & 1 \end{pmatrix}\begin{pmatrix} 4 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 30 & 7 \\ 13 & 3 \end{pmatrix} . $$
The value is $\frac{30}{13}$, and the convergent before it is $\frac73$. The determinant is $90 - 91 = -1$, the product of three determinants $-1$.
:::

::: solution exr:dcfr-root-three
We have $\sqrt3 = [1; 1, 2, 1, 2, \dots]$. The period is $1, 2$, and by @ex:dcfr-constants $1/k(\sqrt3) = \sqrt{12}$. So $k(\sqrt3) = \frac{1}{\sqrt{12}} = 0.2886\ldots$.
:::

::: solution exr:dcfr-neighbors
The new entries are $3\cdot1\cdot5 - 13 = 2$, $3\cdot1\cdot13 - 5 = 34$ and $3\cdot5\cdot13 - 1 = 194$. So the neighbors are $(1, 2, 5)$, $(1, 13, 34)$ and $(5, 13, 194)$.
:::

::: solution exr:dcfr-seven-points
The numbers $\{k\xi\}$ for $k = 1, \dots, 6$ are $0.4142$, $0.8284$, $0.2426$, $0.6569$, $0.0711$, $0.4853$. So $r = 5$ and $s = 2$, with $\alpha = 0.0711$ and $\beta = 0.1716$. Since $r + s = N$, there are two lengths: $7 - 5 = 2$ arcs of length $0.0711$, and $7 - 2 = 5$ arcs of length $0.1716$.
:::

::: solution exr:dcfr-hurwitz
Put $u_n = q_{n-1}/q_n$ for $n \geq 0$, with $u_0 = 0$. For $n \geq 1$ the recurrence gives $1/u_n = a_n + u_{n-1}$. With $x_n = a_n + 1/x_{n+1}$ we get
$$ S_{n-1} = x_n + u_{n-1} = \frac{1}{u_n} + \frac{1}{x_{n+1}}, \qquad S_n = x_{n+1} + u_n . $$
Suppose that $S_{n-1}, S_n, S_{n+1}$ are all at most $\sqrt5$. Then $0 < \frac{1}{x_{n+1}} \leq \sqrt5 - \frac{1}{u_n}$ and $0 < x_{n+1} \leq \sqrt5 - u_n$. The product of the two inequalities is
$$ 1 \leq \Bigl(\sqrt5 - \frac{1}{u_n}\Bigr)(\sqrt5 - u_n) = 6 - \sqrt5\Bigl(u_n + \frac{1}{u_n}\Bigr) . $$
So $u_n + 1/u_n \leq \sqrt5$, which means $u_n^2 - \sqrt5u_n + 1 \leq 0$. The roots of this polynomial are $\frac{\sqrt5 \pm 1}{2}$, and $u_n$ is rational, so $u_n > \frac{\sqrt5-1}{2}$. The same argument for $S_n$ and $S_{n+1}$ gives $u_{n+1} > \frac{\sqrt5-1}{2}$, so $1/u_{n+1} < \frac{\sqrt5+1}{2}$. Then $a_{n+1} = 1/u_{n+1} - u_n < \frac{\sqrt5+1}{2} - \frac{\sqrt5-1}{2} = 1$, a contradiction.

So $S_n > \sqrt5$ for infinitely many $n$, and $1/k(\xi) = \limsup S_n \geq \sqrt5$.
:::

::: solution exr:dcfr-negative
The matrix with rows $(-1, 0)$ and $(0, 1)$ has determinant $-1$ and sends $\xi$ to $-\xi$. Let $x_1 = [a_1; a_2, \dots]$ and $x_2 = [a_2; a_3, \dots]$. Then
$$ -\xi = -a_0 - \frac{1}{x_1} = (-a_0 - 1) + \frac{x_1 - 1}{x_1} = (-a_0 - 1) + \cfrac{1}{1 + \cfrac{1}{x_1 - 1}} . $$
If $a_1 \geq 2$, then $x_1 - 1 = [a_1 - 1; a_2, \dots]$ and $-\xi = [-a_0 - 1; 1, a_1 - 1, a_2, a_3, \dots]$. If $a_1 = 1$, then $x_1 - 1 = 1/x_2$ and $-\xi = [-a_0 - 1; 1 + a_2, a_3, \dots]$. In both cases the tail is the tail of $\xi$, as the theorem of Serret says.
:::

::: solution exr:dcfr-root-thirteen
Take $\xi = [3; 3, 3, \dots] = \frac{3+\sqrt{13}}{2}$. The period is $3$, and the matrix has the rows $(3, 1)$ and $(1, 0)$. So $t = 3$, $s = 1$ and $D = 9 + 4 = 13$. By @prop:dcfr-period $1/k(\xi) = \sqrt{13}$.
:::

::: solution exr:dcfr-coprime
Suppose that a prime $p$ divides two entries of a triple. By the equation $p$ divides the square of the third entry, so $p$ divides all three. Then $p$ divides all entries of every neighbor, because the new entry is of the form $3xy - z$. By @thm:dcfr-markov-tree a path of neighbors leads to $(1, 1, 1)$. So $p$ divides $1$, a contradiction.
:::

::: solution exr:dcfr-edges
For $n = 1$ the triples are $(1, 1, 2)$ and $(2, 1, 5)$. Suppose that $(1, F_{2n-1}, F_{2n+1})$ is a triple. Its neighbor with a new middle entry is $(1, F_{2n+1}, 3F_{2n+1} - F_{2n-1})$. Since $F_{2n} = F_{2n+1} - F_{2n-1}$,
$$ F_{2n+3} = F_{2n+2} + F_{2n+1} = 2F_{2n+1} + F_{2n} = 3F_{2n+1} - F_{2n-1} . $$
For the Pell numbers replace $P_{2n-1}$ by $3\cdot2\cdot P_{2n+1} - P_{2n-1}$. Since $2P_{2n} = P_{2n+1} - P_{2n-1}$,
$$ P_{2n+3} = 2P_{2n+2} + P_{2n+1} = 5P_{2n+1} + 2P_{2n} = 6P_{2n+1} - P_{2n-1} . $$
So both statements follow by induction.
:::

::: solution exr:dcfr-first-integral
Let $J_k = \int_0^1x^ke^x\,dx$. Then $J_0 = e - 1$, and $J_k = e - kJ_{k-1}$ by parts. So $J_1 = 1$, $J_2 = e - 2$, $J_3 = 6 - 2e$ and $J_4 = 9e - 24$. Hence $A_1 = J_2 - J_1 = e - 3$ and
$$ A_2 = \tfrac12(J_4 - 2J_3 + J_2) = \tfrac12(14e - 38) = 7e - 19 . $$
The integrand of $A_2$ is positive in $(0, 1)$ and at most $\frac12\cdot\frac{1}{16}e$. So $0 < 7e - 19 \leq \frac{e}{32}$. The left side gives $e > \frac{19}{7}$. The right side gives $\frac{223}{32}e \leq 19$, so $e \leq \frac{608}{223} = 2.72645\ldots$.
:::

::: solution exr:dcfr-square
The number $\xi$ is irrational too. Let $0 < \nu < \mu(\xi)$. There are infinitely many $p/q$ in lowest terms with $0 < \lvert\xi - p/q\rvert < q^{-\nu} \leq 1$. For each $q$ there are finitely many $p$, so $q$ is unbounded. Then
$$ 0 < \Bigl\lvert\xi^2 - \frac{p^2}{q^2}\Bigr\rvert = \Bigl\lvert\xi - \frac pq\Bigr\rvert\,\Bigl\lvert\xi + \frac pq\Bigr\rvert < (2\lvert\xi\rvert + 1)\,(q^2)^{-\nu/2} . $$
The left side is not $0$, because $\xi^2$ is irrational. The fraction $p^2/q^2$ is in lowest terms. For each $\nu' < \frac\nu2$ the right side is less than $(q^2)^{-\nu'}$ for large $q$. So $\mu(\xi^2) \geq \frac\nu2$ for all $\nu < \mu(\xi)$, and this is the claim.
:::

::: solution exr:dcfr-moebius
Put $\Delta = ad - bc$ and $\eta = \frac{a\xi+b}{c\xi+d}$. The number $\eta$ is irrational, and $\xi = \frac{d\eta-b}{-c\eta+a}$ with the determinant $\Delta$. So it is enough to prove $\mu(\eta) \geq \mu(\xi)$, because we can exchange the two numbers.

Let $1 < \nu < \mu(\xi)$. There are infinitely many $p/q$ in lowest terms with $0 < \lvert\xi - p/q\rvert < q^{-\nu}$, and $q \to \infty$ for them. Put $P = ap + bq$ and $Q = cp + dq$. Then $Q = q(c\xi + d) + c(p - q\xi)$, and $p - q\xi \to 0$ because $\nu > 1$. So $\lvert Q\rvert \leq C_1q$ for large $q$, and $\lvert Q\rvert \geq C_2q$ with $C_2 > 0$. The constants depend on $\xi$ and on $a, b, c, d$. A calculation gives
$$ \eta - \frac PQ = \frac{(a\xi+b)Q - (c\xi+d)P}{(c\xi+d)Q} = \frac{\Delta(q\xi - p)}{(c\xi+d)Q} . $$
So $0 < \lvert\eta - P/Q\rvert \leq C_3q^{-\nu} \leq C_4\lvert Q\rvert^{-\nu}$. Let $Q'$ be the denominator of $P/Q$ in lowest terms. Then $Q' \leq \lvert Q\rvert$, so the error is at most $C_4(Q')^{-\nu}$. The errors are not $0$ and tend to $0$, so infinitely many different fractions occur, and $Q' \to \infty$ because $\eta$ is irrational. For $\nu' < \nu$ we have $C_4(Q')^{-\nu} < (Q')^{-\nu'}$ for large $Q'$. So $\mu(\eta) \geq \nu'$, and therefore $\mu(\eta) \geq \mu(\xi)$.
:::

::: solution exr:dcfr-e-quotient
The equation $C_n = B_n - A_n$ holds for all $n \geq 0$. For $n \geq 1$ add $C_{n-1} = -A_n - B_{n-1}$ and $C_{n-1} = B_{n-1} - A_{n-1}$. This gives $2C_{n-1} = -A_n - A_{n-1}$. Now
$$ A_{n+1} = -B_n - C_n = A_n - 2B_n = A_n + 4nA_n - 2C_{n-1} = (4n+2)A_n + A_{n-1} . $$
The integrand of $A_n$ has the sign $(-1)^n$ in $(0, 1)$. So $y_n = -A_n/A_{n-1}$ is positive for $n \geq 1$. Divide the recurrence by $A_n$ to get $\frac{1}{y_n} = 4n + 2 + y_{n+1}$. So $0 < y_n < 1$ for all $n \geq 1$, and the integer part of $1/y_n$ is $4n + 2$. Therefore $y_1 = [0; 6, 10, 14, \dots]$. Finally $A_0 = e - 1$ and $A_1 = e - 3$, so
$$ 2 + y_1 = 2 + \frac{3 - e}{e - 1} = \frac{e+1}{e-1} . $$
:::

::: solution exr:dcfr-third
Let $\xi$ be equivalent neither to $\varphi$ nor to $\sqrt2$. If $a_n \geq 3$ infinitely often, then $1/k(\xi) \geq 3$. Otherwise the list consists of $1$ and $2$ from some place on, and as in the proof of @thm:dcfr-first-two both occur infinitely often. So the list is made of runs of $1$ and runs of $2$ in turn. At the place of a $2$ the sum $S_n$ is $2$ plus two numbers $[0; \dots]$, one for each side. All estimates are for large $n$, so that the backward list is long enough.

*A run $2$ of length one, infinitely often.* At this place both sides are $[0; 1, \dots] > \frac12$. So $S_n > 3$.

*A run $1$ of length one, infinitely often.* Take the $2$ beside it. One side is $[0; 1, 2, \dots] > [0; 1, 2] = \frac23$. The other side is at least $[0; 2, \dots] > \frac13$. So $S_n > 3$.

In both cases $1/k(\xi) \geq 3$. In the other cases all runs from some place on have length at least two.

*A run of $1$ of length at least three, infinitely often.* Take the $2$ beside it. One side is $[0; 1, 1, w]$ with $1 < w < 2$. This is $\frac{w+1}{2w+1} > \frac35$. The other side is $[0; 2, v]$, where $v = [2; \dots] > 2$ or $v = [1; 1, w'] > \frac32$. So it is greater than $\frac{1}{2 + 2/3} = \frac38$, and $S_n > 2 + \frac35 + \frac38 = 2.975$.

*A run of $2$ of length at least three, infinitely often.* Take its $2$ beside a run of $1$. On the side of the $1$ we have $[0; 1, 1, w]$, where $w = [1; \dots] < 2$ or $w = [2; 2, \dots] < \frac52$. So this side is greater than $\frac{5/2 + 1}{5 + 1} = \frac{7}{12}$. The other side is $[0; 2, 2, \dots] > [0; 2, 2] = \frac25$. So $S_n > 2 + \frac{7}{12} + \frac25 = 2.983\ldots$.

In the last case all runs from some place on have length two. Then $\xi$ is equivalent to $[\overline{2; 2, 1, 1}]$, and $1/k(\xi) = \sqrt{221}/5 = 2.9732\ldots$ by @ex:dcfr-constants. All other values are at least $2.975$, except $\sqrt5$ and $\sqrt8$.
:::

::: solution exr:dcfr-uncountable
Let $r_1 < r_2 < \dots$ be positive integers, and let $\xi$ have $a_0 = 0$ and then the blocks $2, 2$ separated by $r_1$, then $r_2$, then $r_3$ entries $1$, and so on. Different sequences give different numbers, and there are uncountably many increasing sequences of positive integers.

At the place of a $1$ we have $S_n < 1 + 1 + 1 = 3$. At the place of a $2$ one side is a $2$ followed by a long run of $1$, and the other side is a long run of $1$. The lengths of the runs tend to $\infty$, so the two sides tend to
$$ [0; 2, 1, 1, 1, \dots] = \frac{1}{2 + 1/\varphi} = \frac{1}{1 + \varphi} = \frac{1}{\varphi^2} \qquad\text{and}\qquad [0; 1, 1, 1, \dots] = \frac1\varphi . $$
Their sum is $1$, because $\varphi + 1 = \varphi^2$. So $S_n \to 3$ along the places of the entries $2$. Hence $\limsup S_n = 3$ and $k(\xi) = \frac13$.
:::

::: solution exr:dcfr-prime-power
The number $m$ occurs in a triple. If it is not the largest entry, go down in the tree. The lower neighbor replaces the largest entry, so it still contains $m$, and after finitely many steps $m$ is the largest entry. So there is at least one triple.

By @exr:dcfr-coprime the entries of a triple have no common factors in pairs. Let $p = 2$ and let $(a, b, m)$ be a triple with the largest entry $m$. Then $a$ and $b$ are odd, so $a^2 + b^2 \equiv 2 \pmod 4$. But $m$ divides $a^2 + b^2 = m(3ab - m)$. So $m = 2$ and $a = b = 1$.

Now let $p$ be odd, and let $(a, b, m)$ and $(a', b', m)$ be two triples with the largest entry $m$. No entry $a, b, a', b'$ is divisible by $p$. Insert $a^2 = 3abm - m^2 - b^2$ and $a'^2 = 3a'b'm - m^2 - b'^2$ in $a^2b'^2 - a'^2b^2$. This gives
$$ (ab' - a'b)(ab' + a'b - 3mbb') = m^2(b^2 - b'^2) . $$
If we exchange $a'$ and $b'$, we get
$$ (aa' - bb')(aa' + bb' - 3mba') = m^2(b^2 - a'^2) . $$
Suppose that $p$ divides neither $ab' - a'b$ nor $aa' - bb'$. Since $p$ divides both right sides and $m$, it divides $ab' + a'b$ and $aa' + bb'$. Then $b(a'^2 - b'^2) = a'(ab' + a'b) - b'(aa' + bb')$ is divisible by $p$, so $p$ divides $a'^2 - b'^2$. It also divides $a'^2 + b'^2 = m(3a'b' - m)$. So $p$ divides $2a'^2$, a contradiction.

So $p$ divides one of the two differences. Suppose that it divides $ab' - a'b$. Then it does not divide $ab' + a'b$, because otherwise it divides $2ab'$. Hence $m^2 = p^{2n}$ divides $ab' - a'b$. Both products lie between $1$ and $m^2$, so the difference is less than $m^2$ in absolute value. It is $0$, and $ab' = a'b$. Since $a, b$ have no common factor and $a', b'$ have none, $a = a'$ and $b = b'$. If $p$ divides $aa' - bb'$, the same argument gives $a = b'$ and $b = a'$. In both cases the triples are equal up to the order. Zhang gave an elementary proof in [@zhang2007].
:::

::: solution exr:dcfr-table
The first lines of the table are as follows.

| $d$ | Period of $\sqrt d$ | $D$ | $\min s_i$ | $1/k(\sqrt d)$ |
| --- | --- | --- | --- | --- |
| $2$ | $2$ | $8$ | $1$ | $2.8284$ |
| $3$ | $1, 2$ | $12$ | $1$ | $3.4641$ |
| $5$ | $4$ | $20$ | $1$ | $4.4721$ |
| $6$ | $2, 4$ | $96$ | $2$ | $4.8990$ |
| $7$ | $1, 1, 1, 4$ | $252$ | $3$ | $5.2915$ |
| $8$ | $1, 4$ | $32$ | $1$ | $5.6569$ |

All $43$ values for $d \leq 50$ agree with $1/k(\sqrt d) = 2\sqrt d$, and the package `examples/T8/spectrum` tests them. For the proof take the form $f(x, y) = x^2 - dy^2$ with the root $\sqrt d$ and the discriminant $4d$, which is no square. It has integer coefficients, and it is not $0$ at integer points other than $(0, 0)$. Since $f(1, 0) = 1$, we have $m(f) = 1$. By @prop:dcfr-form $k(\sqrt d) = \frac{1}{\sqrt{4d}}$.
:::

::: solution exr:dcfr-lean
The equation gives $z(3xy - z) = x^2 + y^2$, so the new entry is positive. If it were at least $y$, then $(z - y)(3xy - z - y) \geq 0$. This means $x^2 + 2y^2 \geq 3xy^2 \geq 3y^2$, which contradicts $x < y$.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

example (x y z : ℤ) (hx : 0 < x) (hxy : x < y) (hyz : y < z)
    (h : x ^ 2 + y ^ 2 + z ^ 2 = 3 * x * y * z) :
    x ^ 2 + y ^ 2 + (3 * x * y - z) ^ 2 = 3 * x * y * (3 * x * y - z) ∧
      0 < 3 * x * y - z ∧ 3 * x * y - z < y := by
  have hy : 0 < y := hx.trans hxy
  have hz : 0 < z := hy.trans hyz
  have hprod : z * (3 * x * y - z) = x ^ 2 + y ^ 2 := by linarith [h]
  refine ⟨by linarith [h], ?_, ?_⟩
  · have hpos : 0 < z * (3 * x * y - z) := by
      rw [hprod]
      positivity
    exact (mul_pos_iff_of_pos_left hz).1 hpos
  · by_contra hle
    have h1 : 0 ≤ (z - y) * (3 * x * y - z - y) :=
      mul_nonneg (by linarith) (by linarith)
    have h2 : x ^ 2 < y ^ 2 := by nlinarith
    have h3 : 0 ≤ (x - 1) * y ^ 2 := mul_nonneg (by linarith) (sq_nonneg y)
    nlinarith
```
:::
