---
title: The time hierarchy theorem
---

Take a table with a row for each machine $M_i$ and a column for each word. The entry says if the machine accepts the word. @fig:tihi-diagonal shows a corner. If we change each entry of the diagonal, we get the set $\{ w : M_w \text{ does not accept } w \}$, which is different from each row in at least one place.

::: figure fig:tihi-diagonal {fig=d14-tihi-diagonal width=0.8}
Rows for five machines and columns for the words that are their codes, as an example. A filled square means "accepts", and an empty square means "does not accept". The frames mark the diagonal. The row below has the opposite of each entry on the diagonal, so it is not equal to any row above.
:::

This set is not decidable at all. For a theorem on time, the diagonal machine runs each machine with a clock, and it gives the opposite answer only when the answer comes in time. So its set can be decided in a little more time than the clock allows, and no fast machine decides it.

::: theorem thm:tihi-time-hierarchy (Time hierarchy) {lean="none: Mathlib has no time classes"}
Let $f, g \colon \mathbb{N} \to \mathbb{N}$ with $f(n) \geq n + 1$. Let $g$ be time-constructible and let $f(n) \log f(n) = o(g(n))$. Then $\mathrm{DTIME}(f) \subsetneq \mathrm{DTIME}(g)$. This is the [[time-hierarchy-theorem|**time hierarchy theorem**]].
:::

::: proof
The inclusion holds because $f(n) = O(g(n))$. We build a machine $D$ that runs in time $O(g(n))$ and decides a set $B \notin \mathrm{DTIME}(f)$.

*The machine.* On an input $w$ of length $n$, the machine $D$ writes the pair $\langle w, w \rangle$ on a work tape in $O(n)$ steps. With this tape in place of the input tape, it runs the universal machine $U$ of @cor:tihi-universal for at most $g(n)$ steps, with the clock of @lem:tihi-clock. If $U$ has halted and has rejected, then $D$ accepts $w$. If $U$ has accepted or if the clock has run out, then $D$ rejects $w$. So $D$ halts on every input within $O(g(n))$ steps, and the set $B$ that it decides is in $\mathrm{DTIME}(g)$.

*No fast machine decides $B$.* Suppose that a machine $M$ decides $B$ in at most $c_0 \, f(n)$ steps, with $c_0 \geq 1$. Let $u$ be its description. For each $j \geq 0$ the word $w = u10^j$ is a code of $M$, and it has the length $n = |u| + 1 + j$. By @eq:tihi-universal-cost the machine $U$ halts on $\langle w, w \rangle$ with the answer of $M$ on $w$, after at most
$$ c \, n + c_u \bigl( 1 + c_0 f(n) \log (c_0 f(n)) \bigr) \leq C \, f(n) \log f(n) $$
steps for all large $n$. The constant $C$ depends on $u$ and $c_0$, but not on $j$. Because $f(n) \log f(n) = o(g(n))$, there is a $j$ for which the right side is less than $g(n)$. For this $j$ the clock does not run out, so $D$ accepts $w$ exactly if $M$ rejects $w$. But $D$ and $M$ decide the same set $B$, a contradiction.
:::

The order of the choices matters. First come the machine $M$ and the constants $c_u$ and $c_0$. After that we take a long code of the same machine. With only one code, the clock could be too short.

::: example ex:tihi-own-code (The diagonal machine on its own code)
$D$ is a machine too, so it has codes $w = u10^j$ of its own. What does $D$ do on such a word? The machine $U$ starts to simulate $D$ on $w$. If $U$ finished within the clock with some answer, then $D$ would give the opposite answer on $w$. But $U$ gives the answer that $D$ gives on $w$. So the clock runs out for every $j$, and $D$ rejects all its own codes. The reason is simple: $D$ spends about $g(n)$ steps on running $U$, so $U$ needs more than $g(n)$ steps to simulate $D$.
:::

For example $\mathrm{DTIME}(n^2) \neq \mathrm{DTIME}(n^{2.01})$, if we round the last bound to a constructible one. So inside $\mathrm{P}$ there is no largest exponent (@exr:tihi-p-not-fixed).

## P and EXP

::: definition def:tihi-exp (Exponential time) {lean="none: Mathlib has no time classes"}
$$ \mathrm{E} = \bigcup_{c \geq 1} \mathrm{DTIME}(2^{cn}) , \qquad \mathrm{EXP} = \bigcup_{k \geq 1} \mathrm{DTIME}(2^{n^k}) . $$
The [[complexity-class-exp|**class EXP**]] is the class of the sets that a machine decides in time $2^{p(n)}$ for a polynomial $p$.
:::

The class $\mathrm{E}$ is smaller than $\mathrm{EXP}$ (@exr:tihi-e-exp). $\mathrm{EXP}$ is closed under reductions in polynomial time, and $\mathrm{E}$ is not (@exr:tihi-e-not-closed).

