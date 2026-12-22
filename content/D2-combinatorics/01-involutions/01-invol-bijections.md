---
title: Bijective proofs revisited
---

D1 proved many counting facts in two ways, once by algebra and once by a map between finite sets. This section recalls the second way and asks what it gives that the first does not. Then it adds a weight to each element of a set, so that one bijection proves a whole identity of generating functions.

## Proofs by a map

To prove $\lvert A \rvert = \lvert B \rvert$ by a [[bijective-proof|bijective proof]], you give a map $f: A \to B$ and show that it is a [[bijective|bijection]]. D1 used this method many times. The complement $S \mapsto [n] \setminus S$ matches the $k$-subsets of $[n]$ with the $(n - k)$-subsets, so $\binom{n}{k} = \binom{n}{n-k}$ (@prop:bin-symmetry). A subset $S$ of $[n]$ is the same object as the binary word whose $i$-th letter is 1 when $i \in S$, so there are $2^n$ subsets. A committee of $k$ people from $m$ women and $n$ men has $j$ women and $k - j$ men for some $j$, which proves the [[vandermonde-identity|Vandermonde identity]] (@thm:vandermonde). And the Catalan number $C_n$ counts binary trees with $n$ nodes, Dyck paths of length $2n$, bracketings of $n + 1$ factors and triangulations of a polygon with $n + 2$ vertices, with explicit maps between them (@sec:catalan-numbers).

Each of these facts also has a proof by algebra. The binomial theorem gives the Vandermonde identity from $(1 + x)^m(1 + x)^n = (1 + x)^{m+n}$, and a generating function gave the Catalan numbers. Such a proof tells you that two numbers are equal. A bijection tells you more, in three ways.

- It explains the equality. The complement explains the symmetry of Pascal's triangle in a way that the formula $n!/(k!(n-k)!)$ does not.
- It keeps more information. A bijection sends each object to a partner, so every property of the objects that the map respects gives a finer identity for free.
- It is an algorithm. A bijection between Dyck paths and binary trees turns a program that lists or samples paths into one that lists or samples trees.

The opening figure shows the second point. Cut a Dyck path $P$ of semilength $n$ at its first return to the axis, as in the proof of @prop:gf-dyck-count: $P = U P_1 D P_2$ with Dyck paths $P_1$ and $P_2$ of semilength $k$ and $n - 1 - k$. So the number of paths with the first return at $2k + 2$ is $C_k C_{n-1-k}$. For $n = 4$ these numbers are $5, 2, 2, 5$, the four colour classes of @fig:invol-opening. The list is symmetric, and the formula shows it: the product $C_k C_{n-1-k}$ does not change when $k$ becomes $n - 1 - k$. A bijection shows more. The map
$$ U P_1 D P_2 \longmapsto U P_2 D P_1 $$
is a bijection from the paths with the first return at $2k + 2$ onto the paths with the first return at $2(n - 1 - k) + 2$. It is its own inverse, and it is the reason for the symmetry.

## Weighted sets

A generating function records a whole sequence of counts at once. To prove an identity of generating functions by a map, we give each object a size.

::: definition def:invol-weighted-set (Weighted set)
A **weighted set** is a set $A$ with a function $w: A \to \{0, 1, 2, \dots\}$, the [weight]{.idx}, such that for each $m$ only finitely many $a \in A$ have $w(a) = m$. Its [generating function]{.idx} is
$$ A(x) = \sum_{a \in A} x^{w(a)} = \sum_{m \ge 0} a_m x^m , \qquad a_m = \lvert \{ a \in A : w(a) = m \} \rvert . $$ {#eq:invol-weighted-gf}
:::

::: lean def:invol-weighted-set
:::

The condition makes each coefficient $a_m$ finite, so $A(x)$ is a [[formal-power-series|formal power series]] in the sense of D1. Here are three weighted sets that you know.

1. The subsets of $[n]$, with the weight $\lvert S \rvert$. The generating function is $(1 + x)^n$, by @eq:bin-expansion.
2. All binary trees, with the number of nodes as the weight. The generating function is the Catalan series $C(x)$ of @prop:gf-catalan-equation.
3. All [[integer-partition|integer partitions]], with the weight $\lambda_1 + \lambda_2 + \dots$, the number that is partitioned. The generating function is $\prod_{k \ge 1} 1/(1 - x^k)$, from @sec:integer-partitions.

The two rules of counting hold with weights. If $A$ and $B$ are disjoint weighted sets, the weight on $A \cup B$ that agrees with both has the generating function $A(x) + B(x)$. On the product $A \times B$ the weight $w(a, b) = w(a) + w(b)$ gives $A(x)B(x)$, because $x^{w(a)}x^{w(b)} = x^{w(a, b)}$. D1 used both rules without the name when it found $C(x) = 1 + xC(x)^2$: a binary tree is empty, or it is a root of weight 1 together with a pair of binary trees.

A bijection $f: A \to B$ between weighted sets is [weight-preserving]{.idx} when $w(f(a)) = w(a)$ for all $a$. Then $f$ matches the elements of weight $m$ in $A$ with those of weight $m$ in $B$ for each $m$, so $a_m = b_m$ and $A(x) = B(x)$. One map proves infinitely many equalities.

::: example
Give each Dyck path the half of its length as its weight, and give each binary tree the number of its nodes. The map $w(T) = U\,w(L)\,D\,w(R)$ of D1 is a weight-preserving bijection, so both sets have the generating function $C(x)$. Now add a second weight: the half $k + 1$ of the first return of a path, and $1 + \lvert L \rvert$ for a tree with the left subtree $L$. The map respects this weight too, since the first return of $U\,w(L)\,D\,w(R)$ is at $2\lvert L \rvert + 2$. With one variable for each weight, both sets have the series
$$ \sum_{n \ge 1} \sum_{k=0}^{n-1} C_k C_{n-1-k}\, x^n y^{k+1} = x y\, C(x)\, C(xy) , $$
where $y$ marks the second weight. The term $x^4$ is $x^4(5y + 2y^2 + 2y^3 + 5y^4)$, the four classes of @fig:invol-opening.
:::

A weight can also be negative or take values in a ring. The next section uses the simplest such case: each element carries a sign $+1$ or $-1$, and the sum of the signs replaces the number of elements.

::: check chk:invol-bijections
1. Write the generating function of the binary words of length $n$ with the weight "number of letters 1", and explain why it equals $(1 + x)^n$ by a bijection.
2. Apply the map $U P_1 D P_2 \mapsto U P_2 D P_1$ to the path $UUDUDDUD$. Where are the first returns of the path and of its image?
:::
