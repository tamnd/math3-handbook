---
title: Exercises
---

::: exercise exr:smb-words-compositions {level=1}
1. Show that the compositions of $n$ with all parts at least 3 have the series $(1 - x)/(1 - x - x^3)$, and count them for $n \le 10$.
2. How many compositions of 10 have exactly 4 parts?
3. Describe the words over $\{a, b, c\}$ that do not start with $a$ by the constructions, and find their series.
:::

::: exercise exr:smb-motzkin-first {level=1}
1. Draw the four Motzkin paths of length 3.
2. Compute $M_6$ with the sum in @eq:smb-motzkin.
3. Draw the unary-binary trees with 4 vertices, and check that there are $M_3$ of them.
:::

::: exercise exr:smb-parts-one-two {level=1 lean=true}
Let $a_{n,k}$ be the number of compositions of $n$ with parts in $\{1, 2\}$ and exactly $k$ parts equal to 2.

1. Show that $\sum_{n,k} a_{n,k} x^n u^k = 1/(1 - x - u x^2)$.
2. Show that $a_{n,k} = \binom{n-k}{k}$, and deduce $F_{n+1} = \sum_{k} \binom{n-k}{k}$.
:::

::: lean exr:smb-parts-one-two
:::

::: exercise exr:smb-odd-parts {level=2 lean=true}
1. Show that the coefficients of $(1 - x^2)/(1 - x - x^2)$ are the Fibonacci numbers $F_n$ for $n \ge 1$, so that $n$ has $F_n$ compositions into odd parts.
2. List the compositions of 5 into odd parts.
3. Find a bijection between the compositions of $n$ into odd parts and the compositions of $n - 1$ into parts 1 and 2, for $n \ge 1$.
:::

::: exercise exr:smb-degree-023 {level=2 compute=true}
Let $t_n$ be the number of plane trees with $n$ vertices in which each vertex has 0, 2 or 3 children.

1. Show that $T(x) = x \bigl( 1 + T(x)^2 + T(x)^3 \bigr)$.
2. Compute $t_n$ for $n \le 9$ by comparing coefficients.
3. Draw the trees with 6 vertices.
:::

::: exercise exr:smb-narayana-bgf {level=2}
1. Prove @eq:smb-narayana-bgf for the plane trees with $x$ for the vertices and $u$ for the leaves.
2. Compute the coefficients of $x^4$ and $x^5$ of $P(x, u)$ by iterating the equation, and compare with @eq:smb-narayana.
:::

::: exercise exr:smb-mean-leaves {level=2}
1. Use the symmetry of @eq:smb-narayana to show that a random plane tree with $n \ge 1$ edges has $(n + 1)/2$ leaves on average.
2. Prove the same with @thm:smb-mean-variance. Differentiate @eq:smb-narayana-bgf in $u$ at $u = 1$, and use $P = x/(1 - P)$ and $P = (1 - \sqrt{1 - 4x})/2$.
:::

::: exercise exr:smb-distinct-pset {level=2 compute=true}
1. Describe the partitions of $n$ into distinct odd parts by the powerset construction, and write their series.
2. Count them for $n \le 15$.
3. Compare with the self-conjugate partitions of @exr:ptid-self-conjugate.
:::

::: exercise exr:smb-necklace-prime {level=2 lean=true}
Let $p$ be a prime and $q \ge 1$.

1. Use @eq:smb-cycle to show that there are $(q^p - q)/p + q$ necklaces of length $p$ with beads of $q$ colours.
2. Deduce Fermat's little theorem $q^p \equiv q \pmod p$.
3. Prove the count of part 1 without series. Which words of length $p$ are equal to one of their other rotations?
:::

::: exercise exr:smb-cyclic-compositions {level=2 compute=true}
A cyclic composition of $n$ is a composition up to rotation of its parts, so that $2 + 1 + 1$, $1 + 2 + 1$ and $1 + 1 + 2$ are the same.

1. Show that the number of cyclic compositions of $n \ge 1$ is $\frac{1}{n} \sum_{d \mid n} \varphi(d) \bigl( 2^{n/d} - 1 \bigr)$.
2. List the cyclic compositions of 4 and 5, and compute the count for $n \le 10$.
:::

::: exercise exr:smb-powerset-proof {level=3}
Prove @thm:smb-powerset in the same way as @thm:smb-multiset. Use $\log(1 + y) = \sum_{k \ge 1} (-1)^{k-1} y^k/k$, which follows from @lem:smb-exp-log.
:::

::: exercise exr:smb-parts-variance {level=3}
1. Use @eq:smb-composition-bgf and @thm:smb-mean-variance to show that the number of parts of a random composition of $n \ge 2$ has the variance $(n - 1)/4$.
2. Explain the mean and the variance without series, by the $n - 1$ gaps of @fig:smb-compositions.
:::

::: exercise exr:smb-schroeder-paths {level=3 compute=true}
1. Show that the lattice paths from $(0, 0)$ to $(n, n)$ with the steps $(1, 0)$, $(0, 1)$ and $(1, 1)$ that never go above the line $y = x$ are $r_n$ in number.
2. Show that $r_n = \sum_{k=0}^{n} \binom{n+k}{2k} C_k$, where $k$ is the number of up steps of a large Schröder path. Check the counts of @fig:smb-schroeder.
3. Compute $r_n$ for $n \le 8$ with the recurrence of @sec:smb-recursive and with part 2.
:::

::: exercise exr:smb-otter-small {level=3 compute=true}
1. Use @eq:smb-otter with $h_1, \dots, h_7$ to compute $f_6$ and $f_7$.
2. Draw the six free trees with 6 vertices.
3. Run `FreeTrees` of `examples/D2/symbolic` up to $n = 20$, and compare with the alkanes of @fig:smb-alkanes: why are there fewer alkanes than free trees?
:::

::: exercise exr:smb-motzkin-paper {level=4 source=motzkin1948}
Read [@motzkin1948], and list the counting problems in it. The number $M_n$ also counts the ways to join some of $n$ points on a circle by chords that do not cross, with each point on at most one chord. Show this by a first chord decomposition, and give a bijection with the Motzkin paths of length $n$.
:::

::: exercise exr:smb-cayley-trees {level=4 source=cayley1857}
Read [@cayley1857]. Cayley counts the trees by the number of their branches, that is, their edges. Write his product in the notation of @thm:smb-rooted-trees, explain the shift of the index, and compare his values with those of @sec:smb-trees.
:::

::: exercise exr:smb-otter {level=4 source=otter1948}
Read [@otter1948]. State the dissimilarity characteristic theorem, which relates the kinds of vertices, the kinds of edges and the symmetric edges of a tree. Check it for the three free trees with 5 vertices. Then explain how the sum of the theorem over all free trees gives @eq:smb-otter.
:::

::: exercise exr:smb-flajolet {level=4 source=flajolet2009}
Read Chapter I of [@flajolet2009]. It adds two constructions to those of this chapter: pointing, which marks one atom of an object, and substitution. Find the operation on series of each. Use pointing to count the plane trees with $n$ vertices and one marked vertex, and check the answer for $n = 3$.
:::
