---
title: Decidable but not feasible
---

No computable function bounds the time of the halting runs (@prop:halt-time-bound). With a bound in the input, halting becomes decidable, and feasible only if the bound is in unary.

We code a Turing machine $M$ by a word $\langle M \rangle$ over $\{ 0, 1 \}$ that lists its rows. Rows for states that are never reached change nothing, so every machine has arbitrarily long codes. Words over $\{ 0, 1, \# \}$ are coded with two bits a symbol, which changes times only by a constant factor. $\mathrm{bin}(t)$ is $t$ in binary.

::: definition def:pnp-bounded-halting (Bounded halting) {lean="none: the definition uses a coding of machines as words, which this library has not stated yet"}
The **bounded halting problem** is the set
$$ \mathrm{BH} = \{ \langle M \rangle \# w \# 1^t : M \text{ halts on } w \text{ within } t \text{ steps} \} . $$
$\mathrm{BH}_2$ is the same set with $\mathrm{bin}(t)$ in place of $1^t$.
:::

::: proposition prop:pnp-bounded-halting-decidable (Bounded halting) {lean="none: the proof needs bounded halting, which this library has not stated yet"}
Let $m$ be the length of the input.

1. A machine with three tapes decides $\mathrm{BH}$ in $O(m^2)$ steps, so $\mathrm{BH} \in \mathrm{P}$.
2. $\mathrm{BH}_2$ is decidable, but $\mathrm{BH}_2 \notin \mathrm{P}$.
:::

::: proof
1. The machine copies $w$ to tape $2$, which plays the tape of $M$, keeps the state of $M$ on tape $3$, and moves a pointer through $1^t$ on tape $1$. For each step of $M$ it finds the row in $\langle M \rangle$ in $O(m)$ steps, carries it out on tapes $2$ and $3$, and advances the pointer. It answers $1$ if $M$ halts before the pointer leaves the block, and $0$ otherwise. There are at most $t \le m$ steps to simulate.
2. A binary counter in place of the pointer decides $\mathrm{BH}_2$. Suppose a machine $D$ decided $\mathrm{BH}_2$ in time $q(m)$ for a polynomial $q$. Let $z(u) = u \# u \# 1 0^{|u|}$, which asks whether the machine coded by $u$ halts on $u$ within $2^{|u|}$ steps. Let $N$ on $u$ write $z(u)$, of length $3|u| + 3$, and run $D$ on it. $N$ runs forever if $D$ answers $1$ and halts if it answers $0$, so when it halts it takes at most $p(|u|)$ steps for a polynomial $p$. Take a code $u$ of $N$ with $p(|u|) < 2^{|u|}$. If $D$ answers $1$ on $z(u)$, then $z(u) \in \mathrm{BH}_2$ and $N$ halts on $u$, but $N$ runs forever. If $D$ answers $0$, then $N$ halts on $u$ within $p(|u|) < 2^{|u|}$ steps, so $z(u) \in \mathrm{BH}_2$. Both cases are impossible.
:::

The proof is the diagonal argument of @thm:halt-halting with a clock (@fig:pnp-hierarchy). With machines that count their own steps, Hartmanis and Stearns turned it into the time hierarchy theorem of D14 [@hartmanis1965].

::: figure fig:pnp-hierarchy {fig=f5-pnp-hierarchy width=1.0}
The machine $N$ of the proof that $\mathrm{BH}_2 \notin \mathrm{P}$, drawn as @fig:halt-diagonal. Both answers of $D$ on $z(u)$ are wrong at the code $u$ of $N$.
:::

A set outside P need not look artificial. Presburger arithmetic is decidable (@thm:pa-presburger-complete), but every decision procedure for it is slow.

::: theorem thm:pnp-fischer-rabin (Fischer and Rabin, stated) {lean="none: the book states this result without a proof"}
There is a $c > 0$ such that every Turing machine that decides $\mathfrak{N}_+ \models \sigma$ for the sentences $\sigma$ of $\mathcal{L}_+$ (@def:pa-presburger) takes more than $2^{2^{c n}}$ steps on some sentence of length $n$, for all large $n$ [@fischer1974].
:::

## Guessing

A c.e. set asks for some $y$ in a decidable relation (@thm:cenum-equivalent-forms, form 4). NP asks for a short $y$ and a fast check.

::: definition def:pnp-np (NP)
A *verifier* for $A \subseteq \{ 0, 1 \}^*$ is a machine $V$ with a polynomial $p$. It decides a set of words $x \# y$ in polynomial time, and $x \in A$ exactly when $V$ answers $1$ on $x \# y$ for some $y \in \{ 0, 1 \}^*$ with $|y| \le p(|x|)$. NP is the class of the sets with a verifier, and coNP the class of their complements. $A \le_p B$ if a function $f$ computable in polynomial time has $f(x) \in B$ exactly when $x \in A$. A set $B \in \mathrm{NP}$ is *NP-complete* if $A \le_p B$ for every $A \in \mathrm{NP}$, and coNP-complete sets are defined in the same way.
:::

::: lean def:pnp-np
:::

::: proposition prop:pnp-np-sigma-one (NP is bounded $\Sigma_1$) {lean="none: the proof is long and is left to a later pass"}
For $A \subseteq \{ 0, 1 \}^*$ these are equivalent.

1. $A \in \mathrm{NP}$.
2. There are a one-tape machine $M$ and a polynomial $p$ such that $x \in A$ exactly when $M$ halts on $x \# y$ within $p(|x|)$ steps for some $y$ with $|y| = p(|x|)$.
:::

::: proof
(1 ⇒ 2) Let $V$ and $p_0$ be a verifier for $A$. Code a certificate $y = b_1 \cdots b_k$ by the word $y'$ that starts with $1 b_1 \cdots 1 b_k\,0 0$ and has $0$s after it, up to a fixed length $p(|x|) \ge 2 p_0(|x|) + 2$. $M$ on $x \# y'$ reads at most $p_0(|x|) + 1$ pairs of $y'$. If they hold the code of some $y$, it runs $V$ on $x \# y$ and halts if $V$ answers $1$. Otherwise, or if $V$ answers $0$, it runs forever. $M$ never reads past the cell $2 p_0(|x|) + 2$ of $y'$, so by @thm:pnp-multitape a large enough polynomial $p$ bounds its steps on one tape.

(2 ⇒ 1) $V(x, y)$ answers $0$ if $|y| \ne p(|x|)$. Otherwise it runs $M$ on $x \# y$ with a counter for $p(|x|)$ steps, and answers $1$ if $M$ has halted.
:::

::: check chk:pnp-feasible
1. Why is $1^t \mapsto \mathrm{bin}(t)$ computable in polynomial time, while the converse map is not?
2. In the proof that $\mathrm{BH}_2 \notin \mathrm{P}$, where are arbitrarily long codes used?
3. Does the proof of part 2 show that the halting problem is undecidable?
:::
