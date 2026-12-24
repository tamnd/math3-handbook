---
title: Time against space
---

In $T$ steps a machine with $k$ work tapes visits at most $k(T + 1)$ cells. So $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(T)$. Is there a way to do long computations with much less memory? The first answer is from 1977.

::: theorem thm:spcx-hpv (Hopcroft, Paul and Valiant, stated) {lean="none: Mathlib has no space classes"}
If $T(n) \geq n$ is space-constructible, then $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(T / \log T)$ [@hopcroftpaulvaliant1977].
:::

For almost fifty years nobody could save more than a logarithm. In 2025 R. Williams showed that a square root is possible, up to a logarithm.

::: theorem thm:spcx-williams (Williams) {lean="none: Mathlib has no space classes"}
Let $T(n) \geq n$, and let a machine compute $\operatorname{bin}(T(n))$ from each input of length $n$ in space $O(\sqrt{T(n) \log T(n)})$. Then
$$ \mathrm{DTIME}(T) \subseteq \mathrm{SPACE}\bigl( \sqrt{T \log T} \bigr) . $$
:::

The proof is from [@williams2025]. We cut the time into intervals and the tapes into blocks. What happens in one interval depends on a few earlier intervals only. So the computation is a tree, and @thm:spcx-cook-mertz evaluates it.

## Intervals and blocks

Let $M$ decide $A$ in at most $t = c \, T(n)$ steps, for a constant $c \geq 1$, with $k \geq 1$ work tapes. After it halts, we let its configuration stay the same. Let $b$ be a whole number, which we choose later. We cut the time into $B = \lceil t / b \rceil$ *intervals* of $b$ steps. We cut each work tape into *blocks* of $b$ cells: the block $q$ has the cells $qb, qb + 1, \dots, qb + b - 1$, and every head starts at the cell $0$. The input tape is not cut.

A head can go over the border of a block at any moment, in the middle of an interval too, as often as it likes. But in $b$ steps it moves by at most $b$ cells. So if the head of the tape $j$ is in the block $q_j(i)$ at the start of the interval $i$, then during the whole interval it is in one of the three blocks $q_j(i) - 1$, $q_j(i)$, $q_j(i) + 1$. At the end of the interval its block is $q_j(i + 1) = q_j(i) + g_j(i)$ with $g_j(i) \in \{-1, 0, 1\}$.

::: figure fig:spcx-blocks {fig=d14-spcx-blocks width=0.95}
The way of one head over a tape that is cut into blocks of $b = 4$ cells. Time goes downward, with seven intervals of $4$ steps. The shaded blocks are the three blocks around the block in which the head starts the interval. The head never leaves them during the interval.
:::

Let the *record* of the interval $i$ be the following data at the *end* of the interval $i$:

- the state of $M$ and the positions of all heads, also of the head on the input tape;
- for each work tape $j$ the contents of the three blocks $q_j(i) - 1$, $q_j(i)$, $q_j(i) + 1$.

A position is a number of absolute value at most $t + n + 1$, so the record is a word of length $O(b + \log t)$.

Which data do we need to compute the record of the interval $i$? First the state and the positions at its start. They are in the record of $i - 1$. Then the contents of the three blocks of each tape $j$ at its start. Take one of them, the block $r = q_j(i) + e$ with $e \in \{-1, 0, 1\}$. Let $i' < i$ be the last earlier interval with $|q_j(i') - r| \leq 1$. After $i'$ and before $i$, the head was never in the block $r$. So its content is in the record of $i'$. If there is no such $i'$, then no head has ever visited the block $r$, and all its cells are blank. Last, we need the letters of the input, and these the machine reads on its own input tape. With all this, it simulates $b$ steps of $M$ and writes the new record.

So the record of $i$ is a function of at most $3k + 1$ earlier records. The interval $1$ needs no other record.

