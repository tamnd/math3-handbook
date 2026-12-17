---
title: Solutions
---

## Check yourself

::: answer chk:rgm-algorithms
1. The pairs are $(105, 45)$, $(45, 15)$ and $(15, 0)$, so $\gcd(105, 45) = 15$.
2. A formula of first-order logic has infinitely many interpretations, and most of them have infinite domains. So the rule does not act on finite data and has no finite number of steps.
3. The search finds a derivation when the formula is valid. When it is not valid, the search runs for ever, and at no step does it learn that it may stop with the answer no.
:::

::: answer chk:rgm-machines
1. The trace is $(1; 0, 1, 1)$, $(2; 0, 0, 1)$, $(3; 1, 0, 1)$, $(1; 1, 0, 1)$, $(4; 1, 0, 1)$, $(5; 1, 0, 0)$, $(6; 2, 0, 0)$, $(4; 2, 0, 0)$, $(7; 2, 0, 0)$. It takes $8 = 3 + 3 + 2$ steps.
2. The first program goes $(1; 0, 0)$, $(2; 0, 1)$, $(3; 0, 0)$ and halts after $2$ steps with $0$ in $R_0$. The second goes $(1; 0, 0)$, $(2; 1, 0)$, $(3; 0, 0)$; the number $3$ is not the number of an instruction, so it halts after $2$ steps with $0$.
3. $c_0 = (1; 0, 5)$ and $c_1 = (1; 0, 5)$, so $c_0$ comes back after one step.
:::

::: answer chk:rgm-computable
1. With one argument it computes the function that is $0$ at $0$ and undefined elsewhere: for $x > 0$ the run reaches instruction 2 with $R_2 = 0$, and $\mathrm{dec}(2, 2)$ jumps to itself. With two arguments it is $0$ at every $(0, y)$ and at every $(x, y)$ with $x > 0$ and $y > 0$, and undefined at every $(x, 0)$ with $x > 0$. When $y > 0$, instruction 2 lowers $R_2$ and goes on to instruction 3, which does not exist, so the run halts after $2$ steps with $0$. When $y = 0$, instruction 2 jumps to itself.
2. On $0, y$ it takes $1$ step. On $x, 0$ it takes $3x + 1$ steps.
3. $x \mapsto x \mathbin{\dot -} 1$ is total. $(x, y) \mapsto \lfloor x / y \rfloor$ is undefined at $(x, 0)$, so it is not total on $\mathbb{N}^2$, and it is total on $\mathbb{N} \times \{ 1, 2, 3, \dots \}$.
:::

::: answer chk:rgm-macros
1. The program names $R_1$, so $z = R_2$, and the expansion is $1\ \mathrm{dec}(1, 3)$, $2\ \mathrm{dec}(2, 1)$, $3\ \mathrm{inc}(1)$, $4\ \mathrm{halt}$. It uses $R_1$ and $R_2$; the scratch register $t$ is not needed.
2. Moving $R_r$ into $R_s$ empties $R_r$, and copy must keep it. With $t$, each unit goes to both $R_s$ and $R_t$, and $R_t$ is then moved back into $R_r$. Without a second copy, the program cannot restore $R_r$ and still keep $R_s$.
3. A call line can run many times, as line 3 of the program for $\pi$ in @thm:rgm-pairing-computable does. Each run of the subroutine leaves numbers in $u_0, \dots, u_q$, and the next run expects $0$ in every register except its input.
:::

::: answer chk:rgm-coding
1. $\pi(4, 0) = T(4) = 10$ and $\pi(0, 4) = T(4) + 4 = 14$. Since $T(5) = 15 \le 20 < 21 = T(6)$, the diagonal is $5$, $n = 5$ and $m = 0$, so $20 = \pi(0, 5)$.
2. $3 - 1 = 2 = \pi(0, 1)$ and $1 - 1 = 0$ is the code of the empty sequence, so $3$ is the code of $(0, 0)$. $5 - 1 = 4 = \pi(1, 1)$, so $5$ is the code of $(1, 0)$.
3. The codes are $1, 2, 3, 4, 5, 6, 7$. The last letter of $13$ is $((13 - 1) \bmod 2) + 1 = 1$, and the rest has the code $6$, which is $22$. So $13$ is the code of $221$, and indeed $2 \cdot 4 + 2 \cdot 2 + 1 = 13$.
:::

