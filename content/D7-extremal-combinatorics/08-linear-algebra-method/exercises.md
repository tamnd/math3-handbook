---
title: Exercises
---

::: exercise exr:ldim-four-clubs {level=1}
Four people want four clubs under the odd rule: each size is odd, and every two clubs have an even number of common members. Find all lists of four clubs. How many are there, if the order of the clubs does not matter?
:::

::: exercise exr:ldim-size-one {level=1}
1. Why is the family $\{1\}, \dots, \{n\}$ a largest family for the odd rule?
2. For which $n$ is it the only largest family?
:::

::: exercise exr:ldim-k5-bicliques {level=1}
1. Find a decomposition of $K_5$ into four bicliques in which one member is $K_{2,2}$.
2. Show that every decomposition of $K_5$ into four bicliques has at least three stars. Here a star is a biclique with one vertex on one side.
:::

::: exercise exr:ldim-pair-points {level=1}
Take the 10 points $e_i + e_j$ of @ex:ldim-pairs for $n = 4$.

1. How many of the other points have the distance $\sqrt 2$ from a given point, and how many the distance 2?
2. Join two points at distance 2. Which well-known graph do you get?
3. Now take the points $e_i + e_j + e_k$ in $\mathbb{R}^7$ for the seven lines $\{i, j, k\}$ of a Fano plane. Which distances occur?
:::

::: exercise exr:ldim-odd-odd {level=2}
Let $\mathcal{F}$ be a family of different subsets of $[n]$, $n \ge 1$, such that all sizes are odd and all intersections of two members are odd. Show that $\lvert \mathcal{F} \rvert \le 2^{\lfloor (n-1)/2 \rfloor}$, and that this bound is attained.

*Hint.* Let $v_1, \dots, v_m$ be the incidence vectors over $\mathbb{F}_2$. Look at the vectors $v_i + v_1$, and then add $v_1$ to their span.
:::

::: exercise exr:ldim-fano {level=2}
1. The sets $\{i, i + 1, i + 3\}$ for $i = 1, \dots, 7$, with numbers modulo 7 in $[7]$, are the lines of a Fano plane. Check that they give equality in @thm:ldim-fisher. Find $\det(A A^{\mathsf T})$ and $\lvert \det A \rvert$ for the $7 \times 7$ table $A$ of these sets.
2. Suppose that $n$ different subsets of $[n]$ have the same size $k$, and that every two have exactly $\lambda$ common elements, with $1 \le \lambda < k$. Show that each element of $[n]$ is in exactly $k$ of the sets.
:::

::: exercise exr:ldim-one-distance {level=2}
Show that a set of points in $\mathbb{R}^n$ in which every two different points have the same distance has at most $n + 1$ points. Show that $n + 1$ is possible.

*Hint.* Move one point to 0, and compute the scalar products of the others.
:::

::: exercise exr:ldim-lines {level=2}
1. Let $n \ge 3$ points of the plane be given, not all on one line. Draw all lines that contain at least two of the points. Use @thm:ldim-fisher to show that there are at least $n$ lines.
2. Find for each $n \ge 3$ a set of points with exactly $n$ lines.
3. Which properties of lines did you use? State a theorem on families of subsets of a finite set that has the same proof.
:::

::: exercise exr:ldim-two-sizes {level=2}
Let $f(n, k, L)$ be the largest size of a family of $k$-subsets of $[n]$ in which the intersection of every two members has a size in $L$.

1. Show that $f(n, 2, \{0, 1\}) = \binom{n}{2}$ for $n \ge 2$, so that @thm:ldim-ray-chaudhuri-wilson is exact here.
2. Let $n \ge k \ge 3$. Show that $f(n, k, \{k - 2, k - 1\}) \ge \binom{n-k+2}{2}$.
3. Find $f(n, 3, \{1, 2\})$ for all $n \ge 6$.
4. Show that $f(7, 3, \{0, 1\}) = 7$. What does the theorem give?
:::

::: exercise exr:ldim-sphere {level=2}
1. Let $X$ be a two-distance set of points in $\mathbb{R}^n$ that all lie on one sphere. Show that $\lvert X \rvert \le \frac12 n (n + 3)$.
2. Give an example with equality for $n = 2$.
3. Show that the set of @ex:ldim-pairs lies on a sphere. How far is it from the bound?
:::

::: exercise exr:ldim-weak-triangles {level=2}
Let $n \ge 3$.

