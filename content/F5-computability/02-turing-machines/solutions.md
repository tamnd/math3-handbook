---
title: Solutions
---

## Check yourself

::: answer chk:turm-analysis
1. The person must remember the carry, $0$ or $1$, and where they are in the method: adding a column, or done. A few states suffice, whatever the length of the numbers. The digits themselves, and the digits of the sum, are written down: twenty digits are far more than a state of mind holds, and longer numbers would need more.
2. Symbols that a person can tell apart with certainty lie at some least distance from each other, and a square has room for only finitely many such shapes. A numeral of $20$ digits is a word of $20$ symbols. The person reads it one digit at a time, and tells two such numerals apart only by reading the digit where they differ.
3. The person reads the first symbol, remembers it in the state of mind, and moves square by square to the end of the word, where the last symbol is read and compared. A mark on the paper can record which symbols have been compared. This is the plan of the machine Pal of @sec:turm-examples.
:::

::: answer chk:turm-machine
1. The configurations are $q_0\,1$, $1\,q_0\,\sqcup$, $11\,q_1\,\sqcup$, $1\,q_2\,1$, $q_3\,1$, $q_3\,\sqcup 1$ and $h\,1$. The run takes $6$ steps, and $2 \cdot 1 + 2 \cdot 0 + 4 = 6$.
2. On the empty word the head reads $\sqcup$ for ever and moves right for ever, so the run never halts. On $1$ the machine has no row for $(q_0, 1)$, so it halts at once, with $1$ under the head. On $1^x$ it halts at once when $x \ge 1$, with the output $1^x$. So it computes the partial function that is $x$ for $x \ge 1$ and undefined at $0$.
3. It is $01\,q\,\sqcup$. The content from the first cell that is not blank, cell $0$, up to the cell left of the head is $01$. No cell right of the head holds a symbol, so $v$ is the blank under the head.
:::

::: answer chk:turm-examples
1. On $0111$, $w = 0\,1^3$ and the run takes $2 \cdot 4 + 2 = 10$ steps and leaves $1000$. On $111 = 1^3$ it takes $2 \cdot 3 + 3 = 9$ steps and leaves $1000$, one symbol longer.
2. The rows are $q_0\,0110$, $r_0\,110$, $1\,r_0\,10$, $11\,r_0\,0$, $110\,r_0\,\sqcup$ and $11\,t_0\,0$. In the first row the head is on cell $0$; in the second, cell $0$ is blank and the head is on cell $1$.
3. On the words whose first and last symbols differ, as $01000$: the first round finds the mismatch, which costs $2m + 2 = 12$ steps for $m = 5$. Every other word of length $5$ takes a round of $2 \cdot 5 + 1 = 11$ steps first and then at least $2$ more.
:::

::: answer chk:turm-variants
1. The cell $-3 = -2 - 1$ is held by cell $2$ of $M'$, on the lower track. A move left of $M$ takes it to $-4 = -3 - 1$, on the lower track of cell $3$, so the head of $M'$ moves right.
2. $\ell = 3$, since $2^2 = 4 < 5 \le 8 = 2^3$. A step of $M$ costs at most $3 \cdot 3 + 2 = 11$ steps of $M_2$.
3. $(28 + 1)(2 \cdot 8 + 2 \cdot 28 + 2 \cdot 2 + 5) + 2 \cdot 8 + 3 = 29 \cdot 81 + 19 = 2368$. The package counts $651$, less than a third of the bound: the heads of Pal2 stay inside the cells of the input, so most rounds do not move the end markers outwards.
:::

::: answer chk:turm-equivalence
1. The tape is $\$\#11\#1\#$, since $R_0$ is an empty block. After $\mathrm{dec}(1, k)$ it is $\$\#1\#1\#$, and the machine enters the state of the next instruction.
2. The head reads $a = 19 \bmod 3 = 1$ and writes $b = 0$. Then $L' = \lfloor 5 / 3 \rfloor = 1$ and $R' = 3 (19 - 1 + 0) + (5 \bmod 3) = 54 + 2 = 56$. On the tape, the cells left of the head held $2, 1$ and those from the head on held $1, 0, 2$; after the write they hold $0, 0, 2$. The head moves onto the cell that holds $2$, so the cells from the head on are $2, 0, 0, 2$, which is $2 + 2 \cdot 27 = 56$, and the one cell left of it holds $1 = L'$.
3. $N = 2^1 \cdot 3^0 \cdot 5^2 = 50$. After $\mathrm{inc}(1)$ it is $3 \cdot 50 = 150$.
:::