::: answer chk:rgm-decidable
1. Both are decidable. The empty program computes the constant $0$, the indicator of the empty set, and $\mathrm{inc}(0)$ computes the constant $1$, the indicator of $\mathbb{N}$.
2. The set $\{ 1, 2, 3, \dots \}$ is infinite, with the finite complement $\{ 0 \}$. The even numbers are infinite, with the infinite complement of the odd numbers.
3. No: its values are $5$ and $0$, not $1$ and $0$, so it does not compute $\chi$ of the primes. But the primes are decidable: the macro program $R_1 \leftarrow P(R_1)$ followed by the program $P_{24}$ of @sec:rgm-counting, which maps $5$ to $1$ and $0$ to $0$, computes their indicator.
:::

::: answer chk:rgm-counting
1. $3 = 2 \cdot 1 + 1$ is $\mathrm{inc}(1)$. $4 = 2 \cdot 1 + 2$ and $1 = \pi(1, 0)$, so $4$ is $\mathrm{dec}(1, 0)$. $8 = 2 \cdot 3 + 2$ and $3 = \pi(2, 0)$, so $8$ is $\mathrm{dec}(2, 0)$.
2. $3 - 1 = 2 = \pi(0, 1)$, so $P_3$ is $\mathrm{halt}, \mathrm{halt}$. $4 - 1 = 3 = \pi(2, 0)$ and $\#2$ is $\mathrm{dec}(0, 0)$, so $P_4$ is $\mathrm{dec}(0, 0)$, which jumps to $0$ at once. Both compute the constant $0$.
3. Let $f(e) \simeq \varphi_e(e) + 1$. Where $\varphi_e(e)$ is defined, $f(e) \neq \varphi_e(e)$. Where it is undefined, $f(e)$ is undefined too, so $f$ and $\varphi_e$ agree at $e$, and the argument gives no difference. So $f$ is undefined exactly at the $e$ with $\varphi_e(e) \uparrow$. Chapter 6 shows that $f$ is computable.
:::

## Exercises

::: solution exr:rgm-add-trace
The run takes $20 = 3 \cdot 2 + 3 \cdot 4 + 2$ steps and halts with $6$ in $R_0$.

| $t$ | $\ell$ | $R_0$ | $R_1$ | $R_2$ | $t$ | $\ell$ | $R_0$ | $R_1$ | $R_2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 2 | 4 | 11 | 5 | 3 | 0 | 2 |
| 1 | 2 | 0 | 1 | 4 | 12 | 6 | 4 | 0 | 2 |
| 2 | 3 | 1 | 1 | 4 | 13 | 4 | 4 | 0 | 2 |
| 3 | 1 | 1 | 1 | 4 | 14 | 5 | 4 | 0 | 1 |
| 4 | 2 | 1 | 0 | 4 | 15 | 6 | 5 | 0 | 1 |
| 5 | 3 | 2 | 0 | 4 | 16 | 4 | 5 | 0 | 1 |
| 6 | 1 | 2 | 0 | 4 | 17 | 5 | 5 | 0 | 0 |
| 7 | 4 | 2 | 0 | 4 | 18 | 6 | 6 | 0 | 0 |
| 8 | 5 | 2 | 0 | 3 | 19 | 4 | 6 | 0 | 0 |
| 9 | 6 | 3 | 0 | 3 | 20 | 7 | 6 | 0 | 0 |
| 10 | 4 | 3 | 0 | 3 | | | | | |

$R_3$ stays $0$ throughout.
:::

::: solution exr:rgm-double
The program
$$ 1\ \mathrm{dec}(1, 5), \quad 2\ \mathrm{inc}(0), \quad 3\ \mathrm{inc}(0), \quad 4\ \mathrm{dec}(2, 1), \quad 5\ \mathrm{halt} $$
adds $2$ to $R_0$ for each unit of $R_1$. From $(1; a, b, 0)$ with $b > 0$, four steps lead to $(1; a + 2, b - 1, 0)$. By induction on $j$, after $4j$ steps the configuration is $(1; 2j, x - j, 0)$ for $j \le x$. After $4x$ steps it is $(1; 2x, 0, 0)$, and one more step jumps to $5$. So the run takes $4x + 1$ steps; on $3$ it takes $13$.
:::