1. Show that a graph with $n$ vertices is weakly $K_3$-saturated exactly when it is connected.
2. How many steps does it take from a tree to $K_n$, if each step adds one edge?
3. Now add in each round all edges that are allowed at the start of the round. How many rounds does the path with $n$ vertices need?
:::

::: exercise exr:ldim-plane {level=2}
1. Let $P, Q, R, S$ be points of the plane such that $PQR$ and $QRS$ are two equilateral triangles with side 1 and $P \ne S$. What is the distance $PS$? What do the colors of $P$ and $S$ look like in a coloring with 3 colors without two points of the same color at distance 1?
2. Turn the figure around $P$ such that $S$ moves to a point $S'$ at distance 1 from $S$. Deduce that $\chi(\mathbb{R}^2) \ge 4$.
3. What is the smallest $n$ for which @eq:ldim-chi-prime with $p = 2$ gives more than 4?
:::

::: exercise exr:ldim-cube {level=2 compute=true}
1. Write a program that finds the largest number of vertices of the cube $\{0, 1\}^5$ such that only two distances occur. Which two distances are they?
2. Describe a set of this size in words, and prove that no larger set exists for these two distances.
3. Compare your number with @thm:ldim-two-distance. What do you get for $\{0, 1\}^4$ and $\{0, 1\}^6$?
:::

::: exercise exr:ldim-lean {level=2 lean=true}
1. Prove in Lean: any $n + 1$ vectors in $\mathbb{F}_2^n$ have a nonempty subfamily with sum 0. Use `LinearIndependent.fintype_card_le_finrank` of Mathlib.
2. Deduce a statement on clubs: among $n + 1$ clubs for $n$ people there are some, at least one, such that each person is in an even number of them.
:::

::: exercise exr:ldim-nonuniform {level=3}
Let $L$ be a set of $s$ integers that are at least 0, and let $\mathcal{F} = \{A_1, \dots, A_m\}$ be a family of different subsets of $[n]$, of any sizes, such that $\lvert A_i \cap A_j \rvert \in L$ for all $i \ne j$. This exercise shows that $m \le \sum_{i=0}^{s} \binom{n}{i}$.

1. Order the sets such that $\lvert A_1 \rvert \le \dots \le \lvert A_m \rvert$, and let $v_i \in \mathbb{R}^n$ be the incidence vectors. Define $f_i(x) = \prod_l (v_i \cdot x - l)$, where $l$ runs over the members of $L$ with $l < \lvert A_i \rvert$. Show that $f_i(v_i) \ne 0$, and that $f_i(v_j) = 0$ for $j < i$.
2. Show that $f_1, \dots, f_m$ are linearly independent as functions on $\{0, 1\}^n$.
3. Show that all $f_i$ lie in a space of functions on $\{0, 1\}^n$ of dimension at most $\sum_{i=0}^{s} \binom{n}{i}$. (On this set $x_i^2 = x_i$.)
4. Show that the bound is attained for all $n \ge s \ge 0$.
:::

::: exercise exr:ldim-raigorodskii {level=3}
Let $a > b \ge 0$ and $n \ge a + b$. Let $V$ be the set of all vectors in $\{-1, 0, 1\}^n$ with exactly $a$ entries 1 and $b$ entries $-1$. Let $p$ be a prime with $\frac12 (a + 3b) < p \le a + b$.

1. Show that for $x \ne y$ in $V$ the number $x \cdot y$ is congruent to $a + b$ modulo $p$ only if $x \cdot y = a + b - p$. What is then the distance of $x$ and $y$?
2. Let $X \subseteq V$ have no two vectors at this distance. Show that $\lvert X \rvert \le D$, where $D$ is the number of monomials $y_1^{c_1} \cdots y_n^{c_n}$ with all $c_i \in \{0, 1, 2\}$ and $\sum_i c_i \le p - 1$. Use polynomials over $\mathbb{F}_p$, as in @exr:ldim-nonuniform.
3. Show that $D \le q^{-(p-1)} (1 + q + q^2)^n$ for each real $q$ with $0 < q < 1$.
4. Take $a \approx 0.3 n$, $b \approx 0.06 n$, $p \approx 0.24 n$ and $q = 0.23$. Show that $\chi(\mathbb{R}^n) \ge 1.238^n$ for all large $n$.
:::