::: answer chk:turm-busy-beaver
1. $\bigl(4 \cdot 3\bigr)^{4} = 20\,736$. A step writes one symbol, so after $t$ steps at most $t$ cells hold $1$. A machine that leaves $\Sigma(n)$ ones has therefore taken at least $\Sigma(n)$ steps, and $S(n) \ge \Sigma(n)$.
2. The run is $A$ on the blank, then $B$, $A$, $B$, $A$, $B$, and the last step enters $H$: $6$ steps, with $1111$ on the tape. This is the champion with two states: $\Sigma(2) = 4$ and $S(2) = 6$.
3. Let $M$ leave $\Sigma(n)$ ones, and let its row $q, a \mapsto b, D, H$ be the one by which it halts. Send that row to a new state $X$ instead of $H$, and give $X$ the rows $X, 1 \mapsto 1, \mathrm{R}, X$ and $X, \sqcup \mapsto 1, \mathrm{R}, H$. Then $X$ walks right over the $1$s to the first blank, writes $1$ there and halts. There are finitely many $1$s, so it finds a blank, and the new machine leaves $\Sigma(n) + 1$ ones.
:::

## Exercises

::: solution exr:turm-succ-trace
On $111$ the configurations are $\mathit{right}\,111$, $1\,\mathit{right}\,11$, $11\,\mathit{right}\,1$, $111\,\mathit{right}\,\sqcup$, $11\,\mathit{carry}\,1$, $1\,\mathit{carry}\,10$, $\mathit{carry}\,100$, $\mathit{carry}\,\sqcup 000$, $\mathit{back}\,\sqcup 1000$ and $h\,1000$: $9 = 2 \cdot 3 + 3$ steps.

On $1000$ they are $\mathit{right}\,1000$, $1\,\mathit{right}\,000$, $10\,\mathit{right}\,00$, $100\,\mathit{right}\,0$, $1000\,\mathit{right}\,\sqcup$, $100\,\mathit{carry}\,0$, $10\,\mathit{back}\,01$, $1\,\mathit{back}\,001$, $\mathit{back}\,1001$, $\mathit{back}\,\sqcup 1001$ and $h\,1001$: $10 = 2 \cdot 4 + 2$ steps, and $s = 0$ in the proof of @prop:turm-binary-successor.
:::

::: solution exr:turm-erase
In $q_0$ each symbol is erased and the head moves on, one step per symbol. On the first blank, cell $n$, the machine moves right once more and halts in $h$. So it halts after $n + 1$ steps with every cell blank. The output is read from the head to the first blank, so it is the empty word: Erase computes the constant function $w \mapsto \varepsilon$.
:::

::: solution exr:turm-add-proof
Let the input be $1^x \sqcup 1^y$ on the cells $0, \dots, x + y$. In $q_0$ the machine passes the $x$ ones in $x$ steps. On the blank at cell $x$ it writes $1$ and enters $q_1$, $1$ step. Now the cells $0, \dots, x + y$ all hold $1$. In $q_1$ it passes the $y$ ones on the cells $x + 1, \dots, x + y$ in $y$ steps and turns on the blank at cell $x + y + 1$, $1$ step. In $q_2$ it erases the $1$ at cell $x + y$, $1$ step. In $q_3$ it walks left over the cells $x + y - 1, \dots, 0$, which hold $1$, in $x + y$ steps, and turns on the blank at cell $-1$, $1$ step, which puts it in $h$ on cell $0$. The tape holds $1^{x + y}$ on the cells $0, \dots, x + y - 1$ and blanks elsewhere. The total is $x + 1 + y + 1 + 1 + (x + y) + 1 = 2x + 2y + 4$.

When $x = y = 0$ the tape is blank. The run is $q_0\,\sqcup$, $1\,q_1\,\sqcup$, $q_2\,1$, $q_3\,\sqcup$, $h\,\sqcup$: the $1$ written at cell $0$ is erased again, and the machine halts on cell $0$ after $4$ steps with the empty output, the number $0$. The count above holds with $x + y - 1 = -1$, an empty walk.
:::