::: example ex:spcx-blocks (Seven intervals)
In @fig:spcx-blocks the head starts the intervals $1, \dots, 7$ in the blocks $0, 0, 1, 2, 2, 1, 0$. The interval $7$ needs the state from $6$, the blocks $0$ and $1$ from $6$, and the block $-1$. The last earlier interval that had the block $-1$ among its three blocks is $2$. So the children of $7$ are $6$ and $2$. The children of $6$ are $5$ and $3$. The interval $4$ needs the block $3$, which nobody has visited, so this block is blank, and the only child of $4$ is $3$. @fig:spcx-tree shows the tree.
:::

::: figure fig:spcx-tree {fig=d14-spcx-tree width=0.85}
The tree of the seven intervals of @fig:spcx-blocks. At each edge stands what the parent takes from the child: the state with the positions, or the numbers of blocks. The same interval occurs at several vertices, and its record is computed again each time.
:::

## The proof

::: proof (of @thm:spcx-williams)
*The tree.* The root is the interval $B$. The children of a vertex with the interval $i \geq 2$ are the interval $i - 1$ and the intervals $i'$ from above, one for each tape $j$ and each $e$, if it exists. A vertex with the interval $1$ is a leaf. Along an edge the number of the interval gets smaller, so the height is at most $B - 1$. Each vertex has at most $d = 3k + 1$ children, and a value is a record.

*The moves are not known.* To find the children, the machine needs the numbers $q_j(i)$, and it does not know them before the computation. All of them follow from the table $G$ of the moves $g_j(i) \in \{-1, 0, 1\}$ for $1 \leq j \leq k$ and $1 \leq i < B$, because $q_j(1) = 0$. A table has $k(B - 1)$ entries, so $O(B)$ bits. The machine tries all $3^{k(B-1)}$ tables in a loop, one after the other in the same cells. It does not guess, so it is deterministic.

*A wrong table shows itself.* For a table $G$ we define the tree with the numbers $q_j(i)$ that $G$ gives. We add a special value $\bot$. The function $f_u$ of a vertex with the interval $i$ does this:

- if the value of a child is $\bot$, the value is $\bot$;
- otherwise it simulates $b$ steps, from the state and the positions in the record of $i - 1$ and from the contents of the blocks as above;
- if $i < B$ and if for some $j$ the head of the tape $j$ is not in the block $q_j(i) + g_j(i)$ at the end, the value is $\bot$;
- otherwise the value is the new record.

A leaf does the same from the start configuration. If $G$ is the table of the real moves, then by induction on $i$ all values are the true records. If not, let $i$ be the first interval with a wrong entry $g_j(i)$. Up to here the numbers $q_j$ are the true ones, so the records before $i$ are true, and the value for $i$ is $\bot$. The interval $i$ is a child of $i + 1$, this is a child of $i + 2$, and so on. So the root has the value $\bot$.

So exactly one table gives a value at the root that is not $\bot$. The state in this value is the state of $M$ after $Bb \geq t$ steps, and the machine gives the same answer as $M$.

