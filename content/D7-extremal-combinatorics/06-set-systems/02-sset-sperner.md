---
title: Antichains
---

A **Sperner family** is a family $\mathcal{F}$ of sets such that no member of $\mathcal{F}$ is a subset of another member. It is also called an [antichain]{.idx}, because its members cannot follow each other in a chain of inclusions. Each level $\binom{[n]}{k}$ is a Sperner family. So is the empty family, and so is each family with one member.

A *maximal chain* in $\mathcal{P}([n])$ is a sequence of sets
$$ \emptyset = C_0 \subset C_1 \subset \dots \subset C_n = [n] \quad \text{with } \lvert C_i \rvert = i \text{ for each } i . $$
It is the same thing as an order of the $n$ elements: the element number $i$ is the one in $C_i \setminus C_{i-1}$. So there are $n!$ maximal chains. The next inequality counts them in two ways.

::: theorem thm:sset-lym (Inequality of Lubell, Yamamoto and Meshalkin)
Let $n \ge 1$, and let $\mathcal{F}$ be a Sperner family of subsets of $[n]$. Then
$$ \sum_{F \in \mathcal{F}} \binom{n}{\lvert F \rvert}^{-1} \le 1 . $$ {#eq:sset-lym}
Equality holds exactly when every maximal chain contains a member of $\mathcal{F}$.
:::

::: proof
Let $F$ be a set with $k$ elements. A maximal chain through $F$ first adds the $k$ elements of $F$ in some order, and then the other $n - k$ elements in some order. So exactly $k! \, (n-k)!$ maximal chains contain $F$.

A chain cannot contain two members of $\mathcal{F}$, since one of them would be a subset of the other. So the sets of chains that belong to different members are disjoint, and together they have at most $n!$ chains:
$$ \sum_{F \in \mathcal{F}} \lvert F \rvert! \, (n - \lvert F \rvert)! \le n! . $$
We divide by $n!$ and get @eq:sset-lym. Equality means that no chain is left over.
:::

This is the **LYM inequality**, named after Lubell, Yamamoto and Meshalkin. @fig:sset-lym shows the maximal chains through two members of a Sperner family in $\mathcal{P}([4])$.

::: figure fig:sset-lym {fig=d7-sset-lym width=1}
Maximal chains in $\mathcal{P}([4])$, drawn as paths from $\emptyset$ to $[4]$. The sets $\{1, 2\}$ and $\{3\}$ do not contain each other. (a) The $2! \cdot 2! = 4$ chains through $\{1, 2\}$. (b) The $1! \cdot 3! = 6$ chains through $\{3\}$. No chain is in both pictures. Together they use 10 of the 24 chains, so $\frac{1}{6} + \frac{1}{4} = \frac{10}{24}$.
:::

There is a second proof, with the inequality for pairs of sets from D4. Let $F_1, \dots, F_h$ be the members of $\mathcal{F}$, and let $B_i = [n] \setminus F_i$. Then $F_i \cap B_j = \emptyset$ means $F_i \subseteq F_j$. In a Sperner family this happens exactly when $i = j$. So the pairs $(F_i, B_i)$ satisfy the hypothesis of @eq:fmm-lym. With $\lvert F_i \rvert + \lvert B_i \rvert = n$ this inequality is @eq:sset-lym. The proof in D4 takes a random order of the elements, and the event that $F_i$ comes before $B_i$ is the event that the chain of the order contains $F_i$. So both proofs are the same idea, but the inequality for pairs does not need a common ground set.

## The largest Sperner families

The number $\binom{n}{k}$ is largest for $k = \lfloor n/2 \rfloor$. For even $n$ this is the only place of the maximum. For odd $n$ the maximum occurs two times, for $k = \frac{n-1}{2}$ and $k = \frac{n+1}{2}$. In both cases the reason is that $\binom{n}{k+1}/\binom{n}{k} = \frac{n-k}{k+1}$ is larger than 1 for $k < \frac{n-1}{2}$, equal to 1 for $k = \frac{n-1}{2}$, and smaller than 1 for $k > \frac{n-1}{2}$.

::: theorem thm:sset-sperner (Sperner)
Let $n \ge 1$, and let $\mathcal{F}$ be a Sperner family of subsets of $[n]$. Then
$$ \lvert \mathcal{F} \rvert \le \binom{n}{\lfloor n/2 \rfloor} . $$
Equality holds exactly when $\mathcal{F}$ is a level of the largest size: $\binom{[n]}{n/2}$ for even $n$, and $\binom{[n]}{(n-1)/2}$ or $\binom{[n]}{(n+1)/2}$ for odd $n$.
:::

The bound follows from the LYM inequality in one line. For even $n$ equality is as short. For odd $n$ we must show that a largest family does not mix the two middle levels.

::: proof
Let $N = \binom{n}{\lfloor n/2 \rfloor}$. Each term in @eq:sset-lym is at least $1/N$, so $\lvert \mathcal{F} \rvert / N \le 1$. This is the bound. The levels in the theorem are Sperner families with $N$ members.

Now let $\lvert \mathcal{F} \rvert = N$. Then each term equals $1/N$, so each member lies in a level of the largest size. If $n$ is even, there is one such level, and $\mathcal{F}$ is this level.

Let $n = 2m + 1$ be odd. The members have $m$ or $m + 1$ elements. We also have equality in @eq:sset-lym, so every maximal chain contains a member of $\mathcal{F}$. Suppose that $\mathcal{F}$ contains some $m$-set $A$, but not every $m$-set. Then there is an $m$-set $B \notin \mathcal{F}$. We go from $A$ to $B$ by replacing one element at a time. All sets on the way are $m$-sets, and two neighbors on the way differ by one exchange. So there are neighbors $A' \in \mathcal{F}$ and $B' \notin \mathcal{F}$ on the way. The set $D = A' \cup B'$ has $m + 1$ elements.

Take a maximal chain through $B'$ and $D$. It contains a member of $\mathcal{F}$. The only sets of the sizes $m$ and $m + 1$ on this chain are $B'$ and $D$, and $B' \notin \mathcal{F}$. So $D \in \mathcal{F}$. But $A' \subset D$ and $A' \in \mathcal{F}$, a contradiction.

So $\mathcal{F}$ contains all $m$-sets or none of them. If it contains all, it contains no $(m+1)$-set, because each $(m+1)$-set contains an $m$-set. If it contains none, all its $N$ members are $(m+1)$-sets, and there are exactly $N$ of these.
:::

This is **Sperner's theorem**. For $n = 4$ it gives the 6 pairs of the first section, and for $n = 5$ it gives 10 sets. How large is the bound compared with all $2^n$ subsets? By Stirling's formula the quotient $\binom{n}{\lfloor n/2 \rfloor} / 2^n$ is close to $\sqrt{2/(\pi n)}$ for large $n$. So for $n = 100$ a Sperner family contains at most about 8 percent of all subsets.

::: example ex:sset-mixed (A family with two sizes)
Let $n = 5$ and take the pairs $12, 13, 14, 15$. We add triples such that the family stays a Sperner family. A triple that contains 1 contains one of the pairs. So only the triples in $\{2, 3, 4, 5\}$ are possible, and all four of them fit. The family has 8 members, and the sum in @eq:sset-lym is $\frac{4}{10} + \frac{4}{10} = \frac{4}{5}$.

Which chains are left over? They contain no member of the family. Let such a chain have the sets $C_2$ and $C_3$ of sizes 2 and 3. If $1 \in C_2$, then $C_2$ is one of the four pairs. If $1 \notin C_3$, then $C_3$ is one of the four triples. So the element 1 comes in the third place. There are $4! = 24$ such chains, and this is one fifth of 120.
:::

::: pitfall pit:sset-lym-converse (The inequality is not a test for Sperner families)
The LYM inequality is a necessary condition. It does not say that sizes with a small sum can be reached. For $n = 3$ the sizes $1, 2, 2$ give the sum $\frac{1}{3} + \frac{2}{3} = 1$. But a singleton $\{x\}$ in a Sperner family allows only one pair, the pair without $x$. Also a family with a small sum can contain an inclusion, for example $\{1\}$ and $\{1, 2\}$ in $[4]$.
:::

::: check chk:sset-sperner
1. Which subsets of $[n]$ can be in a Sperner family together with $\emptyset$? What does the LYM inequality say in this case?
2. Give the largest size of a Sperner family of subsets of $[7]$. How many such families are there?
3. A Sperner family of subsets of $[6]$ has 5 members of size 2. How many members of size 3 are possible at most by @eq:sset-lym?
:::
