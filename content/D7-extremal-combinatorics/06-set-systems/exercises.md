---
title: Exercises
---

::: exercise exr:sset-two-sizes {level=1}
Consider Sperner families of subsets of $[4]$ whose members have exactly two different sizes. Show that the largest number of members is 4, and give a family for each pair of sizes that reaches 4.
:::

::: exercise exr:sset-chains-by-hand {level=1}
1. Write the three symmetric chains for $n = 3$ and check that each pair $\{A, [3] \setminus A\}$ has one set of size at most 1.
2. How many chains of each length does a symmetric chain decomposition for $n = 5$ have? Check that the lengths add up to 32.
3. Use @eq:sset-two-chains to find the chain for $n = 5$ that starts at $\{5\}$.
:::

::: exercise exr:sset-ten-triples {level=1}
1. Write the first ten triples in colex order without looking at the text. Which numbers do they give in binary?
2. Which place does $\{2, 4, 7\}$ have among the triples, if $\{1, 2, 3\}$ has the place 1?
3. Which triple has the place 50?
:::

::: exercise exr:sset-cascade-hundred {level=1}
Write 100 as a cascade for $k = 4$. What is the smallest shadow of 100 sets of size 4? Which 4-set has the place 101 in colex order?
:::

::: exercise exr:sset-lym-equality {level=2}
Let $\mathcal{F}$ be a Sperner family of subsets of $[n]$ with equality in @eq:sset-lym. Show that $\mathcal{F}$ is one complete level $\binom{[n]}{k}$.

*Hint.* Let $k$ be the largest size of a member. Use the exchange argument in the proof of @thm:sset-sperner for the sizes $k$ and $k - 1$.
:::

::: exercise exr:sset-divisors {level=2}
A set of divisors of a positive integer $N$ is *free* if no member divides another member.

1. Let $N$ be a product of $n$ different primes. What is the largest size of a free set?
2. Let $N = 360 = 2^3 \cdot 3^2 \cdot 5$. Split the 24 divisors of $N$ into 6 chains, in which each number divides the next one. Deduce the largest size of a free set, and find one.
:::

::: exercise exr:sset-half {level=2}
Let $k \ge 1$ and $n = 2k$. Show that exactly $2^{\binom{2k-1}{k-1}}$ intersecting families of $k$-sets in $[2k]$ have the largest size $\binom{2k-1}{k-1}$. How many of them are stars? Compare your answer with @tab:sset-search.
:::

::: exercise exr:sset-any-size {level=2}
Let $\mathcal{F}$ be an intersecting family of subsets of $[n]$, of any sizes, with $n \ge 1$.

1. Show that $\lvert \mathcal{F} \rvert \le 2^{n-1}$.
2. Suppose that no other subset of $[n]$ can be added to $\mathcal{F}$. Show that $\lvert \mathcal{F} \rvert = 2^{n-1}$.
3. Why does the statement of Part 2 fail for families of $k$-sets? Use $n = 5$ and $k = 2$.
:::

::: exercise exr:sset-two-families {level=2}
Let $\mathcal{A}$ and $\mathcal{B}$ be two families of subsets of $[n]$ such that $A \cap B \ne \emptyset$ for all $A \in \mathcal{A}$ and $B \in \mathcal{B}$.

1. Show that $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert \le 2^n$, and deduce $\lvert \mathcal{A} \rvert \cdot \lvert \mathcal{B} \rvert \le 4^{n-1}$.
2. Now let all members of both families have size $k$, with $n \ge 2k$ and $k \ge 1$. Show that the smaller family has at most $\binom{n-1}{k-1}$ members.

*Hint for Part 2.* Follow the second proof of @thm:sset-ekr at the end of @sec:sset-kruskal-katona.
:::

::: exercise exr:sset-seven-pairs {level=2}
Let $k = 2$. A family of pairs is a graph, and its shadow is the set of the vertices with an edge.

1. What is the smallest shadow of 7 pairs? Compare it with $\partial_2(7)$.
2. How many graphs with 7 edges reach it, up to isomorphism?
3. How many triangles can a graph with 7 edges have at most? Use @thm:sset-kruskal-katona for triples.
:::

::: exercise exr:sset-cube-equality {level=2}
Let $\mathcal{A}$ be a nonempty set of vertices of the $n$-cube with equality in @eq:sset-edges. Show that $\mathcal{A}$ is the vertex set of a subcube: there are sets $B \subseteq C \subseteq [n]$ with $\mathcal{A} = \{A : B \subseteq A \subseteq C\}$.

*Hint.* For which $b$ is $g(b) = 0$ in @eq:sset-entropy? Do this for each of the $n$ directions of the cube.
:::

::: exercise exr:sset-shatters-nothing {level=2}
1. Which families of subsets of $[n]$ shatter no set of size 1?
2. Take $n$ different points on a line. How many different subsets of these points can you cut out with a closed interval, where the empty set also counts? Show that no set of 3 points is shattered, and compare the number with @eq:sset-sauer.
:::

::: exercise exr:sset-no-long-chain {level=3}
Let $1 \le k \le n + 1$. Let $\mathcal{F}$ be a family of subsets of $[n]$ that contains no $k + 1$ sets $F_0 \subset F_1 \subset \dots \subset F_k$, all different.

