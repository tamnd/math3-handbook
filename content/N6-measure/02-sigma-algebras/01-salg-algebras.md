---
title: Which sets to measure
---

Chapter 1 showed that no length on all subsets of $\mathbb{R}$ obeys the three rules of Lebesgue. So a measure gives a size only to some sets. This section asks which families of sets are good enough: if we can measure some sets, which other sets should we then be able to measure?

## A worked case

Look again at the set $X = \{1, 2, \dots, 8\}$ of @fig:salg-opening, cut into the three cells $A = \{1, 2, 3\}$, $B = \{4, 5\}$ and $C = \{6, 7, 8\}$. An observer sees only the cell of a point, not the point. She can say whether a point lies in $\{1, 2, 3, 4, 5\}$: it does if the cell is $A$ or $B$. She cannot say whether it lies in $\{1, 2\}$, since the points $2$ and $3$ lie in the same cell. The sets that she can decide are the unions of cells. There are $2^3 = 8$ of them, one for each choice of cells:
$$ \emptyset, \quad A, \quad B, \quad C, \quad A \cup B, \quad A \cup C, \quad B \cup C, \quad X . $$
The right panel of @fig:salg-opening draws them, with a line from each set up to each set that has one more cell.

This family contains $X$. The complement of a union of cells is the union of the other cells, and a union of unions of cells is a union of cells. In words: if the observer can decide $E$ and $F$, she can decide $E^c$ and $E \cup F$. These are the rules of the next definition.

## Algebras and σ-algebras

Let $X$ be a set. For $E \subseteq X$ we write $E^c = X \setminus E$ for the complement of $E$ in $X$.

::: definition def:salg-algebra (Algebra of sets)
A family $\mathcal{A}$ of subsets of a set $X$ is an **algebra of sets** on $X$ if

1. $X \in \mathcal{A}$;
2. $E^c \in \mathcal{A}$ whenever $E \in \mathcal{A}$;
3. $E \cup F \in \mathcal{A}$ whenever $E, F \in \mathcal{A}$.
:::

From the three rules follow others. The empty set $\emptyset = X^c$ is in $\mathcal{A}$. By induction, a finite union $E_1 \cup \dots \cup E_n$ of members is a member. By the laws of De Morgan, $E \cap F = (E^c \cup F^c)^c$, so finite intersections are members, and so is $E \setminus F = E \cap F^c$.

The limits of Chapter 1 need more. The set $\{f > 0\}$ of a limit $f = \lim f_n$ is built from countably many sets $\{f_n > t\}$, and the Lebesgue sums of a function need its level sets for countably many levels. So we ask for countable unions.

::: definition def:salg-sigma-algebra (σ-algebra)
A family $\mathcal{A}$ of subsets of a set $X$ is a **σ-algebra** on $X$ if

1. $X \in \mathcal{A}$;
2. $E^c \in \mathcal{A}$ whenever $E \in \mathcal{A}$;
3. $\bigcup_{n=1}^\infty E_n \in \mathcal{A}$ whenever $E_1, E_2, \dots \in \mathcal{A}$.

The pair $(X, \mathcal{A})$ is then a **measurable space**, and the members of $\mathcal{A}$ are the **measurable sets** of $(X, \mathcal{A})$.
:::

The letter σ stands for "sum", the old word for union, as in the $\sigma$ of $\sum$. A σ-algebra is an algebra: take $E_1 = E$, $E_2 = F$ and $E_n = \emptyset$ for $n \ge 3$. A countable intersection is a member, since $\bigcap_n E_n = \left(\bigcup_n E_n^c\right)^c$. A finite algebra is a σ-algebra, since a sequence of its members takes only finitely many values, and so its union is a finite union.

Countable unions and intersections give the sets that limits need. Here is one that later chapters use. Let $E_1, E_2, \dots$ be measurable. A point $x$ lies in infinitely many of the $E_n$ exactly when for each $n$ there is a $k \ge n$ with $x \in E_k$. So
$$ \{x : x \in E_k \text{ for infinitely many } k\} = \bigcap_{n=1}^\infty \bigcup_{k=n}^\infty E_k , $$
and this set is measurable. So is the set $\bigcup_n \bigcap_{k \ge n} E_k$ of the points that lie in all $E_k$ from some index on.

## Examples

