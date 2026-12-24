---
title: Universal simulation on two tapes
---

A universal machine has a fixed number of tapes, but it must run machines with any number of tapes. We also want its heads to move in a way that is known in advance.

::: definition def:tihi-oblivious (Oblivious machine) {lean="none: Mathlib has no such machines"}
An [[oblivious-turing-machine|**oblivious Turing machine**]] is a machine whose number of steps depends only on the length $n$ of the input, and whose heads have positions after $s$ steps that depend only on $n$ and $s$.
:::

So we know in advance which step reads what an earlier step has written. Chapters 2 and 6 use this.

## The simple way

Let $T$ be time-constructible, and let $M$ decide $A$ in at most $b = c \, T(n)$ steps. An oblivious machine puts all tapes of $M$ on one work tape with several *tracks*: one cell holds one symbol for each tape of $M$, and marks for the heads that are there. For each step of $M$, one sweep over the cells $-b, \dots, b$ and back collects the symbols at the marks. A second one writes the new symbols and moves the marks. The sweeps go on until $b$ steps are done, also when $M$ halts earlier. All this costs $O(T(n)^2)$ steps. The machine computes $T(n)$ first, and for this it reads each letter of $x$ as $1$. @fig:tihi-oblivious shows the result.

::: figure fig:tihi-oblivious {fig=d14-tihi-oblivious width=0.95}
The head of a work tape against the time. Left, a machine that goes right for each $0$ and left for each $1$ of the input, on $00110101$ and $11100010$. Right, the simple oblivious simulation of its nine steps, with $b = 9$. Its path is the same for each input of length $8$.
:::

Most of the walk is wasted, because a step of $M$ changes only one cell of each tape.

## Zones

F. C. Hennie and R. E. Stearns found a better way in 1966 [@henniestearns1966]. The head stays near the cell $0$, and the contents of the tapes move. The tape has free space at many places, so most shifts are short.

Let $M$ have $k$ work tapes. With the input tape there are $K = k + 1$ tapes, which we put on $K$ tracks of the first work tape of the new machine $Z$. The cell $0$ holds the $K$ symbols under the heads of $M$. On each side of it there are *zones* $0, 1, 2, \dots$ The zone $i$ consists of six *blocks* of $2^i$ cells. On the right side it fills the cells from $6(2^i - 1) + 1$ to $6(2^{i+1} - 1)$, and the left side is the mirror image. On each track a block is *full*, and then each of its cells holds a symbol of $M$, or it is *empty*. At the start three blocks of each zone are full.

Let $l_i$ and $r_i$ be the numbers of full blocks of one track in the left and in the right zone $i$. The simulation keeps two properties.

1. The full blocks of a zone are the ones nearest to the cell $0$, and $l_i + r_i = 6$.
2. The full blocks and the cell $0$, read from left to right without the empty blocks, are a connected piece of the tape of $M$, with the head of $M$ at the cell $0$.

The number $e_i = l_i - 3 = 3 - r_i$ is the *excess* of the zone $i$. It is $0$ at the start.

The simulation goes in rounds $t = 1, 2, 3, \dots$, one for each step of $M$. Let $\nu(t)$ be the largest $\nu$ such that $2^\nu$ divides $t$.

::: algorithm alg:tihi-zones (Round $t$ of the simulation with zones)
1. *Step.* Read the $K$ symbols in the cell $0$, find in the table of $M$ what $M$ does, and write the new symbols there.
2. *Move.* On each track whose head goes right, put the symbol of the cell $0$ in front of the left zone $0$. Then take the first symbol of the right zone $0$ into the cell $0$. So $e_0$ grows by $1$. If the head goes left, do the mirror image, and $e_0$ falls by $1$.
3. *Carry.* For $i = 0, 1, \dots, \nu(t) - 1$ do this on each track. If $e_i \geq 2$, take the two outer full blocks of the left zone $i$ and make them the inner block of the left zone $i + 1$. Take the inner block of the right zone $i + 1$ and make it the two outer full blocks of the right zone $i$. So $e_i$ falls by $2$ and $e_{i+1}$ grows by $1$. If $e_i \leq -2$, do the mirror image. Otherwise change nothing.
:::

