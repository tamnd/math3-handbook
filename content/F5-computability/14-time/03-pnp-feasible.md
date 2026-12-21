---
title: Decidable but not feasible
---

Chapter 6 proved that no computable function bounds the time of the halting runs (@prop:halt-time-bound). With a bound in the input the halting problem becomes decidable. Whether it becomes feasible depends on how the bound is written.

We code a Turing machine $M$ by a word $\langle M \rangle$ over $\{ 0, 1 \}$ that lists its table row by row. Rows for states that are never reached do not change the runs, so every machine has codes of every large enough length. For a number $t$, $1^t$ is $t$ in unary and $\mathrm{bin}(t)$ is $t$ in binary. Words over $\{ 0, 1, \# \}$ are coded in $\{ 0, 1 \}^*$ two bits a symbol, which changes times only by a constant factor.

::: definition def:pnp-bounded-halting (Bounded halting)
The **bounded halting problem** is the set
$$ \mathrm{BH} = \{ \langle M \rangle \# w \# 1^t : M \text{ halts on } w \text{ within } t \text{ steps} \} . $$
$\mathrm{BH}_2$ is the same set with $\mathrm{bin}(t)$ in place of $1^t$.
:::

The two sets carry the same information, but the input of $\mathrm{BH}_2$ is exponentially shorter.

::: proposition prop:pnp-bounded-halting-decidable (Bounded halting)
Let $m$ be the length of the input.

1. A machine with three tapes decides $\mathrm{BH}$ in $O(m^2)$ steps, so $\mathrm{BH} \in \mathrm{P}$.
2. $\mathrm{BH}_2$ is decidable, but $\mathrm{BH}_2 \notin \mathrm{P}$.
:::

::: proof
1. The machine copies $w$ to tape $2$, which plays the tape of $M$, and writes the start state on tape $3$. It keeps a pointer in the block $1^t$ on tape $1$. For each step of $M$ it searches $\langle M \rangle$ for the row of the state on tape $3$ and the symbol under head $2$, in $O(m)$ steps. It then writes, moves head $2$, copies the new state to tape $3$ and advances the pointer by one cell. If $M$ halts before the pointer leaves the block, the answer is $1$; otherwise it is $0$. There are at most $t \le m$ steps of $M$ to simulate, so the total is $O(m^2)$, and @thm:pnp-multitape gives one tape in $O(m^4)$.
2. The same machine, with a binary counter on tape $1$ in place of the pointer, decides $\mathrm{BH}_2$. Now $t$ can be close to $2^m$, so the time is exponential.

Suppose a machine $D$ decided $\mathrm{BH}_2$ in time $q(m)$ for a polynomial $q$. For a word $u$ let $z(u) = u \# u \# 1 0^{|u|}$, so $z(u)$ asks whether the machine coded by $u$ halts on its own code within $2^{|u|}$ steps. Let $N$ be the machine that, on a word $u$, writes $z(u)$ and runs $D$ on it. If $D$ answers $1$, then $N$ runs forever, and if $D$ answers $0$, then $N$ halts. Writing $z(u)$ takes $O(|u|^2)$ steps on one tape, and $|z(u)| = 3|u| + 3$. So $N$ halts within $p(|u|)$ steps, if it halts, for a polynomial $p$. Since $p(k) < 2^k$ for all large $k$, $N$ has a code $u$ with $p(|u|) < 2^{|u|}$.

Run $N$ on $u$. If $D$ answers $1$ on $z(u)$, then $N$ halts on $u$ within $2^{|u|}$ steps, but then $N$ runs forever. If $D$ answers $0$, then $N$ halts on $u$ within $p(|u|) < 2^{|u|}$ steps, so $z(u) \in \mathrm{BH}_2$ and $D$ is wrong. Both cases are impossible, so $D$ does not exist.
:::

The proof is the diagonal argument of @thm:halt-halting with a clock. The clock makes the problem decidable, and the diagonal shows that a machine with less time than the clock allows cannot decide it. Here the gap is between a polynomial and $2^m$. The same argument with machines that count their own steps gives much finer gaps.

::: theorem thm:pnp-hierarchy (Time hierarchy, stated)
Let $t_1$ and $t_2$ be functions on $\mathbb{N}$ such that some machine computes $\mathrm{bin}(t_2(n))$ from $1^n$ in $O(t_2(n))$ steps, and $t_1(n)^2 / t_2(n) \to 0$. Then some set is decided by a machine with several tapes in time $O(t_2)$ but by no machine with several tapes in time $O(t_1)$ [@hartmanis1965].
:::

So $n^3$ steps decide more than $n$ steps, and $2^n$ steps more than any polynomial. A set outside P need not look artificial. Presburger arithmetic is decidable (@thm:pa-presburger-complete), but every decision procedure for it is slow.

::: theorem thm:pnp-fischer-rabin (Fischer and Rabin, stated)
There is a constant $c > 0$ with the following property. For every Turing machine that decides, for each sentence $\sigma$ of $\mathcal{L}_+$, whether $\mathfrak{N}_+ \models \sigma$ (@def:pa-presburger), there is an $n_0$ such that for every $n \ge n_0$ some sentence of length $n$ takes the machine more than $2^{2^{c n}}$ steps [@fischer1974].
:::

The decision procedure eliminates quantifiers, and each elimination can multiply the size of the formula. Fischer and Rabin showed that no procedure avoids this: short sentences can describe numbers with exponentially many digits. @fig:pnp-hierarchy places the sets of this section in the classes of time.

::: figure fig:pnp-hierarchy {fig=f5-pnp-hierarchy width=1.0}
Classes of time as nested regions. The palindromes are in $\mathrm{TIME}(n^2)$ but not in $\mathrm{TIME}(n)$, by @thm:kolm-palindromes. $\mathrm{BH}$ is in P. $\mathrm{BH}_2$ is decidable in exponential time but not in P. Presburger arithmetic needs doubly exponential time.
:::

::: check chk:pnp-feasible
1. Why is $\langle M \rangle \# w \# 1^t \mapsto \langle M \rangle \# w \# \mathrm{bin}(t)$ computable in polynomial time, while the converse map is not?
2. In the proof that $\mathrm{BH}_2 \notin \mathrm{P}$, where is the padding of codes used?
3. Does the proof of part 2 show that the halting problem is undecidable?
:::
