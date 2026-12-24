---
title: Tally sets and exponential time
---

How do sets in $\mathrm{NP}$ look that have few words? The extreme case is a set with at most one word of each length.

::: definition def:npcr-tally (Tally sets and sparse sets) {lean="none: Mathlib has no such classes of languages"}
A set $U \subseteq \{0, 1\}^*$ is a [[tally-set|**tally set**]] if each of its words has the form $1^m$. A set $S$ is a [[sparse-set|**sparse set**]] if there is a polynomial $p$ such that for each $n$ the set $S$ has at most $p(n)$ words of length at most $n$.
:::

A tally set is a set of natural numbers, and the input is the number $m$ itself, written with $m$ strokes. The same set with binary numerals has much shorter inputs, of length about $\log m$. So polynomial time for $1^m$ is exponential time for $\operatorname{bin}(m)$. This observation of R. V. Book from 1974 [@book1974] turns a question on tally sets into a question on large time bounds.

::: theorem thm:npcr-tally (Tally sets in NP) {lean="none: Mathlib has no time classes"}
$\mathrm{E} = \mathrm{NE}$ if and only if each tally set in $\mathrm{NP}$ is in $\mathrm{P}$.
:::

::: proof
*First direction.* Let $\mathrm{E} = \mathrm{NE}$, and let $U$ be a tally set in $\mathrm{NP}$. A nondeterministic machine $N$ decides $U$ in time $q(m)$ with a polynomial $q$ (@sec:tihi-ntime). Let
$$ A = \{ \operatorname{bin}(m) : 1^m \in U \} . $$
A nondeterministic machine for $A$ gets $w = \operatorname{bin}(m)$ of length $n$, writes $1^m$ and runs $N$. Since $m < 2^n$, this takes $2^{O(n)}$ steps. So $A \in \mathrm{NE} = \mathrm{E}$, and a deterministic machine $M$ decides $A$ in at most $c \, 2^{cn}$ steps. For $U$, we reject each word that contains a $0$. On $1^m$ we count to find $\operatorname{bin}(m)$, which has $n \leq 1 + \log m$ digits for $m \geq 1$, and we run $M$. This takes at most $c \, 2^{cn} \leq c \, (2m)^c$ steps, and so $U \in \mathrm{P}$.

*Second direction.* Let each tally set in $\mathrm{NP}$ be in $\mathrm{P}$, and let $A \in \mathrm{NE}$. We must not lose zeros at the front of a word, so we write a $1$ before it. For a word $x$ let $m(x)$ be the number with the numeral $1x$. Different words have different numbers, and $2^{|x|} \leq m(x) < 2^{|x| + 1}$. Let
$$ U_A = \{ 1^{m(x)} : x \in A \} . $$ {#eq:npcr-tally-set}
A nondeterministic machine decides $A$ in $2^{O(|x|)}$ steps. On $1^m$ with $m \geq 1$ we find $x$ with $m(x) = m$ and run this machine. The time is polynomial in $m$. So $U_A$ is in $\mathrm{NP}$, and by hypothesis it is in $\mathrm{P}$. Now we decide $A$: on $x$ write $1^{m(x)}$ in $2^{O(|x|)}$ steps, and then run the machine for $U_A$, which takes a time polynomial in $2^{|x| + 1}$. So $A \in \mathrm{E}$.
:::

Suppose that $\mathrm{E} \neq \mathrm{NE}$. Then a tally set in $\mathrm{NP}$ is not in $\mathrm{P}$. If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{E} = \mathrm{NE}$. So this is a stronger form of the step from @prop:tihi-padding. It speaks of tally sets, so the other direction holds too. Both directions relativize: the proof only runs machines on longer or shorter words.

::: example ex:npcr-tally (The composite numbers in strokes)
Let $U$ be the set of the words $1^m$ for which $m$ is composite. In time polynomial in $m$ we can test all $d < m$, so $U \in \mathrm{P}$. The proof then says that the set of the numerals of the composite numbers is in $\mathrm{E}$: for a numeral of length $n$ we test up to $2^n$ divisors. This set is even in $\mathrm{P}$, by a theorem of M. Agrawal, N. Kayal and N. Saxena [@agrawal2004], but the tally set cannot show it. Going to strokes and back loses a lot.
:::

A tally set in $\mathrm{NP}$ that is not in $\mathrm{P}$ would lie between $\mathrm{P}$ and the NP-complete sets. For we show in @sec:npcr-sparse that no sparse set is NP-hard, unless $\mathrm{P} = \mathrm{NP}$. So if $\mathrm{E} \neq \mathrm{NE}$, there are concrete sets in between. The next section has a weaker hypothesis.

::: check chk:npcr-tally
1. For which word $x$ is $m(x) = 13$? Which word $x$ has $m(x) = 1$?
2. Where does the first direction use that $M$ is deterministic?
3. Is each subset of a sparse set sparse? Is the complement of a sparse set sparse?
:::