::: solution exr:rgm-empty-program
Yes: @def:rgm-program allows $n = 0$. The first configuration $(1; 0, x)$ has $\ell = 1$, which is not one of the numbers $1, \dots, n$ of an empty list. So it is halting, and the run halts after $0$ steps with $0$ in $R_0$. The empty program computes the constant function $0$. So do $\mathrm{halt}$ and $\mathrm{dec}(0, 0)$, which are $P_1$ and $P_4$.
:::

::: solution exr:rgm-monus-max-even
1. The program Monus is
$$ 1\ \mathrm{dec}(2, 4), \quad 2\ \mathrm{dec}(1, 7), \quad 3\ \mathrm{dec}(3, 1), \quad 4\ \mathrm{dec}(1, 7), \quad 5\ \mathrm{inc}(0), \quad 6\ \mathrm{dec}(3, 4), \quad 7\ \mathrm{halt}. $$
Instructions 1 to 3 take one unit from $R_1$ for each unit of $R_2$, and halt with $0$ when $R_1$ runs out first, that is when $x \le y$. Then instructions 4 to 6 move the rest $x - y$ of $R_1$ into $R_0$.
2. The program Max is
$$ \begin{array}{llcllcll} 1 & \mathrm{dec}(1, 5) & \quad & 5 & \mathrm{dec}(2, 11) & \quad & 9 & \mathrm{inc}(0) \\ 2 & \mathrm{inc}(0) & & 6 & \mathrm{inc}(0) & & 10 & \mathrm{dec}(3, 8) \\ 3 & \mathrm{dec}(2, 8) & & 7 & \mathrm{dec}(3, 5) & & 11 & \mathrm{halt} \\ 4 & \mathrm{dec}(3, 1) & & & & & & \end{array} $$
Instructions 1 to 4 take one unit from each of $R_1$ and $R_2$ and add one to $R_0$, as long as both have units. If $R_1$ runs out first, instructions 5 to 7 move the rest of $R_2$ into $R_0$, which ends at $y$. If $R_2$ runs out first, at instruction 3, the unit already taken from $R_1$ is already counted, and instructions 8 to 10 move the rest of $R_1$ into $R_0$, which ends at $x$. On $2, 5$ it halts after $19$ steps with $5$.
3. The program IsEven is
$$ 1\ \mathrm{inc}(0), \quad 2\ \mathrm{dec}(1, 7), \quad 3\ \mathrm{dec}(0, 5), \quad 4\ \mathrm{dec}(2, 2), \quad 5\ \mathrm{inc}(0), \quad 6\ \mathrm{dec}(2, 2), \quad 7\ \mathrm{halt}. $$
$R_0$ starts at $1$. For each unit of $R_1$, instruction 3 lowers $R_0$ from $1$ to $0$, or finds $0$ and jumps to 5, which raises it to $1$. So $R_0$ ends at $1$ when $x$ is even and at $0$ when $x$ is odd.
:::

::: solution exr:rgm-codes
1. By powers of primes, $2^{2} \cdot 3^{1} \cdot 5^{3} = 1500$. By pairing, $\operatorname{code}(2) = 1 + \pi(2, 0) = 4$, $\operatorname{code}(0, 2) = 1 + \pi(0, 4) = 15$ and $\operatorname{code}(1, 0, 2) = 1 + \pi(1, 15) = 1 + T(16) + 15 = 152$.
2. $3$ is the code of $(0, 0)$ and $5$ of $(1, 0)$, as in @chk:rgm-coding. For $20$: $19 = T(5) + 4 = \pi(1, 4)$, and $4$ is the code of $(2)$, so $20$ is the code of $(1, 2)$.
3. The code of a sequence of length $k$ is divisible by $p_1, \dots, p_k$ and by no other prime. The number $10 = 2 \cdot 5$ is divisible by $p_3 = 5$ but not by $p_2 = 3$.
:::

::: solution exr:rgm-squares
The number $x$ is a square exactly when $y \cdot y = x$ for some $y \le x$, since $y \le y^2$ for every $y$. A macro program puts $y = 0$ in a register and repeats: compute $w = y \cdot y$ by a call of Mult; if $w = x$, halt with $1$; if $y = x$, halt with $0$; otherwise add $1$ to $y$. The test $w = x$ holds exactly when $(w \mathbin{\dot -} x) + (x \mathbin{\dot -} w) = 0$, computed by calls of Monus and Add and tested with $\mathrm{dec}$. The loop runs at most $x + 1$ times, and each call halts since Mult, Monus and Add are total, so the program halts on every input with $\chi(x)$, where $\chi$ is the indicator of the squares.
:::

