---
title: Solutions
---

## Check yourself

::: answer chk:prec-initial
1. $(x, y, z) \mapsto y$ is $\operatorname{proj}^3_2$. The constant $2$ of two arguments is $\operatorname{succ} \circ \operatorname{succ} \circ \operatorname{zero} \circ \operatorname{proj}^2_1$.
2. $h(5, 7) = \operatorname{succ}(\operatorname{succ}(7)) = 9$.
3. Every composition of initial functions is a constant $c$ or has the form $x_i + c$, and $x + y$ is neither: it is not constant, and $x + y = x_1 + c$ fails at $y = c + 1$, $x + y = x_2 + c$ at $x = c + 1$.
:::

::: answer chk:prec-recursion
1. $\operatorname{pow} = \operatorname{Rec}(\operatorname{succ} \circ \operatorname{zero}, \operatorname{mult} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$.
2. $h(x, 0) = x$ and $h(x, y + 1) = h(x, y)^2$, so $h(2, \cdot) = 2, 4, 16, 256$ and $h(x, y) = x^{2^y}$.
3. $3y + 2$ calls: $14$ for $\operatorname{add}(5, 4)$ and $17$ for $\operatorname{add}(4, 5)$. The count depends on the second argument only.
:::

::: answer chk:prec-predicates
1. $\mu y \le 10 \, [\, y^2 > 30 \,] = 6$, since $5^2 = 25 \le 30 < 36$. With the bound $4$ no $y$ qualifies, and the value is $4 + 1 = 5$.
2. The products for $w = 0, 1, 2, 3$ are $1$, $1 \cdot 1 = 1$, $1 \cdot 1 \cdot 0 = 0$ and $0$, so the sum is $2$.
3. $7 = T(3) + 1$, so $m + n = 3$ and $n = 1$: $\pi_1(7) = 2$ and $\pi_2(7) = 1$. Then $\operatorname{code}(1, 0) = \operatorname{cons}(1, \operatorname{cons}(0, 0)) = \operatorname{cons}(1, 1) = 1 + \pi(1, 1) = 1 + T(2) + 1 = 5$, and $\operatorname{lh}(5) = 2$, since $\operatorname{tl}(5) = 1$, $\operatorname{tl}(1) = 0$.
:::

::: answer chk:prec-loop
1. It computes $2x$: $R_0$ starts at $x$ and the loop adds $1$ to it $x$ times. With $R_1 \leftarrow R_1 + 1$ in the body it still computes $2x$, since the loop reads $R_1$ once, when it starts.
2. $R_0 \leftarrow 0$; $R_2 \leftarrow 0$; $\mathrm{LOOP}\ R_1\ \mathrm{DO}\ R_0 \leftarrow R_2;\ R_2 \leftarrow R_2 + 1\ \mathrm{END}$. After pass $i$, $R_2 = i$ and $R_0 = i - 1$, so the program ends with $R_0 = x - 1$ for $x \ge 1$, and with $R_0 = 0$ for $x = 0$.
3. The instructions before the outer loop count $4$, and pass $y$ counts $4 + y(1 + (y - 1)!)$. So FactL makes $4$ instructions on $0$, $4 + 6 = 10$ on $1$, and $10 + 8 = 18$ on $2$.
:::

::: answer chk:prec-course-of-values
1. $\overline{h}(3) = \operatorname{code}(F_2, F_1, F_0) = \operatorname{code}(1, 1, 0) = \operatorname{cons}(1, \operatorname{cons}(1, \operatorname{cons}(0, 0)))$.
2. $g(y, z) = 1$ if $y = 0$, and $g(y, z) = \sum_{1 \le i \le y} \operatorname{entry}(z, i)$ if $y \ge 1$. The values are $1, 1, 2, 4, 8$, so $h(4) = 8$.
3. The history $\overline{h}(x, y)$ has length $y$, so the entries $1$ to $y$ are the values $h(x, y - 1)$ down to $h(x, 0)$. For $i > y$, $\operatorname{entry}$ is $0$ by its definition in @prop:prec-coding.
:::

::: answer chk:prec-ackermann
1. $A(1, 2) = A(0, A(1, 1)) = A(1, 1) + 1$, $A(1, 1) = A(1, 0) + 1$ and $A(1, 0) = A(0, 1) = 2$, so $A(1, 2) = 4 = 2 + 2$. And $A(2, 0) = A(1, 1) = 3$, $A(2, 1) = A(1, 3) = 5$, $A(2, 2) = A(1, 5) = 7 = 2 \cdot 2 + 3$.
2. The stacks are $1, 2$; $0, 1, 1$; $0, 0, 1, 0$; $0, 0, 0, 1$; $0, 0, 2$; $0, 3$; and $4$. The run takes $6$ steps, which is $N(1, 2) = 2 \cdot 2 + 2$.
3. $\operatorname{proj}^1_1$ has the bound $0$. $\operatorname{succ}$ has $1$ and $\operatorname{proj}^3_3$ has $0$, so the composition has $K + 2 = 3$. For the recursion $M = 3$ and $K = \max(4, 2) = 4$, so the proof gives the bound $6$. The bound $2$ is true as well: $x + y \le 2t < 2t + 3 = A(2, t)$ with $t = \max(x, y)$. The bound $1$ is not: $A(1, 2) = 4 = 2 + 2$.
:::

::: answer chk:prec-diagonal
1. $\operatorname{cons}(1, 0) = 1 + \pi(1, 0) = 1 + T(1) = 2$. $\operatorname{cons}(1, 2) = 1 + T(3) + 2 = 9$. $\operatorname{cons}(2, 9) = 1 + T(11) + 9 = 1 + 66 + 9 = 76$.
2. $f_7(7) = \operatorname{proj}^1_1(\operatorname{zero}(7)) = 0$, so $d(7) = 1$.
3. The argument diagonalizes against the list $f_0, f_1, \dots$ of primitive recursive functions only, and shows that $d$ differs from each of them. To show that a function differs from every total computable function, one would need a computable list of all of them, and the first point of @sec:prec-diagonal shows that there is none. Besides, $A(n, n)$ is itself total and computable, so it does not differ from itself.
:::

## Exercises

::: solution exr:prec-pred
1. A composition of initial functions is a constant or $x_1 + c$, as @sec:prec-initial shows. $\operatorname{pred}$ is not constant, since $\operatorname{pred}(0) = 0 \ne 1 = \operatorname{pred}(2)$, and it is not $x_1 + c$, since $\operatorname{pred}(0) = \operatorname{pred}(1)$.
2. $h(0) = 0$, $h(1) = \operatorname{proj}^2_1(0, 0) = 0$, $h(2) = \operatorname{proj}^2_1(1, 0) = 1$ and $h(3) = \operatorname{proj}^2_1(2, 1) = 2$. The evaluation makes one call for the recursion and one for each of the three steps, $4$ in all.
:::

::: solution exr:prec-ackermann-hand
$A(1, 0) = A(0, 1) = 2$, $A(1, 1) = A(0, A(1, 0)) = 3$, $A(1, 2) = A(0, A(1, 1)) = 4$ and $A(1, 3) = A(0, A(1, 2)) = 5 = 3 + 2$. Then $A(2, 0) = A(1, 1) = 3$, $A(2, 1) = A(1, A(2, 0)) = A(1, 3) = 5$ and $A(2, 2) = A(1, A(2, 1)) = A(1, 5)$. Unfolding as before, $A(1, 5) = 7 = 2 \cdot 2 + 3$.
:::

::: solution exr:prec-loop-monus
For $\operatorname{sg}$: $R_0 \leftarrow 0$; $\mathrm{LOOP}\ R_1\ \mathrm{DO}\ R_0 \leftarrow 0;\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$. For $x \mathbin{\dot -} y$, put the program for $\operatorname{pred}$ of @chk:prec-loop inside a loop on $R_2$, with fresh registers that it clears on each pass:
$$ R_0 \leftarrow R_1;\ \mathrm{LOOP}\ R_2\ \mathrm{DO}\ R_3 \leftarrow 0;\ R_4 \leftarrow 0;\ \mathrm{LOOP}\ R_0\ \mathrm{DO}\ R_3 \leftarrow R_4;\ R_4 \leftarrow R_4 + 1\ \mathrm{END};\ R_0 \leftarrow R_3\ \mathrm{END}. $$
On $5, 2$ the register $R_0$ goes $5, 4, 3$, and the result is $3$. On $2, 5$ it goes $2, 1, 0, 0, 0, 0$, and the result is $0$.
:::

::: solution exr:prec-divides
With a quantifier: $x \mid y$ exactly when $\exists q \le y \, [\, q \cdot x = y \,]$. If $x \ge 1$ divides $y$, the quotient $q = y / x$ is at most $y$, so the bound loses nothing. For $x = 0$ the formula says $y = 0$. By parts 2 and 3 of @thm:prec-closure the predicate is primitive recursive.

With the remainder: $\chi(x, y) = \overline{\operatorname{sg}}(\operatorname{rem}(y, x))$. For $x \ge 1$, $\operatorname{rem}(y, x) = 0$ exactly when $x \mid y$. For $x = 0$ the formulas of @sec:prec-predicates give $\operatorname{rem}(y, 0) = y \mathbin{\dot -} 0 = y$, which is $0$ exactly when $y = 0$. So the two ways agree for all $x$ and $y$.
:::

::: solution exr:prec-prime-bound
1. The number $N = p_0 \cdots p_n + 1 \ge 2$ has a prime factor $q$. Each $p_i$ leaves the remainder $1$ on $N$, so $q$ is none of them, and $q > p_n$. So $p_{n + 1} \le q \le N$. Now $p_0 = 2 = 2^{2^0}$, and if $p_i \le 2^{2^i}$ for all $i \le n$, then
$$ p_{n + 1} \le 2^{2^0 + 2^1 + \cdots + 2^n} + 1 = 2^{2^{n + 1} - 1} + 1 \le 2^{2^{n + 1}}. $$
2. $p_n$ is the one prime $y$ with exactly $n$ primes below it, and $p_n \le 2^{2^n}$. So
$$ p_n = \mu y \le 2^{2^n} \, \Bigl[\, y \text{ prime} \wedge \sum_{z < y} \chi_{\mathrm{prime}}(z) = n \,\Bigr], $$
a bounded minimization with the primitive recursive bound $n \mapsto 2^{2^n}$, of a predicate built by @thm:prec-closure.
:::

::: solution exr:prec-row-three
By induction on $n$. $A(3, 0) = A(2, 1) = 5 = 2^3 - 3$. If $A(3, n) = 2^{n + 3} - 3$, then $A(3, n + 1) = A(2, A(3, n)) = 2(2^{n + 3} - 3) + 3 = 2^{n + 4} - 3$.
:::

::: solution exr:prec-ackermann-rows
1. By induction on $n$. $A(4, 0) = A(3, 1) = 2^4 - 3 = 13$, and $2 \uparrow\uparrow 3 = 2^{2^2} = 16$. If $A(4, n) = 2 \uparrow\uparrow (n + 3) - 3$, then by @exr:prec-row-three
$$ A(4, n + 1) = A(3, A(4, n)) = 2^{A(4, n) + 3} - 3 = 2^{2 \uparrow\uparrow (n + 3)} - 3 = 2 \uparrow\uparrow (n + 4) - 3. $$
2. $A(4, 2) = 2^{65\,536} - 3$. Since $65\,536 \log_{10} 2 \approx 19\,728.3$, the power $2^{65\,536}$ is about $2.0 \cdot 10^{19\,728}$, and subtracting $3$ does not change its number of digits: $19\,729$.
:::

::: solution exr:prec-fibonacci
$g(y, z) = y$ for $y \le 1$, and $g(y, z) = \operatorname{entry}(z, 1) + \operatorname{entry}(z, 2)$ for $y \ge 2$, a definition by cases. Then $\overline{F}(4)$ is the code of $(F_3, F_2, F_1, F_0) = (2, 1, 1, 0)$. The history carries all earlier values from one step to the next, the pair $a, b$ only the last two. Both are primitive recursive, and the pair is cheaper: its codes stay small, while the history grows with every step.
:::

::: solution exr:prec-rows-pr
1. The row $0$ is $\operatorname{succ}$. If the row $A_m$ has a term $t_m$, then the row $m + 1$ is $t_{m + 1} = \operatorname{Rec}(A(m, 1), t_m \circ \operatorname{proj}^2_2)$: it starts at $A(m + 1, 0) = A(m, 1)$, a fixed number, and its step is $h(n + 1) = A_m(h(n))$, which is @eq:prec-ackermann.
2. Each row has its own term, and $t_{m + 1}$ contains $t_m$, so the terms grow with $m$. A primitive recursive function of two arguments must be given by one term, in which $m$ is an argument, not a part of the term. @thm:prec-ackermann-not-pr shows that no single term will do.
:::

::: solution exr:prec-ackermann-steps
$N(1, 0) = 1 + N(0, 1) = 2$, and $N(1, n + 1) = 1 + N(1, n) + N(0, A(1, n)) = N(1, n) + 2$, so $N(1, n) = 2n + 2$. Then $N(2, 0) = 1 + N(1, 1) = 5$ and
$$ N(2, n + 1) = 1 + N(2, n) + N(1, 2n + 3) = N(2, n) + 4n + 9. $$
The formula $2n^2 + 7n + 5$ is $5$ at $n = 0$, and it grows by $2(2n + 1) + 7 = 4n + 9$ from $n$ to $n + 1$. Its values $5, 14, 27, 44, 65, 90$ for $n \le 5$ are those of the table.
:::

::: solution exr:prec-diagonal-max
1. To compute $D(x)$, find the codes of $f_0, \dots, f_x$ as in the proof of @thm:prec-diagonal, evaluate each at $x$, and take the largest value plus $1$. Every unary primitive recursive $f$ is some $f_e$, and for $x \ge e$ the maximum includes $f_e(x)$, so $D(x) > f(x)$.
2. If $D = f_e$, then $D(e) > f_e(e) = D(e)$ by part 1, which is false. The argument is a diagonal one, but its conclusion is about growth, as in @thm:prec-ackermann-dominates: $D$ eventually exceeds every primitive recursive function, as $n \mapsto A(n, n)$ does.
:::

::: solution exr:prec-loop-depth-one
We show that every program $P$ of depth at most $1$ has a constant $c_P \ge 1$ with the following property. If every register is at most $B \ge 1$ at the start, every register is at most $c_P B$ at the end. For $R_i \leftarrow 0$ and $R_i \leftarrow R_j$, $c = 1$. For $R_i \leftarrow R_i + 1$, $B + 1 \le 2B$, so $c = 2$. For a list of instructions, multiply the constants. For a loop $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$ with $Q$ of depth $0$ and $q$ instructions: a pass raises the largest register by at most $q$, since only increments raise it and a copy does not exceed it. The loop makes at most $B$ passes, so at the end every register is at most $B + qB$, and $c = 1 + q$.

At the start the registers hold $x_1, \dots, x_k$ and zeros, all at most $B = \max x + 1$. So $f(x) \le c_P (\max x + 1)$. If a program of depth $1$ computed $x \cdot y$, then $n^2 \le c_P (n + 1)$ for all $n$, which fails for $n = c_P + 1$, where $n^2 = c_P n + n > c_P n + c_P$.
:::

::: solution exr:prec-loop-while
1. With fresh registers $T$ and $U$, the instruction $R_i \leftarrow R_i \mathbin{\dot -} 1$ becomes $T \leftarrow 0;\ U \leftarrow 0;\ \mathrm{LOOP}\ R_i\ \mathrm{DO}\ T \leftarrow U;\ U \leftarrow U + 1\ \mathrm{END};\ R_i \leftarrow T$, and $\mathrm{IF}\ R_i = 0\ \mathrm{THEN}\ Q\ \mathrm{END}$ becomes $T \leftarrow 0;\ T \leftarrow T + 1;\ \mathrm{LOOP}\ R_i\ \mathrm{DO}\ T \leftarrow 0\ \mathrm{END};\ \mathrm{LOOP}\ T\ \mathrm{DO}\ Q\ \mathrm{END}$. The last loop runs $Q$ once if $R_i = 0$ and never otherwise. Each translation clears its fresh registers first, so it works inside loops too. Replacing every new instruction gives a LOOP program for the same function.
2. Keep the stack of @alg:prec-ackermann in a register $Z$ as a code, top first. The step on codes is a primitive recursive function $\operatorname{step}(z)$, by cases on $\operatorname{hd}(\operatorname{tl}(z)) = 0$ and $\operatorname{hd}(z) = 0$ with $\operatorname{cons}$, as in @exr:prec-ackermann-graph, and so is $\operatorname{sg}(\operatorname{lh}(z) \mathbin{\dot -} 1)$. By @thm:prec-loop each has a LOOP program, which runs as a subroutine as in the proof there. The program sets $Z \leftarrow \operatorname{code}(R_2, R_1)$ and $F \leftarrow \operatorname{sg}(\operatorname{lh}(Z) \mathbin{\dot -} 1)$, then runs $\mathrm{WHILE}\ F \ne 0\ \mathrm{DO}\ Z \leftarrow \operatorname{step}(Z);\ F \leftarrow \operatorname{sg}(\operatorname{lh}(Z) \mathbin{\dot -} 1)\ \mathrm{END}$, and ends with $R_0 \leftarrow \operatorname{hd}(Z)$. By @prop:prec-ackermann-computable it halts with $A(x_1, x_2)$. The program $R_0 \leftarrow 0;\ R_0 \leftarrow R_0 + 1;\ \mathrm{WHILE}\ R_0 \ne 0\ \mathrm{DO}\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$ never halts. So WHILE programs compute more functions than LOOP programs, and some of their runs do not end.
:::

::: solution exr:prec-ackermann-graph
1. A step changes only the innermost application $A(a_j, b)$. If $a_j = 0$ it replaces it by $b + 1 = A(0, b)$. If $a_j > 0$ and $b = 0$, by $A(a_j - 1, 1) = A(a_j, 0)$. Otherwise by $A(a_j - 1, A(a_j, b - 1)) = A(a_j, b)$. Each is an equation of @eq:prec-ackermann, so the value does not change. By part 1 of @prop:prec-ackermann-monotone each of the $j$ applications adds at least $1$, so the value is at least $b + j$.
2. The first stack $m, n$ has the value $A(m, n) = v$, and so has every later stack. So $b + j \le v$: the stack has $j + 1 \le v + 1$ numbers, and $b \le v$. The numbers $a_i$ below the top are at most $m$, since a step pushes below the top only $m' - 1$ and $m'$, where $m'$ was there before. A stack with $j$ numbers below the top can be chosen in at most $(m + 1)^j (v + 1)$ ways, and $\sum_{j \le v} (m + 1)^j (v + 1) \le (v + 1)^2 (m + 1)^v$. The run halts, so no stack occurs twice: a repeated stack would repeat the whole run after it. So the run takes fewer than $K(m, v)$ steps.
3. Code the stack $a_1, \dots, a_j, b$ as $z = \operatorname{code}(b, a_j, \dots, a_1)$. With $b = \operatorname{hd}(z)$, $a = \operatorname{hd}(\operatorname{tl}(z))$ and $r = \operatorname{tl}(\operatorname{tl}(z))$, let $\operatorname{step}(z)$ be $z$ if $\operatorname{lh}(z) < 2$, and otherwise $\operatorname{cons}(b + 1, r)$ if $a = 0$, $\operatorname{cons}(1, \operatorname{cons}(a - 1, r))$ if $a > 0 = b$, $\operatorname{cons}(b - 1, \operatorname{cons}(a, \operatorname{cons}(a - 1, r)))$ if $a, b > 0$. This is a definition by cases, so it is primitive recursive, and so is $\operatorname{run}(z, t)$, the step applied $t$ times, by a primitive recursion on $t$. Now
$$ A(m, n) = v \iff \operatorname{run}\bigl(\operatorname{code}(n, m), K(m, v)\bigr) = \operatorname{code}(v). $$
If the left side holds, the run ends with $v$ within $K(m, v)$ steps by part 2, and then stays. If the right side holds, the run has ended with $v$, so $A(m, n) = v$. The right side is a primitive recursive predicate of $m, n, v$.
4. A search $\mu v \le b(m, n) \, [A(m, n) = v]$ needs a primitive recursive bound $b(m, n) \ge A(m, n)$. With such a bound, $n \mapsto A(n, n)$ would be primitive recursive, against @thm:prec-ackermann-not-pr. So no primitive recursive function bounds $A$, and the graph is easy while the function is not.
:::

::: solution exr:prec-ackermann1928
1. The paper defines $\varphi(a, b, 0) = a + b$, $\varphi(a, 0, 1) = 0$, $\varphi(a, 0, 2) = 1$, $\varphi(a, 0, n) = a$ for $n \ge 3$, and $\varphi(a, b + 1, n + 1) = \varphi(a, \varphi(a, b, n + 1), n)$. Level $1$ adds $a$ to the previous value, starting from $0$, so $\varphi(a, b, 1) = a \cdot b$. Level $2$ multiplies by $a$, starting from $1$, so $\varphi(a, b, 2) = a^b$. Level $3$ raises $a$ to the previous value, starting from $a$, so $\varphi(a, b, 3)$ is a tower of $b + 1$ copies of $a$.
2. In outline, Ackermann shows that every function built by the recursions of this chapter is bounded by a fixed level of $\varphi$, by induction on its definition. The function $\varphi$ itself is not, since its level is an argument. This is the plan of @thm:prec-ackermann-dominates, with the levels of $\varphi$ in place of the rows of $A$.
:::

::: solution exr:prec-peter1935
1. Péter writes the rows as functions $\varphi_m$ and starts from $\varphi_0(n) = 2n + 1$, with $\varphi_{m + 1}(0) = \varphi_m(1)$ and $\varphi_{m + 1}(n + 1) = \varphi_m(\varphi_{m + 1}(n))$ [@peter1935, p. 56]. Robinson keeps the last two equations, writes the rows as one function of two arguments, and replaces the first row by $A(0, n) = n + 1$ [@robinson1948]. With these choices each row is the iterate of the one before, started at $1$, as in @eq:prec-ackermann-iterate. The rows $1$ and $2$ come out as $n + 2$ and $2n + 3$, and the proofs of @sec:prec-ackermann need only the three equations.
2. A diagonal argument needs a list of the primitive recursive functions and a way to evaluate the $e$-th one at $x$. @thm:prec-diagonal takes the list from the codes of terms and evaluates by a program with a stack. Péter wrote before the definitions of computability of 1936, so she could not appeal to a program. She had to show that her diagonal function is given by equations of a recursion, of a kind more general than primitive recursion. The idea, change the $e$-th value of the $e$-th function, is the same.
:::

::: solution exr:prec-compute
1. The test `TestAckermann` checks `AckStack` against `Ack`, the rows of @eq:prec-ackermann-iterate and `AckSteps` for $m \le 3$ and $n \le 6$, and `TestStackTrace` prints the steps and the heights for $n \le 5$. For $m \ge 1$ the height is $A(m, n)$; for $m = 0$ the stack never grows beyond its first two numbers, so the height is $2$.
2. Without `-short`, `TestAckermann` runs `AckStack(4, 1, nil)`: $2\,862\,984\,010$ steps for $65\,533$, with a highest stack of $65\,533$ numbers. The test took about a minute on a busy server. A step pushes at most one number larger than those it pops, namely $n' + 1$, so the largest number on the stack grows by at most $1$ per step. It starts at $4$ and ends at $A(4, 2) = 2^{65\,536} - 3$, so the run takes at least $2^{65\,536} - 7$ steps, far more than any computer can make.
3. The test `TestCalls` checks $58$ calls for $\operatorname{mult}(3, 4) = 12$, the count $2 + y(3x + 5)$ for small $x$ and $y$, and $178$ calls for $4! = 24$.
:::

::: solution exr:prec-lean
`exists_lt_ack_of_nat_primrec` says: if `Nat.Primrec f` for `f : ℕ → ℕ`, then `∃ m, ∀ n, f n < ack m n`. This is @thm:prec-ackermann-dominates for $k = 1$. Mathlib's `Nat.Primrec` works with functions of one argument and codes several arguments by a pairing, which is why one argument suffices. `ack_three` says `ack 3 n = 2 ^ (n + 3) - 3`, and `norm_num` rewrites with it and finishes the arithmetic. (`ack_three` is a `simp` lemma, so `simp` by itself also closes the goal.)

```lean
import Mathlib

example : ack 3 2 = 29 := by
  norm_num [ack_three]

#check @exists_lt_ack_of_nat_primrec
#check @not_primrec₂_ack
```
:::
