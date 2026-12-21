---
title: Decidable but not feasible
---

No computable function bounds the time of the halting runs (@prop:halt-time-bound). With a bound in the input, halting becomes decidable, and feasible only if the bound is in unary.

We code a Turing machine $M$ by a word $\langle M \rangle$ over $\{ 0, 1 \}$ that lists its rows. Rows for states that are never reached change nothing, so every machine has codes of every large length. Words over $\{ 0, 1, \# \}$ are coded with two bits a symbol, which changes times only by a constant factor. $\mathrm{bin}(t)$ is $t$ in binary.

::: definition def:pnp-bounded-halting (Bounded halting)
The **bounded halting problem** is the set
$$ \mathrm{BH} = \{ \langle M \rangle \# w \# 1^t : M \text{ halts on } w \text{ within } t \text{ steps} \} . $$
$\mathrm{BH}_2$ is the same set with $\mathrm{bin}(t)$ in place of $1^t$.
:::

::: proposition prop:pnp-bounded-halting-decidable (Bounded halting)
Let $m$ be the length of the input.

1. A machine with three tapes decides $\mathrm{BH}$ in $O(m^2)$ steps, so $\mathrm{BH} \in \mathrm{P}$.
2. $\mathrm{BH}_2$ is decidable, but $\mathrm{BH}_2 \notin \mathrm{P}$.
:::

::: proof
1. The machine copies $w$ to tape $2$, which plays the tape of $M$, keeps the state of $M$ on tape $3$, and moves a pointer through $1^t$ on tape $1$. For each step of $M$ it finds the row in $\langle M \rangle$ in $O(m)$ steps, carries it out on tapes $2$ and $3$, and advances the pointer. It answers $1$ if $M$ halts before the pointer leaves the block, and $0$ otherwise. There are at most $t \le m$ steps to simulate.
2. A binary counter in place of the pointer decides $\mathrm{BH}_2$. Suppose a machine $D$ decided $\mathrm{BH}_2$ in time $q(m)$ for a polynomial $q$. Let $z(u) = u \# u \# 1 0^{|u|}$, which asks whether the machine coded by $u$ halts on $u$ within $2^{|u|}$ steps. Let $N$ on $u$ write $z(u)$, of length $3|u| + 3$, and run $D$ on it. $N$ runs forever if $D$ answers $1$ and halts if it answers $0$, so when it halts it takes at most $p(|u|)$ steps for a polynomial $p$. Take a code $u$ of $N$ with $p(|u|) < 2^{|u|}$. If $D$ answers $1$ on $z(u)$, then $z(u) \in \mathrm{BH}_2$ and $N$ halts on $u$, but $N$ runs forever. If $D$ answers $0$, then $N$ halts on $u$ within $p(|u|) < 2^{|u|}$ steps, so $z(u) \in \mathrm{BH}_2$. Both cases are impossible.
:::

The proof is the diagonal argument of @thm:halt-halting with a clock (@fig:pnp-hierarchy). Hartmanis and Stearns refined it with machines that count their own steps: if $t_1(n)^2 / t_2(n) \to 0$ and $t_2$ is computable in time $O(t_2)$, then machines with several tapes decide more sets in time $O(t_2)$ than in time $O(t_1)$ [@hartmanis1965]. D14 proves this time hierarchy theorem.

::: figure fig:pnp-hierarchy {fig=f5-pnp-hierarchy width=1.0}
The diagonal of the proof that $\mathrm{BH}_2 \notin \mathrm{P}$, in the picture of Chapter 6. Entry $(u, v)$ says whether the machine coded by $u$ halts on $v$ within $2^{|v|}$ steps. $N$ would flip the diagonal and contradict itself at its own code.
:::

A set outside P need not look artificial. Presburger arithmetic is decidable (@thm:pa-presburger-complete), but every decision procedure for it is slow.

::: theorem thm:pnp-fischer-rabin (Fischer and Rabin, stated)
There is a $c > 0$ such that every Turing machine that decides $\mathfrak{N}_+ \models \sigma$ for the sentences $\sigma$ of $\mathcal{L}_+$ (@def:pa-presburger) takes more than $2^{2^{c n}}$ steps on some sentence of length $n$, for all large $n$ [@fischer1974].
:::

::: check chk:pnp-feasible
1. Why is $1^t \mapsto \mathrm{bin}(t)$ computable in polynomial time, while the converse map is not?
2. In the proof that $\mathrm{BH}_2 \notin \mathrm{P}$, where are codes of every large length used?
3. Does the proof of part 2 show that the halting problem is undecidable?
:::
