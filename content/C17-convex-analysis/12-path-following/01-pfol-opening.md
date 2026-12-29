---
title: A curve through the middle
---

Maximize $3 x_1 + 2 x_2$ subject to $x_1 + x_2 \le 4$, $x_1 + 3 x_2 \le 6$, $x_1 \le 3$ and $x_1, x_2 \ge 0$. This is the program of the volume (@ex:lpcx-volume-program). Its feasible set $P$ is the quadrilateral with the corners $(0, 0)$, $(3, 0)$, $(3, 1)$ and $(0, 2)$. The point $(3, 1)$ makes the first three rows tight and has the value $11$. The prices $(2, 0, 1)$ of the three rows prove that $11$ is the maximum: on $P$ we have $3 x_1 + 2 x_2 = 2 (x_1 + x_2) + x_1 \le 2 \cdot 4 + 3 = 11$.

The simplex method finds $(3, 1)$ by a walk on the edges of $P$, for example from $(0, 0)$ to $(3, 0)$ and then to $(3, 1)$. This chapter takes a different route, through the inside of $P$. Write the five rows as $\langle a_i, x \rangle \le b_i$ with $a_4 = (-1, 0)$, $a_5 = (0, -1)$ and $b_4 = b_5 = 0$, and put $s_i(x) = b_i - \langle a_i, x \rangle$. The [[logarithmic-barrier|logarithmic barrier]]
$$ \varphi(x) = - \sum_{i=1}^{5} \log s_i(x) $$
is finite inside $P$ and tends to $+\infty$ at the boundary. For each $t > 0$ the function $- t (3 x_1 + 2 x_2) + \varphi(x)$ has exactly one minimizer $x(t)$ in the interior of $P$, as @sec:pfol-path proves. Its gradient vanishes there:
$$ 3 t = \frac{1}{s_1} + \frac{1}{s_2} + \frac{1}{s_3} - \frac{1}{s_4} , \qquad 2 t = \frac{1}{s_1} + \frac{3}{s_2} - \frac{1}{s_5} , $$ {#eq:pfol-volume-centre}
with $s_i = s_i(x(t))$. At $t = 0$ the minimizer is the analytic centre of $P$, the point $(0.8333, 0.7143)$ to four places. As $t$ grows, the term $- t (3 x_1 + 2 x_2)$ pulls the point toward the corner $(3, 1)$. @fig:pfol-path, at the start of the chapter, shows this curve.

The equations @eq:pfol-volume-centre give more than the point. Put $y_i = 1 / (t s_i)$ for $i = 1, \dots, 5$. These five numbers are positive, and after a division by $t$ the equations say $y_1 + y_2 + y_3 - y_4 = 3$ and $y_1 + 3 y_2 - y_5 = 2$. So $p = (y_1, y_2, y_3)$ is a feasible point of the dual program of @ex:lpcx-volume-program, and its value $4 y_1 + 6 y_2 + 3 y_3$ is an upper bound on the maximum. The difference of the two values is
$$ 4 y_1 + 6 y_2 + 3 y_3 - (3 x_1 + 2 x_2) = \sum_{i=1}^{5} y_i s_i = \frac{5}{t} , $$
since $\sum_i y_i b_i - \sum_i y_i \langle a_i, x \rangle = \sum_i y_i s_i$ and each product $y_i s_i$ equals $1/t$. So the point $x(t)$ comes with a certificate: its value is at most $5/t$ below the maximum. @tbl:pfol-volume lists eight points of the path, computed with the program of this chapter.

| $t$ | $x_1(t)$ | $x_2(t)$ | $3 x_1 + 2 x_2$ | $11 - (3 x_1 + 2 x_2)$ | $5/t$ |
|---|---|---|---|---|---|
| $0.1$ | $0.9948$ | $0.7503$ | $4.4850$ | $6.5150$ | $50$ |
| $0.3$ | $1.3967$ | $0.7822$ | $5.7545$ | $5.2455$ | $16.667$ |
| $1$ | $2.3598$ | $0.7567$ | $8.5928$ | $2.4072$ | $5$ |
| $3$ | $2.8038$ | $0.8381$ | $10.0877$ | $0.9123$ | $1.667$ |
| $10$ | $2.9433$ | $0.9392$ | $10.7084$ | $0.2916$ | $0.5$ |
| $30$ | $2.9813$ | $0.9786$ | $10.9009$ | $0.0991$ | $0.1667$ |
| $100$ | $2.9944$ | $0.9934$ | $10.9701$ | $0.0299$ | $0.05$ |
| $1000$ | $2.9994$ | $0.9993$ | $10.9970$ | $0.0030$ | $0.005$ |

: Points of the central path of the program of the volume, to four places. The gap in the fifth column is always below $5/t$. {#tbl:pfol-volume}

The table shows two facts. First, the bound $5/t$ holds and is not far from the truth: for large $t$ the gap is near $3/t$. The other $2/t$ is the distance of the dual value from $11$. Second, the path bends. For small $t$ the point moves mostly to the right, and only near the corner does $x_2$ move up to $1$.

The curve gives a method. Take a point near $x(t)$. Make $t$ larger, and move toward the new point of the path by one step of Newton's method. Repeat. Each step costs one linear system of size $2$, and each step makes the certificate $5/t$ smaller by a fixed factor. Two questions remain, and the rest of the chapter answers them. How much can $t$ grow in one step so that one Newton step is still enough? And how does the method start? For this program the answer of @sec:pfol-short-step is the factor $1 + (5/36)/(1/9 + \sqrt5) \approx 1.0592$. From $t = 1$ to $t = 5 \cdot 10^6$, where the certificate is $10^{-6}$, this takes $269$ steps.

That is many steps for a program that the simplex method solves in two pivots. The point is the form of the count. It depends on the number $\nu = 5$ of rows and on the accuracy, through $\sqrt{\nu} \log(\nu/\varepsilon)$, and on nothing else. For a program with $10^6$ rows the same rule gives a bound that is polynomial in the size of the data (@sec:pfol-linear). For the simplex method no pivot rule with such a bound is known (@sec:lpcx-strongly-polynomial).

::: check chk:pfol-opening
(a) Check that $p = (2, 0, 1)$ is feasible for the dual program and has the value $11$. (b) At $t = 1$ the table gives $x(1) = (2.3598, 0.7567)$. Compute the five slacks and the dual point $(y_1, y_2, y_3)$, and check the value $4 y_1 + 6 y_2 + 3 y_3 \approx 8.5928 + 5$. (c) Check the count $269$: solve $1.0592^k \ge 5 \cdot 10^6$ for $k$.
:::