::: example ex:salg-examples (Four σ-algebras)
Let $X$ be a set.

1. The [[power-set|power set]] $\mathcal{P}(X)$, the family of all subsets of $X$, is a σ-algebra. It is the largest one on $X$.
2. The family $\{\emptyset, X\}$ is a σ-algebra, the smallest one on $X$.
3. Let $X$ be the disjoint union of countably many cells $P_1, P_2, \dots$. The unions $\bigcup_{i \in I} P_i$, one for each set $I$ of indices, form a σ-algebra. The complement of such a union is the union over the other indices, and a union of such unions is the union over the union of the index sets. The family of @fig:salg-opening is the case of three cells.
4. The family of the sets $E \subseteq X$ such that $E$ or $E^c$ is [[countable-set|countable]] is a σ-algebra. It contains $X$, whose complement $\emptyset$ is countable, and it is closed under complements, since the rule is the same for $E$ and $E^c$. Let $E_1, E_2, \dots$ be members. If all are countable, then so is their union (@prop:card-countable-union). If some $E_m^c$ is countable, then $\left(\bigcup_n E_n\right)^c \subseteq E_m^c$ is countable.
:::

When $X$ is countable, the fourth family is the power set. When $X = \mathbb{R}$ it is much smaller: the interval $[0, 1]$ is not in it, since $[0, 1]$ and its complement are both uncountable.

Now an algebra that is not a σ-algebra. Let $X = (0, 1]$, and let $\mathcal{E}$ be the family of the finite unions of intervals $(a, b]$ with $0 \le a \le b \le 1$, where $(a, a] = \emptyset$.

::: proposition prop:salg-intervals-algebra (The finite unions of intervals)
The family $\mathcal{E}$ is an algebra on $(0, 1]$. It is not a σ-algebra.
:::

::: proof
The set $(0, 1]$ is in $\mathcal{E}$, and finite unions of members are finite unions of intervals. The intersection of two intervals $(a, b]$ and $(c, d]$ is the interval $(\max(a, c), \min(b, d)]$, or empty, so the intersection of two members of $\mathcal{E}$ is again a finite union of intervals. The complement of $(a, b]$ is $(0, a] \cup (b, 1]$, a member. So the complement of $(a_1, b_1] \cup \dots \cup (a_n, b_n]$ is the intersection of $n$ members, a member. So $\mathcal{E}$ is an algebra.

For $k \ge 1$ let $E_k = \left(\frac1{2k+1}, \frac1{2k}\right]$. These intervals are disjoint, and between $E_{k+1}$ and $E_k$ lies the gap $\left(\frac1{2k+2}, \frac1{2k+1}\right]$, as in @fig:salg-not-sigma. Suppose that $U = \bigcup_k E_k$ were a union of $n$ intervals $I_1, \dots, I_n$. Each $I_j$ lies in $U$ and so does not meet a gap, so each $I_j$ lies in one $E_k$. Then the $n$ intervals meet at most $n$ of the sets $E_k$, and they do not cover $U$. So $U \notin \mathcal{E}$.
:::

::: figure fig:salg-not-sigma {fig=n6-salg-not-sigma width=0.9}
The unions $E_1 \cup \dots \cup E_n$ of the intervals $E_k = \left(\frac1{2k+1}, \frac1{2k}\right]$ for $n = 1, 2, 3, 6$, and at the bottom the union of all of them. Each finite union is a member of the algebra $\mathcal{E}$. The full union has infinitely many pieces that pile up at $0$, and no finite list of intervals gives it.
:::

So countable additivity, the rule that limits need, cannot even be stated for all sequences in $\mathcal{E}$. Chapter 3 extends length from $\mathcal{E}$ to a σ-algebra. The next section finds the smallest σ-algebra that contains a given family, such as $\mathcal{E}$.

::: check chk:salg-algebras
1. Let $X = \{1, 2, 3, 4\}$. Is $\{\emptyset, \{1\}, \{2, 3, 4\}, X\}$ an algebra? Is $\{\emptyset, \{1\}, \{2\}, X\}$?
2. Show that an algebra $\mathcal{A}$ is a σ-algebra if it is closed under unions of increasing sequences $E_1 \subseteq E_2 \subseteq \dots$.
3. Let $X = \mathbb{N}$. Is the family of the finite sets and their complements an algebra? Is it a σ-algebra?
:::
