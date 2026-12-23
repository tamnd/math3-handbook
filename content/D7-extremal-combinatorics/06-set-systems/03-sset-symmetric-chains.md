---
title: Symmetric chains
---

A set in the middle level has more information than a number. In this section we place all $2^n$ subsets into as many chains as the middle level has members. This proves Sperner's bound again, since a Sperner family takes at most one set from each chain. It also gives more: the chains can be replaced by other classes of sets, and then the same count solves a problem on sums of vectors.

::: definition def:sset-symmetric-chain (Symmetric chain)
Let $n \ge 0$ and $0 \le r \le n/2$. A *symmetric chain* in $\mathcal{P}([n])$ is a sequence of sets $A_r \subset A_{r+1} \subset \dots \subset A_{n-r}$ with $\lvert A_i \rvert = i$ for each $i$. A **symmetric chain decomposition** of $\mathcal{P}([n])$ is a partition of $\mathcal{P}([n])$ into symmetric chains.
:::

A symmetric chain skips no size, and it starts as far below the middle as it ends above it. If $n$ is even, it can consist of one set of size $n/2$. Since $r \le \lfloor n/2 \rfloor \le n - r$, each symmetric chain contains exactly one set of size $\lfloor n/2 \rfloor$. So each symmetric chain decomposition has exactly $\binom{n}{\lfloor n/2 \rfloor}$ chains.

::: theorem thm:sset-symmetric-chains (De Bruijn, Tengbergen and Kruyswijk)
For each $n \ge 0$ the family $\mathcal{P}([n])$ has a symmetric chain decomposition. It has $\binom{n}{\lfloor n/2 \rfloor}$ chains.
:::

