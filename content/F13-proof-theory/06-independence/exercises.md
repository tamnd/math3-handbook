---
title: Exercises
---

::: exercise exr:indp-from-five {level=1}
Compute the Goodstein sequence from 5 for four steps. Write each term in hereditary form and give its ordinal.
:::

::: exercise exr:indp-small-ordinals {level=1}
Find $o_2(m)$ for $m = 5, 6, 7, 8, 9, 10$. Which of these ordinals are limits?
:::

::: exercise exr:indp-two-heads {level=1}
The root of a hydra has one child, and this child has two heads. Hercules always cuts the head on the right and begins at stage 1. Write down the stage and the ordinal before each cut that hits a head not on the root. How many steps does the battle take?
:::

::: exercise exr:indp-large-subsets {level=1}
How many subsets of $\{1, 2, 3, 4, 5\}$ are relatively large? Sort them by their smallest member.
:::

::: exercise exr:indp-last-phase {level=2}
Let $m \ge 2$, and let $L$ be the last base of the Goodstein sequence from $m$.

1. Show: if the term in base $b$ is at least $b$, the next term is at least as large. If the term is smaller than $b$ and not 0, the next term is smaller by 1.
2. Let $b$ be the last base in which the term is at least $b$. Show that the term is equal to $b$.
3. Conclude that $L = 2b + 1$ and that $b$ is the largest term of the sequence. So the last base is odd for each $m \ge 2$. What is the largest term of the sequence from 4?
:::

::: exercise exr:indp-other-bases {level=2}
Let $2 = b_0 \le b_1 \le b_2 \le \dots$ be any sequence of bases that does not go down. Start with a number $m$ in base $b_0$. In step $i$ write the number in hereditary base $b_i$, put $b_{i + 1}$ in the place of each $b_i$, and subtract 1.

1. Show that this sequence also reaches 0.
2. How many steps does it take from 3 if $b_i = 2$ for all $i$? And if $b_i = 2^{i + 1}$?
3. An opponent chooses the bases. Is there a bound for the number of steps from 3 that holds for all his choices?
:::

::: exercise exr:indp-hardy-omega-one {level=2}

1. Write down all states (code and number) of the walk that computes $H_{\omega + 1}(2)$. Mark the states that belong to terms of the Goodstein sequence from 3. Which state is left over, and why?
2. Let $a, c < b$ and $m = a b + c$. Show that the last base of the sequence from $m$ in base $b$ is $2^a (b + c + 1) - 1$.
3. Find the number of steps of the sequence from 99 in base 10.
:::

::: exercise exr:indp-star-hydra {level=2}
A star hydra has $c \ge 1$ necks at the root, and each neck has one head. So its ordinal is $\omega \cdot c$. The battle begins at stage 1.

1. Hercules cuts the heads on the necks at the stages $n_1 < n_2 < \dots < n_c$. Show that the battle takes $2c + n_1 + n_2 + \dots + n_c$ steps, no matter what he does at the other stages.
2. Find the shortest battle and the longest battle. Show that the longest one has $3 \cdot 2^c - 3$ steps.
:::

::: exercise exr:indp-stupid {level=2}
Hercules fights against the hydra $\omega^2$ from stage 1 and wants to win as late as possible.

1. Find all lengths that a battle can have, and a strategy for the longest one.
2. Now the battle begins at stage $s \ge 1$. Find formulas for the shortest and the longest battle. Which of the two grows like a polynomial in $s$?
:::

::: exercise exr:indp-embedding {level=2}
We use the embeddings of @sec:indp-outlook and the ordinals @eq:indp-hydra-ordinal for finite rooted trees.

1. Let $S$ be embeddable in $T$. Show that the ordinal of $S$ is at most the ordinal of $T$.
2. Give two trees $S$ and $T$ such that $S$ has a smaller ordinal than $T$ and is not embeddable in $T$.
3. Conclude that no hydra of a battle is embeddable in a later hydra of the same battle.
:::

::: exercise exr:indp-finite-ramsey {level=2}

1. Prove the finite theorem of Ramsey from @thm:indp-ramsey. It says: for all $k, c \ge 1$ and all $m$ there is an $N$ such that each colouring of the $k$-subsets of $\{1, \dots, N\}$ with $c$ colours has a homogeneous set with $m$ members.
2. Prove it from the principle of Paris and Harrington in one line.
:::

