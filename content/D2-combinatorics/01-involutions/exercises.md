---
title: Exercises
---

::: exercise exr:invol-small-signed-sums {level=1}
Find the signed sum of each signed set by listing its elements, and give a sign-reversing involution that explains the result.

1. The subsets of $[4]$, with the sign $(-1)^{\lvert S \rvert}$.
2. The compositions of 4, that is, the ways to write 4 as an ordered sum of positive integers, with the sign $(-1)^{\text{number of parts}}$.
3. The permutations of $[3]$, with the sign $\operatorname{sgn} \sigma$.
:::

::: exercise exr:invol-toggle-five {level=1}
Run the involution in the proof of @prop:invol-alternating-binomial for $n = 5$ and $m = 2$. List the pairs and the fixed points, and check @eq:invol-alternating-binomial.
:::

::: exercise exr:invol-catalan-three {level=1}
Write down the five Dyck paths of semilength 3. For each path, draw the plane tree whose contour it is, the binary tree of map 2 and the noncrossing partition of map 4 in @thm:invol-catalan-bijections.
:::

::: exercise exr:invol-binomial-squares {level=2}
Prove by a sign-reversing involution that
$$ \sum_{k=0}^{n} (-1)^k \binom{n}{k}^2 = \begin{cases} (-1)^{n/2} \binom{n}{n/2} & \text{if } n \text{ is even,} \\ 0 & \text{if } n \text{ is odd.} \end{cases} $$
Use the pairs $(S, T)$ of subsets of $[n]$ with $\lvert S \rvert + \lvert T \rvert = n$ and the sign $(-1)^{\lvert S \rvert}$.
:::

::: exercise exr:invol-ternary-sum {level=2}
Prove $\sum_{k=0}^{n} (-1)^k \binom{n}{k} 2^{n-k} = 1$ by an involution on the words of length $n$ in the letters $a$, $b$ and $c$.
:::

::: exercise exr:invol-nc-dyck {level=2}
Find the Dyck paths of the noncrossing partitions $\{1, 4\}, \{2, 3\}$ and $\{1, 2, 5\}, \{3, 4\}$ under map 4 of @thm:invol-catalan-bijections. Find the noncrossing partition whose path is $UUUDDUDDUD$. Then prove that the number of blocks of a noncrossing partition is the number of peaks $UD$ of its path.
:::

::: exercise exr:invol-narayana-count {level=2 compute=true}
The [Narayana number]{.idx} $N(n, k)$ is the number of Dyck paths of semilength $n$ with $k$ peaks. Show that $N(n, k)$ also counts the noncrossing partitions of $[n]$ with $k$ blocks and the plane trees with $n$ edges and $k$ leaves. Check the formula $N(n, k) = \frac{1}{n}\binom{n}{k}\binom{n}{k-1}$ by hand for $n \le 4$, and with a program for $n \le 10$.
:::

::: exercise exr:invol-fuss-catalan {level=2 compute=true}
Let $m \ge 2$. Use the cycle lemma to show that the number of words with $(m-1)n + 1$ steps $+1$ and $n$ steps $-(m-1)$ whose partial sums are all positive is
$$ \frac{1}{mn + 1} \binom{mn + 1}{n} = \frac{1}{(m-1)n + 1} \binom{mn}{n} . $$
List the good words for $m = 3$ and $n = 2$. What does $m = 2$ give?
:::

::: exercise exr:invol-stirling-alternating {level=2}
Prove $\sum_{k} (-1)^k k!\, S(n, k) = (-1)^n$ for $n \ge 1$, where $S(n, k)$ is a Stirling number of the second kind. Use the ordered set partitions $(B_1, \dots, B_k)$ of $[n]$ with the sign $(-1)^k$, and move the element $n$.
:::

::: exercise exr:invol-gm-table {level=2}
In the example of @sec:invol-garsia-milne, compute $\Phi(a)$ for all six fixed points $a$ of $\alpha$, with the number of rounds for each. Then replace $f$ by the map that adds 1 modulo 5, and explain the new table.
:::

::: exercise exr:invol-ring-weights {level=3 lean=true}
Let $\iota$ be an involution of a finite set $A$, and let $g: A \to R$ be a function into a commutative ring with $g(\iota(a)) = -g(a)$ for every $a \notin \operatorname{Fix} \iota$. Prove that $\sum_{a \in A} g(a) = \sum_{a \in \operatorname{Fix} \iota} g(a)$. Explain why @thm:invol-signed-sum and its weighted form are special cases.
:::

::: lean exr:invol-ring-weights
:::

::: exercise exr:invol-tournaments-small {level=3 compute=true}
1. List the 8 tournaments on $[3]$ with their signs, weights and partners under the involution of @thm:invol-vandermonde-tournaments, and check that the fixed points give the six terms of the determinant.
2. Find all tournaments on $[4]$ with the scores $(1, 1, 2, 2)$, and their partners.
:::

::: exercise exr:invol-gm-general {level=3 lean=true}
In @thm:invol-garsia-milne, show that the same process with the roles of $A$ and $B$ exchanged, starting with $f^{-1}$, computes the inverse of $\Phi$. Show that if $f$ maps $\operatorname{Fix} \alpha$ into $\operatorname{Fix} \beta$, then $\Phi = f$ on $\operatorname{Fix} \alpha$.
:::

::: exercise exr:invol-rotation {level=3}
Let $T$ be a plane tree with $n$ edges. Remove the root, and make each other vertex $v$ a node of a binary tree. The left child of the node is the first child of $v$, and its right child is the next sibling of $v$ to the right. Prove that this is a bijection onto the binary trees with $n$ nodes, and that it equals map 1 followed by map 2 of @thm:invol-catalan-bijections.
:::

::: exercise exr:invol-narayana-proof {level=4 source=stanley2015}
Prove the formula of @exr:invol-narayana-count for the Narayana numbers.
:::

::: exercise exr:invol-kreweras {level=4 source=kreweras1972}
Put the points $1, 1', 2, 2', \dots, n, n'$ on a circle in this order. For a noncrossing partition $\pi$ of $[n]$, let $K(\pi)$ be the coarsest partition of $\{1', \dots, n'\}$ such that the blocks of $\pi$ and of $K(\pi)$ together form a noncrossing partition of all $2n$ points. Prove that $K$ is a bijection from the noncrossing partitions of $[n]$ to themselves, that $\pi$ and $K(\pi)$ together have $n + 1$ blocks, and that $N(n, k) = N(n, n + 1 - k)$.
:::

::: exercise exr:invol-cayley-hamilton {level=4 source=straubing1983}
Let $p_A$ be the characteristic polynomial of an $n \times n$ matrix $A$. Prove the Cayley-Hamilton theorem by a sign-reversing involution: write each entry of $p_A(A)$ as a signed sum of weighted combinatorial objects, and cancel all of them.
:::
