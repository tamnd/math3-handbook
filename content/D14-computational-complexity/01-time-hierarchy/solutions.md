---
title: Solutions
---

## Check yourself

::: answer chk:tihi-opening
1. Pal takes $\frac{101 \cdot 102}2 + 1 = 5152$ steps, and Pal2 takes $304$.
2. From $n = 5$ on, with $19$ steps against $22$. The inequality $3n + 4 < \frac{(n+1)(n+2)}2 + 1$ says $(n - 4)(n + 1) > 0$. For $n = 4$ both take $16$ steps.
3. Another machine for the same set can be faster. A lower bound must speak about all machines.
:::

::: answer chk:tihi-machines
1. $\langle 011, 0 \rangle = 001111\,01\,0$. The word $001101\,01$ has the letter pairs $00, 11, 01$, so the first word is $01$, and the second word is $01$. The word $011$ has the number with the numeral $1011$, which is $11$.
2. The bound of the proof is $n + \frac nm + \frac{240 n^2}m + c$. For $m = 241$ it is less than $n^2$ for all large $n$.
3. At the end of the four reading steps the state knows the middle block and its two neighbors. Since the head of $M$ starts in the middle block, it cannot leave these three blocks in $m$ steps, and it cannot visit both neighbors.
:::

::: answer chk:tihi-clocks
1. We have $T(n) = n + \ell(n + 1)$. The machine counts the input in $O(n)$ steps, adds $1$, counts the digits of the numeral, and adds. Also $T(n) \geq n + 1$.
2. As many as from $0$ up to $1024$, so $2 \cdot 1024 - 1 = 2047$.
3. No. A set has many machines. We need that each set of $\mathrm{P}$ occurs, not that it occurs once.
:::

::: answer chk:tihi-universal
1. After round $5$ they are $1, 0, 1$. After round $6$ they are $0, 1, 1$, after round $7$ they are $1, 1, 1$, and after round $8$ they are $0, 0, 0$. In round $8$ there are three carries, and $e_3$ becomes $1$.
2. On each side $6(1 + 2 + 4 + 8 + 16) = 186$, together $372$.
3. Stage 1 fails, because the machine does not know when to stop. The machine $Z$ still simulates $M$ with zones, its heads move in the same way for all inputs of one length, and after $s$ rounds it has spent $O(s \log s)$ steps. If it stops when $M$ halts, the number of steps can depend on $x$.
:::

::: answer chk:tihi-hierarchy
1. For $(n^2, n^2 \log n)$ no, because $f \log f$ is of the same order as $g$. For $(n^2, n^2 \log^2 n)$ yes. For $(2^n, 2^{n+5})$ no, and the two classes are equal, since the bounds differ by a constant factor.
2. It must give some answer, and any answer will do. In the proof the clock does not run out for the word $w$ that gives the contradiction. If $D$ accepted when the clock runs out, the proof would work in the same way.
3. The proof of @prop:tihi-exp-complete decides $K_{\mathrm{EXP}}$ in time $O(2^{3m})$, so it is in $\mathrm{E}$. A set $A \in \mathrm{EXP}$ reduces to it, but the image of $x$ can be much longer than $x$, about $n^k$ letters. So the reduction gives time $2^{O(n^k)}$ for $A$ and not $2^{O(n)}$.
:::

::: answer chk:tihi-ntime
1. There are $2^n$ paths, one for each word $y$, and one of them accepts.
2. The machine $D$ must compute $L = i \cdot f(h)$ to know whether $|w| < L$, and it has only $o(g(n))$ steps for this. In the deterministic theorem $D$ never computes $f$.
3. The root $110\,10$ has $h = 5$, and $L = 2 \cdot 25 = 50$. The leaves have the length $55$.
:::

::: answer chk:tihi-gap
1. $a_0 = 3$ and $r(3) = 9$, then $a_1 = 10$ and $r(10) = 100$, then $a_2 = 101$ and $r(101) = 10\,201$. So $I_0 = \{4, \dots, 9\}$, $I_1 = \{11, \dots, 100\}$ and $I_2 = \{102, \dots, 10\,201\}$.
2. $I_0 = \{5, \dots, 16\}$ contains none of the three times, because $4$ is not in it. So $t(3) = 4$.
3. The number $t(n)$ takes care of the machines $M_1, \dots, M_n$ only. A machine $M_i$ is not looked at for the lengths $n < i$.
:::