*The space.* By @thm:spcx-cook-mertz we need a machine $F$ for the data of the tree. The table $G$ and the numbers $b$ and $B$ stand on a tape of their own. From the name of a vertex, $F$ goes down from the root with a counter for the present interval. At each vertex on the way it finds the child from $G$ with counters for sums and for intervals, in $O(\log t)$ cells. To compute $f_u$, it holds the $3k$ blocks and simulates $b$ steps, in space $O(b + \log t)$. So $\sigma = O(b + B + \log t)$. The values have length $O(b + \log t)$, the number $d$ is a constant, and $h \leq B$. If $b \geq \log t$, then the whole space is
$$ O(b + B \log b + \sigma) = O\Bigl( b + \Bigl( \frac tb + 1 \Bigr) \log b \Bigr) . $$ {#eq:spcx-balance}

*The choice of $b$.* Let $b$ be the least whole number with $b^2 \geq t \, \ell(t)$. Then $b \leq \sqrt{t \, \ell(t)} + 1$ and $t / b \leq \sqrt{t / \ell(t)}$, and $\log b = O(\log t)$. So both terms are $O(\sqrt{t \log t}) = O(\sqrt{T \log T})$, since $t = c \, T(n)$. The machine computes $\operatorname{bin}(T(n))$ in the allowed space, by the hypothesis, and then $t$, $b$ and $B$ with numbers of $O(\log t)$ digits. The position of the input head needs $\ell(n + 1) = O(\log t)$ cells, because $T(n) \geq n$.
:::

For $T = 10^{12}$ steps, $\sqrt{T \log T}$ is about $6.3 \cdot 10^6$. There are about $1.6 \cdot 10^5$ intervals. So up to a constant factor, a memory of a few million cells is enough for a computation that could fill $10^{12}$ cells. The time gets enormous, since the machine tries all tables.

One can do without the hypothesis on $T$. The machine tries $t = 1, 2, 4, 8, \dots$, and each time it looks if the state at the root is a state in which $M$ halts. The last $t$ is less than $2c \, T(n)$.

## What follows

::: corollary cor:spcx-williams-lower (Linear space needs almost quadratic time) {lean="none: Mathlib has no space classes"}
There is a set $A \in \mathrm{SPACE}(n)$ that is in $\mathrm{DTIME}(n^{2 - \varepsilon})$ for no $\varepsilon > 0$.
:::

::: proof
Let $f(n) = \lceil n / \ell(n) \rceil$, with $1$ in place of $0$. Then $f(n) = o(n)$. The function $n$ is space-constructible, so by @thm:spcx-hierarchy there is a set $A \in \mathrm{SPACE}(n)$ with $A \notin \mathrm{SPACE}(f)$.

Suppose that $A \in \mathrm{DTIME}(n^{2 - \varepsilon})$ for some $\varepsilon > 0$. A smaller $\varepsilon$ gives a larger class, so we may take $\varepsilon < 1$ rational. Then $T(n) = \lceil n^{2 - \varepsilon} \rceil \geq n$, and $\operatorname{bin}(T(n))$ can be computed in space $O(\log n)$. By @thm:spcx-williams the set $A$ is in $\mathrm{SPACE}(\sqrt{T \log T})$, and
$$ \sqrt{T \log T} = O\bigl( n^{1 - \varepsilon/2} \sqrt{\log n} \bigr) = O\Bigl( \frac n{\log n} \Bigr) . $$
So $A \in \mathrm{SPACE}(f)$, a contradiction.
:::

With @thm:spcx-hpv in place of @thm:spcx-williams one gets only times below $n \log n$. The set $A$ is the same for all $\varepsilon$. It comes from a diagonal proof. But then each set that is complete for $\mathrm{SPACE}(n)$ under reductions in linear time has the same property.

How far could this go? Suppose that somebody proves $\mathrm{DTIME}(n^c) \subseteq \mathrm{SPACE}(n^{\delta c})$ for all $c \geq 1$ and all $\delta > 0$. Then $\mathrm{P} \neq \mathrm{PSPACE}$. If the two classes were equal, a set that is complete for $\mathrm{SPACE}(n)$ under reductions in linear time would be in $\mathrm{DTIME}(n^c)$ for some $c$, and with it all of $\mathrm{SPACE}(n)$. For $\delta < \frac1c$ this is against @thm:spcx-hierarchy. The theorem of Williams is the case $\delta = \frac12$, up to a logarithm. On 24 December 2026 no better exponent than $\frac12$ was known for machines with several tapes.

This proof does not relativize as it stands. With an oracle, a single step can depend on a question that lies on many blocks of its tape.

::: check chk:spcx-williams
1. Suppose that the blocks have the length $2b$ and the intervals the length $b$. How many blocks of a tape can the head visit in an interval?
2. Why is the position of the input head in the record, but no part of the input?
3. Put $b = \sqrt T$ into @eq:spcx-balance. Which bound do you get?
:::