1. Show that $\sum_{F \in \mathcal{F}} \binom{n}{\lvert F \rvert}^{-1} \le k$.
2. Deduce that $\lvert \mathcal{F} \rvert$ is at most the sum of the $k$ largest binomial coefficients $\binom{n}{i}$ with $0 \le i \le n$, and that this is the best possible bound.
3. Let $x_1, \dots, x_n \ge 1$ be real numbers. Show that a half-open interval $[a, a + k)$ contains at most this number of the sums $\sum_{i \in S} x_i$, counted for each $S \subseteq [n]$.
:::

::: exercise exr:sset-lovasz-steps {level=3}
Let $1 \le j \le k$. For a family $\mathcal{F}$ of $k$-sets let $\partial^j \mathcal{F}$ be the family of all $(k-j)$-sets that lie in a member of $\mathcal{F}$.

1. Let $\lvert \mathcal{F} \rvert = \binom{x}{k}$ with a real number $x \ge k$. Show that $\lvert \partial^j \mathcal{F} \rvert \ge \binom{x}{k-j}$.
2. Let $G$ be a graph with $\binom{x}{2}$ edges, where $x \ge 2$ is real. Show that $G$ has at most $\binom{x}{r}$ complete subgraphs with $r$ vertices, for each $r$ with $2 \le r \le x$.
3. A graph has 100 edges. What does Part 2 give for the number of triangles? What does @thm:sset-kruskal-katona give?
:::

::: exercise exr:sset-ekr-ratio {level=3}
Let $k \ge 1$ and $n \ge 2k$. The *Kneser graph* has the $k$-sets in $[n]$ as vertices, and two of them are joined if they are disjoint. Its eigenvalues are
$$ (-1)^j \binom{n-k-j}{k-j} \quad \text{for } j = 0, 1, \dots, k . $$
You may use this without proof.

1. Which eigenvalue is the smallest one?
2. Deduce the bound @eq:sset-ekr from the [[ratio-bound|ratio bound]] (@thm:gmx-ratio-bound).
3. Let $a_1, \dots, a_n$ be real numbers with sum 0. Show that $f(S) = \sum_{x \in S} a_x$ is an eigenvector for $j = 1$, if the $a_x$ are not all 0 and $n > k$.
:::

::: exercise exr:sset-complexes {level=3}
A *simplicial complex* on $[n]$ is a down-set $\mathcal{K}$ of subsets of $[n]$ that contains $\emptyset$. Let $f_i$ be the number of its members with $i$ elements.

1. Let $f_0 = 1$ and let $f_1, \dots, f_r$ be positive integers. Show that a simplicial complex with these numbers, and with no member of size larger than $r$, exists for some $n$ exactly if $\partial_{i+1}(f_{i+1}) \le f_i$ for $1 \le i < r$.
2. Is there a simplicial complex with 5 points, 9 edges, 7 triangles and 2 members of size 4? What about 5 points, 9 edges and 8 triangles?
:::

::: exercise exr:sset-kk-equality {level=4 source=mors1985}
Let $k \ge 2$ and let $m \ge 1$ have the cascade @eq:sset-cascade. A family of $m$ sets of size $k$ is *extremal* if its shadow has $\partial_k(m)$ members. We say that $m$ is *rigid* for $k$ if all extremal families are equal up to the names of the elements. M. Mörs found all rigid numbers [@mors1985]. This exercise gives a part of the answer.

1. Show that $m = \binom{a}{k}$ is rigid for all integers $a \ge k$.
2. Show that $m = \binom{a}{k} - 1$ is rigid for all integers $a > k$.
3. Let $s = 1$ in the cascade of $m$, and let $q = a_2 - a_1$. Suppose that $m$ is not of the form in Part 2. Show that $m$ is not rigid.
:::

::: exercise exr:sset-count-families {level=2 compute=true}
1. Write a program that finds all intersecting families of the largest size among the triples in $[6]$. How many are there?
2. Group them by the names of the elements: two families are of the same type if a permutation of $[6]$ maps one to the other. How many types are there? Which type has the largest number of families that are equal to it up to names, and which type is the most symmetric one?
3. One type has every element in exactly 5 triples. How many families are of this type?
:::

::: exercise exr:sset-lean-sperner {level=2 lean=true}
Mathlib has Sperner's theorem as `IsAntichain.sperner`, for a finite set of finite sets over a finite type.

1. Prove in Lean that a Sperner family of subsets of a set with 4 elements has at most 6 members.
2. Prove in Lean that 6 is reached.
:::

## Talk about it

1. Explain to a friend why at most 6 subsets of $\{1, 2, 3, 4\}$ can be chosen without an inclusion. Use only the 24 orders of the four elements.
2. The circle of Katona, the chains of Lubell and the shifts all prove a bound for a family. Which of these methods also tell you which families are the largest? What more do you need in each case?
3. A shift can lose information: the family $123, 145, 246$ becomes part of a star. Give a property of a family that every shift keeps, and a property that a shift can destroy.
4. Small project: choose $m$ random triples in $[8]$ for $m = 10, 20, 30, 40$, and compare the size of the shadow with $\partial_3(m)$. Then apply the shifts one after the other and draw the size of the shadow after each step.