When $M$ has halted, the rounds go on without steps and moves. The two outer blocks of the zone $i$ hold as many symbols as one block of the zone $i + 1$, and they come next to each other on the tape of $M$. So Property 2 stays true. @fig:tihi-zones shows a round with two carries.

::: figure fig:tihi-zones {fig=d14-tihi-zones width=1.0}
One track in a run in which the head of $M$ goes right in each step. Full blocks are shaded. Above, after round $3$: the left zones $0$ and $1$ have four full blocks each. Below, after round $4$: the two marked blocks of the left zone $1$ have become one block of the zone $2$. On the right a block of the zone $2$ has become two blocks of the zone $1$.
:::

Why is there always room for the new blocks? The zone $i$ changes only in rounds that $2^i$ divides, and it can get rid of an excess in every second one of these.

::: lemma lem:tihi-excess (There is always room) {lean="none: Mathlib has no such simulation"}
On each track, after each round $t$ and for each $i$ we have $|e_i| \leq 2$. If $2^{i+1}$ divides $t$, then even $|e_i| \leq 1$. Each block that a carry needs is full, and each block that it fills is empty.
:::

::: proof
The number $e_0$ changes by at most $1$ in a move. For $i \geq 1$, the number $e_i$ changes by at most $1$ in the carry step for $i - 1$, which happens only if $2^i$ divides $t$. Apart from this, $e_i$ changes only in the carry step for $i$, which happens only if $2^{i+1}$ divides $t$, and there $|e_i|$ becomes smaller.

Fix $i$ and suppose that $|e_i| \leq 1$ after a round $s$ that $2^{i+1}$ divides. This holds for $s = 0$. In round $s + 2^i$ the excess changes by at most $1$, so then $|e_i| \leq 2$. In round $s + 2^{i+1}$ it changes by at most $1$ again, so $|e_i| \leq 3$ for a moment. But the carry step for $i$ follows at once, and it turns $\pm 2$ into $0$ and $\pm 3$ into $\pm 1$. In no other round up to $s + 2^{i+1}$ does $e_i$ change. By induction the two bounds hold for all rounds.

By symmetry, look at a carry step for $i$ with $e_i \geq 2$. We have $l_i \geq 5$ and $r_i \leq 1$. So the left zone $i$ has two outer full blocks, and the right zone $i$ has room for two more. Before the step, $|e_{i+1}| \leq 2$, since the zone $i + 1$ has not changed in this round. So the left zone $i + 1$ has room for one block, and the right one has a full block.

The move has room too. Before it $|e_0| \leq 2$, so each of the two zones $0$ has at least one full and one empty block.
:::

So the zone $i$ changes at most once in $2^i$ rounds, and this costs $O(2^i)$ steps, because the zones $0, \dots, i$ fill $O(2^i)$ cells. In each row of the timetable in @fig:tihi-zone-times the work per round is bounded, and $s$ rounds have about $\log s$ rows.

::: figure fig:tihi-zone-times {fig=d14-tihi-zone-times width=0.95}
The timetable for the rounds $1$ to $64$. A dot in the row $i$ means that the zone $i$ may change in this round. Its size shows the size of a block. The rows $0, 1, \dots, 6$ have $64, 32, 16, 8, 4, 2, 1$ dots.
:::

::: example ex:tihi-zones (One thousand moves in one direction, and to and fro)
We count the symbols on one track. If the zone $v$ is the last zone that changes in a round, then $2^v$ symbols go into it or out of it on the left, and as many on the right. We count $2 \cdot 2^v$ for this round.

*One direction.* The head of $M$ goes right in each of $1024$ rounds. Then each excess is carried on as soon as the timetable permits, and the last zone that changes in round $t$ is the zone $\nu(t)$. For $v \leq 9$ this is the zone $v$ in $2^{9-v}$ rounds: the zone $0$ in $512$ rounds, and the zone $5$ in $16$. In round $1024$ it is the zone $10$. Each of the ten numbers $v \leq 9$ gives $2^{9-v} \cdot 2 \cdot 2^v = 1024$ symbols, and the last round gives $2048$. The sum is $12\,288 = 1.2 \cdot 1024 \cdot \log 1024$.