::: answer chk:tihi-padding
1. $\sqrt{10^6} = 1000$ ones.
2. If $\mathrm{NP}$ were $\mathrm{EXP}$ too, then $\mathrm{P} = \mathrm{EXP}$, against @cor:tihi-p-exp.
3. We would have to turn a word $x$ of a set in $\mathrm{NP}$ into a much shorter word, such that a machine with exponential time on the short word is polynomial in $|x|$. There are far fewer short words than long ones, so different $x$ would get the same short word.
:::

::: answer chk:tihi-link-one-tape
1. It is not $o(n \log n)$. So there is a constant $a > 0$ with $T(n) \geq a \, n \log n$ for infinitely many $n$.
2. The numbers of zeros that remain are $5, 2, 1, 0$, so there are three sweeps. The numbers of ones are the same.
:::

## Exercises

::: solution exr:tihi-copy
The machine reads $x$ and writes each letter on the output tape. After $n$ steps the input head is on the cell $n + 1$. There it sees a blank and goes back to the left until it sees the blank in the cell $0$. These are $n + 1$ steps. With one step it returns to the cell $1$. Then it writes $x$ again in $n$ steps, and at the second blank it halts with one more step. The sum is $n + (n + 1) + 1 + n + 1 = 3n + 3$. Each step writes at most one symbol on the output tape, so every machine needs at least $2n$ steps.
:::

::: solution exr:tihi-cube
Count the letters of the input with a binary counter. This takes $O(n)$ steps, because fewer than $2n$ digits change. Multiply $\operatorname{bin}(n)$ by itself and then the result by $\operatorname{bin}(n)$ with the school method. The numbers have at most $3\,\ell(n)$ digits, so this takes $O(\ell(n)^2)$ steps, which is $O(n + 1)$. If $n \leq 1$, write $\operatorname{bin}(n + 1)$. The sum is $O(n^3 + 1)$. For $n = 1000$ the numerals of $1000$, $10^6$ and $10^9$ have $10$, $20$ and $30$ digits.
:::

::: solution exr:tihi-square-cube
Take $f(n) = \max(n^2, n + 1)$ and $g(n) = \max(n^3, n + 1)$. Then $f(n) \geq n + 1$. The function $g$ is time-constructible by @exr:tihi-cube. For $n \geq 2$ we have $f(n) \log f(n) = 2n^2 \log n$, and $\frac{2 n^2 \log n}{n^3} = \frac{2 \log n}n \to 0$. So @thm:tihi-time-hierarchy gives $\mathrm{DTIME}(n^2) \subsetneq \mathrm{DTIME}(n^3)$.
:::

::: solution exr:tihi-p-closed
Let $M$ decide $A$ in time $c \, T$ and $M'$ decide $B$ in time $c' \, T$. Exchange the states $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ of $M$. The new machine decides the complement of $A$ in the same time. This works because $M$ halts on every input.

For the union, take a machine with the work tapes of both. It runs $M$, brings the input head back to the cell $1$ in at most $n + 2$ steps, and runs $M'$. It accepts if one of the two has accepted. The time is at most $c \, T(n) + c' \, T(n) + n + 2 = O(T(n))$. For $\mathrm{P}$ take $T(n) = n^k$ with the larger of the two exponents.
:::

::: solution exr:tihi-composition
Let $C_S$ and $C_T$ compute $\operatorname{bin}(S(n))$ and $\operatorname{bin}(T(n))$ in $O(S(n))$ and $O(T(n))$ steps. On $x$ of length $n$ run $C_S$. Then write the word $1^{S(n)}$ on a work tape: write a $1$ and subtract $1$ from the numeral until it is $0$. As in the proof of @lem:tihi-clock this takes $O(S(n))$ steps. Now run $C_T$ with this work tape in place of the input tape. It takes $O(T(S(n)))$ steps and writes $\operatorname{bin}(T(S(n)))$. Since $T(m) \geq m + 1$, the first part is also $O(T(S(n)))$, and $T(S(n)) \geq S(n) + 1 \geq n + 1$.
:::

