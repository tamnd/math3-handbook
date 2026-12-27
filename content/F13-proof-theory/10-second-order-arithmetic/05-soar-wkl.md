---
title: Trees of zeros and ones
---

Between the computable sets and the jump there is room. One axiom in this room is the lemma of König for trees of zeros and ones. The proof in F2 asks at each node which side has infinitely many nodes above it, and no program answers this. But must it be so? Can another proof give a path that a program computes?

No proof can do that. There is an infinite tree that a program decides, and that has no computable path. We build it now.

## A tree without a computable path

Think of a test with infinitely many questions, and each answer is 0 or 1. Question $e$ belongs to the program $P_e$. If $P_e$ halts on $e$ with output 0, then only the answer 1 is right. If it halts with output 1, then only 0 is right. In all other cases both answers are right. So a perfect list of answers differs from the function of each program with values 0 and 1. Therefore no program writes a perfect list. But a program can check whether the first answers are right *as far as one can see now*.

::: theorem thm:soar-kleene-tree (Kleene's tree) {lean="none: planned for the Lean module of this chapter, and not yet done"}
There is a computable infinite tree of finite sequences of zeros and ones that has no computable path.
:::

::: proof
This is a statement about $\mathbb{N}$, and we argue outside the theories. Recall from F5 the sets
$$ A = \{ e : P_e \text{ halts on } e \text{ with output } 0 \} , \qquad B = \{ e : P_e \text{ halts on } e \text{ with output } 1 \} . $$
Let $A_s$ and $B_s$ be the sets of those $e$ for which this happens within $s$ steps. Let $T$ be the set of all sequences $\sigma$ of zeros and ones such that, with $n$ the length of $\sigma$ and for all $e < n$,
$$ e \in A_n \rightarrow \sigma(e) = 1 \qquad \text{and} \qquad e \in B_n \rightarrow \sigma(e) = 0 . $$ {#eq:soar-kleene-tree}

1. *$T$ is a tree, and a program decides it.* The program runs $n$ programs for $n$ steps. If $\sigma \in T$ has length $n$ and $\rho$ is its initial segment of length $m$, then $A_m \subseteq A_n$ and $B_m \subseteq B_n$. So $\rho$ has fewer conditions than $\sigma$, and $\rho \in T$.
2. *$T$ is infinite.* $A$ and $B$ have no common member. For each $n$ the sequence with $\sigma(e) = 1$ for $e \in A$ and $\sigma(e) = 0$ for all other $e < n$ is a node.
3. *No path is computable.* Let $P$ be a path, and let $C = \{ e : P(e) = 1 \}$. If $e \in A$, then $e \in A_n$ for some $n > e$, and so $P(e) = 1$. If $e \in B$, then $P(e) = 0$ in the same way. So $A \subseteq C$, and $C$ has no member of $B$. By @thm:cenum-inseparable no decidable set has this property. So $P$ is not computable.
:::

::: example ex:soar-level-five (Eight nodes on level 5)
Take the programs of @ex:soar-eight-programs. Program 2 halts after 2 steps with output 0, and program 0 after 3 steps with output 1. So on level 5, where $n = 5$, the digit number 0 must be 0 and the digit number 2 must be 1. Programs 1, 3 and 4 have not halted within 5 steps, and their digits are free. This gives eight nodes:

$$ 00100 , \quad 00101 , \quad 00110 , \quad 00111 , \quad 01100 , \quad 01101 , \quad 01110 , \quad 01111 . $$

Which of them lie on a path? After 7 steps program 3 halts with output 0, and so the digit number 3 must be 1. The four nodes with $\sigma(3) = 0$ have children on level 6 and nothing on level 7. They are dead ends. But on level 5 nothing shows it, and level 6 does not show it either. Program 5 halts with output 4. It puts no condition on its digit.

The other four nodes lie on paths, if no program after number 7 halts with output 0 or 1. The levels 0 to 8 have 1, 2, 4, 2, 4, 8, 16, 16 and 32 nodes. From one level to the next the number doubles, except where a program with output 0 or 1 has halted and fixes a digit. This happens at level 3 for the programs 0 and 2, and at level 7 for program 3 (@fig:soar-kleene-tree).
:::

::: figure fig:soar-kleene-tree {fig=f13-soar-kleene-tree width=1.0}
The tree of the eight programs up to level 7. On the way to level 3 two programs halt, and two of the four nodes of level 2 lose all their children. On level 7 the digit of program 3 is fixed, and each node with the other digit is seen to be a dead end.
:::

A dead end is seen only from a higher level, and no program says in advance how much higher. This is the difference between "computable tree" and "computable path".

## Weak König's lemma

::: definition def:soar-wkl (The theory WKL₀) {lean="none: Mathlib has no theories of numbers and sets in two sorts"}
A *0-1 tree* is a tree of finite sequences of zeros and ones. **Weak König's lemma** is the sentence: each infinite 0-1 tree has a path. $\mathsf{WKL}_0$ is $\mathsf{RCA}_0$ with this axiom.
:::

A 0-1 tree is infinite exactly if it has a node on each level, because each level has at most $2^n$ nodes. $\mathsf{RCA}_0$ proves this. The formula "there is a node on level $n$" is bounded in $n$ and $2^n$, so "$T$ is infinite" is $\Pi^0_1$, and "$T$ is finite" is $\Sigma^0_1$.

Weak König's lemma is a special case of the fourth statement in @thm:soar-aca. So $\mathsf{ACA}_0$ proves each theorem of $\mathsf{WKL}_0$. By @thm:soar-kleene-tree the family $\mathrm{REC}$ is not a model of $\mathsf{WKL}_0$: it contains the tree and no path. So $\mathsf{RCA}_0$ does not prove weak König's lemma. The next section shows that $\mathsf{WKL}_0$ is weaker than $\mathsf{ACA}_0$.

## Covering an interval

Which theorem of analysis needs this axiom? Think of the interval $[0, 1]$ and of infinitely many open intervals that together cover it. The theorem of Heine and Borel says that finitely many of them are enough. In $\mathcal{L}_2$ a *cover* is a sequence of open intervals $(a_i, b_i)$ with rational ends such that each real number $x$ with $0 \le x \le 1$ has an $i$ with $a_i < x < b_i$.

::: theorem thm:soar-heine-borel (Heine and Borel) {lean="none: Mathlib has the theorem itself, but no theories of numbers and sets in two sorts"}
Over $\mathsf{RCA}_0$ the following are equivalent.

1. Weak König's lemma.
2. For each cover of $[0, 1]$ there is an $n$ such that its first $n$ intervals cover $[0, 1]$.
:::

*From trees to covers.* We cut $[0, 1]$ in halves again and again. A sequence $\sigma$ of zeros and ones of length $k$ belongs to a closed interval $I_\sigma$ of length $2^{-k}$: a digit 0 takes the left half, and 1 takes the right half. For example, $I_{01} = [\frac{1}{4}, \frac{1}{2}]$.

::: proof {of=thm:soar-heine-borel}
*From 1 to 2.* We work in $\mathsf{WKL}_0$. Let a cover $(a_0, b_0), (a_1, b_1), \dots$ be given. Let $T$ be the set of all $\sigma$ such that $I_\sigma$ is *not* contained in one of the intervals $(a_i, b_i)$ with $i$ below the length of $\sigma$. This is a comparison of finitely many fractions, so $T$ exists. If $\rho$ is an initial segment of $\sigma \in T$, then $I_\sigma \subseteq I_\rho$, and $\rho$ has fewer intervals to test. So $\rho \in T$, and $T$ is a tree.

Suppose that $T$ is infinite. Then it has a path $P$. The left ends of the intervals $I_{P(0) \dots P(k - 1)}$, for $k = 0, 1, 2, \dots$, form a real number $x$ that lies in all these intervals. Since we have a cover, $a_i < x < b_i$ for some $i$. The inequalities are strict, so $(a_i, b_i)$ contains each closed interval with the member $x$ that is short enough. So it contains $I_{P(0) \dots P(k - 1)}$ for some $k > i$. This contradicts that $P(0) \dots P(k - 1)$ is in $T$.

So $T$ is finite, and some level $n$ of $T$ is empty. Then each $I_\sigma$ with $\sigma$ of length $n$ is contained in one of the first $n$ intervals of the cover. The intervals $I_\sigma$ of level $n$ fill $[0, 1]$, so the first $n$ intervals cover it.
:::

*From covers to trees.* Now we want the opposite. Given a 0-1 tree $T$ without a path, we have to show that it is finite. So we make a cover of $[0, 1]$ from $T$ such that a finite part of the cover can take care of a finite tree only.

Halves are not good for this, since the point $\frac{1}{2}$ belongs to $I_0$ and to $I_1$. So we cut into thirds and use the two outer ones. For a sequence $\sigma$ of length $k$ let $J_\sigma$ be the closed interval of length $3^{-k}$ in which 0 takes the left third and 1 takes the right third. So $J_0 = [0, \frac{1}{3}]$, $J_1 = [\frac{2}{3}, 1]$ and $J_{10} = [\frac{2}{3}, \frac{7}{9}]$. The open middle third of $J_\sigma$ is the *gap* of $\sigma$. Two different intervals $J_\sigma$, $J_\rho$ of the same length $3^{-k}$ have at least the distance $3^{-k}$, since there is a gap between them.

We take a sequence with the following members.

- *Gaps*: the gap of $\sigma$, for each $\sigma$ whatever.
- *Outer intervals*: for each $\tau$ that is not in $T$, while each shorter initial segment of $\tau$ is in $T$, the open interval $U_\tau$. It is $J_\tau$ with one third of its length more on each side.

::: example ex:soar-small-cover (The cover of a small tree)
Let $T$ have the two nodes $\emptyset$ (the empty sequence) and $1$. It is finite, so it has no path. The sequences just outside are 0, 10 and 11. The gaps of all sequences other than $\emptyset$ and $1$ are in the cover too, but we do not need them. In parts of 27 the other five members are

| from | gap of $\emptyset$ | gap of $1$ | $U_0$ | $U_{10}$ | $U_{11}$ |
| --- | --- | --- | --- | --- | --- |
| interval | $\left( \frac{9}{27}, \frac{18}{27} \right)$ | $\left( \frac{21}{27}, \frac{24}{27} \right)$ | $\left( -\frac{3}{27}, \frac{12}{27} \right)$ | $\left( \frac{17}{27}, \frac{22}{27} \right)$ | $\left( \frac{23}{27}, \frac{28}{27} \right)$ |

These five intervals cover $[0, 1]$ (@fig:soar-heine-borel). The left end of $J_1$ is $\frac{18}{27}$. Only $U_{10}$ contains it. If we leave out the intervals of all sequences longer than 1, the point $\frac{18}{27}$ is not covered, and this shows that $T$ has a node of length 1.
:::

::: figure fig:soar-heine-borel {fig=f13-soar-heine-borel width=0.95}
The cover of the small tree. Above are the intervals $J_\sigma$ of the nodes. Below are the two gaps and the three outer intervals, which reach a little over the ends of their thirds. All numbers count parts of $\frac{1}{27}$.
:::

::: proof {of=thm:soar-heine-borel}
*From 2 to 1.* We work in $\mathsf{RCA}_0$ with statement 2. Let $T$ be a 0-1 tree without a path. We show that $T$ is finite.

*Step 1: the gaps and the outer intervals cover $[0, 1]$.* Let $x$ be a real number in $[0, 1]$, given by the fractions $q_0, q_1, \dots$. Suppose that $x$ is in no gap. We follow $x$ through the thirds and define $P(0), P(1), \dots$ by recursion. Let $\sigma = P(0) \dots P(k - 1)$, and let $z$ be the middle point of $J_\sigma$. Take the fraction $q$ of $x$ with an error of at most $3^{-k - 2}$. Let $P(k) = 0$ if $q < z$, and $P(k) = 1$ otherwise. This asks only for a comparison of fractions, so @lem:soar-recursion gives $P$.

We claim that $x \in J_{P(0) \dots P(k - 1)}$ for each $k$. The claim is a $\Pi^0_1$ formula, and @thm:frag-induction-least allows induction for it. For $k = 0$ it says $0 \le x \le 1$. Let $x \in J_\sigma$ with $\sigma$ as above, and let $q < z$. The gap has the length $3^{-k - 1}$, so its right end is more than $3^{-k - 2}$ away from $z$. So $x$ is to the left of the right end of the gap. Since $x$ is not in the gap, $x$ lies in the left third, and this is $J_{\sigma 0}$. The case $q \ge z$ is the same with left and right exchanged.

Since $T$ has no path, there is a first $k$ such that $\tau = P(0) \dots P(k - 1)$ is not in $T$. Then $U_\tau$ is an outer interval, and $x \in J_\tau \subseteq U_\tau$.

*Step 2: a finite part covers.* By statement 2, finitely many of these intervals cover $[0, 1]$. Let $m$ be larger than the lengths of all $\sigma$ and $\tau$ from which they come.

*Step 3: $T$ has no node on level $m$.* Suppose that $\sigma \in T$ has length $m$. Let $l$ be the left end of $J_\sigma$. We show that none of the finitely many intervals contains $l$.

- Take the gap of a $\rho$ of length $k < m$. If $\sigma$ begins with $\rho$, then $J_\sigma$ lies in an outer third of $J_\rho$. If not, then $J_\sigma$ lies in another interval of level $k$, and this is disjoint from $J_\rho$. In both cases $l$ is not in the gap.
- Let $U_\tau$ be an outer interval with $\tau$ of length $k < m$. The initial segment $\rho$ of $\sigma$ of length $k$ is in $T$, and $\tau$ is not. So $\rho \ne \tau$, and $J_\rho$ has at least the distance $3^{-k}$ from $J_\tau$. But $U_\tau$ goes only $3^{-k - 1}$ beyond $J_\tau$. So $l \in J_\rho$ is not in $U_\tau$.

This is a contradiction. So $T$ has no node on level $m$, and $T$ is finite.
:::

In step 1 we avoided a trap. A program cannot decide if $x \le \frac{1}{2}$, since this is a $\Pi^0_1$ question. But it can always decide one of two statements that overlap, here "$x$ is left of the right end of the gap" and "$x$ is right of its left end". This trick appears again and again in proofs in $\mathsf{RCA}_0$.

Many theorems are equivalent to weak König's lemma. Among them is the theorem that a continuous function on $[0, 1]$ has a maximum. Both directions are in @exr:soar-maximum. They have in common that one must choose infinitely often between two sides, and that each wrong choice shows itself after finite time, but one does not know when.

::: check chk:soar-wkl

1. How many nodes does the tree of @ex:soar-level-five have on level 9, if program 8 halts after 4 steps with output 1?
2. In the first half of the proof of @thm:soar-heine-borel, why did we need $k > i$?
3. For the tree with the nodes $\emptyset$, 0 and 1, which outer intervals are there?
4. The theorem of Heine and Borel for the *rational* numbers in $[0, 1]$ is false. Which real numbers would you leave uncovered?
:::