::: solution exr:rgm-halts-even
The program HaltsIfEven of @sec:rgm-decidable takes $2$ from $R_1$ in each round, halts when $R_1$ is $0$ at instruction 1, and jumps to the loop $5\ \mathrm{dec}(2, 5)$ when $R_1$ runs out at instruction 2. For multiples of $3$:
$$ 1\ \mathrm{dec}(1, 5), \quad 2\ \mathrm{dec}(1, 6), \quad 3\ \mathrm{dec}(1, 6), \quad 4\ \mathrm{dec}(2, 1), \quad 5\ \mathrm{halt}, \quad 6\ \mathrm{dec}(2, 6). $$
Each round takes $3$ from $R_1$. The run halts when $R_1$ is $0$ at the start of a round, and loops at 6 when $R_1$ runs out inside a round, that is when $x$ is not a multiple of $3$.
:::

::: solution exr:rgm-bounded
1. A configuration of the run that is not halting has $\ell \in \{ 1, \dots, n \}$ and registers in $\{ 0, \dots, B \}$, so there are at most $N = n(B + 1)^{m + 1}$ of them. If none of $c_0, \dots, c_N$ is halting, these $N + 1$ configurations take at most $N$ values, and two of them are equal.
2. Without $\mathrm{inc}$, no register ever exceeds its value at the start, so part 1 applies with $B$ the largest input.
3. The program $1\ \mathrm{inc}(0)$, $2\ \mathrm{dec}(1, 1)$ on the input $0$: instruction 2 always jumps to 1, and $R_0$ grows by $1$ every two steps. So the run never halts, and no two configurations are equal. Div on $x, 0$ is another example.
:::

::: solution exr:rgm-padding
Let $P = P_e$ have $n$ instructions. Change each jump $\mathrm{dec}(r, k)$ with $k \notin \{ 1, \dots, n \}$ into $\mathrm{dec}(r, n + 1)$, and add $j + 1$ instructions $\mathrm{halt}$ at the end, for $j = 0, 1, 2, \dots$. Each new program has the same runs as $P$ on the registers, step for step, with one change. Where $P$ halts by a jump out of range or by running past instruction $n$, the new program reaches instruction $n + 1$, which is $\mathrm{halt}$. So it computes $\varphi_e$. The programs for different $j$ have different lengths, so by @prop:rgm-numbering they have different numbers.
:::

::: solution exr:rgm-pairing-proof
For the program for $\pi$: lines 1 and 2 give $R_0 = n$ and $R_3 = d = m + n$. Claim: each time the run reaches line 3 with $R_3 = j$, it has $R_0 = n + T(d) - T(j)$. This holds for $j = d$. Line 3 adds $j$, giving $n + T(d) - T(j - 1)$ when $j \ge 1$. If $j \ge 1$, line 4 lowers $R_3$ to $j - 1$ and line 5 returns to line 3, and the claim holds for $j - 1$. If $j = 0$, line 3 adds $0$ and line 4 jumps to line 6. Then $R_0 = n + T(d) - T(0) = \pi(m, n)$. The run reaches $j = 0$ after $d$ rounds, so it halts.

For UnpairFst, claim: after $i \le z$ rounds of instructions 1 to 8, the run is at instruction 1 with $R_1 = z - i$, $(R_0, R_2) = (\pi_1(i), \pi_2(i))$ and $R_3 = 0$. This holds for $i = 0$, since $\pi(0, 0) = 0$. In round $i + 1$, instruction 1 lowers $R_1$. If $R_0 = m > 0$, instructions 2 to 4 give $(m - 1, n + 1)$. If $R_0 = 0$, instruction 2 jumps to 5, which gives $R_2 = n + 1$, and instructions 6 to 8 move $R_2$ into $R_0$ and jump to 1 when $R_2 = 0$, giving $(n + 1, 0)$. In both cases the new pair is $\operatorname{next}(\pi_1(i), \pi_2(i))$, which is the pair with the number $i + 1$. After $z$ rounds, instruction 1 finds $R_1 = 0$ and jumps to 9.
:::

