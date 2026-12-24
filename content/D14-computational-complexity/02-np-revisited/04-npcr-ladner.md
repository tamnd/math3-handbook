---
title: Ladner's theorem
---

Let $\mathrm{P} \neq \mathrm{NP}$. A set in $\mathrm{NP}$ that is neither in $\mathrm{P}$ nor NP-complete is called an [[np-intermediate|**NP-intermediate set**]]. R. E. Ladner proved in 1975 that such sets exist [@ladner1975]. D12 states this theorem without proof.

Padding can change how hard a set is. If we write $2^n$ ones after each formula with $n$ letters, then a machine has enough time to try all assignments, and the padded set is in $\mathrm{P}$. If we write only $n^5$ ones, the padded set is still NP-complete. Somewhere between these two there should be an amount of padding for which the set is neither. We cannot name it. But we can construct a function that finds it, because it looks at the set while the set is under construction.

::: theorem thm:npcr-ladner (Ladner) {lean="none: Mathlib has no classes P and NP"}
If $\mathrm{P} \neq \mathrm{NP}$, then there is an NP-intermediate set.
:::

This is [[ladner-theorem|**Ladner's theorem**]]. For the proof we pad each formula $\varphi$ with $n = |\varphi| \geq 1$ letters by $n^{H(n)}$ ones:
$$ S = \{ \varphi \, 0 \, 1^{n^{H(n)}} : \varphi \in \mathrm{SAT}, \ |\varphi| = n \} . $$ {#eq:npcr-ladner-set}
As long as $H(n)$ stays the same, $S$ is a set with polynomial padding. When $H$ grows, the padding grows faster than each polynomial. The function $H$ watches the machines $N_1, N_2, \dots$ of @prop:tihi-clocked-list, which decide exactly the sets in $\mathrm{P}$. It grows by $1$ each time that the next machine has made a mistake on $S$.

## The function H

Imagine one process $\Pi$ that never ends. It works in stages $i = 1, 2, 3, \dots$ In stage $i$ it goes through all words $w$, ordered by length, and compares two answers: does $N_i$ accept $w$, and is $w \in S$? If the two answers are different, stage $i$ ends, and stage $i + 1$ begins. For the second answer, $\Pi$ finds the last $0$ in $w$, takes the word $\varphi$ before it, computes $H(|\varphi|)$ from the definition below, counts the ones, and tries all assignments for $\varphi$. We define
$$ H(n) = \text{the stage in which } \Pi \text{ is after } n \text{ steps.} $$ {#eq:npcr-ladner-h}

Is this a circle? $\Pi$ computes $S$, and $S$ is defined with $H$, and $H$ with $\Pi$. There is no circle, because $\Pi$ must first write $w$ down. In its first $n$ steps it can write only words $w$ with $|w| \leq n$, so it asks only for $H(k)$ with $k < n$. So the values $H(0), H(1), H(2), \dots$ are defined one after another, and $\Pi$ itself is defined step by step.

::: lemma lem:npcr-ladner-h (Properties of H) {lean="none: Mathlib has no classes P and NP"}
1. $H$ is nondecreasing, and $H(0) = 1$.
2. A machine computes $H(n)$ from $1^n$ in time polynomial in $n$.
3. $S \in \mathrm{NP}$.
4. $H$ is bounded if and only if $S \in \mathrm{P}$.
:::

::: proof
1. The stage of $\Pi$ never falls.

2. Compute $H(0), H(1), \dots, H(n)$ in this order and keep them in a table. For $H(k)$, carry out $k$ steps of $\Pi$. When $\Pi$ needs an earlier value of $H$, it takes the value from the table. So we count the look-up as a step of $\Pi$, and $\Pi$ is a machine whose first $k$ steps can be simulated in time polynomial in $k$ and the size of the table. The sum over $k \leq n$ is polynomial in $n$.

3. Given $w$, find the last $0$, the word $\varphi$ before it and the number $e$ of ones after it. Compute $h = H(|\varphi|)$ and compare $e$ with $|\varphi|^h$, where the multiplication stops as soon as the result exceeds $e$. Then guess an assignment for $\varphi$ and check it. All this takes time polynomial in $|w|$.

4. If $H$ is bounded, then $\Pi$ stays forever in some stage $i$. So $N_i$ and $S$ agree on all words, and $S \in \mathrm{P}$. Conversely let $S \in \mathrm{P}$. Then some $N_i$ decides $S$. So stage $i$ never ends if $\Pi$ reaches it, and $H(n) \leq i$ for all $n$.
:::

::: proof (of @thm:npcr-ladner)
Let $\mathrm{P} \neq \mathrm{NP}$. We know that $S \in \mathrm{NP}$. Two cases remain to be excluded.

*Case 1: $S \in \mathrm{P}$.* Then $H$ is bounded and nondecreasing. So there are $h$ and $n_0$ with $H(n) = h$ for all $n \geq n_0$. The function that maps $\varphi$ to $\varphi \, 0 \, 1^{|\varphi|^h}$ can be computed in polynomial time. For $|\varphi| \geq n_0$ its value is in $S$ exactly if $\varphi \in \mathrm{SAT}$. The finitely many shorter formulas are stored in a table. So $\mathrm{SAT} \in \mathrm{P}$, and $\mathrm{P} = \mathrm{NP}$, a contradiction.

*Case 2: $S$ is NP-complete.* Then $S \notin \mathrm{P}$, since $\mathrm{P} \neq \mathrm{NP}$. By the lemma, $H$ is unbounded, and since it is nondecreasing, it goes to infinity. There is a reduction $f$ from $\mathrm{SAT}$ to $S$ that takes polynomial time, so $|f(\varphi)| \leq n^k + k$ for some $k \geq 1$ and all $\varphi$ with $n = |\varphi|$.

We use $f$ to make formulas shorter. Given $\varphi$, compute $f(\varphi)$ and check if it has the form $\psi \, 0 \, 1^{m^{H(m)}}$ with $m = |\psi| \geq 1$. If not, then $\varphi \notin \mathrm{SAT}$. If yes, then $\varphi \in \mathrm{SAT}$ exactly if $\psi \in \mathrm{SAT}$. How long is $\psi$? Take $m_0 \geq 2$ with $H(m) \geq 2k$ for all $m \geq m_0$. If $m \geq m_0$, then
$$ m^{2k} \leq m^{H(m)} < |f(\varphi)| \leq n^k + k , $$ {#eq:npcr-ladner-shorter}
and this gives $m < n$ for all $n \geq n_1$, where $n_1 \geq m_0$ is a constant: if $m \geq n$, then $n^{2k} < n^k + k$, which is false for large $n$. If $m < m_0$, then $m < n$ as well.

So for $|\varphi| \geq n_1$ the formula $\psi$ is shorter than $\varphi$. Repeat this step until the length is less than $n_1$, and then look in a finite table. There are at most $n$ rounds, and each works on a formula of length at most $n$. So the whole algorithm takes polynomial time, and $\mathrm{SAT} \in \mathrm{P}$, a contradiction.
:::

Both cases use $\mathrm{P} \neq \mathrm{NP}$. If $\mathrm{P} = \mathrm{NP}$, the set $S$ still exists, but it is in $\mathrm{P}$, and $H$ stops at some value. The proof relativizes, since it only runs machines and tries assignments, or paths of a machine in the place of $\mathrm{SAT}$.

::: example ex:npcr-ladner (The first jumps of H in a small model)
The real numbers depend on the codes of the machines and are far too large to compute. So we look at a model. In the place of $\mathrm{SAT}$ we take the palindromes. The machine $N_i$ accepts the words $v \, 0 \, 1^{|v|}$ for which $v$ is a palindrome with $1 \leq |v| < i$, and no others. We let $\Pi$ take $2^l$ steps to compare the answers for a word of length $l$.

*Stage 1.* $N_1$ accepts nothing. The first word of $S$ is $001$, since $0$ is a palindrome and $1^{H(1)} = 1$. Before it come all words with at most two letters, which cost $1 \cdot 1 + 2 \cdot 2 + 4 \cdot 4 = 21$ steps, and the word $000$. The words $000$ and $001$ cost $8$ steps each. So stage $1$ ends after $37$ steps, and we have $H(n) = 1$ for $n < 37$ and $H(37) = 2$.

*Stage $i$.* As long as $i < 37$, the first mistake of $N_i$ is on $0^i \, 0 \, 1^i$. In front of it are all shorter words and $2^i - 1$ words of the same length $2i + 1$. So the stage takes
$$ \sum_{l=0}^{2i} 2^l \cdot 2^l + 2^i \cdot 2^{2i+1} = \frac{4^{2i+1} - 1}3 + 2^{3i+1} $$ {#eq:npcr-ladner-cost}
steps. For $i = 1, 2, 3, 4$ these are $37$, $469$, $6485$ and $95\,573$ steps. So $H$ jumps at $n = 37$, $506$, $6991$ and $102\,564$, as @fig:npcr-ladner-steps shows. A palindrome with $36$ letters gets $36$ ones, and one with $37$ letters gets $37^2 = 1369$.
:::

::: figure fig:npcr-ladner-steps {fig=d14-npcr-ladner-steps width=0.85}
The function $H$ in the model of @ex:npcr-ladner. The axis for $n$ is logarithmic. The jumps are at $37$, $506$, $6991$ and $102\,564$.
:::

The set $S$ is artificial. It was made only to escape from two lists of machines. The theorem says nothing about factoring or about graph isomorphism. But it excludes one simple picture of $\mathrm{NP}$: if $\mathrm{P} \neq \mathrm{NP}$, the class does not consist of $\mathrm{P}$ and the NP-complete sets only. The construction gives more. Between any two sets, one strictly harder than the other, there is a third one (@exr:npcr-density), and there are intermediate sets that do not reduce to each other (@exr:npcr-incomparable). U. Schöning found a general theorem behind all these constructions in 1982 [@schoening1982], see @exr:npcr-uniform-diagonal.

::: check chk:npcr-ladner
1. Which formulas are in $S$ with exactly $25$ ones behind them, if $H(5) = 2$ and $H(25) = 3$?
2. In Case 2, why is it not enough that $f(\varphi)$ is computed in polynomial time and that $H(m) \geq 1$?
3. Let $N_1$ decide $S$ by chance. What is $H$ then?
:::
