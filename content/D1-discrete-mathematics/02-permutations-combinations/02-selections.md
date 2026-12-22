---
title: Selections
---

A committee of 3 chosen from 8 people has no gold or bronze: only the set of members matters. The opening counted such sets by first counting podiums and then dividing by the 6 orders of each set. This section turns that division into a proof by double counting.

## Combinations

::: definition def:combination (Combination)
Let $A$ be a finite set and $k \ge 0$ an integer. A $k$-**combination** of $A$, also called a $k$-subset of $A$, is a subset of $A$ with exactly $k$ elements. We write $\binom{A}{k}$ for the set of all $k$-subsets of $A$.
:::

::: lean def:combination
:::

The 2-subsets of $[4]$ are $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{2,3\}$, $\{2,4\}$ and $\{3,4\}$, six in all. A 2-arrangement such as 31 gives the 2-subset $\{1, 3\}$, and so does 13. Each 2-subset comes from 2 arrangements, and there are $4^{\underline{2}} = 12$ arrangements, so $12 / 2 = 6$ subsets.

::: theorem thm:count-combinations (Counting combinations)
Let $A$ be a finite set with $n$ elements and let $0 \le k \le n$. Then
$$ \left\lvert \binom{A}{k} \right\rvert = \frac{n^{\underline{k}}}{k!} = \frac{n!}{k! \, (n - k)!} . $$ {#eq:sel-combinations}
:::

::: proof
Let $W$ be the set of $k$-arrangements of $A$, and let $R \subseteq W \times \binom{A}{k}$ hold the pairs $(w, S)$ where $S$ is the set of letters of $w$. We count $R$ in two ways (@thm:double-counting).

Each arrangement $w$ has exactly one set of letters, and that set has $k$ elements since the letters of $w$ are different. So each row sum is 1, and $\lvert R \rvert = \lvert W \rvert = n^{\underline{k}}$ by @thm:count-injections.

Fix a $k$-subset $S$. The arrangements with the set of letters $S$ are the words of length $k$ over $S$ with all letters different, that is, the permutations of $S$ written as words. By @thm:count-permutations there are $k!$ of them. So each column sum is $k!$, and $\lvert R \rvert = k! \cdot \bigl\lvert \binom{A}{k} \bigr\rvert$.

The two counts are equal, so $\bigl\lvert \binom{A}{k} \bigr\rvert = n^{\underline{k}} / k!$. Finally $n^{\underline{k}} \cdot (n - k)! = n!$, since the product $n (n-1) \cdots (n - k + 1)$ continues with $(n - k)(n - k - 1) \cdots 1$.
:::

::: lean thm:count-combinations
:::

The number in @eq:sel-combinations depends only on $n$ and $k$, and we write it $\binom{n}{k}$, read "$n$ choose $k$". F1 Chapter 7 defined the same symbol by Pascal's rule and the boundary values. Chapter 3 shows that the two meanings agree, so the symbol is safe to use now. For $k > n$ there are no $k$-subsets, and we put $\binom{n}{k} = 0$, which agrees with $n^{\underline{k}} / k!$ since $n^{\underline{k}} = 0$.

The proof is a pattern that comes back many times. When each object of a set $Y$ is made from exactly $m$ objects of a set $X$, and each object of $X$ makes exactly one object of $Y$, then $\lvert Y \rvert = \lvert X \rvert / m$. Here $X$ is the set of arrangements, $Y$ the set of subsets and $m = k!$. Section 5 states this rule in general.

::: example ex:sel-committees (Committees and hands)
A committee of 4 from a class of 10 can be chosen in $\binom{10}{4} = \frac{10 \cdot 9 \cdot 8 \cdot 7}{4 \cdot 3 \cdot 2 \cdot 1} = 210$ ways. A poker hand is a 5-subset of the 52 cards, so there are
$$ \binom{52}{5} = \frac{52 \cdot 51 \cdot 50 \cdot 49 \cdot 48}{120} = 2\,598\,960 $$
hands. A committee of 4 with a chair: choose the committee in 210 ways, then the chair among its 4 members, for $210 \cdot 4 = 840$. Or choose the chair among 10 people and the other 3 among the 9 that remain, for $10 \cdot \binom{9}{3} = 10 \cdot 84 = 840$.
:::

The two counts of committees with a chair agree, as they must. Such a pair of counts proves an identity, here $4 \binom{10}{4} = 10 \binom{9}{3}$, and Chapter 3 proves many identities this way.

::: example ex:sel-complement-subsets (Choosing who stays)
To choose 7 of 10 people for a trip is to choose the 3 who stay home. The map $S \mapsto [10] \setminus S$ is a bijection from $\binom{[10]}{7}$ to $\binom{[10]}{3}$, so $\binom{10}{7} = \binom{10}{3} = 120$. In general $\binom{n}{k} = \binom{n}{n-k}$, which is also clear from the formula $n! / (k! (n-k)!)$.
:::

## Lattice paths

A lattice path from $(0, 0)$ to $(m, n)$ is a walk on the integer grid that makes $m + n$ unit steps, each one step east (E) or one step north (N). It must make exactly $m$ steps E and $n$ steps N, in some order.

::: proposition prop:sel-lattice-paths (Counting lattice paths)
Let $m, n \ge 0$. The number of lattice paths from $(0, 0)$ to $(m, n)$ is $\binom{m + n}{m}$.
:::

::: proof
Record a path as the word of its steps, a word of length $m + n$ over $\{\mathrm{E}, \mathrm{N}\}$ with exactly $m$ letters E. The path and the word determine each other, so this is a bijection. Such a word in turn is determined by the set of places that hold E, a subset of $[m + n]$ with $m$ elements, and each $m$-subset gives one word. So the number of paths is the number of $m$-subsets of $[m + n]$, which is $\binom{m + n}{m}$ by @thm:count-combinations.
:::

::: lean prop:sel-lattice-paths
:::

@fig:lattice-paths (a) shows a path and its word.

::: figure fig:lattice-paths {fig=d1-lattice-paths width=0.9}
(a) The path EENENE from $(0, 0)$ to $(4, 2)$ has E at places 1, 2, 4 and 6 of its word, so it is the 4-subset $\{1, 2, 4, 6\}$ of $[6]$. (b) The number of paths from $(0,0)$ to each grid point, written at the point. Each number is the sum of the numbers to its left and below, and the corner gets $\binom{6}{4} = 15$.
:::

Part (b) of @fig:lattice-paths shows another way to count. A path to $(i, j)$ arrives either from $(i - 1, j)$ or from $(i, j - 1)$, and these two kinds of paths are disjoint. So the sum rule gives the number at $(i, j)$ as the sum of the numbers at its left and below. This is Pascal's rule turned on its side, and Chapter 3 follows this idea.

::: example ex:sel-paths-through (Paths through a point)
On a city grid, a walk from $(0, 0)$ to $(5, 3)$ by the shortest route is a lattice path, so there are $\binom{8}{3} = 56$ walks. A walk that passes the cafe at $(2, 1)$ is a walk to the cafe followed by a walk from the cafe to $(5, 3)$. The second part is a path with 3 steps E and 2 steps N. The product rule gives $\binom{3}{1} \binom{5}{2} = 3 \cdot 10 = 30$ walks through the cafe, and $56 - 30 = 26$ walks that miss it.
:::

::: pitfall pit:sel-order-or-not (Does order matter?)
The words "choose", "select" and "pick" do not tell you whether order matters. Ask whether two outcomes with the same members in a different order are the same outcome. A committee of 3: same outcome, so $\binom{n}{3}$. A president, secretary and treasurer: different outcomes, so $n^{\underline{3}}$. When some roles are named and the rest are not, as in a committee with a chair, use the product rule on the two parts.
:::

::: check chk:sel-selections
1. Compute $\binom{8}{3}$ and $\binom{8}{5}$. Why are they equal?
2. A pizza shop offers 9 toppings. How many pizzas with exactly 3 different toppings are there?
3. How many lattice paths go from $(0, 0)$ to $(3, 3)$?
:::