::: solution exr:turm-shift
Carry the last symbol read in the state. The rows are $q_0, a \mapsto \sqcup, \mathrm{R}, c_a$ for $a \in \{ 0, 1 \}$, $q_0, \sqcup \mapsto \sqcup, \mathrm{R}, h$; $c_a, e \mapsto a, \mathrm{R}, c_e$ for $a, e \in \{ 0, 1 \}$; $c_a, \sqcup \mapsto a, \mathrm{L}, b$; and $b, e \mapsto e, \mathrm{L}, b$, $b, \sqcup \mapsto \sqcup, \mathrm{R}, h$. In $c_a$ the machine writes the symbol it carries and picks up the one it read. On a word of length $n \ge 1$ it takes $n + 1$ steps to the right and $n$ steps back, $2n + 1$ in all; on the empty word it takes $1$ step. With $\$$ and $\#$ added to the alphabet, the same rows are the shift of @alg:turm-from-regm.
:::

::: solution exr:turm-copy-count
Let $w = a_0 \cdots a_{n - 1}$. Claim: before round $j$, for $0 \le j < n$, the cells $0, \dots, n - 1$ hold $w$ and cell $n$ is blank. The cells $n + 1, \dots, n + j$ hold the copy $a_0 \cdots a_{j - 1}$, and the machine is in $q_0$ on cell $j$. Round $j$ marks $a_j$ in $1$ step, passes the $n - j - 1$ cells to cell $n$, the gap in $1$ step, and the $j$ cells of the copy; it writes $a_j$ on cell $n + j + 1$ in $1$ step. That is $n + 2$ steps. Back, $b$ passes the $j$ older cells of the copy and turns into $a$ on the gap, $j + 1$ steps; $a$ passes the $n - j - 1$ cells of $w$ and restores the mark in $1$ step. That is $n + 1$ steps, and the machine is in $q_0$ on cell $j + 1$, as the claim needs for $j + 1$. A round costs $2n + 3$ steps.

After round $n - 1$ the machine is in $q_0$ on the gap. It turns into $e$, $1$ step, walks left over the $n$ cells of $w$, and turns on cell $-1$ into $h$ on cell $0$, $n + 1$ steps. The total is $n(2n + 3) + n + 2 = 2n^2 + 4n + 2 = 2(n + 1)^2$.
:::

::: solution exr:turm-unary-binary
1. Write $0$ left of the input with a blank between, as the counter. Then repeat: walk right to the last $1$ of the input and erase it; walk left to the counter and run Succ on it, ending on its first symbol. When the walk right finds no $1$ left, erase the gap and halt on the counter. After $j$ rounds the counter holds the numeral of $j$, so at the end it holds that of $x$. A round costs $O(x + \log x)$ steps, so the machine takes $O(x^2)$ steps.
2. Repeat: if the numeral is $0$, erase it and halt on the block of $1$s on its right; otherwise subtract $1$ from it and add a $1$ to a unary block on its right. Subtracting is Succ with the roles of $0$ and $1$ exchanged. A leading zero is erased when it appears. After $x$ rounds the numeral is $0$ and the block is $1^x$.
3. If $M$ computes $f$ in unary, then the machine that converts binary into unary, runs $M$ and converts back computes $f$ in binary, by running the three machines one after the other. The output condition of @def:turm-computable, that every other cell be blank, is what lets each machine start where the last one stopped. The other direction is the same with the conversions in the other order.
:::

::: solution exr:turm-anbn
In $q_0$, an $a$ is erased and the machine walks right in $r$ to the end, turns into $t$, and erases a $b$ there. Then $k$ walks back to the first symbol left and goes to $q_0$. A blank in $q_0$ means that every symbol was matched, so the machine writes $1$. A $b$ in $q_0$, or an $a$ or a blank in $t$, means a mismatch: the machine erases the rest and writes $0$. This is the table of AnBn in the package. Each round removes $a$ from the front and $b$ from the end, and $w = a\,u\,b$ is in the set exactly when $u$ is, which gives correctness by induction on the length. On $a^m b^m$ a round costs $1 + (2m - 1) + 1 + 1 + (2m - 2) + 1 = 4m + 1$ steps, and the end costs $2$. So the run on $a^n b^n$ takes $\sum_{m = 1}^{n} (4m + 1) + 2 = 2n^2 + 3n + 2$ steps, of the order of $n^2$.
:::

