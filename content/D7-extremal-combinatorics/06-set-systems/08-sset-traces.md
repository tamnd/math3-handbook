---
title: Traces and the edges of the cube
---

The shifts $S_{ij}$ keep the size of each member. In this section we use a simpler compression, which removes elements. It gives a theorem on traces and a theorem on the edges of the cube.

## Shattered sets

The *trace* of a family $\mathcal{F}$ on a set $T$ is the family $\{ F \cap T : F \in \mathcal{F} \}$. It shows how much of $\mathcal{F}$ you can see through the window $T$.

::: definition def:sset-shattered (Shattered set)
A family $\mathcal{F}$ *shatters* a finite set $T$ if its trace on $T$ consists of all $2^{\lvert T \rvert}$ subsets of $T$. Then $T$ is a **shattered set** of $\mathcal{F}$.
:::

Every nonempty family shatters $\emptyset$. If $\mathcal{F}$ shatters $T$, it shatters each subset of $T$. A family with fewer than $2^d$ members shatters no set with $d$ elements. How many members force a shattered set of this size?

::: definition def:sset-down-shift (Down-shift)
Let $\mathcal{F}$ be a family of subsets of $[n]$ and $x \in [n]$. The *down-shift* $D_x(\mathcal{F})$ is the family that we get when each $A \in \mathcal{F}$ with $x \in A$ and $A \setminus \{x\} \notin \mathcal{F}$ is replaced by $A \setminus \{x\}$.
:::

::: lemma lem:sset-down-shift
Let $\mathcal{F}$ be a family of subsets of $[n]$ and $x \in [n]$.

1. $\lvert D_x(\mathcal{F}) \rvert = \lvert \mathcal{F} \rvert$.
2. If $D_x(\mathcal{F})$ shatters a set $T$, then $\mathcal{F}$ shatters $T$.
3. The number of pairs $\{A, A \cup \{y\}\}$ with $y \notin A$ and both sets in the family is not smaller for $D_x(\mathcal{F})$ than for $\mathcal{F}$.
:::

::: proof
For a set $B$ without $x$ call $B$ and $B \cup \{x\}$ a couple. A down-shift keeps the number of members in each couple. If there is one member, it becomes $B$. This proves Part 1.

*Part 2.* If $x \notin T$, both sets of a couple have the same trace on $T$, so the two families have the same trace. Let $x \in T$, and let $U \subseteq T$ with $x \in U$. There is a set $A \in D_x(\mathcal{F})$ with $A \cap T = U$. It contains $x$, so both sets of its couple are in $\mathcal{F}$. Their traces are $U$ and $U \setminus \{x\}$. Every subset of $T$ has one of these forms, so $\mathcal{F}$ shatters $T$.