::: solution exr:rgm-sequence-proof
Parts 1 and 2 are proved in the text. For part 3 the program for $\operatorname{entry}$, with $z$ in $R_1$ and $i$ in $R_2$, is
$$ \begin{array}{llcll} 1 & \mathrm{dec}(1, 8) & \quad & 5 & R_1 \leftarrow \mathrm{UnpairSnd}(R_1) \\ 2 & \mathrm{dec}(2, 8) & & 6 & \mathrm{goto}\ 1 \\ 3 & \mathrm{dec}(2, 7) & & 7 & R_0 \leftarrow \mathrm{UnpairFst}(R_1) \\ 4 & \mathrm{inc}(2) & & 8 & \mathrm{halt} \end{array} $$
Claim: each time the run reaches line 1, for some $j \ge 1$ the register $R_1$ holds the code of $(a_j, \dots, a_k)$, $R_2 = i - j + 1$ and $R_0 = 0$. If $R_1 = 0$, the sequence has run out before entry $i$, and line 1 halts with $0$. Otherwise line 1 leaves $\pi(a_j, \operatorname{code}(a_{j + 1}, \dots))$ in $R_1$. If $R_2 = 0$, which happens only when $i = 0$, line 2 halts with $0$. If $R_2 = 1$, so $j = i$, line 3 jumps to 7, which puts $a_j = a_i$ in $R_0$. If $R_2 \ge 2$, lines 2 to 4 lower $R_2$ by one, and line 5 replaces $R_1$ by the code of $(a_{j + 1}, \dots, a_k)$, so the claim holds for $j + 1$. Each round lowers $R_1$, since $\pi_2(z - 1) < z$, so the run halts.
:::

::: solution exr:rgm-closure-proof
For the complement, the macro program
$$ 1\ R_{k + 1} \leftarrow P_A(R_1, \dots, R_k), \quad 2\ \mathrm{dec}(k + 1, 4), \quad 3\ \mathrm{halt}, \quad 4\ \mathrm{inc}(0), \quad 5\ \mathrm{halt} $$
halts with $0$ when $\chi_A(x) = 1$ and with $1$ when $\chi_A(x) = 0$. For the intersection, call $P_A$ and jump to a final $\mathrm{halt}$ with $R_0 = 0$ when the value is $0$; then do the same with $P_B$; then $\mathrm{inc}(0)$ and halt. For the union, halt with $1$ as soon as one of the two calls gives $1$, and with $0$ when neither does.

For the bounded search, with $x$ in $R_1$, put $y = 0$ in $R_2$ and repeat the following. Call $P_A$ on $R_1, R_2$. If the value is $1$, halt with $1$; if $R_2 = R_1$, halt with $0$; otherwise add $1$ to $R_2$. The test $R_2 = R_1$ is done as in @exr:rgm-squares. The loop runs at most $x + 1$ times, and each call halts.
:::