::: exercise exr:ldim-parts {level=3}
Let the ground set be a disjoint union of finite sets $X_1, \dots, X_t$, and let $a_1, \dots, a_t$ and $b_1, \dots, b_t$ be integers that are at least 0. Let $A_i, B_i$ for $i = 1, \dots, m$ be sets such that $\lvert A_i \cap X_k \rvert = a_k$ and $\lvert B_i \cap X_k \rvert = b_k$ for all $i$ and $k$. Suppose that $A_i \cap B_i = \emptyset$ for all $i$, and $A_i \cap B_j \ne \emptyset$ for all $i < j$.

1. Show that $m \le \prod_{k=1}^{t} \binom{a_k + b_k}{a_k}$. (Make one determinant for each $X_k$, and multiply them.)
2. Let $M$ and $N$ be the sides of $K_{\mu,\nu}$, with $\mu$ and $\nu$ vertices, and let $1 \le s \le \mu$ and $1 \le t \le \nu$. Start with a subgraph $G$ on all these vertices. A step adds a missing edge between $M$ and $N$ that completes a copy of $K_{s,t}$ with $s$ vertices in $M$ and $t$ in $N$. Suppose that such steps lead to $K_{\mu,\nu}$. Show that $G$ misses at most $(\mu - s + 1)(\nu - t + 1)$ edges, and that this is possible.
:::

::: exercise exr:ldim-odd-cover {level=3}
Let $n \ge 2$, and let $(X_1, Y_1), \dots, (X_m, Y_m)$ be bicliques of $K_n$ such that each edge of $K_n$ is in an odd number of them.

1. Find the rank of the matrix $J - I$ over $\mathbb{F}_2$, and show that $m \ge \lfloor n/2 \rfloor$.
2. Check that these four bicliques cover each edge of $K_8$ an odd number of times: $\{3,4,5\}$ and $\{6,7,8\}$; $\{1,4,7\}$ and $\{2,5,8\}$; $\{1,3,8\}$ and $\{2,4,6\}$; $\{1,5,6\}$ and $\{2,3,7\}$. Which edges are covered three times?
3. Show that the bound of Part 1 is not attained for $n = 3$.
:::

::: exercise exr:ldim-mod-six {level=4 source=grolmusz2000}
@thm:ldim-frankl-wilson is false for the modulus 6. This guided reading builds families of $k$-sets with $k \equiv 0 \pmod 6$ in which no intersection of two members has a size divisible by 6. On a ground set of $h$ elements they have more than $\binom{h}{5}$ members.

1. Where does the proof of @thm:ldim-frankl-wilson fail for $p = 6$ and $L = \{1, 2, 3, 4, 5\}$?
2. For $j \ge 0$ show: $8 \mid j$ exactly when $\binom j1$, $\binom j2$, $\binom j4$ are all even, and $9 \mid j$ exactly when $\binom j1$ and $\binom j3$ are both divisible by 3.
3. Deduce that there is a polynomial $Q$ in 71 variables with integer coefficients and degree at most 8 such that, for $x \in \{0, 1\}^{71}$, $Q(x)$ is divisible by 6 only for $x = 0$.
4. For $q \ge 2$ let $[q]^{71}$ be the set of the words $w$ with 71 letters from $[q]$. Write $Q(1 - z_1, \dots, 1 - z_{71})$ as a sum of products of different variables $z_i$ with coefficients in $\{0, \dots, 5\}$, modulo 6. Use the terms to define a set $S_w$ for each word $w$, such that $\lvert S_w \cap S_{w'} \rvert$ is the value of this sum, where $z_i = 1$ if $w_i = w'_i$ and $z_i = 0$ if not.
5. Show that for large $q$ this is the family that we want. Then read in the source how the number of variables is chosen to get even larger families.
:::

## Talk about it

1. Explain to a friend why 100 people can have at most 100 clubs under the odd rule, without the words vector and dimension. How far do you get?
2. The odd rule and the even rule differ in one word. Which step of the proof of @thm:ldim-oddtown breaks for the even rule, and what replaces it?
3. A set that lies in $\mathbb{R}^{1325}$ needs more than 1326 parts of smaller diameter. What does this say about your picture of space? Which facts about the plane do you still trust in high dimensions?
4. Small project: choose a rule on sizes and intersections modulo 3. Find the largest families for $n \le 6$ with a program, guess a formula, and look for a proof with vectors over $\mathbb{F}_3$.