::: solution exr:turm-bounded-space
1. Let $m = n + 2c + 1$. Every cell outside $-c, \dots, n + c$ is blank at the start and is never visited, so it stays blank. A configuration of the run is then fixed by the state, the position of the head among $m$ cells, and the contents of the $m$ cells: at most $N = |Q| \cdot m \cdot |\Gamma|^m$ configurations. If the run takes $N$ steps, its first $N + 1$ configurations include two that are equal, and a run that comes back to a configuration never halts.
2. Run the machine for $N$ steps. If it has halted, the answer is yes; if it has left the cells, the hypothesis fails; otherwise it never halts. The bound needs $c$ in advance. A run that does not halt may visit more and more cells, and no $c$ is known for it. Chapter 6 shows that no algorithm decides halting in general.
:::

::: solution exr:turm-regm-input
1. The tape holds $1, 1, 0, 1$ on the cells $0, \dots, 3$, so $R = 1 + 2 + 0 + 8 = 11$ and $L = 0$.
2. In $q_0$ the head reads $11 \bmod 2 = 1$; the machine writes $1$ and moves right, so $L = 2 \cdot 0 + 1 = 1$ and $R = \lfloor (11 - 1 + 1)/2 \rfloor = 5$. Next it reads $5 \bmod 2 = 1$, writes $1$, moves right: $L = 3$, $R = \lfloor 5/2 \rfloor = 2$. Then it reads $2 \bmod 2 = 0$, the blank, writes $1$ and moves right into $q_1$: $L = 2 \cdot 3 + 1 = 7$ and $R = \lfloor 3/2 \rfloor = 1$. On the tape the configuration is $111\,q_1\,1$: three $1$s left of the head, the number $7$, and one $1$ from the head on, the number $1$.
:::

::: solution exr:turm-two-tapes-copy
In $c$, copy each symbol of tape $1$ onto tape $2$, moving both heads right; on the blank, move head $1$ right onto the cell after the gap and head $2$ left, and enter $d$. In $d$, move head $2$ left to the blank before its word and back onto the first symbol. In $e$, copy tape $2$ onto tape $1$, moving both heads right; on the blank, walk head $1$ back to cell $0$, over the copy, the gap and the word, $2n + 1$ cells. Each phase passes the word once or twice, and the machine halts after at most $5n + 5$ steps. The simulation with $k = 2$ then takes at most $(5n + 6)(12n + 19) + 2n + 3$ steps by @eq:turm-square-bound, about $60 n^2$, plus $O(n)$ for the output. Copy takes $2(n + 1)^2$, about $2 n^2$. Both are squares; the direct machine has the smaller constant, since it carries one symbol per round rather than sweeping all the columns at every step.
:::

::: solution exr:turm-beaver-bounds
1. Take the states $A_1, \dots, A_n$ with the rows $A_i, \sqcup \mapsto 1, \mathrm{R}, A_{i + 1}$ for $i < n$ and $A_n, \sqcup \mapsto 1, \mathrm{R}, H$, the rows on $1$ chosen at will. On the blank tape the head only meets blanks, so the run takes $n$ steps and leaves $n$ ones. So $\Sigma(n) \ge n$ and $S(n) \ge n$.
2. Let $M$ halt after $S(n)$ steps by the row $q, a \mapsto b, D, H$. Send that row to a new state $X$ with the rows $X, \sqcup \mapsto \sqcup, \mathrm{R}, H$ and $X, 1 \mapsto 1, \mathrm{R}, H$. The new machine has $n + 1$ states and halts one step later.
:::

::: solution exr:turm-two-symbols-proof
By @thm:turm-equivalence, $f$ is computed by a program $P$ with the registers $R_0, \dots, R_m$. The tape holds $1^{r_0 + 1} \sqcup 1^{r_1 + 1} \sqcup \cdots \sqcup 1^{r_m + 1}$, and the head waits on the first cell.

