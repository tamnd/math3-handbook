---
title: How many codes are short?
---

There are infinitely many codes below $\omega$, and infinitely many between $\omega$ and $\omega \cdot 2$. The order says nothing about the length of a name. The code of the number 1000 has a thousand signs $\omega$, and $\omega^{\omega^\omega}$ has four and stands far above it. In this section we measure the length. The measure will give us finite sets of codes, and with finite sets we can count.

## The norm

::: definition def:onot-norm (Norm of a code) {lean="none: planned in math3-lean with an own type of codes"}
The **norm of an ordinal notation** $\alpha$ is the number $N(\alpha)$ of signs $\omega$ in $\alpha$, when $\alpha$ is written without short forms:
$$ N(0) = 0, \qquad N(\omega^{\alpha_1} + \dots + \omega^{\alpha_k}) = k + N(\alpha_1) + \dots + N(\alpha_k) . $$ {#eq:onot-norm}
:::

So $N(1) = N(\omega^0) = 1$ and $N(n) = n$. Further $N(\omega) = 1 + N(1) = 2$, and $N(\omega^2) = 1 + N(2) = 3$, and $N(\omega^\omega) = 1 + N(\omega) = 3$. For the two codes of @ex:onot-compare we get
$$ N(\omega^{\omega^2 + 1} + \omega^3) = (1 + 4) + (1 + 3) = 9, \qquad N(\omega^{\omega^2 + 1} + \omega^2 \cdot 5) = 5 + 5 \cdot 3 = 20 . $$
The smaller code has the larger norm. The norm does not respect the order, and it is not meant to.

## Codes and trees

In @fig:onot-codes each vertex except the root stands for one sign $\omega$. So a code of norm $n$ is a tree with $n + 1$ vertices. Is each tree a code? The branches of a code are in falling order. A rooted tree of combinatorics has no order among its branches. Such trees are called unlabelled rooted trees: two of them are the same if one becomes the other by a change of the order of the branches (D2, @sec:smb-trees). We can sort the branches, and we can do this in one way only.

::: proposition prop:onot-trees (Codes are rooted trees) {lean="none: Mathlib has no unlabelled rooted trees"}
Let $t_n$ be the number of codes of norm $n$.

1. The codes of norm $n$ correspond one to one to the unlabelled rooted trees with $n + 1$ vertices.
2. $t_0 = 1$, and for $n \ge 1$
$$ t_n = \sum \; \binom{t_0 + i_1 - 1}{i_1} \binom{t_1 + i_2 - 1}{i_2} \cdots \binom{t_{n - 1} + i_n - 1}{i_n} , $$ {#eq:onot-trees}
where the sum is over all numbers $i_1, \dots, i_n \ge 0$ with $1 \cdot i_1 + 2 \cdot i_2 + \dots + n \cdot i_n = n$.
3. For each $n$ there are only finitely many codes of norm at most $n$.
:::

::: proof

1. Let $\alpha$ have the exponents $\alpha_1, \dots, \alpha_k$. Its tree is a root whose branches carry the trees of $\alpha_1, \dots, \alpha_k$. We show by induction on the norm that the tree has $N(\alpha) + 1$ vertices. It has $1$ vertex for the root and $N(\alpha_i) + 1$ vertices for each branch, together $1 + k + N(\alpha_1) + \dots + N(\alpha_k) = 1 + N(\alpha)$. We show by induction on the number of vertices that each unlabelled rooted tree belongs to exactly one code. Such a tree is given by the finite multiset of its branches: the list of the branches without regard to their order. By the hypothesis each branch belongs to exactly one code, so the tree is given by a finite multiset of codes. Codes are linearly ordered, so a multiset of codes has exactly one list in which they do not go up. This list is the list of the exponents of one code.
2. A code of norm $n \ge 1$ is given by the multiset of its exponents. Let $i_j$ be the number of exponents of norm $j - 1$, counted as often as they occur. Each of them gives $j$ to the norm of the sum, so $1 \cdot i_1 + 2 \cdot i_2 + \dots + n \cdot i_n = n$. For given $i_j$, one chooses for each $j$ a multiset of $i_j$ codes among the $t_{j - 1}$ codes of norm $j - 1$. There are $\binom{t_{j - 1} + i_j - 1}{i_j}$ such multisets (@thm:stars-and-bars).
3. Each $t_n$ is finite by part 2 and induction on $n$.
:::

@eq:onot-trees gives the numbers one after another. For $n = 4$ the five possible sums are $4 = 1 + 1 + 1 + 1$ with one choice, $2 + 1 + 1$ with one, $2 + 2$ with one, $3 + 1$ with $t_2 = 2$ choices, and $4$ with $t_3 = 4$ choices. Together there are nine. The program of @sec:onot-computing lists all codes, and it finds

| Norm $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Codes of norm $n$ | 1 | 1 | 2 | 4 | 9 | 20 | 48 | 115 | 286 |

D2 counts rooted trees in another way, by an equation for their generating function (@thm:smb-rooted-trees), and gets the same numbers. They are also in the encyclopedia of integer sequences [@oeisa000081].

::: example ex:onot-nine-codes (The nine codes of norm 4)
In increasing order they are
$$ 4, \quad \omega + 2, \quad \omega \cdot 2, \quad \omega^2 + 1, \quad \omega^3, \quad \omega^\omega + 1, \quad \omega^{\omega + 1}, \quad \omega^{\omega^2}, \quad \omega^{\omega^\omega} . $$
@fig:onot-trees shows their trees. The smallest code of norm $n$ is the number $n$, a root with $n$ branches. Written without short forms, the largest is a tower of $n$ signs $\omega$, a path.
:::

::: figure fig:onot-trees {fig=f13-onot-trees width=1.0}
The nine codes of norm 4 in increasing order, with their trees. Each tree has five vertices. The root is the vertex at the bottom, and the branches fall from left to right.
:::

## Short codes bound long walks

A sequence of codes that goes down from $\omega$ can be as long as we want, because the second member can be any number. If the members must be short, the length has a bound that we know in advance. Let $\alpha_0 > \alpha_1 > \dots > \alpha_s$ be codes with $N(\alpha_i) \le n$ for each $i$. They are different, so there are at most $t_0 + t_1 + \dots + t_n$ of them. For $n = 5$ there are at most $1 + 1 + 2 + 4 + 9 + 20 = 37$, and all 37 codes of norm at most 5 in falling order are such a sequence.

In Chapter 5 the bound for the norm may grow slowly along the sequence, for example $N(\alpha_i) \le n + i$. Then the sequences still have a largest possible length. For codes below $\varepsilon_0$ this length, as a function of $n$, grows faster than every function that Peano arithmetic can prove to be total.

::: check chk:onot-norm

1. Compute $N(\omega^{\omega \cdot 2} \cdot 3 + \omega + 4)$.
2. Which codes of norm 3 are there, and which trees do they have?
3. Is $N(\alpha + \beta) = N(\alpha) + N(\beta)$ for the ordinary sum?
:::
