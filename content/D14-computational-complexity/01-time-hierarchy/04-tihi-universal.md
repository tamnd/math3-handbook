---
title: Universal simulation on two tapes
---

A universal machine has a fixed number of tapes, but it must run machines with any number of tapes. So we must put many tapes on few. We also want the heads to move in a way that is known in advance.

::: definition def:tihi-oblivious (Oblivious machine) {lean="none: Mathlib has no machine with several tapes and no position of a head as a function of time"}
An [[oblivious-turing-machine|**oblivious Turing machine**]] is a machine whose number of steps depends only on the length $n$ of the input, and whose heads have positions after $s$ steps that depend only on $n$ and $s$.
:::

The symbols and the states may depend on the input, but the movement does not. This helps when we describe a run by a formula or by a circuit (Chapters 2 and 6). We then know in advance which step reads what an earlier step has written.

## The simple way

Let $T$ be time-constructible, and let $M$ with $k$ work tapes decide $A$ in at most $c \, T(n)$ steps. An oblivious machine puts all tapes of $M$ on one work tape with several *tracks*. This means that one cell holds one symbol for each tape of $M$, and marks for the heads that are there. The input is copied to a track too. For each step of $M$, the head sweeps over the cells $-c \, T(n), \dots, c \, T(n)$ and back, and collects the symbols at the marks. A second sweep to and fro writes the new symbols and moves the marks. This costs $O(T(n))$ for each step of $M$, and $O(T(n)^2)$ together. After $M$ has halted, the sweeps go on until $c \, T(n)$ steps of $M$ are done.

To know $T(n)$, the machine first runs the machine that computes it, and this run could depend on $x$. The remedy is to run it on the word $1^n$: the machine moves over $x$ but treats each letter as $1$. @fig:tihi-oblivious shows the result.

::: figure fig:tihi-oblivious {fig=d14-tihi-oblivious width=0.95}
The head of a work tape against the time. Left, a machine that goes right for each $0$ and left for each $1$ of the input, on the two inputs $00110101$ and $11100010$. Its two paths are different. Right, the simple oblivious simulation of its nine steps, with the bound $9$ in place of $c \, T(n)$. The path is the same for each input of length $8$.
:::

The price is a square, as for machines with one tape. Most of the walk is wasted: a step of $M$ changes one cell of each tape, and the simulation visits all of them.

## Zones

F. C. Hennie and R. E. Stearns found a better way in 1966 [@henniestearns1966]. The head of the simulation stays near the cell $0$, and the contents of the tapes move. If each move of a head of $M$ shifted the whole tape, nothing would be gained. So the tape gets free space at many places, and most shifts end at the next free space.

Let $M$ have $k$ work tapes. The input tape is treated as one more tape, so there are $K = k + 1$ tapes on $K$ tracks of the first work tape of the new machine $Z$. The cell $0$ holds the $K$ symbols under the heads of $M$. On each side of it there are *zones* $0, 1, 2, \dots$ The zone $i$ consists of six *blocks* of $2^i$ cells. On the right side it fills the cells from $6(2^i - 1) + 1$ to $6(2^{i+1} - 1)$. On the left side it is the mirror image. On each track a block is *full*, and then each of its cells holds a symbol of $M$, or it is *empty*. At the start three of the six blocks of each zone are full, so each zone is half full.

Look at one track. Let $l_i$ and $r_i$ be the numbers of full blocks in the left zone $i$ and in the right zone $i$. The simulation keeps two properties.

1. The full blocks of a zone are the ones nearest to the cell $0$, and $l_i + r_i = 6$.
2. If we read the full blocks and the cell $0$ from left to right and skip the empty blocks, we get a connected piece of the tape of $M$, with the head of $M$ at the cell $0$.

The number $e_i = l_i - 3 = 3 - r_i$ is the *excess* of the zone $i$. It is $0$ at the start.

The simulation goes in rounds $t = 1, 2, 3, \dots$, one for each step of $M$. Let $\nu(t)$ be the largest $\nu$ such that $2^\nu$ divides $t$.

