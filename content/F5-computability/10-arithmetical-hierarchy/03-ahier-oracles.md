---
title: Oracle machines
---

A many-one reduction asks one question and returns its answer. Turing let a machine ask many questions [@turing1939].

::: definition def:ahier-oracle (Oracle machine)
An **oracle machine** is a register machine with the instructions of @def:rgm-program and one more, $\mathrm{ask}(r, k)$. Its programs are oracle programs. A run has an oracle, a set $A \subseteq \mathbb{N}$: $\mathrm{ask}(r, k)$ goes to the next instruction if $R_r \in A$, and jumps to instruction $k$ if $R_r \notin A$.
:::

::: lean def:ahier-oracle
:::

Oracle programs are numbered in the manner of @prop:rgm-numbering, with new instruction numbers $0$ for halt, $3r + 1$ for $\mathrm{inc}(r)$, $3 \pi(r, k) + 2$ for $\mathrm{dec}(r, k)$ and $3 \pi(r, k) + 3$ for $\mathrm{ask}(r, k)$. Oracle program $e$ with the oracle $A$ computes a partial function $\varphi^A_e$, with domain $W^A_e$. A set is computable in $A$ if its indicator function is some $\varphi^A_e$, and c.e. in $A$ if it is some $W^A_e$.

::: definition def:ahier-turing-reducible (Turing reducibility)
A set $B$ is **Turing reducible** to $A$, written $B \le_T A$, if $B$ is computable in $A$. An oracle program that computes $\chi_B$ with the oracle $A$ is a **Turing reduction**. We write $A \equiv_T B$ if $A \le_T B$ and $B \le_T A$, and $A <_T B$ if $A \le_T B$ and not $B \le_T A$.
:::

::: lean def:ahier-turing-reducible
:::

The program `NextIn` is $\mathrm{ask}(1, 5), \mathrm{dec}(1, 7), \mathrm{inc}(0), \mathrm{dec}(2, 2), \mathrm{inc}(1), \mathrm{dec}(2, 1)$. Register $2$ stays $0$, so $\mathrm{dec}(2, k)$ is a jump to $k$. Instructions $1$, $5$ and $6$ step $x$ up until the oracle says yes, and instructions $2$ to $4$ move $R_1$ into $R_0$. So `NextIn` outputs the least $y \ge x$ in the oracle set (@fig:ahier-oracle).

::: figure fig:ahier-oracle {fig=f5-ahier-oracle width=1.0}
The program `NextIn` on input $8$, with the primes as oracle; the shaded cells are the primes below $16$. It gets "no" at $8$, $9$ and $10$ and "yes" at $11$, and halts after $44$ steps with output $11$.
:::

::: algorithm alg:ahier-oracle (Run with an oracle)
Input: an oracle program $P$, a procedure for "$x \in A$?", an input and a step limit.

1. Run $P$ as in Chapter 1.
2. At $\mathrm{ask}(r, k)$, ask whether $x = R_r$ is in $A$, and record $x$ and the answer. Go on if yes, and to $k$ if no.
:::

```go file=examples/F5/hier/oracle.go region=ask
if ins := p[c.L-1]; ins.Op == Ask {
    x := c.Reg(ins.R)
    ans := in(x)
    qs = append(qs, Query{Step: t, X: x, In: ans})
    if ans {
        c.L++
    } else {
        c.L = ins.K
    }
    continue
}
p.Step(&c) // inc, dec and halt as in regm
```

A halting run asks finitely many questions, and any oracle with the same answers gives the same run. This is the **use principle**. A finite string $\sigma = \sigma(0) \cdots \sigma(m - 1)$ of $0$s and $1$s is a part of $A$, written $\sigma \subseteq A$, if $\sigma(i) = 1 \iff i \in A$ for all $i < m$.

::: proposition prop:ahier-use (Use principle) {lean="none: this library has oracle machines, but not the link between their runs and Mathlib's RecursiveIn"}
If $\varphi^A_e(x) = y$, then some $\sigma \subseteq A$ has: $\varphi^B_e(x) = y$ for every $B$ with $\sigma \subseteq B$. Moreover, "the run of $e$ on $x$ halts within $t$ steps with output $y$, asking only about numbers below the length of $\sigma$, answered by $\sigma$" is decidable in $e, x, y, t, \sigma$.
:::

::: proof
Take $\sigma$ longer than every number asked in the run. For the second part, run $t$ steps and read the answers from $\sigma$.
:::

::: proposition prop:ahier-preorder (Turing reducibility is a preorder)
1. $A \le_T A$, and $A \le_T B$ and $B \le_T C$ imply $A \le_T C$.
2. $A \le_m B$ implies $A \le_T B$. Every decidable set is $\le_T$ every set, and $A \equiv_T \overline{A}$.
3. If $A$ is c.e. in $B$ and $B \le_T C$, then $A$ is c.e. in $C$.
:::

::: proof
1. The program $\mathrm{ask}(1, 3)$, $\mathrm{inc}(0)$, halt computes $\chi_A$ with the oracle $A$. For transitivity, let $P$ compute $\chi_A$ with the oracle $B$, and $Q$ compute $\chi_B$ with the oracle $C$. In $P$, replace each $\mathrm{ask}(r, k)$ by a call of $Q$ on $R_r$: on output $1$ go on, on $0$ jump to $k$. Macros (@prop:rgm-macro) expand as before.
2. Compute $f(x)$ and ask about it; a decidable set needs no question; for $\overline{A}$, swap the answers.
3. As in part 1, with $P$ halting exactly on $A$.
:::

::: lean prop:ahier-preorder
:::

## Relativization

The proofs of Chapters 6 to 8 only run and transform programs, so they go through when every program may also ask about a fixed oracle $A$. This is relativization. In particular:

- there is a universal oracle program (@alg:halt-universal);
- the s-m-n theorem (@thm:halt-smn) and the padding lemma (@prop:halt-padding) hold for oracle programs;
- $B$ is computable in $A$ if and only if $B$ and $\overline{B}$ are c.e. in $A$ (@thm:cenum-complement).

::: check chk:ahier-oracles
1. What does `NextIn` output on input $14$ with the primes as oracle, and how many questions does it ask?
2. Why can an oracle program not ask whether $\varphi_e(e)$ halts when its oracle is $\emptyset$?
3. Is every set $\le_T$ to its complement? Is it $\le_m$ to its complement?
:::