::: solution exr:tihi-to-and-fro
1. In each odd round $e_0$ becomes $1$, and in each even round it becomes $0$ in the move. So when the carry step for $0$ comes, $e_0 = 0$, and nothing is carried. The last zone that changes is the zone $0$ in each round. This gives $2 \cdot 2^0 = 2$ symbols for each round.
2. Let $p$ be the position of the head of $M$, if the start is $0$. If the head goes right, one more symbol is on the left. A carry keeps the number of symbols on the left. So $p$ is the number of symbols on the left minus the number at the start, and $p = \sum_i e_i 2^i$. This holds also between two carries.

Suppose that a zone after the zone $q$ changes, and take the first time. The change comes from a carry step, so it is a change of the zone $q + 1$ in the carry step for $q$. At this moment all $e_i$ with $i > q$ are $0$, and $|e_q| \geq 2$. The carry steps for all $i < q$ are done, so $|e_i| \leq 1$ for these $i$. Therefore
$$ |p| \geq 2 \cdot 2^q - (2^{q-1} + \dots + 2 + 1) > 2^q , $$
against the hypothesis. So only the zones $0, \dots, q$ change. The zone $v$ is the last zone in at most $T / 2^v$ rounds, and each of these counts $2 \cdot 2^v$ symbols. So each $v \leq q$ gives at most $2T$, and the sum is at most $2(q + 1)T$. For $q = 0$ this is the bound of Part 1.
:::

::: solution exr:tihi-p-not-fixed
Let $f(n) = \max(n^k, n + 1)$ and $g(n) = \max(n^{k+1}, n + 1)$ with $k \geq 2$. Then $g$ is time-constructible, and $f(n) \log f(n) = O(n^k \log n) = o(n^{k+1})$. So there is a set in $\mathrm{DTIME}(n^{k+1}) \subseteq \mathrm{P}$ that is not in $\mathrm{DTIME}(n^k)$. For $k = 1$ use $\mathrm{DTIME}(n) \subseteq \mathrm{DTIME}(n^2)$.

This separates classes of deterministic machines from each other. About $\mathrm{NP}$ it says only that $\mathrm{NP} \not\subseteq \mathrm{DTIME}(n^k)$ for each $k$, since $\mathrm{P} \subseteq \mathrm{NP}$. All these sets could still be in $\mathrm{P}$.
:::

::: solution exr:tihi-e-exp
For each $c$ we have $2^{cn} = O(2^{n^2})$, so $\mathrm{E} \subseteq \mathrm{DTIME}(2^{n^2})$. Let $f(n) = \max(2^{n^2}, n + 1)$ and $g(n) = \max(2^{n^3}, n + 1)$. To write $\operatorname{bin}(2^{n^3})$, compute $\operatorname{bin}(n^3)$ and write a $1$ and then a $0$ for each step of a counter that goes down to $0$. This takes $O(n^3 + 1)$ steps, so $g$ is time-constructible. For $n \geq 2$ we have $f(n) \log f(n) = n^2 2^{n^2} = o(2^{n^3})$. By @thm:tihi-time-hierarchy there is a set in $\mathrm{DTIME}(2^{n^3}) \subseteq \mathrm{EXP}$ that is not in $\mathrm{DTIME}(2^{n^2})$. So it is not in $\mathrm{E}$.
:::

::: solution exr:tihi-e-not-closed
Let $A \in \mathrm{EXP}$ with $A \notin \mathrm{E}$ (@exr:tihi-e-exp), and let a machine decide $A$ in time $c \, 2^{n^k}$ with $k \geq 1$. Let
$$ B = \{ x \, 0 \, 1^{|x|^k} : x \in A \} . $$
On an input of length $m$, find the last $0$, check the number of the ones, and run the machine for $A$ on $x$. Since $|x|^k \leq m$, this takes $O(2^m)$ steps, so $B \in \mathrm{E}$. The map $x \mapsto x \, 0 \, 1^{|x|^k}$ can be computed in polynomial time, and $x \in A$ exactly if the image is in $B$. So $A \le_p B$ and $B \in \mathrm{E}$, but $A \notin \mathrm{E}$.
:::