::: algorithm alg:tihi-zones (Round $t$ of the simulation with zones)
1. *Step.* Read the $K$ symbols in the cell $0$, and find in the table of $M$ what $M$ does. Write the new symbols there.
2. *Move.* On each track whose head goes right, put the symbol of the cell $0$ in front of the left zone $0$, and take the first symbol of the right zone $0$ into the cell $0$. So $e_0$ grows by $1$. If the head goes left, do the mirror image, and $e_0$ falls by $1$.
3. *Carry.* For $i = 0, 1, \dots, \nu(t) - 1$ do this on each track. If $e_i \geq 2$, take the two outer full blocks of the left zone $i$ and make them the inner block of the left zone $i + 1$. Take the inner block of the right zone $i + 1$ and make it the two outer full blocks of the right zone $i$. So $e_i$ falls by $2$ and $e_{i+1}$ grows by $1$. If $e_i \leq -2$, do the mirror image. Otherwise change nothing.
:::

When $M$ has halted, the rounds go on, but their steps and moves do nothing. The two outer blocks of the zone $i$ hold $2 \cdot 2^i$ symbols, as many as one block of the zone $i + 1$. They come next to each other in the order of the tape of $M$, so Property 2 stays true. @fig:tihi-zones shows a round with two carries.

::: figure fig:tihi-zones {fig=d14-tihi-zones width=1.0}
One track in a run in which the head of $M$ goes right in each step. Full blocks are shaded. Above, after round $3$: the left zones $0$ and $1$ have four full blocks each. Below, after round $4$. The symbols of the two marked blocks of the left zone $1$ have become one block of the zone $2$, and on the right a block of the zone $2$ has become two blocks of the zone $1$.
:::

Why is there always room for the new blocks? The answer is in the timetable. The zone $i$ changes only in rounds that $2^i$ divides, and it can get rid of an excess in every second one of these rounds.

::: lemma lem:tihi-excess (There is always room) {lean="none: the simulation is not in Mathlib"}
On each track, after each round $t$ and for each $i$ we have $|e_i| \leq 2$. If $2^{i+1}$ divides $t$, then even $|e_i| \leq 1$. Each block that a carry needs is full, and each block that it fills is empty.
:::

::: proof
The number $e_0$ changes by at most $1$ in a move. For $i \geq 1$, the number $e_i$ changes in the carry step for $i - 1$, which happens only if $2^i$ divides $t$, and there it changes by at most $1$. Apart from this, $e_i$ changes only in the carry step for $i$, which happens only if $2^{i+1}$ divides $t$, and there $|e_i|$ becomes smaller.

Fix $i$ and suppose that $|e_i| \leq 1$ after a round $s$ that $2^{i+1}$ divides. This holds for $s = 0$. Up to round $s + 2^{i+1}$ there are two rounds that $2^i$ divides. In round $s + 2^i$ the excess changes by at most $1$, so then $|e_i| \leq 2$. In round $s + 2^{i+1}$ it changes by at most $1$ again, so $|e_i| \leq 3$ for a moment. But now the carry step for $i$ follows at once, and it turns $\pm 2$ into $0$ and $\pm 3$ into $\pm 1$. So $|e_i| \leq 1$ after this round. By induction the two bounds hold for all rounds.

It remains to look at a carry step for $i$ with $e_i \geq 2$. There $l_i \geq 5$ and $r_i \leq 1$. So the left zone $i$ has two outer full blocks, and the right zone $i$ has room for two more. Before the step, $|e_{i+1}| \leq 2$, since the carry step for $i$ is the first change of the zone $i + 1$ in this round. So the left zone $i + 1$ has at most five full blocks, and the right one has at least one. The case $e_i \leq -2$ is the mirror image.
:::

So the zone $i$ takes part at most once in $2^i$ rounds. A change of the zone $i$ costs a number of steps of the order $2^i$, because the zones $0, \dots, i$ fill $O(2^i)$ cells. @fig:tihi-zone-times shows the timetable. In each row the work per round is bounded, and for $s$ rounds there are about $\log s$ rows. This is where the logarithm comes from.

::: figure fig:tihi-zone-times {fig=d14-tihi-zone-times width=0.95}
The timetable for the rounds $1$ to $64$. A dot in the row $i$ means that the zone $i$ may change in this round, so $2^i$ divides the number of the round. The size of a dot shows the size of a block. The rows $0, 1, 2, 3, 4, 5, 6$ have $64, 32, 16, 8, 4, 2, 1$ dots.
:::