1. Every block holds at least one $1$, so a single blank separates two blocks and two blanks in a row mark the end. $\mathrm{inc}(r)$ passes $r$ blanks and writes $1$ on the first cell of the block. It shifts the rest of the tape one cell to the right up to the two blanks at the end, carrying one symbol in the state. Then it walks back to the two blanks left of the first block. $\mathrm{dec}(r, k)$ finds the block of $R_r$. If the cell after its first $1$ is blank, the register is $0$ and the machine goes to $I_k$. Otherwise it shifts the tape from the start up to the first $1$ of the block one cell to the right, which deletes that $1$, and goes on.
2. The number $k$ of arguments is fixed, so the state can count up to $k$. The separators of the input are the first $k - 1$ blanks from cell $0$ on, and the input ends at the first blank after them. For $i = 1, \dots, k$ in turn, the machine adds a $1$ at the start of block $i$ and shifts the rest of the input one cell to the right. During the shift it counts the separators it passes, so it knows when it has passed the last one and stops at the end of the last block. Then it adds the blocks $1$ of $R_{k + 1}, \dots, R_m$ at the end and writes the block $1$ of $R_0$ two cells left of the input, which leaves one blank between the blocks. When $P$ halts, the machine erases every block but that of $R_0$, erases one $1$ of it, and halts on the first $1$ that is left, or on a blank when $r_0 = 0$.

So the machine uses only $\sqcup$ and $1$, and it computes $f$ by the proof of @thm:turm-simulates-regm with these blocks in place of @eq:turm-registers.
:::

::: solution exr:turm-simulates-regm-steps
The tape holds $\$$, the $1$s of the registers and $m + 1$ separators. Each register starts with $x_i$ or $0$, and each step of $P$ adds at most one $1$, so after $t$ steps at most $x_1 + \cdots + x_k + t + m + 2$ cells are not blank, and they are contiguous. Call this number $s$. The set-up walks over the input twice, $O(s)$ steps. An instruction walks from $\$$ to its block and returns to $\$$. It may shift the part of the tape on one side of the block by one cell, which costs one pass and a walk back. That is $O(s)$ steps. The clean-up erases the tape in one or two passes, $O(s)$. So $M_P$ takes $O(s) + t \cdot O(s) + O(s) = O((t + 1)\,s)$ steps.
:::