*To and fro.* The head goes right and left in turn. Then $e_0$ is $1, 0, 1, 0, \dots$ and no carry happens. Each round moves $2$ symbols, together $2048$.
:::

The package `examples/D14/zones` carries out the simulation for one track, compares it with a plain tape after each round, and counts both numbers of the example. In the listing, `z.Left[i]` holds the symbols in the full blocks of the left zone $i$, and the symbol nearest to the cell $0$ is the first. `TrailingZeros` gives $\nu(t)$.

```go file=examples/D14/zones/zones.go region=tape
// Move does one round: the head moves by d, which is -1, 0 or 1, and then come the carries.
func (z *Tape) Move(d int) {
    z.Round++
    last := -1
    switch d {
    case 1:
        z.Left[0], last = append([]byte{z.Center}, z.Left[0]...), 0
        z.Center, z.Right[0] = z.Right[0][0], z.Right[0][1:]
    case -1:
        z.Right[0], last = append([]byte{z.Center}, z.Right[0]...), 0
        z.Center, z.Left[0] = z.Left[0][0], z.Left[0][1:]
    }
    for i := range bits.TrailingZeros(uint(z.Round)) {
        if i+1 == len(z.Left) {
            z.grow()
        }
        if z.carry(i) {
            last = i + 1
        }
    }
    if last >= 0 {
        z.Last[last]++
        z.Moved += 2 << last
    }
}
```

## The heads

The heads of $Z$ must find the zones and move in the same way for all inputs. The second work tape helps with both.

::: lemma lem:tihi-zones (Simulation with zones) {lean="none: Mathlib has no such simulation"}
There is a constant $c$ such that for each machine $M$ there is a machine $Z$ with two work tapes that does @alg:tihi-zones for $M$ in the rounds $1, 2, 3, \dots$ without an end. After round $s$ its state holds the state of $M$ after $s$ steps, or the answer of $M$ if $M$ has halted. For each $s \geq 1$ the first $s$ rounds take at most $c \, s (1 + \log s)$ steps, and the positions of the heads of $Z$ after a given number of steps depend only on this number and on $n$.
:::

::: proof
*What is on the tapes.* The first work tape has the $K$ tracks with the zones. The second has the same number of tracks, for copies. Both tapes have marks at the cell $0$ and at the first cell of each zone, of each block, and of the second half of each block. One more track of the first tape holds the binary digits of the number of rounds: the digit $i$ is in the first cell of the right zone $i$.

*The timetable.* To count the round, $Z$ looks at the digits $0, 1, 2, \dots$ in this order. As long as the digit $i$ is $1$, it writes $0$, does the carry step for $i$, and goes on to $i + 1$. When it finds $0$, it writes $1$, and the round ends. The digits before round $t$ are those of $t - 1$, which end with a zero and $\nu(t)$ ones. So the carry steps are exactly those for $i < \nu(t)$.

*To the left zone and back.* When $Z$ has read the digit $i$, both heads are on the first cell of the right zone $i$. To find the left zone $i$, the second head goes back to the cell $0$. Then the first head walks to the cell $0$ while the second walks to the left. Where the second head stops, it sets a mark, and this is the first cell of the left zone $i$. It returns to the cell $0$, and both heads walk together to the mark and erase it. The way back is the same with the sides exchanged. So at the end of the carry step both heads are again on the first cell of the right zone $i$, and they walk on to the zone $i + 1$. This takes $O(2^i)$ steps, and the movement depends on $i$ only.

*A carry step.* Cut the blocks of the zone $i + 1$ into halves. Then the zones $i$ and $i + 1$ have $6 + 12 = 18$ pieces of $2^i$ cells on each side. The machine runs once over these pieces, copies them to the same cells of the second tape, and stores in its state which pieces are full on which track. Then it goes through all pairs $(a, b)$ of pieces on the same side, in a fixed order. The second head runs through the piece $a$ while the first head runs through the piece $b$. On the tracks where the new content of $b$ is the old content of $a$, the machine copies. Where $b$ becomes empty, it writes the empty mark. The heads make the same runs, whatever the tracks need. There are $2 \cdot 18^2$ pairs, and all pieces are within $24 \cdot 2^i$ cells of the cell $0$. So a carry step for $i$ takes at most $c' \, 2^i$ steps, and its movement depends on $i$ only.