::: example ex:tihi-zones (One thousand moves in one direction, and to and fro)
We count the symbols on one track. If the zone $v$ is the last zone that changes in a round, then $2^v$ symbols go into it or out of it on the left, and as many on the right. We count $2 \cdot 2^v$ for this round.

*One direction.* The head of $M$ goes right in each of $1024$ rounds. Then each excess is carried on as soon as the timetable permits, and the last zone that changes in round $t$ is the zone $\nu(t)$. For $v \leq 9$ this is the zone $v$ in $2^{9-v}$ rounds: the zone $0$ in $512$ rounds, the zone $5$ in $16$ rounds, and the zone $9$ once. In round $1024$ it is the zone $10$. Each of the ten numbers $v \leq 9$ gives $2^{9-v} \cdot 2 \cdot 2^v = 1024$ symbols, and the last round gives $2048$. The sum is $12\,288 = 1.2 \cdot 1024 \cdot \log 1024$.

*To and fro.* The head goes right and left in turn. Then $e_0$ is $1, 0, 1, 0, \dots$ and no carry happens. Each round moves $2$ symbols, together $2048$.
:::

The package `examples/D14/zones` carries out the simulation for one track, compares it with a plain tape after each round, and counts both numbers of the example. In the listing, `carry` changes the zones $i$ and $i + 1$, and `Round` counts the rounds. `TrailingZeros` gives $\nu(t)$.

