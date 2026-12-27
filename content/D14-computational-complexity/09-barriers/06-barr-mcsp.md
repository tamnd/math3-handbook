---
title: The size of the smallest circuit
---

The counting property of @sec:barr-natural asks if a function needs many gates. This is a computational problem of its own.

::: definition def:barr-mcsp (Minimum circuit size problem) {lean="none: Mathlib has no Boolean circuits"}
The [[circuit-minimization-problem|**minimum circuit size problem**]] $\mathrm{MCSP}$ is a set of pairs $\langle T, s \rangle$. Here $T$ is a word of length $2^n$ with $n \geq 1$, and $s \geq 0$ is a number in binary. The pair is in $\mathrm{MCSP}$ if the function with the truth table $T$ has size at most $s$.
:::

The input has length at least $N = 2^n$, since the table is a part of it. A circuit is a certificate, and it is short: by @prop:ckts-upper each function has size at most $13 \cdot 2^n / n$. So $\mathrm{MCSP} \in \mathrm{NP}$: a machine guesses a circuit with at most $\min(s, 13 \cdot 2^n / n)$ gates and compares its values at all $2^n$ words with the table. With a circuit in place of the table the question would be another one, with a much shorter input.

::: example ex:barr-table (A table of length 16)
Let $T = 0001\,0001\,0001\,1110$, so $n = 4$. The table belongs to $x_1 x_2 \oplus x_3 x_4$: its four blocks are the values of $(x_1, x_2)$, and only the last block, with $x_1 x_2 = 1$, is negated. Three gates are enough. Two are not, because the function depends on all four variables (@exr:ckts-all-variables). So $\langle T, 3 \rangle \in \mathrm{MCSP}$ and $\langle T, 2 \rangle \notin \mathrm{MCSP}$.
:::

A program can try all circuits. The function below gets the table `f`, a number `s` of gates and the list `known` of all tables that are already there. At the start this list has the constants $0$ and $1$ and the variables. The helper `gate(t, g, h, one)` applies the gate of type `t` to two tables, where `one` is the table of the constant $1$.

```go file=examples/D14/barriers/size.go region=fits
// Fits reports if at most s further gates compute f from the tables in known.
func Fits(f Table, s int, known []Table) bool {
    if slices.Contains(known, f) {
        return true
    }
    if s == 0 {
        return false
    }
    seen := slices.Clone(known)
    for i, g := range known {
        for _, h := range known[:i] {
            for t := range 16 {
                k := gate(t, g, h, known[1])
                if slices.Contains(seen, k) {
                    continue
                }
                seen = append(seen, k)
                if Fits(f, s-1, append(known, k)) {
                    return true
                }
            }
        }
    }
    return false
}
```

Gates with two equal nodes are not tried, because a gate with a constant does the same. The function `Size` raises `s` from $0$ until `Fits` gives the answer yes. For $n = 3$ the program gives again the numbers $5, 33, 114, 80, 24$. The pairs $\langle T, s \rangle$ cut this list at $s$ (@fig:barr-mcsp). This search is much too slow for long tables.

::: figure fig:barr-mcsp {fig=d14-barr-mcsp width=0.75}
The $256$ functions of three variables by size. For $s = 2$ the problem $\mathrm{MCSP}$ has the answer yes for the $152$ functions left of the cut and no for the $104$ functions right of it.
:::

::: corollary cor:barr-mcsp (An easy MCSP breaks pseudorandom functions) {lean="none: Mathlib has no Boolean circuits"}
If $\mathrm{MCSP} \in \mathrm{P}$, then for no $\varepsilon > 0$ there is a family in $\mathrm{P/poly}$ that is pseudorandom against circuits of size $2^{k^\varepsilon}$.
:::

::: proof
The counting property $\mathcal{H}$ is large and useful (@sec:barr-natural). We have $f \in \mathcal{H}_n$ exactly if $\langle T, \lfloor 2^n / (2n) \rfloor \rangle \notin \mathrm{MCSP}$ for the table $T$ of $f$. If $\mathrm{MCSP} \in \mathrm{P}$, a machine decides this in time $2^{O(n)}$. So $\mathcal{H}$ is natural and useful, and @thm:barr-razborov-rudich gives the claim.
:::

V. Kabanets and J.-Y. Cai studied the problem in this light in 2000 [@kabanetscai2000]. They give further consequences of $\mathrm{MCSP} \in \mathrm{P}$. They also argue that a proof that $\mathrm{MCSP}$ is NP-complete would give strong lower bounds for circuits. This book proves neither that $\mathrm{MCSP}$ is NP-complete nor that it is not.

For a partial form there is a theorem. A *partial function* has a table with the letters $0$, $1$ and $*$. The input is such a table and a number $s$. The question is if some circuit with at most $s$ gates is right at all places with $0$ or $1$. A *randomized reduction* is a reduction by a probabilistic machine that may err with probability at most $\frac13$ on each input.

::: theorem thm:barr-hirahara (Hirahara) {lean="none: stated only; Mathlib has no Boolean circuits"}
The minimum circuit size problem for partial functions is NP-hard under randomized reductions in polynomial time.
:::

S. Hirahara proved this in 2022 [@hirahara2022]. The paper says that its main result, on learning programs, provably does not relativize.

::: check chk:barr-mcsp
1. Is $\langle 0110, 0 \rangle \in \mathrm{MCSP}$? And $\langle 0110, 1 \rangle$?
2. For which $s$ is $\langle T, s \rangle \in \mathrm{MCSP}$ for every table $T$ of length $8$?
3. Why does the proof of @cor:barr-mcsp not use a bound like $s = n^2$ in place of $\lfloor 2^n/(2n) \rfloor$? Would it work?
:::