*New zones.* At the start only the zone $0$ exists. The zone $v \geq 1$ is needed for the first time in the carry step for $v - 1$ in round $2^v$, and then $Z$ builds it on both sides. A block of the new zone is as long as two blocks of the zone $v - 1$, so the second head runs over two old blocks while the first head marks a new one. Then $Z$ fills three blocks on each side. Up to now the heads of $M$ have made at most $2^v$ moves, and the older zones hold the $3(2^v - 1) \geq 2^v$ cells on each side of the start. So no head of $M$ has been in the cells that come next. They are blank, except for the next $3 \cdot 2^v$ cells on the right side of the input tape. The input head of $Z$ reads these now, and it stops on the blank after the input. The cells $0$ and $n + 1$ of the input tape get a mark, so $Z$ knows when a move of the input head of $M$ has no effect. A new zone $v$ costs at most $c' \, 2^v$ steps.

*The count.* The step, the move and the way back to the cell $0$ have the same bounds. So round $t$ takes at most $c'' \, 2^{\nu(t)}$ steps. Among $1, \dots, s$ there are at most $s / 2^i$ multiples of $2^i$, so
$$ \sum_{t=1}^s 2^{\nu(t)} \leq \sum_{0 \leq i \leq \log s} 2^i \cdot \frac{s}{2^i} \leq s \, (1 + \log s) . $$ {#eq:tihi-zone-sum}
The input head moves only when a zone is built, and it stops at the cell $n + 1$. So the positions depend on $n$ and on the number of steps only.
:::

The machine $Z$ never stops. To stop it at a time that does not depend on the input, we need a clock, and so a constructible bound.

::: theorem thm:tihi-hennie-stearns (Hennie and Stearns) {lean="none: Mathlib has no such simulation"}
Let $T$ be time-constructible and let $M$ be a machine with any number of work tapes that decides $A$ in time $c_0 \, T$, for a constant $c_0$. Then an oblivious machine with two work tapes decides $A$ in time $O(T(n) \log T(n))$.
:::

::: proof
*Stage 1: the stop time.* Let $C$ be a machine that computes $\operatorname{bin}(T(n))$ in $O(T(n))$ steps. Run the machine $Z$ of @lem:tihi-zones for $C$, with the output tape of $C$ as one more tape, and read each letter of the input as $1$. When $C$ halts, the $\ell = \ell(T(n))$ digits of $T(n)$ are in the zones of one track. The first head sweeps once over the zones. For each digit, the second head writes a $1$ on a track of its own and moves one cell away from the cell $0$. It adds $a$ more ones, where $a$ is a constant with $2^a \geq c_0$. So the second tape holds the word $1^{\ell + a}$ next to the cell $0$. The machine erases everything else and brings all heads back. By the lemma, Stage 1 takes $O(T(n) \log T(n))$ steps.

*Stage 2: the simulation.* Run $Z$ for $M$ on $x$. Each time a new zone is built, a mark moves by one cell along the word $1^{\ell + a}$, which takes $O(v)$ steps for the zone $v$. When the zone $\ell + a$ should be built, the machine stops with the answer of $M$. This happens in round $2^{\ell + a}$. So $2^{\ell + a} - 1 \geq 2^a (2^\ell - 1) \geq c_0 \, T(n)$ rounds are complete. By then $M$ has halted, and the state of $Z$ holds the answer. Since $2^\ell \leq 2 \, T(n)$, there are $O(T(n))$ rounds, and Stage 2 takes $O(T(n) \log T(n))$ steps.

The movement in Stage 1 and the number $\ell$ depend only on $n$. With @lem:tihi-zones, the whole machine is oblivious.
:::

Constructibility is used only in Stage 1. Chapter 2 needs more about the movement.

::: corollary cor:tihi-timetable (The timetable can be computed) {lean="none: Mathlib has no such simulation"}
For the machine $Z$ of @lem:tihi-zones, an algorithm computes the positions of all heads after $s$ steps from the binary numerals of $n$ and $s$, in time polynomial in $\log(n + 2) + \log(s + 1)$. The same holds for Stage 2 of @thm:tihi-hennie-stearns if $\ell$ is given.
:::

::: proof
A round $t$ consists of a constant number of runs for each $i \leq \nu(t)$. Each run goes from one end of a piece to another, and all ends are numbers $a \, 2^i + b$ with $a$ and $b$ from a finite list. In Stage 2, each round $t = 2^v$ has also a constant number of runs for the mark on the word $1^{\ell + a}$, and their lengths are explicit in $v$. So the length of round $t$ is an explicit number that depends on $\nu(t)$ and on the question whether $t$ is a power of $2$. Among the first $t$ rounds there are $\lfloor t / 2^i \rfloor - \lfloor t / 2^{i+1} \rfloor$ rounds with $\nu = i$. So the total length of the first $t$ rounds is an explicit sum with $O(\log t)$ terms. Find the round that contains the step $s$ by halving an interval, then the run in this round, and then the positions. The position of the input head is explicit in the same way.
:::

The proof of @lem:tihi-zones never uses that the next step of $M$ is unique. So $Z$ can also simulate a machine with two transition functions, with the same choice as $M$ in each round. Chapter 2 uses this.

## The universal machine

One machine can now run all machines.

::: corollary cor:tihi-universal (A universal machine with a clock) {lean="none: Mathlib has no universal machine with a time bound"}
There is a machine $U$ with four work tapes and a constant $c$ with the following property. For each description $u$ there is a constant $c_u$ for all codes $\alpha = u10^j$ and all words $x$. If $M_\alpha$ halts on $x$ after $t$ steps, then $U$ halts on $\langle \alpha, x \rangle$ with the same answer, and with the same output if $M_\alpha$ has an output tape, after at most
$$ c \, |\alpha| + c_u (1 + t \log t) $$ {#eq:tihi-universal-cost}
steps. If $M_\alpha$ does not halt on $x$, then $U$ does not halt on $\langle \alpha, x \rangle$.

If $g$ is time-constructible, there is a machine that runs $U$ for at most $g(N)$ steps on each input of length $N$ and rejects if $U$ has not halted. It runs in time $O(g(N))$.
:::

::: proof
$U$ reads $\alpha$ and copies the description $u$ to the third work tape. If $\alpha$ is not of the form $u10^j$ with a description $u$, it rejects. All this takes $O(|\alpha|)$ steps, and a constant that depends on $u$ for the test of $u$. The input head is now at the start of $x$.

Now $U$ does what the machine $Z$ for $M_\alpha$ does. It writes the states and symbols of $Z$ as words. A cell of $Z$ becomes a record of $B$ cells on the first or the second work tape, where $B$ depends on $u$ only. The state of $M_\alpha$, the symbols under its heads, and the list of the full pieces of a carry step are words on the third tape, next to $u$. The fourth tape holds the word $1^B$ to measure records, and small counters. For one step of $Z$, the machine $U$ reads and writes a constant number of records, moves by one record, and walks over the third tape. The time for this depends on $u$ only. An output tape of $M_\alpha$ is one more simulated tape. When $M_\alpha$ has halted, $U$ goes once over the zones and copies the output to its own output tape, in $O(t)$ steps for fixed $u$. With @lem:tihi-zones we get @eq:tihi-universal-cost. The input head moves as that of $Z$, inside the word $x$.

The last statement is @lem:tihi-clock for the machine $U$.
:::

The constant $c_u$ does not grow when we add zeros to the code. The diagonal argument depends on this.

::: check chk:tihi-universal
1. In the run in one direction, what are $e_0$, $e_1$, $e_2$ after the rounds $5$, $6$, $7$, $8$?
2. How many cells do the zones $0$ to $4$ have together, on both sides?
3. Which parts of the proof of @thm:tihi-hennie-stearns fail if $T$ is not constructible? What does $Z$ still do?
:::