::: solution exr:tihi-np-e
$\mathrm{NP}$ is closed under $\le_p$ by @prop:npc-p-closed, and $\mathrm{E}$ is not, by @exr:tihi-e-not-closed. So the classes are different. The proof does not name a set in one class that is outside the other. It says only this: if $\mathrm{E} \subseteq \mathrm{NP}$, then the set $A$ of the last solution is in $\mathrm{NP}$ and not in $\mathrm{E}$. If $\mathrm{E} \not\subseteq \mathrm{NP}$, some set is in $\mathrm{E}$ and not in $\mathrm{NP}$. We do not know which case holds.
:::

::: solution exr:tihi-exp-hard
If $K \in \mathrm{P}$, then each $A \in \mathrm{EXP}$ is in $\mathrm{P}$ by @prop:npc-p-closed, because $A \le_p K$. This is against @cor:tihi-p-exp.

For the second part, take a set $A \in \mathrm{DTIME}(4^n)$ that is not in $\mathrm{DTIME}(2^n)$, as in the proof of @cor:tihi-p-exp. Let $\rho$ be a reduction from $A$ to $K$ that takes at most $n^k$ steps for $n \geq n_0$, with $k \geq 1$. So $|\rho(x)| \leq n^k$. Let $a = \frac 1{2k}$ and suppose that $K \in \mathrm{DTIME}(2^{n^a})$. To decide $A$, compute $\rho(x)$ and decide if it is in $K$. For large $n$ this takes at most
$$ n^k + c \cdot 2^{(n^k)^a} + O(n^k) = O\bigl( n^k + 2^{\sqrt n} \bigr) = O(2^n) $$
steps. So $A \in \mathrm{DTIME}(2^n)$, a contradiction.
:::

::: solution exr:tihi-np-fixed
Suppose that also $\mathrm{P} = \mathrm{NP}$. Then $\mathrm{P} \subseteq \mathrm{DTIME}(n^{10})$, and so $\mathrm{P} = \mathrm{DTIME}(n^{10})$. This is false by @exr:tihi-p-not-fixed with $k = 10$.
:::

::: solution exr:tihi-one-tape-speedup
Fix an integer $m \geq \max(2, \frac 6\varepsilon)$. As in @thm:tihi-speedup, one cell shall hold a block of $m$ cells. But there is no second tape, so the machine must collect the blocks in place. For $b = 1, 2, 3, \dots$ it goes to the first letter that is still there, reads $m$ letters into its state, erases them, and looks if another letter follows. Then it goes back to the cell $b$ and writes the block there as one symbol. For the block $b$ the head walks at most $2(bm + 1)$ steps. There are $\lceil \frac nm \rceil$ blocks, so the sum is at most
$$ \sum_{b=1}^{\lceil n/m \rceil} 2(bm + 1) \leq \frac{n^2}m + O(n) . $$
Then the head goes back to the first block, in $O(n)$ steps. Now the machine works in stages of six steps for $m$ steps of $M$, as in the proof of the theorem, with one tape instead of $k + 1$. This takes at most $\frac{6 T(n)}m + 6$ steps. At the end it writes the answer under its head. The total is at most $\varepsilon \, T(n) + \varepsilon \, n^2 + O(n)$.

The term $n^2$ is the price for moving the letters together. A letter in the middle of the word must be carried over a distance of about $\frac n2$, and only $m$ letters go in one trip. In @thm:tihi-speedup the head of the input tape reads while another head writes, so no letter is carried. If $T(n) \geq n^2$, the term $\varepsilon \, n^2$ is at most $\varepsilon \, T(n)$, and it does no harm.
:::

::: solution exr:tihi-not-constructible
The gap theorem says that $t$ is computable, and $t(n) \geq n + 1$. Suppose that $t$ is time-constructible. Then a machine computes $\operatorname{bin}(t(n))$ in $O(t(n))$ steps. With a counter that goes down to $0$ it writes a $1$ and $t(n)$ zeros, in $O(t(n))$ more steps. This is the numeral of $2^{t(n)}$. So $2^t$ is time-constructible. Moreover $t(n) \to \infty$, so $t(n) \log t(n) = o(2^{t(n)})$. By @thm:tihi-time-hierarchy we get $\mathrm{DTIME}(t) \neq \mathrm{DTIME}(2^t)$. This is against @eq:tihi-gap-classes. So $t$ is not time-constructible, and the proof shows the same for $2^t$.
:::

