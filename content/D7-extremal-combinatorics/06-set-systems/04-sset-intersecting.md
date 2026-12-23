---
title: Intersecting families
---

An **intersecting family** is a family $\mathcal{F}$ such that $S \cap T \ne \emptyset$ for all $S, T \in \mathcal{F}$. We also allow $S = T$, so $\emptyset$ is never a member. If the members may have any size, the largest number is $2^{n-1}$ for subsets of $[n]$. This is the case $k = 1$ of @prop:corr-kleitman-union in D4: a union of $k$ intersecting families has at most $2^n - 2^{n-k}$ members. @exr:sset-any-size asks for a short proof of this case.

In this section all members have the same size $k$. If $n < 2k$, every two $k$-sets in $[n]$ meet, and $\binom{[n]}{k}$ is an intersecting family. For $n \ge 2k$ there is a simple candidate: fix an element $x$ and take all $k$-sets that contain it. We call this family the *star* of $x$. It has $\binom{n-1}{k-1}$ members.

::: theorem thm:sset-ekr (Erdős, Ko and Rado)
Let $k \ge 1$ and $n \ge 2k$, and let $\mathcal{F}$ be an intersecting family of $k$-sets in $[n]$. Then
$$ \lvert \mathcal{F} \rvert \le \binom{n-1}{k-1} . $$ {#eq:sset-ekr}
For $n > 2k$ equality holds only for the star of an element.
:::

This is the **Erdős-Ko-Rado theorem**. G. O. H. Katona found a proof with a circle, and we follow it. The plan: place the elements of $[n]$ on a circle, and look only at the $k$-sets whose elements are neighbors. On one circle at most $k$ of these sets can be in $\mathcal{F}$. Then an average over all circles gives the bound. For the case of equality we change the circle by exchanges of two neighbors.

## Arcs on a circle

Take a circle with $n$ places. An *arc* is a set of $k$ places in a row. For $n > k$ there are $n$ arcs, one for each first place.

::: lemma lem:sset-circle
Let $k \ge 1$ and $n \ge 2k$, and let $\mathcal{G}$ be an intersecting family of arcs with $k$ places on a circle with $n$ places. Then $\lvert \mathcal{G} \rvert \le k$. If $n > 2k$ and $\lvert \mathcal{G} \rvert = k$, then $\mathcal{G}$ consists of all arcs that contain one place $p$.
:::

::: proof
Let $A \in \mathcal{G}$. We number the places such that $A$ has the places $1, \dots, k$. For $1 \le i \le k - 1$ let $L_i$ be the arc with last place $i$, and $R_i$ the arc with first place $i + 1$. Since $n \ge 2k$, each arc that meets $A$ and is not $A$ is one of these. The arcs $L_i$ and $R_i$ together have $2k \le n$ places in a row, so they are disjoint. So at most one of them is in $\mathcal{G}$, for each $i$. This gives $\lvert \mathcal{G} \rvert \le 1 + (k - 1) = k$.

Now let $n > 2k$ and $\lvert \mathcal{G} \rvert = k$. Then exactly one of $L_i$ and $R_i$ is in $\mathcal{G}$, for each $i$. The arcs $L_i$ and $R_{i+1}$ lie in the $2k + 1 \le n$ places from $i - k + 1$ to $i + k + 1$ and are disjoint. So $L_i \in \mathcal{G}$ gives $R_{i+1} \notin \mathcal{G}$, and then $L_{i+1} \in \mathcal{G}$. So there is a number $p$ with $1 \le p \le k$ such that $R_i \in \mathcal{G}$ for $i < p$ and $L_i \in \mathcal{G}$ for $i \ge p$. The first places of these arcs are $2, \dots, p$ and $p - k + 1, \dots, 0$. Together with $A$ we get all arcs whose first place is between $p - k + 1$ and $p$. These are the arcs that contain $p$.
:::

@fig:sset-circle shows the pairs of the proof for $n = 8$ and $k = 3$.

::: figure fig:sset-circle {fig=d7-sset-circle width=1}
The circle with $n = 8$ places and arcs with $k = 3$ places, drawn as thick lines outside the circle. (a) The arc $A$ with the places 1, 2, 3 and the four arcs that meet it. They form the pairs $L_1, R_1$ and $L_2, R_2$ of disjoint arcs, so at most $1 + 2 = 3$ arcs meet each other. (b) Three arcs that reach the bound. They are all the arcs that contain the place 3.
:::

For $n = 2k$ the second statement is false: the arcs $L_i$ and $R_i$ are complements, and any choice of one arc from each pair of complements works.

## The proof of the theorem

::: proof {of=thm:sset-ekr}
*The bound.* A *cyclic order* is a way to place the elements of $[n]$ on the circle, up to rotation. There are $(n-1)!$ of them. A $k$-set $S$ is an arc of a cyclic order if its elements have neighboring places. This happens in $k! \, (n-k)!$ cyclic orders: the elements of $S$ come in some order, and then the other elements in some order.

We count the pairs of a cyclic order and a member of $\mathcal{F}$ that is an arc of it. By @lem:sset-circle each order occurs in at most $k$ pairs. So
$$ \lvert \mathcal{F} \rvert \cdot k! \, (n-k)! \le k \cdot (n-1)! , $$ {#eq:sset-circle-count}
and $\frac{k \, (n-1)!}{k! \, (n-k)!} = \binom{n-1}{k-1}$.

*Equality.* Let $n > 2k$ and $\lvert \mathcal{F} \rvert = \binom{n-1}{k-1}$. For $k = 1$ the family has one member, and this is a star. Let $k \ge 2$. Now @eq:sset-circle-count is an equality, so in every cyclic order exactly $k$ arcs are in $\mathcal{F}$. By the lemma they are the arcs that contain one element. We call this element the *center* of the order. It is unique, since the arcs that contain $p$ have only the place $p$ in common.

*The center does not change.* Take one cyclic order, and number its places $0, 1, \dots, n - 1$ modulo $n$ such that the center $x$ has the place 0. Let $T_s$ be the arc with first place $s$. So $T_s \in \mathcal{F}$ exactly for $-k + 1 \le s \le 0$. Exchange the elements at the places $i$ and $i + 1$, where $1 \le i \le n - 2$. We claim that $x$ is also the center of the new order.

Only two arcs become other sets: $T_{i-k+1}$, which ends at the place $i$, and $T_{i+1}$, which starts at the place $i + 1$. The first one contains the place 0 only if $i \le k - 1$. The second one contains it only if $i + k \ge n$. Since $k - 1 < n - k$, at most one of them contains $x$. If none does, the $k$ arcs that contain $x$ are the same sets as before, so $x$ stays the center.

Otherwise we can assume $i \le k - 1$, because the other case is its mirror image. Then $k - 1$ of the arcs that contain $x$ are unchanged members of $\mathcal{F}$. The arcs that do not contain $x$, except for $T_{i+1}$, are unchanged sets outside $\mathcal{F}$. So one more arc of the new order is in $\mathcal{F}$, and it is $T_{i-k+1}$ or $T_{i+1}$. If it is $T_{i-k+1}$, then $x$ is the center. Suppose that it is $T_{i+1}$. By the lemma the first places of the $k \ge 2$ arcs in $\mathcal{F}$ are neighbors, so $i$ or $i + 2$ is one of them. But $1 \le i$ and $i + 2 \le k + 1 \le n - k$, and all first places except $i + 1$ lie between $n - k + 1$ and $n$ modulo $n$. This is a contradiction.

*The end.* Exchanges of neighbors at the places $1, \dots, n-1$ lead from one cyclic order to every other one. So $x$ is the center of all cyclic orders. Each $k$-set that contains $x$ is an arc of some cyclic order, so it is in $\mathcal{F}$. So $\mathcal{F}$ contains the star of $x$, and both have the same number of members.
:::

::: example ex:sset-seven-three (The numbers for $n = 7$ and $k = 3$)
There are 35 triples in $[7]$ and $6! = 720$ cyclic orders. Each triple is an arc in $3! \cdot 4! = 144$ of them. An intersecting family has at most 3 arcs in each order, so at most $3 \cdot 720 / 144 = 15$ members. This is three sevenths of all triples. In general the bound is the fraction $k/n$ of all $k$-sets, because $\binom{n-1}{k-1} = \frac{k}{n} \binom{n}{k}$.
:::

::: pitfall pit:sset-small-n (The range of $n$)
The bound @eq:sset-ekr is false for $n < 2k$. For $n = 5$ and $k = 3$ all 10 triples form an intersecting family, but $\binom{4}{2} = 6$. For $n = 2k$ the bound is true, but the star is not the only family that reaches it. For $n = 4$ and $k = 2$ the triangle $12, 13, 23$ has 3 members, as many as a star. @exr:sset-half counts all families of the largest size for $n = 2k$.
:::

## Shifts

The first proof of the theorem used another tool, and we need it in the next sections. We push the members of a family toward small elements, one exchange at a time.

::: definition def:sset-shift (Shift)
Let $\mathcal{F}$ be a family of subsets of $[n]$ and let $1 \le i < j \le n$. For $A \in \mathcal{F}$ let
$$ S_{ij}(A) = \begin{cases} (A \setminus \{j\}) \cup \{i\} & \text{if } j \in A, \; i \notin A, \; (A \setminus \{j\}) \cup \{i\} \notin \mathcal{F}, \\ A & \text{otherwise.} \end{cases} $$
The *shift* of $\mathcal{F}$ is the family $S_{ij}(\mathcal{F}) = \{ S_{ij}(A) : A \in \mathcal{F} \}$. If $S_{ij}(\mathcal{F}) = \mathcal{F}$, we say that $\mathcal{F}$ is *stable* under $S_{ij}$.
:::

An operation of this kind, which replaces a family by a simpler one of the same size, is called a **compression**. Here is a useful way to read the definition. For a set $A$ let $A^*$ be the set that we get when $i$ and $j$ exchange their roles. So $A^* = A$ if $A$ contains both or none of them, and $A^{**} = A$. Then
$$ A \in S_{ij}(\mathcal{F}) \iff \begin{cases} A \in \mathcal{F} \text{ or } A^* \in \mathcal{F} & \text{if } i \in A, \; j \notin A, \\ A \in \mathcal{F} \text{ and } A^* \in \mathcal{F} & \text{if } j \in A, \; i \notin A, \\ A \in \mathcal{F} & \text{otherwise.} \end{cases} $$ {#eq:sset-shift-rule}
If one of the two sets $A$ and $A^*$ is in $\mathcal{F}$, then the one with $i$ is in the shift. The one with $j$ is in the shift only if both were in $\mathcal{F}$.

::: proposition prop:sset-shift
Let $\mathcal{F}$ be a family of subsets of $[n]$.

1. $S_{ij}(\mathcal{F})$ has as many members of each size as $\mathcal{F}$.
2. If $\mathcal{F}$ is intersecting, then $S_{ij}(\mathcal{F})$ is intersecting.
3. If we apply shifts that change the family, then the process stops after finitely many steps.
:::

::: proof
*Part 1.* By @eq:sset-shift-rule, $S_{ij}(\mathcal{F})$ and $\mathcal{F}$ have the same number of members in each pair $\{A, A^*\}$, and $A$ and $A^*$ have the same size.

*Part 2.* Suppose that $A, B \in S_{ij}(\mathcal{F})$ and $A \cap B = \emptyset$. They are not both in $\mathcal{F}$, so let $A \notin \mathcal{F}$. By @eq:sset-shift-rule, $A$ contains $i$ and not $j$, and $A^* \in \mathcal{F}$. Since $B$ is disjoint from $A$, we have $i \notin B$. If $j \in B$, then $B^* \in \mathcal{F}$ by the second line of the rule. If $j \notin B$, then $B^* = B \in \mathcal{F}$ by the third line. In both cases $A^*$ and $B^*$ are members of $\mathcal{F}$, and $A^* \cap B^* = (A \cap B)^* = \emptyset$. This is a contradiction.

*Part 3.* Consider the sum of all elements of all members. Each member that changes replaces $j$ by the smaller number $i$, so the sum becomes smaller. It is a nonnegative integer, so this happens finitely many times.
:::

::: example ex:sset-shift (A triangle moves down)
Take $\mathcal{F} = \{23, 24, 34\}$. The shift $S_{12}$ replaces $23$ by $13$ and $24$ by $14$. Then $S_{23}$ replaces $13$ by $12$ and $34$ by $24$, and we have $\{12, 14, 24\}$. The shift $S_{34}$ gives $\{12, 13, 23\}$. This family is stable under all shifts. The set $23$ stays, although $S_{12}$ and $S_{13}$ could move it to $13$ or $12$, because both are in the family. The sum of all elements goes from 18 to 16, 14 and 12.
:::

The final family can depend on the order of the shifts. From $12, 14, 23$ the shift $S_{34}$ leads to $12, 13, 23$, and $S_{12}$ leads to $12, 13, 14$, and both are stable. But the final family always has this property: if $j \in A \in \mathcal{F}$, $i \notin A$ and $i < j$, then $(A \setminus \{j\}) \cup \{i\} \in \mathcal{F}$.

::: check chk:sset-intersecting
1. How many intersecting families of 4 pairs are there in $[5]$? Which theorem gives the answer?
2. For $n = 8$ and $k = 3$, in how many cyclic orders is a given triple an arc? Check that @eq:sset-circle-count gives the bound 21.
3. Apply $S_{12}$ to the family $\{2\}, \{1, 3\}, \{2, 3\}$. Which members stay, and why?
:::
