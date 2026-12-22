---
title: Identities by counting
---

Pascal's triangle is full of patterns, and @fig:pascal-identities marks two of them. Each row reads the same from both ends. A sum down a diagonal, stopped anywhere, equals the entry below and to the side of the place where it stops. This section proves these patterns and one more, Vandermonde's identity, by counting.

::: figure fig:pascal-identities {fig=d1-pascal-identities width=0.95}
Rows 0 to 7 of Pascal's triangle. (a) The symmetry: each row reads the same from left and right, so the entries are mirror images in the dashed axis. (b) The hockey stick: the entries $1, 3, 6, 10, 15$ on a diagonal add up to the entry 35 below the end of the diagonal, $\binom{2}{2} + \binom{3}{2} + \dots + \binom{6}{2} = \binom{7}{3}$.
:::

## Symmetry and absorption

::: proposition prop:bin-symmetry (Symmetry)
For $0 \le k \le n$,
$$ \binom{n}{k} = \binom{n}{n-k} . $$
:::

::: proof
Let $A$ be an $n$-set. The complement map $S \mapsto A \setminus S$ sends a $k$-subset to an $(n-k)$-subset. It is its own inverse, so it is a bijection between the two families. By @thm:choose-counts-subsets the families have $\binom{n}{k}$ and $\binom{n}{n-k}$ members.
:::

::: lean prop:bin-symmetry
:::

Chapter 2 counted committees with a chair in two ways and found $k \binom{n}{k} = n \binom{n-1}{k-1}$ (@exr:sel-chair-identity). This identity is called absorption, since the factor $k$ is absorbed into the coefficient. It is the tool for sums such as $\sum_k k \binom{n}{k}$ in the next section.

## The hockey stick

::: theorem thm:hockey-stick (The hockey stick)
For integers $0 \le k \le n$,
$$ \sum_{j=k}^{n} \binom{j}{k} = \binom{k}{k} + \binom{k+1}{k} + \dots + \binom{n}{k} = \binom{n+1}{k+1} . $$
:::

::: proof
The right side counts the $(k+1)$-subsets $S$ of $[n+1]$. Sort them by their largest element $m$. Since $S$ has $k + 1$ elements, $m$ lies between $k + 1$ and $n + 1$. When the largest element is $m$, the rest of $S$ is a $k$-subset of $[m - 1]$, and each $k$-subset $T$ of $[m-1]$ gives the set $T \cup \{m\}$ with largest element $m$. So exactly $\binom{m-1}{k}$ sets have largest element $m$. The sum rule gives
$$ \binom{n+1}{k+1} = \sum_{m=k+1}^{n+1} \binom{m-1}{k} = \sum_{j=k}^{n} \binom{j}{k} . $$
:::

::: lean thm:hockey-stick
:::

The name comes from the shape of the entries in @fig:pascal-identities (b): a long handle down a diagonal and a short blade at the end. For $k = 1$ the theorem says $1 + 2 + \dots + n = \binom{n+1}{2} = n(n+1)/2$, the sum of F1 Chapter 7, with a new proof: a 2-subset of $[n+1]$ with largest element $m$ has $m - 1$ choices for its smaller element. We call the formula of @thm:hockey-stick the **hockey stick identity**.

::: example ex:bin-cannonballs (A pile of cannonballs)
A pile of balls has a triangle of $\binom{m+1}{2}$ balls in layer $m$, for $m = 1, \dots, n$, with $n$ layers in all. By @thm:hockey-stick with $k = 2$, the pile holds
$$ \binom{2}{2} + \binom{3}{2} + \dots + \binom{n+1}{2} = \binom{n+2}{3} = \frac{n(n+1)(n+2)}{6} $$
balls. A pile of 6 layers holds $\binom{8}{3} = 56$ balls.
:::

The sum $1^2 + 2^2 + \dots + n^2$ follows in the same way. Write $j^2 = 2\binom{j}{2} + \binom{j}{1}$ and apply the hockey stick to each part: the sum is $2\binom{n+1}{3} + \binom{n+1}{2} = \frac{n(n+1)(2n+1)}{6}$. In the same way each power $j^r$ is a combination of $\binom{j}{1}, \dots, \binom{j}{r}$, and the hockey stick sums it. The coefficients of these combinations are the Stirling numbers of Chapter 8.

## Vandermonde's identity

::: theorem thm:vandermonde (Vandermonde's identity)
For integers $m, n, k \ge 0$,
$$ \sum_{j=0}^{k} \binom{m}{j} \binom{n}{k-j} = \binom{m+n}{k} . $$ {#eq:bin-vandermonde}
:::

::: proof
A club has $m$ women and $n$ men, $m + n$ members in all, and the right side counts its committees of $k$ members. Sort the committees by the number $j$ of women in them, from 0 to $k$. A committee with $j$ women is a $j$-subset of the women together with a $(k-j)$-subset of the men. The two choices are free, so the product rule gives $\binom{m}{j}\binom{n}{k-j}$ such committees. The sum rule adds the classes. Terms with $j > m$ or $k - j > n$ are 0, as they should be: no such committee exists.
:::

::: lean thm:vandermonde
:::

@fig:vandermonde shows the case of 4 women, 3 men and committees of 3. We call @eq:bin-vandermonde **Vandermonde's identity**, and @exr:bin-vandermonde-two-ways proves it a second time by algebra.

::: figure fig:vandermonde {fig=d1-vandermonde width=0.95}
Vandermonde's identity for $m = 4$, $n = 3$, $k = 3$. (a) A club of 4 women and 3 men, with one committee of 2 women and 1 man marked. (b) The 35 committees of 3, sorted by the number $j$ of women: $\binom{4}{j}\binom{3}{3-j}$ is $1, 12, 18, 4$ for $j = 0, 1, 2, 3$.
:::

Two special cases are worth knowing. With $n = 1$ the identity is Pascal's rule, $\binom{m}{k} + \binom{m}{k-1} = \binom{m+1}{k}$. With $m = n = k$ and the symmetry $\binom{n}{n-j} = \binom{n}{j}$, it gives the sum of the squares of row $n$:
$$ \sum_{j=0}^{n} \binom{n}{j}^2 = \binom{2n}{n} , $$ {#eq:bin-sum-squares}
so that $1 + 16 + 36 + 16 + 1 = 70 = \binom{8}{4}$. @exr:bin-sum-squares asks for a direct proof with lattice paths.

::: example ex:bin-paths-midline (Paths through a line)
Each lattice path from $(0,0)$ to $(m, n)$ crosses the line $x + y = k$ at exactly one point $(j, k - j)$, after $k$ steps. By @prop:sel-lattice-paths it reaches that point in $\binom{k}{j}$ ways and continues in $\binom{m+n-k}{m-j}$ ways. So $\sum_j \binom{k}{j}\binom{m+n-k}{m-j} = \binom{m+n}{m}$, which is again Vandermonde's identity, with other letters.
:::

::: check chk:bin-counting
1. Compute $\binom{3}{3} + \binom{4}{3} + \binom{5}{3} + \binom{6}{3}$ with the hockey stick, and check by adding.
2. A shop has 5 kinds of tea and 4 kinds of coffee. How many ways are there to choose 3 different drinks? Write the answer as a sum by the number of teas.
3. Which entry of Pascal's triangle equals $\binom{12}{9}$ by symmetry?
:::