::: solution exr:tihi-cook-padding
1. Let $n = |x|$. Try all $2^{n^3}$ choice words of length $n^3$ one after another, and simulate $N_x$ on $x$ along each of them for at most $n^3$ steps. As in the proof of @prop:tihi-exp-complete, each simulation takes time polynomial in $n$. So the sum is $2^{O(n^3)}$.

2. The set $B$ of the words that $R$ accepts is in $\mathrm{NTIME}(n^3)$, because of the clock. Words that are not of the form $z(\alpha, x, N)$ are rejected. In the second case $R$ writes the word $z(\alpha, x, 2N)$, which takes $O(N)$ steps, and runs the machine $V$ of @lem:tihi-two-tape-ntime. The length doubles at most $|x|^4$ times before it is at least $2^{|x|^4}$.

3. Let $N_\beta$ decide $B$ in time $c \max(n^2, n + 1)$. We claim that for all long $x$ and all $N$ for which the word exists, $z(\beta, x, N) \in B$ exactly if $x \in D_0$. In the first case, $N \geq 2^{|x|^4}$, the deterministic decision takes $2^{O(|x|^3)} \leq N$ steps for long $x$. So the clock is long enough and the claim holds. In the second case $R$ simulates $N_\beta$ on a word of length $2N$. An accepting path of $N_\beta$ has at most $4cN^2$ steps, so $V$ has one of $O(N^2)$ steps, with a constant that depends on $\beta$ only. For long $x$ this is less than $N^3$, and the clock is long enough again. So $z(\beta, x, N) \in B$ exactly if $N_\beta$ accepts $z(\beta, x, 2N)$, that is, exactly if $z(\beta, x, 2N) \in B$. After at most $|x|^4$ such steps we are in the first case. This proves the claim.

Take the shortest word $z(\beta, x, N)$, with $j = 0$. Then $N = O(|x|)$. To decide if $x \in D_0$, write this word and run $N_\beta$ on it. This takes $O(|x|^2)$ steps, and the finitely many short $x$ go into a table. So a machine decides $D_0$ in time $c' \max(n^2, n + 1)$. Let $x$ be a code of this machine with $c' |x|^2 \leq |x|^3$ and $|x| \geq 2$. By the definition of $D_0$, we have $x \in D_0$ exactly if $N_x$ does not accept $x$ within $|x|^3$ steps. But all paths of $N_x$ on $x$ halt within this time, so $x \in D_0$ exactly if $N_x$ does not accept $x$. And $N_x$ decides $D_0$. This is a contradiction.
:::

::: solution exr:tihi-crossing
The input is in the cells $1, \dots, n$. The border $b$ is the one between the cells $b$ and $b + 1$, for each integer $b$. In each step the head crosses one border, so the time is the sum of the lengths of all crossing sequences.

1. The head starts on the first letter of $w_1$, which is on the left of both ends of $w_2$. So at both ends the first crossing goes right, the second goes left, and so on. Let $S$ be the common crossing sequence. If its length is odd, the last crossing goes right at both ends, and $M$ halts on the right of $w_2$. If it is even, $M$ halts on the left of $w_2$. So $M$ does not halt inside $w_2$.

Compare with the run on $w_1 w_3$, with one border in place of two. On the left of it, $M$ does the same as on $w$ on the left of $w_2$ until the first crossing, in the first state of $S$. Then it does on the right the same as on $w$ on the right of $w_2$, because it enters in the same state and finds the same tape. It comes back in the second state of $S$, and so on. By induction on the crossings, both sides see what they saw before. So $M$ halts with the same answer, and all other borders keep their crossing sequences.

2. Let $w$ be a shortest word with a crossing sequence of length at least $K$, at a border $b_0$. Let $n = |w|$. Suppose that the borders $b_1 < b_2 < b_3$ among $1, \dots, n$ have the same crossing sequence. The border $b_0$ is not strictly between $b_1$ and $b_2$, or it is not strictly between $b_2$ and $b_3$. In this part we can cut the word by Part 1, and the shorter word still has the crossing sequence of $b_0$. This is against the choice of $w$. So each crossing sequence occurs at most twice at the borders $1, \dots, n$.