::: exercise exr:indp-pigeonhole-formulas {level=2}
Let $A(x)$ and $F(x, i)$ be formulas of arithmetic. We write $\mathrm{Unb}_x \, B(x)$ for $\forall y \, \exists x > y \; B(x)$. Show that $\mathsf{PA}$ proves
$$ \forall c \, \Bigl( \mathrm{Unb}_x \, A(x) \wedge \forall x \, \bigl( A(x) \rightarrow \exists i < c \; F(x, i) \bigr) \rightarrow \exists i < c \; \mathrm{Unb}_x \, \bigl( A(x) \wedge F(x, i) \bigr) \Bigr) . $$
This is @thm:indp-ramsey for $k = 1$, with formulas in the place of sets. For which formula do you use induction?
:::

::: exercise exr:indp-smallest-member {level=2}
In the principle of Paris and Harrington the size of $H$ is compared with the smallest member of $H$. We try other conditions in the place of $|H| \ge \min H$.

1. Show that the principle becomes false with the condition $|H| \ge \max H$.
2. Let $f \colon \mathbb{N} \to \mathbb{N}$ be any function. Show that the principle remains true with the condition $|H| \ge f(\min H)$.
3. Is it true with the condition that $|H|$ is at least the second smallest member of $H$?
4. Which condition gives the finite theorem of Ramsey?
:::

::: exercise exr:indp-good-colourings {level=2 compute=true}
We call a colouring of the pairs of $\{2, \dots, 7\}$ with two colours *bad* if it has no relatively large homogeneous set with at least three members.

1. Write a program that finds all bad colourings. How many are there?
2. Look at the list. What do the bad colourings have in common?
3. Prove your answer to part 2 by hand.
:::

::: exercise exr:indp-lean-values {level=2 lean=true}
Define the bump $B_b(m)$ and the Goodstein sequence in Lean. Let Lean check the first eight terms of the sequence from 4 and the complete sequence from 3. Then prove that $B_b(m) = m$ for $m < b$.
:::

::: exercise exr:indp-square-by-hand {level=3}
We follow the sequence from 4 without a computer and without the Hardy hierarchy. Let $\gamma$ be an ordinal such that the sums below are normal.

1. A term in base $x$ has the ordinal $\gamma + \omega$. Show that the ordinal $\gamma$ comes in base $2x + 1$.
2. A term in base $x$ has the ordinal $\gamma + \omega \cdot e$ with $e < x$. In which base does $\gamma$ come?
3. A term in base $x$ has the ordinal $\gamma + \omega^2$. Show that $\gamma$ comes in base $2^{x + 1} (x + 1) - 1$.
4. Go from $26$ in base 3 to the ordinals $\omega^2 \cdot 2 + \omega$, $\omega^2 \cdot 2$, $\omega^2$ and $0$, and find the four bases.
:::

::: exercise exr:indp-ph-pairs {level=3}
Show that $\mathsf{PA}$ proves the principle of Paris and Harrington for pairs, with one proof for all $c$, $m$ and $n$. Work in $\mathsf{PA}$ and suppose that for certain $c$, $m$ and $n$ there is no $N$ with $[n, N] \to_* (m)^2_c$.

1. Define with a formula a colouring $F$ of all pairs of numbers from $n$ on, such that each restriction to $\{n, \dots, N\}$ is bad.
2. The proof of @thm:indp-ramsey for $k = 2$ chooses infinite sets $X_i$. Show that a finite list of numbers is enough to describe $X_i$. Define the sequence of the $x_i$ and $c_i$ with a formula.
3. Finish the proof. Which sentence that is not provable in $\mathsf{PA}$ would you get if the same method worked for all $k$ with one proof?
:::

::: exercise exr:indp-ph-goodstein {level=4 source=ketonen1981}
We show in $\mathsf{PA}$: the principle of Paris and Harrington implies that each Goodstein sequence ends. The idea of colouring descending sequences of ordinals in this way comes from the work of Ketonen and Solovay. Work in $\mathsf{PA}$ and use the function signs $B$, $G$ and $\hat{o}$ of @sec:indp-goodstein.

1. Let $b \ge 2$. Show: if $m \le m'$, then $G(b, m, j) \le G(b, m', j)$ for all $j$.
2. Let $E(n, d)$ be the number that has the hereditary form $e_d$ in base $n$. Suppose that for some $n \ge 2$ and $d \ge 1$ the sequence from $E(n, d)$ in base $n$ never reaches 0. Read the proof of @lem:indp-colouring for a finite part of this sequence, with the bases $n + 1, \dots, M$. Which inductions does it use? Where does it use that codes are well-ordered?
3. Apply the principle and get a contradiction. So $\mathsf{PA}$ with the principle as an axiom proves that all sequences from $E(n, d)$ in base $n$ end.
4. Conclude the sentence @eq:indp-goodstein. This gives a second proof that $\mathsf{PA}$ does not prove the principle.
:::