*Part 3.* The pairs with $y = x$ are the couples with two members, and their number does not change. Now fix $y \ne x$ and a set $B$ without $x$ and $y$. Let $c$ be the number of members in the couple of $B$, and $c'$ the number in the couple of $B \cup \{y\}$. Between these couples there are two possible pairs with the element $y$. The family $\mathcal{F}$ has at most $\min(c, c')$ of them. The family $D_x(\mathcal{F})$ has exactly $\min(c, c')$, because in each couple the set without $x$ comes first.
:::

We apply down-shifts $D_1, \dots, D_n$ again and again, as long as the family changes. Each change lowers the sum of the sizes of the members, so the process stops. At the end $A \setminus \{x\} \in \mathcal{F}$ for all $x \in A \in \mathcal{F}$. So the final family is a [[down-set|down-set]] of $\mathcal{P}([n])$: with a set it contains all its subsets. A down-set shatters each of its members.

::: theorem thm:sset-sauer-shelah (Sauer; Shelah; Vapnik and Chervonenkis)
Let $\mathcal{F}$ be a family of subsets of $[n]$. Then $\mathcal{F}$ shatters at least $\lvert \mathcal{F} \rvert$ sets. So if $0 \le d \le n$ and
$$ \lvert \mathcal{F} \rvert > \sum_{i=0}^{d-1} \binom{n}{i} , $$ {#eq:sset-sauer}
then $\mathcal{F}$ shatters a set with $d$ elements. The bound in @eq:sset-sauer is the best possible.
:::

::: proof
Let $\mathcal{D}$ be the final family of the down-shifts. It has $\lvert \mathcal{F} \rvert$ members and shatters all of them. By Part 2 of @lem:sset-down-shift, $\mathcal{F}$ shatters them too. This is the first statement.

The sum in @eq:sset-sauer is the number of subsets of $[n]$ with fewer than $d$ elements. So one of the shattered sets has at least $d$ elements, and its subsets with $d$ elements are shattered. The family of all sets with fewer than $d$ elements shatters no set $T$ with $d$ elements, since $T$ is not in the trace on $T$. So the bound cannot be smaller.
:::

This is the **Sauer-Shelah lemma**. The largest size of a shattered set is called the *Vapnik-Chervonenkis dimension* of the family.

::: example ex:sset-twelve (Twelve subsets of a set with four elements)
Take any 12 subsets of $[4]$. Since $1 + 4 = 5 < 12$, some pair is shattered. Since $1 + 4 + 6 = 11 < 12$, some triple is shattered: three elements such that all 8 subsets occur as traces. With 11 subsets this can fail, for the family of all sets with at most two elements. No family of fewer than 16 sets shatters $[4]$.
:::

## Edges inside a set of vertices

The $n$-cube is the graph whose vertices are the subsets of $[n]$, where two sets are joined if they differ in one element. It has degree $n$. For a set $\mathcal{A}$ of vertices let $e(\mathcal{A})$ be the number of edges with both ends in $\mathcal{A}$. How large can $e(\mathcal{A})$ be for a given number of vertices? By Part 3 of @lem:sset-down-shift we need to look only at down-sets. @fig:sset-cube shows one step.

::: figure fig:sset-cube {fig=d7-sset-cube width=1}
A down-shift in the 3-cube. The vertices are the subsets of $\{1, 2, 3\}$, and the element 3 points up. (a) The set $\emptyset, 3, 12, 13, 23$ has 3 edges inside, drawn thick. (b) After $D_3$ the set is $\emptyset, 1, 2, 3, 12$ with 5 edges inside. The vertices $13$ and $23$ moved down. The vertex $3$ stays, because $\emptyset$ is in the set.
:::

::: theorem thm:sset-edge-isoperimetry (Edges inside a set)
Let $n \ge 1$, and let $\mathcal{A}$ be a nonempty set of vertices of the $n$-cube. Then
$$ e(\mathcal{A}) \le \tfrac{1}{2} \lvert \mathcal{A} \rvert \log_2 \lvert \mathcal{A} \rvert . $$ {#eq:sset-edges}
:::

::: proof
We use induction on $n$. For $n = 1$ the sizes 1 and 2 give $0 \le 0$ and $1 \le 1$. Let $n \ge 2$. Let $\mathcal{A}_0$ be the sets in $\mathcal{A}$ without $n$, and $\mathcal{A}_1$ the sets in $\mathcal{A}$ with $n$. Both lie in cubes of dimension $n - 1$. Let $a$ and $b$ be their sizes, and let $a \ge b$. The other case is the same with the names exchanged. Each vertex of $\mathcal{A}_1$ has at most one neighbor in $\mathcal{A}_0$, so
$$ e(\mathcal{A}) \le e(\mathcal{A}_0) + e(\mathcal{A}_1) + b \le \tfrac{1}{2} a \log_2 a + \tfrac{1}{2} b \log_2 b + b . $$
Here $b \log_2 b$ means 0 for $b = 0$. It is enough to show that
$$ g(b) = (a + b) \log_2 (a + b) - a \log_2 a - b \log_2 b - 2b \ge 0 \quad \text{for } 0 \le b \le a . $$ {#eq:sset-entropy}
We have $g(0) = 0$ and $g(a) = 2a (1 + \log_2 a) - 2a \log_2 a - 2a = 0$. The function $g$ is continuous, and for $0 < b < a$ its second derivative is $\frac{1}{\ln 2} \left( \frac{1}{a+b} - \frac{1}{b} \right) < 0$. So $g$ is concave, and it is not negative between its two zeros.
:::

If $\lvert \mathcal{A} \rvert = 2^r$, the bound is $r 2^{r-1}$. This is the number of edges of an $r$-cube, so a subcube of dimension $r$ reaches it. For the five vertices in @fig:sset-cube the bound is $\frac{5}{2} \log_2 5 \approx 5.8$, so 5 edges are the largest number.

The degrees give a bound for the edges that leave $\mathcal{A}$. The sum of the degrees is $n \lvert \mathcal{A} \rvert$, and each edge inside counts two times. So at least
$$ n \lvert \mathcal{A} \rvert - 2 e(\mathcal{A}) \ge \lvert \mathcal{A} \rvert \, (n - \log_2 \lvert \mathcal{A} \rvert) $$ {#eq:sset-edge-boundary}
edges join $\mathcal{A}$ to its complement. For half of all vertices this is $2^{n-1}$, the number of edges in one direction.

There is also a bound for vertices. Let $N(\mathcal{A})$ consist of $\mathcal{A}$ and all neighbors of its members.

::: theorem thm:sset-harper (Harper, stated without proof)
Let $0 \le r < n$, and let $\mathcal{A}$ be a set of vertices of the $n$-cube with at least $\sum_{i=0}^{r} \binom{n}{i}$ members. Then $N(\mathcal{A})$ has at least $\sum_{i=0}^{r+1} \binom{n}{i}$ members.
:::

The family of all sets with at most $r$ elements shows that this is the best possible. We do not prove this theorem here. L. H. Harper proved a stronger form for all sizes [@harper1966].

::: check chk:sset-traces
1. Which sets does the family $\{\emptyset, 1, 12, 123\}$ shatter? Compare their number with the number of members.
2. How many subsets of $[10]$ force a shattered set with 3 elements?
3. What does @eq:sset-edges say for a set of 6 vertices? Find 6 vertices of the 3-cube with 7 edges inside.
:::