```go file=examples/D14/zones/zones.go region=tape
// Tape is one simulated tape. A zone is the list of the symbols in its full blocks,
// and the symbol nearest to cell 0 is the first.
type Tape struct {
    Center      byte     // the symbol under the head
    Left, Right [][]byte // the zones, at most 6 * 2^i symbols in zone i
    Round       int      // the number of rounds so far
    Moved       int      // the moved symbols, 2 * 2^v if zone v is the last to change
    Last        []int    // Last[v] counts the rounds in which zone v is the last
    input       []byte   // the symbols of the start that no zone holds yet
}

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

The count of moved symbols is not yet a count of steps. The machine $Z$ has heads that must find the zones, and we want them to move in the same way for all inputs. The second work tape helps with both.

::: lemma lem:tihi-zones (Simulation with zones) {lean="none: the simulation is not in Mathlib"}
There is a constant $c$ such that for each machine $M$ there is a machine $Z$ with two work tapes that does @alg:tihi-zones for $M$ in the rounds $1, 2, 3, \dots$ without an end. After round $s$ its state holds the state of $M$ after $s$ steps, or the answer of $M$ if $M$ has halted. For each $s \geq 1$ the first $s$ rounds take at most $c \, s (1 + \log s)$ steps, and the positions of the heads of $Z$ after a given number of steps depend only on this number and on $n$.
:::

::: proof
*What is on the tapes.* The first work tape has the $K$ tracks with the zones. The second has the same number of tracks, for copies. Both tapes have marks at the first cell of each zone, of each block, and of the second half of each block. One more track of the first tape holds the binary digits of the number of rounds: the digit $i$ is in the first cell of the right zone $i$.

*The timetable.* To count the round, $Z$ looks at the digits $0, 1, 2, \dots$ in this order. As long as the digit $i$ is $1$, it writes $0$, does the carry step for $i$, and goes on to $i + 1$. When it finds $0$, it writes $1$, and the round ends. The digits before round $t$ are those of $t - 1$. Their last digits are $\nu(t)$ ones after a zero. So the carry steps are exactly those for $i < \nu(t)$.

*A carry step.* Cut the blocks of the zone $i + 1$ into halves. Then the zones $i$ and $i + 1$ have $6 + 12 = 18$ pieces of $2^i$ cells on each side. The machine runs once over all these pieces, copies them to the same cells of the second tape, and stores for each track which pieces are full. So its state knows for each track what has to be done. Then it goes through all pairs $(a, b)$ of pieces on the same side, in a fixed order. The head of the second tape goes to the piece $a$, the head of the first tape goes to the piece $b$, and both run through their pieces together. On the tracks where the new content of $b$ is the old content of $a$, the machine copies. On the tracks where $b$ becomes empty, it writes the empty mark. On the other tracks it changes nothing. All of this happens in the same runs of the heads, whatever the tracks need. There are $2 \cdot 18^2$ pairs, and all pieces are within $24 \cdot 2^i$ cells of the cell $0$. So a carry step for $i$ takes at most $c' \, 2^i$ steps, and the movement depends on $i$ only.

*New zones.* At the start only the zone $0$ exists. The zone $v \geq 1$ is needed for the first time in the carry step for $v - 1$ in round $2^v$, and then $Z$ builds it on both sides. The marks come from the zone $v - 1$: a block of the new zone is as long as two blocks of the old one, and the second head runs over two old blocks while the first head walks along a new one. Then $Z$ fills three blocks on each side. Up to now the heads of $M$ have made at most $2^v$ moves. The older zones hold the $3(2^v - 1) \geq 2^v$ cells on each side of the start of each head. So no head of $M$ has been in the cells that come next. They hold what they held at the start: blanks on the work tapes and on the left side of the input tape, and the next $3 \cdot 2^v$ cells of the input on the right side of the input tape. The input head of $Z$ reads these cells now, or it stands on the blank after the input if there are no more letters. The cell $0$ and the cell $n + 1$ of the input tape get a mark on their track. So the state of $Z$ knows when a move of the input head of $M$ has no effect. A new zone $v$ costs at most $c' \, 2^v$ steps.

*The count.* The steps and moves of a round, and the way back to the cell $0$, are covered by the same bounds. So round $t$ takes at most $c'' \, 2^{\nu(t)}$ steps. Now $2^{\nu(t)}$ is at most the sum of all $2^i$ such that $2^i$ divides $t$. Among $1, \dots, s$ there are at most $s / 2^i$ multiples of $2^i$, so
$$ \sum_{t=1}^s 2^{\nu(t)} \leq \sum_{0 \leq i \leq \log s} 2^i \cdot \frac{s}{2^i} \leq s \, (1 + \log s) . $$ {#eq:tihi-zone-sum}
Nothing in the movement depends on the symbols. The input head moves only when a zone is built, and it stops at the cell $n + 1$. So the positions depend on $n$ and on the number of steps.
:::

The machine $Z$ never stops. To make it stop at a time that does not depend on the input, we need a clock, and only here do we need a constructible bound.

::: theorem thm:tihi-hennie-stearns (Hennie and Stearns) {lean="none: Mathlib has no machine with several tapes and no simulation of one kind of machine by another with a count of steps"}
Let $T$ be time-constructible and let $M$ be a machine with any number of work tapes that decides $A$ in time $c_0 \, T$, for a constant $c_0$. Then an oblivious machine with two work tapes decides $A$ in time $O(T(n) \log T(n))$.
:::

::: proof
The machine works in two stages.

*Stage 1: the stop time.* Let $C$ be a machine that computes $\operatorname{bin}(T(n))$ in $O(T(n))$ steps. Run the machine $Z$ of @lem:tihi-zones for $C$, with the output tape of $C$ as one more tape, and read each letter of the input as $1$. So we simulate $C$ on $1^n$, and this run is the same for all inputs of length $n$. When $C$ halts, the $\ell = \ell(T(n))$ digits of $T(n)$ are in the zones of one track. The first head sweeps once over the zones. For each digit that it finds, the second head writes a $1$ on a track of its own and moves one cell away from the cell $0$. It adds $a$ more ones, where $a$ is a constant with $2^a \geq c_0$. Now the second tape holds the word $1^{\ell + a}$ next to the cell $0$. The machine erases everything else and brings all heads back. By the lemma, Stage 1 takes $O(T(n) \log T(n))$ steps.

*Stage 2: the simulation.* Run $Z$ for $M$ on $x$. Each time a new zone is built, a mark moves by one cell along the word $1^{\ell + a}$, which takes $O(v)$ steps for the zone $v$. When the zone $\ell + a$ should be built, the machine stops with the answer of $M$. This happens in round $2^{\ell + a}$. So
$$ 2^{\ell + a} - 1 \geq 2^a (2^\ell - 1) \geq c_0 \, T(n) $$
rounds are complete. By then $M$ has halted, and the state of $Z$ holds the answer. Since $2^\ell \leq 2 \, T(n)$, there are $O(T(n))$ rounds, and Stage 2 takes $O(T(n) \log T(n))$ steps.

The movement in Stage 1 depends only on $n$, and so does the number $\ell$. With @lem:tihi-zones, the whole machine is oblivious.
:::

Constructibility is used in Stage 1 and nowhere else. The movement is also known in advance in a stronger sense, which Chapter 2 needs for a short formula.

::: corollary cor:tihi-timetable (The timetable can be computed) {lean="none: the simulation is not in Mathlib"}
For the machine $Z$ of @lem:tihi-zones, an algorithm computes the positions of all heads after $s$ steps from the binary numerals of $n$ and $s$, in time polynomial in $\log(n + 2) + \log(s + 1)$. The same holds for Stage 2 of @thm:tihi-hennie-stearns if $\ell$ is given.
:::

::: proof
A round $t$ consists of a constant number of runs for each $i \leq \nu(t)$. In each run a head goes from one end of a piece to the other or from one piece to the next, and all ends are numbers of the form $a \, 2^i + b$ with $a$ and $b$ from a finite list. So the length of round $t$ is an explicit number that depends on $\nu(t)$, and on the question whether $t$ is a power of $2$. Among the first $t$ rounds there are $\lfloor t / 2^i \rfloor - \lfloor t / 2^{i+1} \rfloor$ rounds with $\nu = i$. So the total length of the first $t$ rounds is an explicit sum with $O(\log t)$ terms. Find the round that contains the step $s$ by halving an interval, then find the run in this round, and then the positions. The input head has read a known number of cells, or it is at the cell $n + 1$.
:::

The proof of @lem:tihi-zones never uses that the next step of $M$ is unique. A machine with two transition functions can be simulated in the same way, and in each round $Z$ makes the choice that $M$ makes. We use this in Chapter 2.

## The universal machine

One machine can now run all machines. It reads the table of $M$ from its input, so it needs time to look things up. But this time does not depend on the input of $M$.

::: corollary cor:tihi-universal (A universal machine with a clock) {lean="none: Mathlib has no universal machine with a count of its steps"}
There is a machine $U$ with four work tapes and a constant $c$ with the following property. For each description $u$ there is a constant $c_u$ such that for each code $\alpha = u10^j$ and each word $x$: if $M_\alpha$ halts on $x$ after $t$ steps, then $U$ halts on $\langle \alpha, x \rangle$ with the same answer after at most
$$ c \, |\alpha| + c_u (1 + t \log t) $$ {#eq:tihi-universal-cost}
steps. If $M_\alpha$ does not halt on $x$, then $U$ does not halt on $\langle \alpha, x \rangle$.

If $g$ is time-constructible, there is a machine that runs $U$ for at most $g(N)$ steps on each input of length $N$ and rejects if $U$ has not halted. It runs in time $O(g(N))$.
:::

::: proof
$U$ reads $\alpha$ and copies the description $u$ to the third work tape. If $\alpha$ is not of the form $u10^j$ with a description $u$, it rejects. The input head is now at the start of $x$. All this takes $O(|\alpha|)$ steps, and a constant that depends on $u$ for the test of $u$.

Now $U$ does what the machine $Z$ for $M_\alpha$ does. The states and symbols of $Z$ depend on $M_\alpha$, so $U$ cannot hold them in its own states. It writes them as words. A cell of $Z$ becomes a record of $B$ cells on the first or the second work tape, where $B$ depends on $u$ only. The state of $M_\alpha$, the symbols under its heads, and the list of the full pieces of a carry step are words on the third tape, next to $u$. The fourth tape holds the word $1^B$ to measure records, and it has room for small counters. For one step of $Z$, the machine $U$ reads and writes a constant number of records, moves by one record, and walks over the third tape a number of times that depends on $u$. So one step of $Z$ costs at most a number of steps that depends on $u$ only. With @lem:tihi-zones we get @eq:tihi-universal-cost. The input head moves as that of $Z$, inside the part $x$ of the input. The blank before $x$ is only in the marks, since $Z$ does not read the cell $0$.

The last statement is @lem:tihi-clock for the machine $U$.
:::

The constant $c_u$ does not grow when we add zeros to the code. This fact makes the diagonal work.

::: check chk:tihi-universal
1. In the run in one direction, what are $e_0$, $e_1$, $e_2$ after the rounds $5$, $6$, $7$, $8$?
2. How many cells do the zones $0$ to $4$ have together, on both sides?
3. Which parts of the proof of @thm:tihi-hennie-stearns fail if $T$ is not constructible? What does $Z$ still do?
:::