::: corollary cor:tihi-p-exp (P is not EXP) {lean="none: Mathlib has no time classes"}
$\mathrm{P} \subsetneq \mathrm{EXP}$.
:::

::: proof
We have $\mathrm{P} \subseteq \mathrm{DTIME}(2^n)$. The function $4^n = 2^n \cdot 2^n$ is time-constructible by @prop:tihi-constructible, and $2^n \log 2^n = n \, 2^n = o(4^n)$. By @thm:tihi-time-hierarchy there is a set in $\mathrm{DTIME}(4^n)$ that is not in $\mathrm{DTIME}(2^n)$. It is in $\mathrm{EXP}$ and not in $\mathrm{P}$.
:::

The set $B$ of the proof looks artificial. But a natural question is as hard: does a machine accept within a given time, written in binary? A set $K$ is *complete for* $\mathrm{EXP}$, or EXP-complete, if $K \in \mathrm{EXP}$ and $A \le_p K$ for each $A \in \mathrm{EXP}$.

::: proposition prop:tihi-exp-complete (An EXP-complete set) {lean="none: Mathlib has no time classes"}
The set
$$ K_{\mathrm{EXP}} = \{ \langle \langle \alpha, x \rangle, \operatorname{bin}(t) \rangle : M_\alpha \text{ accepts } x \text{ within } t \text{ steps} \} $$
is EXP-complete, and it is not in $\mathrm{P}$.
:::

::: proof
*It is in $\mathrm{EXP}$.* Let $m$ be the length of the input. Then $t < 2^m$ and $|\alpha| \leq m$. A machine simulates $M_\alpha$ on $x$ directly for $t$ steps. It keeps all tapes of $M_\alpha$ one after another on one work tape, each with the $2t + 1$ cells that $M_\alpha$ can reach. For one step it walks over these cells once for each tape and looks into the table $\alpha$. This costs at most $p(m) \, t$ steps for a polynomial $p$. So the whole simulation costs at most $p(m) \, t^2 \leq p(m) \, 4^m$ steps, and the set is even in $\mathrm{E}$.

*Every set in $\mathrm{EXP}$ reduces to it.* Let $M_\alpha$ decide $A$ in time $c \, 2^{n^k}$. Choose an integer $a$ with $2^a \geq c$, and let $q(n) = n^k + a$. The map $x \mapsto \langle \langle \alpha, x \rangle, 1 \, 0^{q(|x|)} \rangle$ has the numeral of $2^{q(n)} \geq c \, 2^{n^k}$ as its second part. So $x \in A$ exactly if the image is in $K_{\mathrm{EXP}}$. The numeral has only $q(n) + 1$ digits, so a machine writes the image in polynomial time.

*It is not in $\mathrm{P}$.* If it were in $\mathrm{P}$, then each set of $\mathrm{EXP}$ would be in $\mathrm{P}$ by @prop:npc-p-closed. This is false by @cor:tihi-p-exp.
:::

In the bounded halting problem of F5 (@prop:pnp-bounded-halting-decidable) the time is written in unary, as the word $1^t$, and the set is in $\mathrm{P}$. In binary the input is exponentially shorter. No assumption such as $\mathrm{P} \neq \mathrm{NP}$ stands in @prop:tihi-exp-complete: we do not know that the NP-complete problems of D12 are hard, but for $K_{\mathrm{EXP}}$ we know it.

## What the diagonal needs

The proof of @thm:tihi-time-hierarchy uses four facts on machines.

1. There is a list of all machines, and each machine is in it with codes of every large length.
2. One machine $U$ simulates all of them, in time $C \, t \log t$ for $t$ steps, and $C$ depends on the simulated machine only.
3. The bound $g$ can be computed within its own time, so there is a clock.
4. The answer of a machine can be changed into its opposite: exchange $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$.

The distance between $f$ and $g$ comes from the second fact. If simulation cost a constant factor, as it does for memory in Chapter 3, then $f = o(g)$ would be enough. The third fact cannot be left out, by @sec:tihi-gap. The fourth is false for machines that guess.

The proof runs the machine $M$ and does not look inside it. So it stays true if all machines get the same oracle. Chapter 9 calls such a proof relativizing, and it shows that no proof of this kind can decide if $\mathrm{P} = \mathrm{NP}$.

::: check chk:tihi-hierarchy
1. For which of the pairs $(n^2, n^2 \log n)$, $(n^2, n^2 \log^2 n)$, $(2^n, 2^{n+5})$ of bounds does @thm:tihi-time-hierarchy show that the classes are different? Take the rounded values as constructible.
2. Why does the machine $D$ reject when the clock runs out? Would the proof work if it accepted then?
3. Show that $K_{\mathrm{EXP}} \in \mathrm{E}$ and that $\mathrm{E}$ has an EXP-complete set. Is this a contradiction to $\mathrm{E} \neq \mathrm{EXP}$?
:::
