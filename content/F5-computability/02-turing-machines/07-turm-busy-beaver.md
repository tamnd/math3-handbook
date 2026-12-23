---
title: The busy beaver
---

Every Turing machine with $n$ states and two symbols can be written down, and there are finitely many of them. Some halt on the blank tape and some do not. Among those that halt, one runs longest, and one leaves the most $1$s. Radó asked how long and how many, and the answers grow faster than any computable function [@rado1962]. This section defines the two functions and computes them for $n \le 3$ by a search.

## Two functions of $n$

Radó's machines have the states $A, B, C, \dots$, $n$ in all, and a halting state $H$, and the tape alphabet $\{ \sqcup, 1 \}$. Each of the $2n$ rows, one for each state and symbol, writes a symbol, moves left or right, and goes to one of the $n + 1$ states. The step into $H$ counts, and it writes and moves as the others do. So the table is total, and the machine halts when it enters $H$. Each row can be chosen in $2 \cdot 2 \cdot (n + 1)$ ways, so there are
$$ \bigl(4(n + 1)\bigr)^{2n} $$ {#eq:turm-beaver-count}
machines with $n$ states: $64$ for $n = 1$, $20\,736$ for $n = 2$ and $16\,777\,216$ for $n = 3$.

::: definition def:turm-busy-beaver (Busy beaver functions)
Let $n \ge 1$. Consider the machines with $n$ states above that halt when started in $A$ on the blank tape. Among them, $\Sigma(n)$ is the largest number of $1$s left on the tape at the halt, and $S(n)$ is the largest number of steps before the halt. The function $n \mapsto \Sigma(n)$ is the **busy beaver function**. The letter $\Sigma$ here is a function of $n$, not the input alphabet $\Sigma$ of @def:turm-machine.
:::

::: lean def:turm-busy-beaver
:::

Both are defined for every $n$: the machine whose first row goes to $H$ halts after $1$ step, and there are finitely many machines, so each maximum is over a finite nonempty set. A machine that leaves $\Sigma(n)$ ones writes each of them in a step of its own, so $\Sigma(n) \le S(n)$. With one state, the machine $A, \sqcup \mapsto 1, \mathrm{R}, H$ gives $\Sigma(1) = S(1) = 1$; a machine with one state whose first row does not go to $H$ comes back to $A$ for ever, since it only meets blanks.

## A search

To find $\Sigma(n)$ and $S(n)$ one runs every machine. The trouble is the machines that do not halt: the search cannot wait for them for ever. So it runs each machine for at most $N$ steps.

::: algorithm alg:turm-busy-beaver (Search the machines with $n$ states)
1. input: $n \ge 1$ and a bound $N$ on the number of steps
2. $\sigma \leftarrow 0$, $s \leftarrow 0$
3. for each of the $\bigl(4(n + 1)\bigr)^{2n}$ tables: run the machine from $A$ on the blank tape for at most $N$ steps. If it enters $H$ after $t$ steps with $k$ ones on the tape, set $\sigma \leftarrow \max(\sigma, k)$ and $s \leftarrow \max(s, t)$
4. return $\sigma$ and $s$, with a machine for each
:::

The output is a lower bound: $\sigma \le \Sigma(n)$ and $s \le S(n)$. It is the value exactly when each machine that has not halted after $N$ steps never halts, and the search does not check that. The Go function `Search` carries out @alg:turm-busy-beaver. Its inner loop keeps the tape as an array of $2N + 3$ cells and counts the $1$s as it writes them:

```go file=examples/F5/tm/beaver.go region=beaver
// run runs the machine on the blank tape for at most limit steps, and returns
// the steps, the ones on the tape at the end, and whether it halted.
func (b BB) run(limit int, tape []uint8) (steps, ones int, halted bool) {
    clear(tape)
    pos, q := len(tape)/2, 0
    for steps < limit {
        i := 2*q + int(tape[pos])
        ones += int(b.W[i]) - int(tape[pos])
        tape[pos] = b.W[i]
        pos += int(b.M[i])
        q = int(b.N2[i])
        steps++
        if q == b.N {
            return steps, ones, true
        }
    }
    return steps, ones, false
}
```

With $N = 50$ the search finds $\Sigma(2) \ge 4$ and $S(2) \ge 6$ among $9784$ machines that halt, and $\Sigma(3) \ge 6$ and $S(3) \ge 21$ among $7\,571\,840$, in a few seconds. @fig:turm-busy-beaver runs the two champions with three states.

::: figure fig:turm-busy-beaver {fig=f5-turm-busy-beaver width=1.0}
The champions with three states as space-time diagrams, time going down. A filled cell holds $1$, and the framed cell is under the head. Left, a machine that runs longest, $21$ steps, so $S(3) = 21$; it leaves $4$ ones. Right, a machine that leaves $6$ ones, so $\Sigma(3) = 6$, after $14$ steps. The tables are to the right of the diagrams.
:::

To prove that the bounds are the values, one must show that every machine that runs past $50$ steps runs for ever. Lin did this for $n = 3$, with a program that sorted the remaining machines by the patterns of their runs and checked the few that were left by hand [@lin1965]. Brady did it for $n = 4$ [@brady1983]. The known values are

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $\Sigma(n)$ | $1$ | $4$ | $6$ | $13$ | $4098$ |
| $S(n)$ | $1$ | $6$ | $21$ | $107$ | $47\,176\,870$ |

The values $\Sigma(5)$ and $S(5)$ were settled in 2024 by a collaboration, bbchallenge, which proved that every one of the remaining machines with five states never halts, with the proof checked in Coq [@bbchallenge2026]. The machine that runs longest, found by Marxen and Buntrock in 1989, leaves $4098$ ones. For $n = 6$ there are machines whose number of steps is a tower of powers of $2$ far too tall to write in decimal, and no one knows $\Sigma(6)$ or $S(6)$.

## Why no program computes $\Sigma$

The search works for each $n$, so why can it not run for every $n$? Because no bound $N$ is known in advance. For each $N$ there are $n$ such that some machine with $n$ states halts after more than $N$ steps, and the search cannot tell a machine that halts late from one that never halts. Chapter 6 proves that this cannot be repaired. $\Sigma(n)$ grows faster than every computable function, so $\Sigma$ is not computable, and neither is $S$. If it were, a program could run each machine with $n$ states for $S(n)$ steps and decide which ones halt, which the halting problem of Chapter 6 forbids. The table above shows the growth already: from $107$ to $47\,176\,870$ in one step of $n$.

::: check chk:turm-busy-beaver
1. Count the machines with $2$ states by @eq:turm-beaver-count. Why is $\Sigma(n) \le S(n)$?
2. Run the machine $A, \sqcup \mapsto 1, \mathrm{R}, B$; $A, 1 \mapsto 1, \mathrm{L}, B$; $B, \sqcup \mapsto 1, \mathrm{L}, A$; $B, 1 \mapsto 1, \mathrm{R}, H$ on the blank tape. How many steps does it take, and how many $1$s does it leave?
3. Show that $\Sigma(n + 1) \ge \Sigma(n) + 1$: from a machine with $n$ states that leaves $\Sigma(n)$ ones, build one with $n + 1$ states that leaves one more.
:::