We may take $q \geq 2$. There are at most $q^s$ sequences that are shorter than $s$. Let $s = \lfloor \log_q \frac n4 \rfloor$, for $n \geq 4q$. Then at most $2 q^s \leq \frac n2$ of the $n$ borders have a sequence shorter than $s$. At least $\frac n2$ borders have a length of at least $s$, and so $T(n) \geq \frac n2 \lfloor \log_q \frac n4 \rfloor$. If $K$ grows, then $n$ grows without a bound, because $K \leq T(n)$. So this inequality holds for infinitely many $n$, against $T(n) = o(n \log n)$.

3. By Part 2 there is a $K$ such that all crossing sequences on all words have a length of at most $K$. For a word $u \neq \varepsilon$ look only at the cells up to the right end of $u$. From the start, $M$ either halts there with an answer, or runs there forever, or leaves to the right in some state $s_1$. If it comes back in a state $s_2$, the same three cases are possible, and so on. The *table* of $u$ says for each list $(s_2, s_4, \dots)$ of at most $K$ states of return what happens after the last one. There are finitely many tables.

Let $u$ and $u'$ have the same table, and let $v$ be a word. The runs on $uv$ and $u'v$ have the same crossing sequence at the right end of $u$ and $u'$: the right side is the same, and the left side answers from the same table. The table is long enough, since the crossing sequence on $uv$ has at most $K$ entries. So the two runs end on the same side with the same answer. So $uv \in A$ exactly if $u'v \in A$.

Let $S(u) = \{ v : uv \in A \}$. We have shown that $S(u)$ depends only on the table of $u$ if $u \neq \varepsilon$. So there are finitely many sets $S(u)$. They are the states of a finite automaton. The start state is $S(\varepsilon) = A$. The letter $a$ leads from $S(u)$ to $S(ua) = \{ v : av \in S(u) \}$, which depends only on $S(u)$. A state is accepting if it contains $\varepsilon$. After the word $u$ the automaton is in the state $S(u)$, and it accepts exactly if $\varepsilon \in S(u)$, that is, if $u \in A$. So $A$ is regular.
:::

::: solution exr:tihi-random-walk
The test `TestRandomWalk` makes three runs for each number of rounds. The moved symbols per round, cut to three decimals, are these.

| Rounds | Run 1 | Run 2 | Run 3 | One direction |
|---|---|---|---|---|
| $2^{10}$ | $2.914$ | $2.888$ | $2.916$ | $12$ |
| $2^{13}$ | $3.034$ | $3.088$ | $3.051$ | $15$ |
| $2^{16}$ | $3.054$ | $3.074$ | $3.049$ | $18$ |
| $2^{19}$ | $3.059$ | $3.069$ | $3.075$ | $21$ |

For a carry into the zone $v$, the head must move by about $2^v$ cells in one direction. A random walk needs about $(2^v)^2 = 4^v$ rounds for this. So the zone $v$ is the last zone in about $T / 4^v$ of $T$ rounds, up to a constant factor. Each of these rounds moves $2 \cdot 2^v$ symbols, and the sum over $v$ is at most a constant times $\sum_v \frac{T}{4^v} \cdot 2 \cdot 2^v \leq 4T$. So the average stays bounded. This is a heuristic count, not a proof, and the runs agree with it. The oblivious machine of @lem:tihi-zones gains nothing from it, because its heads visit the zones at the times of the timetable, whether symbols move or not.
:::

::: solution exr:tihi-lean
Take $d(n) = \neg \, e(n, n)$. It is computable, because $e$ is computable in both variables and the negation of a Boolean value is primitive recursive. If $d = e(i)$, then the value at $i$ gives $\neg \, e(i, i) = e(i, i)$, which is impossible.

```lean
import Mathlib.Computability.Partrec

theorem diagonal (e : ℕ → ℕ → Bool) (he : Computable₂ e) :
    ∃ d : ℕ → Bool, Computable d ∧ ∀ i, d ≠ e i := by
  refine ⟨fun n => !e n n, ?_, fun i h => ?_⟩
  · exact Primrec.not.to_comp.comp (he.comp Computable.id Computable.id)
  · have h' := congrFun h i
    simp at h'
```
:::