::: solution exr:rgm-nth-prime
The macro program NthPrime of the package is
$$ 1\ \mathrm{dec}(1, 6), \quad 2\ \mathrm{inc}(2), \quad 3\ R_3 \leftarrow \mathrm{IsPrime}(R_2), \quad 4\ \mathrm{dec}(3, 2), \quad 5\ \mathrm{goto}\ 1, \quad 6\ \mathrm{copy}(2, 0), \quad 7\ \mathrm{halt}. $$
$R_2$ runs through the candidates $1, 2, 3, \dots$, and $R_1$ counts down the primes still to be found. Lines 2 to 4 move to the next candidate until one is prime; then line 5 returns to line 1, which counts it. When $R_1$ is $0$, the last prime found is in $R_2$, and line 6 copies it into $R_0$. For $n = 0$, line 1 jumps to 6 at once and gives $0$. The search between two primes ends, since there are infinitely many primes (Euclid's theorem), so the run halts on every input. The expansion has $131$ instructions, and on $5$ it halts with $11$ after $6283$ steps.
:::

::: solution exr:rgm-search
Let $F$ compute $f$. The macro program
$$ 1\ R_3 \leftarrow F(R_1, R_2), \quad 2\ \mathrm{dec}(3, 5), \quad 3\ \mathrm{inc}(2), \quad 4\ \mathrm{goto}\ 1, \quad 5\ \mathrm{copy}(2, 0), \quad 6\ \mathrm{halt} $$
tries $y = 0, 1, 2, \dots$ in $R_2$. Each call halts, since $f$ is total. If $f(x, y) = 0$ for some $y$, the run halts at the least such $y$ with $y$ in $R_0$. If there is none, it runs for ever, and $g(x)$ is undefined. So the program computes $g$.

For $f(x, y) = 1$, $g$ is the empty function. For $f(x, y) = (x + 1) \mathbin{\dot -} (y + 1)^2$, which is computable, $f(x, y) = 0$ exactly when $(y + 1)^2 > x$, and the least such $y$ is $\lfloor \sqrt{x} \rfloor$.
:::

::: solution exr:rgm-lambek
1. Lambek's abacus has places that hold counters, without bound. Its two operations are to add a counter to a place, and to take a counter from a place, with a second exit when the place is empty. These are $\mathrm{inc}$ and $\mathrm{dec}$; the exit of the diagram plays the part of $\mathrm{halt}$.
2. The diagram of Mult is @fig:rgm-flowchart, with one node for each $\mathrm{inc}$ and $\mathrm{dec}$ and no nodes for "go to": in a diagram an arrow can go anywhere, so no register $z$ is needed.
3. Lambek builds the diagrams for composite functions by joining diagrams with fresh places, and copies the arguments first, as the call of @prop:rgm-macro does. Recursion and search are loops in the diagram, as in @exr:rgm-nth-prime and @exr:rgm-search.
:::

::: solution exr:rgm-shepherdson
1. The instructions closest to ours add $1$ to a register, subtract $1$ from a register, and jump when a register is empty. Ours are macros over theirs and theirs over ours. A jump on an empty register with no change is $\mathrm{dec}(r, k)$ followed by $\mathrm{inc}(r)$ on the branch that subtracted. And $\mathrm{dec}(r, k)$ is a test followed by a subtraction.
2. Their larger sets have instructions for clearing and copying, and they show each of these to be a block of the small set, as @alg:rgm-expand does for clear and copy. Their subroutines are the calls of @prop:rgm-macro.
3. They prove that their machines compute exactly the partial recursive functions: every partial recursive function by building programs for composition, recursion and search, and only those by coding the runs. Chapter 4 proves both directions for register machines.
:::

::: solution exr:rgm-compute
1. The test `TestStatedRuns` checks each number of steps and each value that the text states. Among them are Add on $3, 2$ in $17$ steps, Mult on $3, 4$ in $94$, Monus on $5, 2$ in $17$, Div on $17, 5$ in $124$, Rem on $17, 5$ in $138$, and the others.
2. The test `TestPrograms` checks $x(7y + 3) + 1$ for $x, y \le 12$; with the bound $20$ in place of $12$ the check passes as well.
3. They are $P_2 = \mathrm{inc}(0)$, $P_5 = \mathrm{inc}(0), \mathrm{halt}$, $P_{14} = \mathrm{inc}(0), \mathrm{halt}, \mathrm{halt}$ and $P_{18} = \mathrm{inc}(1), \mathrm{inc}(0)$.
:::

::: solution exr:rgm-lean
The pairing of Mathlib is Szudzik's: $\mathtt{pair}(a, b) = b^2 + a$ when $a < b$, and $a^2 + a + b$ otherwise, so `Nat.pair 3 5 = 25 + 3 = 28`, and `decide` evaluates it. `Nat.unpair_pair` says that unpairing undoes pairing, which gives injectivity, and `Nat.pair_unpair` says that every number is a pair, which gives surjectivity. The file was checked against Mathlib.

```lean
import Mathlib

example : Nat.pair 3 5 = 28 := by decide

example : Nat.unpair (Nat.pair 3 5) = (3, 5) := Nat.unpair_pair 3 5

theorem pair_bijective : Function.Bijective (fun p : ℕ × ℕ => Nat.pair p.1 p.2) := by
  constructor
  · rintro ⟨a, b⟩ ⟨c, d⟩ h
    have := congrArg Nat.unpair h
    simpa [Nat.unpair_pair] using this
  · intro z
    exact ⟨Nat.unpair z, Nat.pair_unpair z⟩
```
:::
