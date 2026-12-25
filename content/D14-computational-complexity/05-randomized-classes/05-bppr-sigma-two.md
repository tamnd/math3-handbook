---
title: BPP in the polynomial hierarchy
---

We know $\mathrm{RP} \subseteq \mathrm{NP}$: an accepting word of coins is a certificate. For $\mathrm{BPP}$ one accepting word proves nothing, since also a non-member can have some. Whether $\mathrm{BPP} \subseteq \mathrm{NP}$ holds was not known on 25 December 2026. But two quantifiers are enough.

::: theorem thm:bppr-sigma-two (Sipser, Gács, Lautemann) {lean="none: Mathlib has no classes defined by coins and no polynomial hierarchy"}
$\mathrm{BPP} \subseteq \Sigma_2^p \cap \Pi_2^p$.
:::

M. Sipser proved that $\mathrm{BPP}$ is in the hierarchy, and P. Gács found the level [@sipser1983]. The short proof here is by C. Lautemann [@lautemann1983]. For the classes of the hierarchy see @def:phie-hierarchy.

The idea: let $S_x \subseteq \{0, 1\}^m$ be the set of the coin words that accept $x$. If $x \in A$, then $S_x$ is nearly everything. If $x \notin A$, then it is a very small part. For $u \in \{0, 1\}^m$ let
$$ S_x \oplus u = \{ s \oplus u : s \in S_x \} $$
be the set *shifted* by $u$, where $\oplus$ adds the letters at each place modulo $2$. A few shifts of a large set cover the whole space. The same number of shifts of a small set cannot cover it. "There are shifts that cover each point" has the form $\exists \forall$.

::: figure fig:bppr-shifts {fig=d14-bppr-shifts width=0.95}
The $16$ words of length $4$ as cells. Left, a set with $14$ words, and its shift by a word $u$: together they cover all cells. Right, a set with $2$ words and four shifts of it: they cover at most $8$ cells.
:::

::: example ex:bppr-shifts (Fourteen of sixteen words)
Let $m = 4$ and let $S$ have $14$ words, all but $a$ and $b$ (@fig:bppr-shifts). The set $S \oplus u_1$ misses only $a \oplus u_1$ and $b \oplus u_1$, and $S \oplus u_2$ misses only $a \oplus u_2$ and $b \oplus u_2$. A common missing word exists exactly if $u_1 \oplus u_2$ is $0$ or $a \oplus b$. So for each $u_1$, $14$ of the $16$ words $u_2$ give two shifts that cover everything.

A set with only $2$ words covers at most $4 \cdot 2 = 8$ words with four shifts.
:::

The number of shifts will be $m$, the number of coins. So the error must be smaller than $\frac1m$. The vote of @sec:bppr-amplify makes the error smaller, but it also makes $m$ larger. We need that the error falls faster than $m$ grows. It does: the coins grow by the factor $k$, and the error falls exponentially in $k$.

::: proof
*A machine with a small error.* Let $M$ be a machine for $A \in \mathrm{BPP}$ that uses $p = p(n) \geq 1$ coins on inputs of length $n$. Run $M$ for $k = 90p$ times and take the majority. This needs $m = 90 p^2$ coins. As in @thm:bppr-amplification, with the advantage $\frac16$, the error is at most
$$ e^{-2k/36} = e^{-5p} < \frac{1}{90 p^2} = \frac1m . $$
For the inequality, $90 p^2 e^{-5p}$ is $0.606\ldots$ for $p = 1$. From $p$ to $p + 1$ it changes by the factor $\bigl( 1 + \frac1p \bigr)^2 e^{-5} \leq 4 e^{-5} < 1$.

Let $S_x \subseteq \{0, 1\}^m$ be the set of the coin words with which the new machine accepts $x$. We claim
$$ x \in A \iff \exists u_1, \dots, u_m \; \forall r \; \; r \oplus u_i \in S_x \text{ for some } i , $$ {#eq:bppr-shifts}
where all words have length $m$. Note that $r \oplus u_i \in S_x$ says the same as $r \in S_x \oplus u_i$.

*Members.* Let $x \in A$. Choose $u_1, \dots, u_m$ independently and uniformly. Fix $r$. Then each word $r \oplus u_i$ is uniform, so it is not in $S_x$ with probability less than $\frac1m$. The $m$ words are independent, so all of them are outside $S_x$ with probability less than $m^{-m}$. By the union bound some $r$ is not covered with probability less than
$$ 2^m \cdot m^{-m} = \Bigl( \frac2m \Bigr)^m < 1 . $$
So some choice of $u_1, \dots, u_m$ covers all $r$.

*Non-members.* Let $x \notin A$. Then $|S_x| < \frac{2^m}{m}$. The $m$ sets $S_x \oplus u_i$ have together fewer than $2^m$ elements. So for each choice of shifts some $r$ is not covered.

*The level.* Given $x$, $u_1, \dots, u_m$ and $r$, a deterministic machine computes the $m$ words $r \oplus u_i$ and runs the new machine with each of them as coins. This takes polynomial time. The first block has $m^2$ letters. We give $r$ also $m^2$ letters and ignore all but the first $m$. So @eq:bppr-shifts has the form of @def:phie-hierarchy with $k = 2$, and $A \in \Sigma_2^p$.

*The other class.* The complement $\overline{A}$ is in $\mathrm{BPP}$ too: exchange the answers of $M$. So $\overline{A} \in \Sigma_2^p$, which means $A \in \Pi_2^p$.
:::

For the first time coins and quantifiers meet here, and one theorem on quantifiers now gives one on coins.

::: corollary cor:bppr-p-np (If P = NP, then coins do not help) {lean="none: Mathlib has no such classes"}
If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{BPP} = \mathrm{P}$.
:::

::: proof
If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{NP}$ is closed under complement, so $\Sigma_1^p \subseteq \Pi_1^p$. By @thm:phie-collapse with $k = 1$ the whole hierarchy is $\mathrm{NP}$, which is $\mathrm{P}$. By the theorem, $\mathrm{BPP} \subseteq \mathrm{P}$.
:::

@fig:bppr-classes collects what we have proved about the classes. For most pairs we do not know if the inclusion is strict. For example, on 25 December 2026 it was open if $\mathrm{BPP} = \mathrm{NEXP}$.

::: figure fig:bppr-classes {fig=d14-bppr-classes width=0.8}
The randomized classes and their neighbours. A line goes up from a class to a larger one. The shaded classes are defined with coins.
:::

::: check chk:bppr-sigma-two
1. Let $S$ have $15$ of the $16$ words of length $4$. How many pairs $(u_1, u_2)$ do not cover all words?
2. In the proof, where do we use that the error is less than $\frac1m$ for members? Where for non-members?
3. Use the theorem to show: if $\mathrm{NP} \subseteq \mathrm{BPP}$, then $\mathrm{NP} \subseteq \Pi_2^p$. Why is this nothing new?
:::
