---
title: The time hierarchy theorem
---

Suppose that we have a table with a row for each machine $M_i$ and a column for each word. The entry says if the machine accepts the word. @fig:tihi-diagonal shows a corner of such a table. If we change each entry of the diagonal, we get a set that is different from each row in at least one place. So no machine of the list decides it. The new set is $\{ w : M_w \text{ does not accept } w \}$.

::: figure fig:tihi-diagonal {fig=d14-tihi-diagonal width=0.8}
Rows for five machines and columns for the words that are their codes. A filled square means "accepts", and an empty square means "does not accept". The frames mark the diagonal. The row below has the opposite of each entry on the diagonal, so it is not equal to any row above. The entries are an example.
:::

If the list has all machines, then the new set is not decidable at all. That was the halting problem. For a theorem on time, the diagonal machine runs each machine with a clock. It changes the answer only when the answer comes in time. So its set has two properties. It can be decided in a little more time than the clock allows, and no fast machine decides it.

::: theorem thm:tihi-time-hierarchy (Time hierarchy) {lean="none: Mathlib has no time classes"}
Let $f, g \colon \mathbb{N} \to \mathbb{N}$ with $f(n) \geq n + 1$. Let $g$ be time-constructible and let $f(n) \log f(n) = o(g(n))$. Then
$$ \mathrm{DTIME}(f) \subsetneq \mathrm{DTIME}(g) . $$ {#eq:tihi-hierarchy}
This is the [[time-hierarchy-theorem|**time hierarchy theorem**]].
:::

::: proof
The inclusion holds because $f(n) = O(g(n))$. We build a machine $D$ that runs in time $O(g(n))$, and we show that no machine decides the same set in time $O(f(n))$.

*The machine.* On an input $w$ of length $n$, the machine $D$ writes the pair $\langle w, w \rangle$ on a work tape. This takes $O(n)$ steps. It computes $\operatorname{bin}(g(n))$ on another tape in $O(g(n))$ steps. Then it runs the universal machine $U$ of @cor:tihi-universal on $\langle w, w \rangle$, with the work tape in place of the input tape, for at most $g(n)$ steps of $U$. The clock is that of @lem:tihi-clock. If $U$ has halted and has rejected, then $D$ accepts $w$. In every other case $D$ rejects $w$: if $U$ has accepted, and if the clock has run out.

So $D$ halts on every input within $O(g(n))$ steps. Let $B$ be the set that $D$ decides. Then $B \in \mathrm{DTIME}(g)$.

*No fast machine decides $B$.* Suppose that a machine $M$ decides $B$ in at most $c_0 \, f(n)$ steps, with $c_0 \geq 1$. Let $u$ be its description. For each $j \geq 0$ the word $w = u10^j$ is a code of $M$, and it has the length $n = |u| + 1 + j$. By @eq:tihi-universal-cost the machine $U$ halts on $\langle w, w \rangle$ with the answer of $M$ on $w$, after at most
$$ c \, n + c_u \bigl( 1 + c_0 f(n) \log (c_0 f(n)) \bigr) \leq C \, f(n) \log f(n) $$
steps for all large $n$. The constant $C$ depends on $u$ and $c_0$, but not on $j$. Because $f(n) \log f(n) = o(g(n))$, there is a $j$ for which the right side is less than $g(n)$. For this $j$ the clock does not run out. So $D$ accepts $w$ exactly if $M$ rejects $w$. But $D$ and $M$ decide the same set $B$. This is a contradiction.
:::

The order of the choices matters. First comes the machine $M$, and with it the constants $c_u$ and $c_0$. After that we take a long code of the same machine. A machine that had only one code would be on the diagonal only once, and there the clock could be too short.

::: example ex:tihi-own-code (The diagonal machine on its own code)
$D$ is a machine too, so it has codes $w = u10^j$ of its own. What does $D$ do on such a word? The machine $U$ starts to simulate $D$ on $w$. If $U$ finished within the clock with some answer, then $D$ would give the opposite answer on $w$. But $U$ gives the answer that $D$ gives on $w$. So this cannot happen. The clock runs out for every $j$, and $D$ rejects all its own codes.

There is no paradox here. $D$ spends about $g(n)$ steps on running $U$, so $U$ needs more than $g(n)$ steps to simulate $D$. The machine $D$ is too slow for its own clock, and it must be, since $B \notin \mathrm{DTIME}(f)$.
:::

For example $\mathrm{DTIME}(n) \neq \mathrm{DTIME}(n^2)$ and $\mathrm{DTIME}(n^2) \neq \mathrm{DTIME}(n^{2.01})$, if we round the last bound to a constructible one. So inside $\mathrm{P}$ there is no largest exponent (@exr:tihi-p-not-fixed).

## P and EXP

::: definition def:tihi-exp (Exponential time) {lean="none: Mathlib has no time classes"}
$$ \mathrm{E} = \bigcup_{c \geq 1} \mathrm{DTIME}(2^{cn}) , \qquad \mathrm{EXP} = \bigcup_{k \geq 1} \mathrm{DTIME}(2^{n^k}) . $$
The [[complexity-class-exp|**class EXP**]] is the class of the sets that a machine decides in time $2^{p(n)}$ for a polynomial $p$.
:::

The class $\mathrm{E}$ is the smaller one, and the theorem separates the two (@exr:tihi-e-exp). $\mathrm{EXP}$ is closed under reductions in polynomial time, and $\mathrm{E}$ is not (@exr:tihi-e-not-closed). So $\mathrm{EXP}$ is the class that belongs to $\mathrm{P}$ and $\mathrm{NP}$.

::: corollary cor:tihi-p-exp (P is not EXP) {lean="none: Mathlib has no time classes"}
$\mathrm{P} \subsetneq \mathrm{EXP}$.
:::

::: proof
Each polynomial is $O(2^n)$, so $\mathrm{P} \subseteq \mathrm{DTIME}(2^n)$. Let $f(n) = 2^n$ and $g(n) = 4^n = 2^n \cdot 2^n$. Then $g$ is time-constructible by @prop:tihi-constructible, and $f(n) \log f(n) = n \, 2^n = o(4^n)$. By @thm:tihi-time-hierarchy there is a set in $\mathrm{DTIME}(4^n)$ that is not in $\mathrm{DTIME}(2^n)$. It is in $\mathrm{EXP}$ and not in $\mathrm{P}$.
:::

The set $B$ of the proof looks artificial. But a natural question has the same difficulty: does a machine accept within a given time, if the time is written in binary? A set $K$ is *complete for* $\mathrm{EXP}$, or EXP-complete, if $K \in \mathrm{EXP}$ and $A \le_p K$ for each $A \in \mathrm{EXP}$.

::: proposition prop:tihi-exp-complete (An EXP-complete set) {lean="none: Mathlib has no time classes and no reductions in polynomial time"}
The set
$$ K_{\mathrm{EXP}} = \{ \langle \langle \alpha, x \rangle, \operatorname{bin}(t) \rangle : M_\alpha \text{ accepts } x \text{ within } t \text{ steps} \} $$
is EXP-complete, and it is not in $\mathrm{P}$.
:::

::: proof
*It is in $\mathrm{EXP}$.* Let $m$ be the length of the input. Then $t < 2^m$, and $|\alpha| \leq m$. A machine simulates $M_\alpha$ on $x$ directly for $t$ steps. It keeps all tapes of $M_\alpha$ one after another on one work tape, each with the $2t + 1$ cells that $M_\alpha$ can reach, and marks for the heads. The number of tapes and the length of a symbol are at most $m$. For one step of $M_\alpha$ it walks over all these cells once for each tape and looks into the table $\alpha$. This costs at most $p(m) \, t$ steps for a polynomial $p$. So the whole simulation costs at most $p(m) \, t^2 \leq p(m) \, 4^m$ steps, which is $O(2^{3m})$. The set is even in $\mathrm{E}$.

*Every set in $\mathrm{EXP}$ reduces to it.* Let $M_\alpha$ decide $A$ in time $c \, 2^{n^k}$. Choose an integer $a$ with $2^a \geq c$, and let $q(n) = n^k + a$. The map
$$ x \longmapsto \langle \langle \alpha, x \rangle, 1 \, 0^{q(|x|)} \rangle $$
sends $x$ to a pair whose second part is the numeral of $2^{q(n)} \geq c \, 2^{n^k}$. So $x \in A$ exactly if the image is in $K_{\mathrm{EXP}}$. A machine writes the image in polynomial time, because the numeral has only $q(n) + 1$ digits.

*It is not in $\mathrm{P}$.* If it were in $\mathrm{P}$, then each set of $\mathrm{EXP}$ would be in $\mathrm{P}$ by @prop:npc-p-closed. This is false by @cor:tihi-p-exp.
:::

Compare this with the bounded halting problem of F5 (@prop:pnp-bounded-halting-decidable). There the time $t$ was written in unary, as the word $1^t$, and the set was in $\mathrm{P}$. In binary the input is shorter by an exponential, and the same question needs exponential time.

No assumption such as $\mathrm{P} \neq \mathrm{NP}$ stands in @prop:tihi-exp-complete. For the NP-complete problems of D12 we do not know that they are hard. For $K_{\mathrm{EXP}}$ we know it.

## What the diagonal needs

The proof of @thm:tihi-time-hierarchy uses four facts on machines.

1. There is a list of all machines, and each machine is in it with codes of every large length.
2. One machine $U$ simulates all of them, and the time for $t$ steps is at most $C \, t \log t$ with a constant $C$ that depends on the simulated machine only.
3. The bound $g$ can be computed within its own time, so there is a clock.
4. The answer of a machine can be changed into its opposite: exchange $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$.

The distance between $f$ and $g$ comes from the second fact. A cheaper universal machine gives a finer theorem. If simulation cost a constant factor, then $f = o(g)$ would be enough. Chapter 3 repeats the proof for memory, where the second fact holds with a constant factor. The third fact cannot be left out, as @sec:tihi-gap shows. The fourth is false for machines that guess, and the next section has to work around it.

The proof does not look inside the machine $M$. It runs $M$ and uses the answer. So it stays true if all machines get the same oracle. Chapter 9 calls such a proof relativizing, and it shows that no proof of this kind can decide if $\mathrm{P} = \mathrm{NP}$.

::: check chk:tihi-hierarchy
1. For which of the pairs $(n^2, n^2 \log n)$, $(n^2, n^2 \log^2 n)$, $(2^n, 2^{n+5})$ of bounds does @thm:tihi-time-hierarchy show that the classes are different? Take the rounded values as constructible.
2. Why does the machine $D$ reject when the clock runs out? Would the proof work if it accepted then?
3. Show that $K_{\mathrm{EXP}} \in \mathrm{E}$ and that $\mathrm{E}$ has an EXP-complete set. Is this a contradiction to $\mathrm{E} \neq \mathrm{EXP}$?
:::