::: proof
We use induction on $n$. For $n = 0$ the one set $\emptyset$ is a symmetric chain. Assume that we have a decomposition for $n$, and write $x = n + 1$ for the new element. From each chain $A_r \subset \dots \subset A_{n-r}$ we make two sequences:
$$ A_r \subset A_{r+1} \subset \dots \subset A_{n-r} \subset A_{n-r} \cup \{x\} \quad \text{and} \quad A_r \cup \{x\} \subset \dots \subset A_{n-r-1} \cup \{x\} . $$ {#eq:sset-two-chains}
If $r = n - r$, the second sequence is empty, and we leave it out.

*The new sequences are symmetric chains.* The sizes in the first one run from $r$ to $n - r + 1 = (n+1) - r$. The sizes in the second one run from $r + 1$ to $n - r = (n + 1) - (r + 1)$. In both, neighbors differ by one element.

*They form a partition.* A subset of $[n+1]$ without $x$ is some $A_i$ in exactly one old chain, and it occurs once, in the first sequence of this chain. A subset with $x$ has the form $A_i \cup \{x\}$ with exactly one $A_i$. It occurs in the first sequence if $i = n - r$, and in the second one otherwise.

The number of chains was found before the theorem.
:::

::: example ex:sset-six-chains (The six chains for $n = 4$)
For $n = 3$ the construction gives the three chains
$$ \emptyset \subset 1 \subset 12 \subset 123, \quad 2 \subset 23, \quad 3 \subset 13 , $$
where $12$ is short for $\{1, 2\}$. Each of them gives two chains for $n = 4$:
$$ \begin{aligned} & \emptyset \subset 1 \subset 12 \subset 123 \subset 1234, & & 4 \subset 14 \subset 124, \\ & 2 \subset 23 \subset 234, & & 24, \\ & 3 \subset 13 \subset 134, & & 34 . \end{aligned} $$
These are $5 + 3 + 3 + 3 + 1 + 1 = 16$ sets. @fig:sset-chains shows the six chains. Each of them passes through one pair.
:::

::: figure fig:sset-chains {fig=d7-sset-chains width=1}
The six symmetric chains of $\mathcal{P}([4])$ from @ex:sset-six-chains are the thick vertical lines. The thin lines are the other inclusions of @fig:sset-opening, and the pairs are marked. In each level the sets have a new order, so that no two chains cross. A Sperner family has at most one member on each chain, so at most 6 members.
:::

How many chains of each length are there? In a decomposition for $n$ every set of size $r \le n/2$ is in a chain that starts at size $r$ or before. So exactly
$$ \binom{n}{r} - \binom{n}{r-1} \quad \text{chains have } n + 1 - 2r \text{ members} $$ {#eq:sset-chain-lengths}
for $0 \le r \le n/2$, where $\binom{n}{-1} = 0$. For $n = 4$ these numbers are $1, 3, 2$ for the lengths $5, 3, 1$.

## Sums that lie close together

Take $n$ real numbers $x_1, \dots, x_n$ with $x_i \ge 1$. They have $2^n$ sums $\sum_{i \in S} x_i$, one for each $S \subseteq [n]$. How many of these sums can lie in an open interval of length 1? J. E. Littlewood and A. C. Offord needed a bound of this kind for their work on the roots of random polynomials. P. Erdős saw that Sperner's theorem gives the best one. If $S \subset T$ are different sets, then their sums differ by at least 1, so they are not both in the interval. So the sets whose sums lie in the interval form a Sperner family, and there are at most $\binom{n}{\lfloor n/2 \rfloor}$ of them.

::: example ex:sset-five-sums (Five numbers)
For five numbers that are at least 1 there are 32 sums, and an open interval of length 1 contains at most $\binom{5}{2} = 10$ of them, counted for each set. The numbers $1, 1.1, 1.2, 1.3, 1.4$ reach the bound: the ten sums of two numbers are between $2.1$ and $2.7$. For the numbers $1, 1.3, 1.4, 1.7, 1.9$ the best interval has 8 sums. @fig:sset-littlewood-offord shows both lists.
:::

::: figure fig:sset-littlewood-offord {fig=d7-sset-littlewood-offord width=1}
The 32 sums of five numbers on the line, with equal sums stacked. (a) For $1, 1.1, 1.2, 1.3, 1.4$ the open interval from $1.9$ to $2.9$ contains the 10 sums of two numbers and no other sum. (b) For $1, 1.3, 1.4, 1.7, 1.9$ the open interval from $4.05$ to $5.05$ contains 8 sums: $4.1, 4.2, 4.3, 4.4, 4.6, 4.6, 4.9, 5$. No open interval of length 1 contains more.
:::

For vectors in the plane the argument of Erdős fails. If $S \subset T$, the extra vectors can cancel, and the two sums can be equal. But the bound stays true in every dimension. The proof of D. J. Kleitman replaces chains by classes in which every two sums are far apart, and it copies the induction in @eq:sset-two-chains.

::: theorem thm:sset-littlewood-offord (Erdős; Kleitman)
Let $d \ge 1$ and $n \ge 1$, and let $v_1, \dots, v_n \in \mathbb{R}^d$ be vectors with length $\lvert v_i \rvert \ge 1$. For $S \subseteq [n]$ let $v_S = \sum_{i \in S} v_i$. Then each open ball of diameter 1 contains $v_S$ for at most $\binom{n}{\lfloor n/2 \rfloor}$ of the $2^n$ sets $S$. This bound is the best possible.
:::

The plan: we split $\mathcal{P}([n])$ into $\binom{n}{\lfloor n/2 \rfloor}$ classes such that the sums of two different sets in the same class have distance at least 1. An open ball of diameter 1 then takes at most one set from each class.

::: proof
Call a class $\{S_1, \dots, S_s\}$ of different subsets of $[n]$ *spread* if $\lvert v_{S_i} - v_{S_j} \rvert \ge 1$ for all $i \ne j$. A class with one set is spread.

*The induction.* We claim that for each $n \ge 0$ the family $\mathcal{P}([n])$ has a partition into spread classes, and that the list of the sizes of these classes is the same as the list of the lengths of the chains in @thm:sset-symmetric-chains. For $n = 0$ there is one class with one set. Assume that the claim holds for $n$, let $x = n + 1$, and let $w = v_{n+1}$. Take a class with $s$ sets. Number its sets such that $S_s$ has the largest scalar product $\langle v_{S_i}, w \rangle$ among $i = 1, \dots, s$. We make the two classes
$$ \{ S_1, \dots, S_s, \; S_s \cup \{x\} \} \quad \text{and} \quad \{ S_1 \cup \{x\}, \dots, S_{s-1} \cup \{x\} \} . $$
For $s = 1$ the second class is empty, and we leave it out. As in the proof for chains, each subset of $[n+1]$ is in exactly one new class. A class of size $s$ gives classes of the sizes $s + 1$ and $s - 1$, exactly as a chain of length $s$ does. So the lists of sizes stay equal.

*The new classes are spread.* In the second class all sums are shifted by the same vector $w$, so the distances do not change. In the first class we compare $S_s \cup \{x\}$ with $S_i$, where $1 \le i \le s$:
$$ \langle v_{S_s} + w - v_{S_i}, \, w \rangle = \langle v_{S_s}, w \rangle - \langle v_{S_i}, w \rangle + \lvert w \rvert^2 \ge \lvert w \rvert^2 . $$
By the inequality of Cauchy and Schwarz the left side is at most $\lvert v_{S_s} + w - v_{S_i} \rvert \cdot \lvert w \rvert$. We divide by $\lvert w \rvert > 0$ and get $\lvert v_{S_s} + w - v_{S_i} \rvert \ge \lvert w \rvert \ge 1$.

*The bound.* So $\mathcal{P}([n])$ splits into $\binom{n}{\lfloor n/2 \rfloor}$ spread classes. Two points in an open ball of diameter 1 have a distance smaller than 1. So the ball contains $v_S$ for at most one set $S$ in each class.

*The bound is reached.* Let all $v_i$ be the same unit vector $u$, and let $m = \lfloor n/2 \rfloor$. The open ball of diameter 1 with center $m u$ contains $v_S$ for all $\binom{n}{m}$ sets $S$ with $m$ elements.
:::

::: pitfall pit:sset-closed-ball (Open and closed balls)
The ball must be open. Let all $v_i$ be the same unit vector $u$, with $n = 2m + 1$. The closed ball of diameter 1 around $(m + \frac{1}{2}) u$ contains the points $m u$ and $(m+1) u$. So it contains $v_S$ for $\binom{n}{m} + \binom{n}{m+1}$ sets, two times the bound of the theorem.
:::

The proof did not use that the numbers $v_S$ are sums over sets in a level or that they are ordered. The induction builds the classes from the vectors, and the classes change when the vectors change. The number of classes is the only thing that stays.

::: check chk:sset-symmetric-chains
1. How many symmetric chains does a decomposition for $n = 6$ have, and what are their lengths?
2. Why does @eq:sset-two-chains put $A_{n-r} \cup \{x\}$ at the end of the first sequence, and not at the end of the second one?
3. Real numbers $x_1, \dots, x_n$ with $\lvert x_i \rvert \ge 1$ may be negative. For how many choices of signs can $\pm x_1 \pm \dots \pm x_n$ lie in an open interval of length 2?
:::
