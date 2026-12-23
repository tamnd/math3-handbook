---
title: The lemma of Sauer and Shelah
---

Above the VC dimension $d$ the growth function is less than $2^N$. It could still be $2^N - 1$. In fact it is at most a polynomial of degree $d$ in $N$, and the reason is a count of shattered sets.

::: lemma lem:vcu-pajor (Pajor's lemma) {lean="none: Mathlib has it as Finset.card_le_card_shatterer; the tie is planned"}
Let $\mathcal{A}$ be a class of subsets of a finite set $F$. Then $\mathcal{A}$ shatters at least $\lvert \mathcal{A} \rvert$ subsets of $F$.
:::

The proof is an induction on the size of $F$. Take a point $x \in F$. Split $\mathcal{A}$ into the members without $x$ and the members with $x$, and take $x$ away from the latter. Both parts are classes of subsets of $F \setminus \{x\}$. If both parts shatter the same set $B$, then $\mathcal{A}$ shatters $B$ and $B \cup \{x\}$. So nothing is lost in the sum of the two counts. @exr:vcu-pajor asks for the details.

::: theorem thm:vcu-sauer (Sauer-Shelah lemma) {lean="none: Mathlib has the first bound for finite families as Finset.card_shatterer_le_sum_vcDim; the tie is planned"}
Let $\mathcal{A}$ have the finite VC dimension $d$. Then for every $N \ge 1$
$$ \Pi(N) \le \sum_{k=0}^d \binom Nk , \qquad \text{and} \qquad \Pi(N) \le \Big( \frac{eN}{d} \Big)^d \quad \text{if } N \ge d \ge 1 . $$ {#eq:vcu-sauer}
:::

::: proof
Let $x_1, \ldots, x_N \in S$, and let $F$ be the set of these points, with $m \le N$ members. The number of vectors $(\mathbf{1}_A(x_i))_{i \le N}$ is the number of sets $A \cap F$. By @lem:vcu-pajor the class of these sets shatters at least as many subsets of $F$. A subset that this class shatters is also shattered by $\mathcal{A}$, so it has at most $d$ points. There are $\sum_{k \le d} \binom mk \le \sum_{k \le d} \binom Nk$ subsets with at most $d$ points (@thm:choose-counts-subsets).

For the second bound let $N \ge d \ge 1$. Since $d/N \le 1$, we have $1 \le (N/d)^d (d/N)^k$ for $k \le d$. So
$$ \sum_{k=0}^d \binom Nk \le \Big( \frac Nd \Big)^d \sum_{k=0}^N \binom Nk \Big( \frac dN \Big)^k = \Big( \frac Nd \Big)^d \Big( 1 + \frac dN \Big)^N \le \Big( \frac{eN}{d} \Big)^d . $$ {#eq:vcu-binomial}
:::

So $\Pi(N)$ is $2^N$ for all $N$, or it is at most a polynomial in $N$. There is nothing between. This is the **Sauer-Shelah lemma**. The first bound cannot be improved: the class of all sets with at most $d$ points of an infinite set has the dimension $d$ and equality for every $N$.

For a special class the growth function can be smaller. We count the subsets that half-planes cut out of $N$ points of the plane in general position, that is, with no three on a line.

::: example ex:vcu-count (Half-planes)
Let $c(N)$ be this number, with $c(1) = 2$. Add a point $p$ to $N$ points so that the position stays general. A subset $B$ of the old points gives two subsets of the new ones exactly when half-planes cut out both $B$ and $B \cup \{p\}$. This happens exactly when a line through $p$, and through none of the old points, has $B$ on one side and the other old points on the other side. (Let $f$ and $g$ be the functions $\langle a, x \rangle - b$ of the two half-planes, without zeros at the points. Some weighted mean of $f$ and $g$ is $0$ at $p$, and it has the same signs as $f$ and $g$ at the old points.)

Turn a directed line around $p$ once. It passes each of the $N$ old points twice, at $2N$ different directions. Between them there are $2N$ arcs. They have $2N$ different sets on the left side. Indeed, one of the two ways from an arc to another is at most half a turn. It passes a point only once, and this point is on the left for only one of the two arcs. So $c(N + 1) = c(N) + 2N$ and
$$ c(N) = N^2 - N + 2 = 2 \sum_{k=0}^2 \binom{N-1}{k} . $$ {#eq:vcu-count}
For $N = 3, 4, 10$ this is $8$, $14$ and $92$. The bound of @thm:vcu-sauer with $d = 3$ gives $8$, $15$ and $176$. The two subsets of four points that are missing are the full dots and the open dots of @fig:vcu-four-points.
:::

@fig:vcu-growth compares these numbers.

::: figure fig:vcu-growth {fig=p8-vcu-growth width=0.75}
The number $2^N$ of all subsets, the bound $\sum_{k \le 3} \binom Nk$ and the number $c(N) = N^2 - N + 2$ for half-planes, for $N \le 20$, on a logarithmic scale. The three are equal up to $N = 3$. At $N = 20$ they are $1{,}048{,}576$, $1{,}351$ and $382$.
:::

In dimension $n$ the count is $2 \sum_{k \le n} \binom{N-1}{k}$. Thomas Cover derived it for linear rules of decision [@cover1965].

::: check chk:vcu-sauer
1. A class has $\Pi(10) = 200$. What is the least possible VC dimension?
2. Write down the $8$ sets with at most one point in $F = \{1, \ldots, 7\}$. How many subsets of $F$ does this class shatter?
3. Let $\mathcal{A}$ have the dimension $5$. Is $\Pi(6) = 63$ possible? And $\Pi(7) = 127$?
:::