::: solution exr:turm-minsky
1. Call the registers $A$ and $B$, with $B = 0$ between macros, and use $z$ for goto. To multiply $A$ by $p$: loop $\mathrm{dec}(A, k')$, then $p$ times $\mathrm{inc}(B)$, then goto the loop; at $k'$, move $B$ back into $A$ by $\mathrm{dec}(B, \cdot)$ and $\mathrm{inc}(A)$. To test $p$: the lines $a_0, \dots, a_{p - 1}$ each run $\mathrm{dec}(A, r_j)$, then go to $a_{j + 1}$, except that $a_{p - 1}$ adds $1$ to $B$ and goes to $a_0$. When $A$ runs out at $a_j$, $B = \lfloor N/p \rfloor$ and the remainder is $j$, held by the line. At $r_0$, move $B$ into $A$ and go on: $A = N/p$. At $r_j$ for $j > 0$, multiply $B$ by $p$ into $A$, add $j$ to $A$ by $j$ lines $\mathrm{inc}(A)$, and go to $k$: $A = N$ again.
2. Replace $\mathrm{inc}(i)$ by "multiply $A$ by $p_i$", and $\mathrm{dec}(i, k)$ by the test of $p_i$ with the target $k$. Send $\mathrm{halt}$ and the targets outside the program to the end routine of part 3. Since $p_i$ divides $N$ exactly when $r_i > 0$, the test goes on when $\mathrm{dec}$ goes on, and jumps when it jumps. Dividing by $p_i$ lowers $r_i$ by one and multiplying raises it. So by induction on the steps of $P$, $A$ holds the code $N$ of the registers of $P$ whenever the program reaches the block of a line of $P$.
3. The input $2^x$ is in $R_1$; take $A = R_1$ and $B = R_0$. At the start, repeat: test $2$; if it divides, multiply by $3$ and repeat; otherwise go on. This turns $2^x$ into $3^x$, the code of $r_1 = x$ with the other registers $0$. At the end, for $i = 1, \dots, m$, repeat the test of $p_i$ until it fails. This leaves $2^{r_0}$ in $A$; move it into $R_0$.
:::

::: solution exr:turm-turing1937
1. With the states $b, c, e, f$ and the start $b$, the rows are $b, \sqcup \mapsto 0, \mathrm{R}, c$; $c, \sqcup \mapsto \sqcup, \mathrm{R}, e$; $e, \sqcup \mapsto 1, \mathrm{R}, f$; $f, \sqcup \mapsto \sqcup, \mathrm{R}, b$. Turing's table allows a row with no move or several moves; here each row writes and moves once. The diagram is a diagonal: in row $t$ the head is on cell $t$, and the cells $0, 2, 4, \dots$ left of it hold $0, 1, 0, \dots$.
2. The F-squares hold the result, which is never erased, and the E-squares hold marks that the machine erases and rewrites while it works, as Copy does with $X$ and $Y$. The tracks of @alg:turm-multitape use the same idea, with the marks beside the symbols rather than between them.
3. A machine $M$ that computes the $n$th digit from $1^n$ gives a circle-free machine. For $n = 1, 2, 3, \dots$ in turn, it writes $1^n$ on a work area and runs $M$. It copies the digit onto the next F-square and erases the work area. Each digit is printed after finitely many steps, so infinitely many are printed. Conversely, from a circle-free machine and $1^n$, run it until it has printed $n$ digits, which happens since it is circle-free, and output the $n$th. Since Turing's machines never erase a digit once printed on an F-square, the $n$th digit printed is the $n$th digit of the number.
:::

::: solution exr:turm-minsky1961
1. Minsky proves that any Turing machine is simulated by a machine with two counters. His proof first codes the tape by numbers, as in @thm:turm-regm-simulates, and then codes several counters by one product of powers of primes, $2^a 3^b 5^c \cdots$, as in @prop:turm-two-counters.
2. A tag system has a finite alphabet, a number $v$, and a word for each letter. A step looks at the first letter of the word, deletes the first $v$ letters, and appends the word of that letter. The tag problem asks whether a tag system, from a given word, ever reaches the empty word. A reduction from the halting problem must turn each machine and input into a tag system and a word, by an algorithm, such that the machine halts exactly when the tag system stops. Minsky builds the tag system from the two-counter machine, which is why the two counters matter.
:::

::: solution exr:turm-compute
1. The test `TestStatedCounts` checks the counts $2n + 2$ and $2n + 3$ of Succ, $2(n + 1)^2$ of Copy and the bound $\frac{(n + 1)(n + 2)}{2} + 1$ of Pal on all words over $\{ 0, 1 \}$ of length at most $10$. It checks that Pal meets the bound on the palindromes, and the counts of Add for $x, y \le 10$.
2. The test `TestSearch3` finds $\Sigma \ge 1, 4, 6$ and $S \ge 1, 6, 21$ for $n = 1, 2, 3$, with $32$, $9784$ and $7\,571\,840$ machines that halt within $50$ steps out of $64$, $20\,736$ and $16\,777\,216$. It takes a few seconds for $n = 3$.
3. `FromRegm(Mult, 2)` has $78$ states. On $2, 3$ it halts after $1277$ steps, against $49$ for Mult, and on $3, 4$ after $3496$, against $94$. Each instruction costs a walk over the tape, which grows with the registers.
:::

::: solution exr:turm-lean
`Turing.Tape Γ` is a structure with the symbol `head` under the head and two lists `left` and `right` of type `Turing.ListBlank Γ` that go outwards from it, each a list followed by blanks for ever. The blank is the default element of `Γ`, the reason for the hypothesis `[Inhabited Γ]`. So a Mathlib tape is our tape up to a shift, as the words $u\,q\,v$ are: the head is always at the origin, and a move shifts the lists. `Turing.Tape.move_left_right` says that a move left and then right gives back the tape, and `Turing.Tape.move_right_left`, a simp lemma, says the converse.

```lean
import Mathlib

example {Γ : Type} [Inhabited Γ] (T : Turing.Tape Γ) :
    (T.move Turing.Dir.left).move Turing.Dir.right = T :=
  Turing.Tape.move_left_right T

example {Γ : Type} [Inhabited Γ] (T : Turing.Tape Γ) :
    (T.move Turing.Dir.right).move Turing.Dir.left = T := by
  simp
```
:::
