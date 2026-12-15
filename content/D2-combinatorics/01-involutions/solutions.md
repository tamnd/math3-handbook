---
title: Solutions
---

## Check yourself

::: answer chk:invol-bijections
A binary word of length $n$ is the same as the subset of the places that hold a 1, so the generating function is $\sum_k \binom{n}{k} x^k = (1 + x)^n$. As a bijection, a word is a choice in each place of the term $1$ or the term $x$ of one factor $1 + x$. The path $UUDUDDUD$ has its first return after 6 letters, with $P_1 = UDUD$ and $P_2 = UD$. Its image is $UUDDUDUD$, with the first return after 4 letters.
:::

::: answer chk:invol-signed-sets
The left side is $1 - 5 + 10 - 10 = -4$, and the right side is $(-1)^3\binom{4}{3} = -4$. The fixed points are the four 3-subsets of $[4]$. The second map is an involution, because toggling 1 or 3 does not change whether 2 is in $S$, so the second step toggles the same element. It changes the size by one, so it reverses the sign, and it has no fixed points.
:::

::: answer chk:invol-inclusion-exclusion
The permutation $132$ has the single fixed point 1, so the pairs are $(132, \varnothing)$ and $(132, \{1\})$, and the involution exchanges them. For $n = 3$ and $m = 1$, the sum is $\binom{3}{1}\binom{1}{1} - \binom{3}{2}\binom{2}{1} + \binom{3}{3}\binom{3}{1} = 3 - 6 + 3 = 0$.
:::

::: answer chk:invol-determinants
The six transitive tournaments are fixed, and they give the six terms $\operatorname{sgn} \sigma\, x_1^{\sigma(1)-1}x_2^{\sigma(2)-1}x_3^{\sigma(3)-1}$. The two 3-cycles have the scores $(1, 1, 1)$. The cycle $1 \to 2 \to 3 \to 1$ has $e = 2$ and the term $x_1x_2x_3$, and the cycle $1 \to 3 \to 2 \to 1$ has $e = 1$ and the term $-x_1x_2x_3$. The involution exchanges the names 1 and 2, and this turns each 3-cycle into the other. With the scores $(2, 1, 2, 1)$ the first pair with equal scores is $(1, 3)$, so $\iota$ exchanges the names 1 and 3.
:::

::: answer chk:invol-garsia-milne
We have $f(\{1, 2\}) = \{3, 4\}$, which is fixed by $\beta$, so $\Phi(\{1, 2\}) = \{3, 4\}$. Next, $f(\{2, 4\}) = \{1, 4\}$, then $\beta$ gives $\{4\}$, $f^{-1}$ gives $\{2\}$, $\alpha$ gives $\{2, 5\}$ and $f$ gives $\{2, 4\}$, which is fixed by $\beta$. So $\Phi(\{2, 4\}) = \{2, 4\}$. In the proof, the walk enters $A$ only by a step $f^{-1}$, and it arrives there at a negative element. Every fixed point of $\alpha$ is positive, so the walk cannot stop in $A$.
:::

::: answer chk:invol-catalan
The path splits as $UUD$, $UD$, $D$, $UD$. So 1 opens a block of two elements, 2 is a block of its own, 3 joins the block of 1, and 4 is a block of its own: the partition is $\{1, 3\}, \{2\}, \{4\}$. The word $DUUDUDU$ has the sum 1, and its rotation by 1 is $UUDUDUD$, with the partial sums $1, 2, 1, 2, 1, 2, 1$. Without the first letter this is $UDUDUD$, the contour of a root with three children, all of them leaves.
:::

## Exercises

::: solution exr:invol-small-signed-sums
1. The sum is $1 - 4 + 6 - 4 + 1 = 0$, and the toggle of 4 has no fixed points.
2. There is one composition with one part, three with two parts, three with three parts and one with four parts, so the sum is $-1 + 3 - 3 + 1 = 0$. If the first part is 1, merge it into the second part. Otherwise split a part 1 off the front of the first part. In terms of the set of the places where the parts end, this is the toggle of 1. So it is an involution, it changes the number of parts by one, and it has no fixed points.
3. Three permutations are even and three are odd, so the sum is 0. The map $\sigma \mapsto \sigma \circ (1\ 2)$ is an involution with no fixed points that reverses the sign.
:::

::: solution exr:invol-toggle-five
The set $A$ has the $1 + 5 + 10 = 16$ subsets of $[5]$ with at most two elements. The pairs are $\varnothing \leftrightarrow \{5\}$ and $\{i\} \leftrightarrow \{i, 5\}$ for $i = 1, 2, 3, 4$, five pairs in all. The six 2-subsets of $[4]$ are fixed. The signed sum is $1 - 5 + 10 = 6 = (-1)^2\binom{4}{2}$.
:::

::: solution exr:invol-catalan-three
The table lists each path with its plane tree, its binary tree and its noncrossing partition.

1. $UDUDUD$: a root with three leaf children; the binary tree whose nodes form a chain of right children; $\{1\}, \{2\}, \{3\}$.
2. $UDUUDD$: a root with a leaf child and then a child that has one child; a root whose right child has a left child; $\{1\}, \{2, 3\}$.
3. $UUDDUD$: a root whose first child has one child and whose second child is a leaf; a root with a left and a right child; $\{1, 2\}, \{3\}$.
4. $UUDUDD$: a root with one child that has two children; a root whose left child has a right child; $\{1, 3\}, \{2\}$.
5. $UUUDDD$: a path with three edges; a chain of left children; $\{1, 2, 3\}$.
:::

::: solution exr:invol-binomial-squares
Since $\binom{n}{k}^2 = \binom{n}{k}\binom{n}{n-k}$, the sum is the signed sum of the pairs $(S, T)$ of subsets of $[n]$ with $\lvert S \rvert = k$ and $\lvert T \rvert = n - k$ for some $k$, with the sign $(-1)^{\lvert S \rvert}$. If $S \neq T$, let $i$ be the least element that lies in exactly one of $S$ and $T$, and move it to the other set. The sum $\lvert S \rvert + \lvert T \rvert$ stays $n$, and $\lvert S \rvert$ changes by one, so the sign is reversed. After the move, $i$ still lies in exactly one of the two sets, and nothing below $i$ changed, so the next step moves $i$ back. The fixed points are the pairs with $S = T$, so $\lvert S \rvert = n/2$. There are none for odd $n$, and $\binom{n}{n/2}$ of them, each with the sign $(-1)^{n/2}$, for even $n$.
:::

::: solution exr:invol-ternary-sum
Give a word the sign $(-1)^{\text{number of letters } c}$. There are $\binom{n}{k}2^{n-k}$ words with $k$ letters $c$, so the signed sum is the left side. If the word has a letter other than $b$, change the first such letter from $a$ to $c$ or from $c$ to $a$. The letters $b$ before it do not change, so the next step changes the same place, and the number of letters $c$ changes by one. The only fixed point is $b^n$, which is positive, so the sum is 1.
:::

::: solution exr:invol-nc-dyck
For $\{1, 4\}, \{2, 3\}$ the letters are $UUD$, $UUD$, $D$, $D$, which gives $UUDUUDDD$. For $\{1, 2, 5\}, \{3, 4\}$ they are $UUUD$, $D$, $UUD$, $D$, $D$, which gives $UUUDDUUDDD$. The path $UUUDDUDDUD$ splits as $UUUD$, $D$, $UD$, $D$, $UD$, so the partition is $\{1, 2, 4\}, \{3\}, \{5\}$. In the path of a partition, a letter $U$ followed by $D$ occurs exactly where $i$ opens a block with $b \ge 1$ elements. The group $U^bD$ ends with a peak, and a group $D$ with $b = 0$ follows a letter $D$. So the peaks match the blocks.
:::

::: solution exr:invol-narayana-count
By @exr:invol-nc-dyck, map 4 sends the noncrossing partitions with $k$ blocks to the Dyck paths with $k$ peaks. In the contour of a plane tree, a peak $UD$ is a step down to a vertex followed at once by the step back, which happens exactly when the vertex has no children. So map 1 sends the trees with $k$ leaves to the paths with $k$ peaks. By hand, the counts are $1$ for $n = 1$, then $1, 1$ for $n = 2$, $1, 3, 1$ for $n = 3$ and $1, 6, 6, 1$ for $n = 4$. The last row is the split of @fig:invol-noncrossing by the number of blocks. The formula gives the same numbers, for instance $\frac14\binom42\binom41 = 6$. A program that lists the Dyck paths and counts their peaks confirms the formula for $n \le 10$. The row $n = 5$ is $1, 10, 20, 10, 1$.
:::

::: solution exr:invol-fuss-catalan
The word has $N = mn + 1$ steps, each at most 1, and the sum $(m - 1)n + 1 - n(m - 1) = 1$. By the cycle lemma each word has exactly one good rotation. As in the proof of @cor:invol-catalan-third-proof, each good word arises from $N$ pairs $(w, r)$, so there are $\binom{mn+1}{n}/(mn + 1)$ good words. Then
$$ \frac{1}{mn + 1}\binom{mn + 1}{n} = \frac{(mn)!}{n!\,((m-1)n + 1)!} = \frac{1}{(m-1)n + 1}\binom{mn}{n} . $$
For $m = 3$ and $n = 2$, write $a = +1$ and $b = -2$. The 21 words have 3 good ones: $aaaaabb$, $aaaabab$ and $aaabaab$. For $m = 2$ the steps are $\pm 1$ and the count is $C_n$, as in @cor:invol-catalan-third-proof.
:::

::: solution exr:invol-stirling-alternating
The number of ordered set partitions of $[n]$ into $k$ blocks is $k!\,S(n, k)$, so the sum is the signed sum of all ordered set partitions with the sign $(-1)^k$. Let $B_j$ be the block that contains $n$. If $B_j \neq \{n\}$, split $n$ off into a new block $\{n\}$ right after $B_j \setminus \{n\}$. If $B_j = \{n\}$ and $j > 1$, merge $\{n\}$ into $B_{j-1}$. A split produces a block $\{n\}$ in a place $j + 1 > 1$, and the merge undoes it. A merge produces a block of at least two elements that contains $n$, and the split undoes it. Both steps change $k$ by one. The fixed points have $B_1 = \{n\}$, and removing $B_1$ leaves an ordered set partition of $[n - 1]$ with one block fewer. So the sum $f(n)$ satisfies $f(n) = -f(n - 1)$ for $n \ge 2$, and $f(1) = -1$. Hence $f(n) = (-1)^n$.
:::

::: solution exr:invol-gm-table
With $f$ adding 2, the table is $\Phi(\{1, 2\}) = \{3, 4\}$, $\Phi(\{1, 3\}) = \{3, 5\}$ and $\Phi(\{2, 3\}) = \{4, 5\}$ in one round, and $\Phi(\{1, 4\}) = \{2, 3\}$, $\Phi(\{2, 4\}) = \{2, 4\}$ and $\Phi(\{3, 4\}) = \{2, 5\}$ in two rounds. For instance, $\{1, 4\} \to \{1, 3\} \to \{3\} \to \{1\} \to \{1, 5\} \to \{2, 3\}$. With $f$ adding 1, a 2-subset of $\{1, 2, 3, 4\}$ goes to a 2-subset of $\{2, 3, 4, 5\}$, which is fixed by $\beta$. So every chain stops after one step and $\Phi = f$.
:::

::: hint exr:invol-ring-weights
Split $A \setminus \operatorname{Fix} \iota$ into the pairs $\{a, \iota(a)\}$ and add $g$ over each pair. For @thm:invol-signed-sum take $g(a) = \operatorname{sgn} a$ in $\mathbb{Z}$, and for the weighted form take $g(a) = \operatorname{sgn}(a)\,x^{w(a)}$ in the ring of polynomials. In Mathlib this is `Finset.sum_involution`.
:::

::: hint exr:invol-tournaments-small
For $n = 3$, the two 3-cycles form the only pair, as in the answer to the check of @sec:invol-determinants. For $n = 4$, players 1 and 2 win two games together, and one of them is their game against each other. So exactly one game between a player $a \in \{1, 2\}$ and a player $b \in \{3, 4\}$ goes to $a$. Show that the choice of $a$ and $b$ decides the whole tournament, which gives four tournaments. The involution exchanges 1 and 2, and it pairs the four tournaments in two pairs.
:::

::: hint exr:invol-gm-general
The graph in the proof of @thm:invol-garsia-milne does not depend on the direction of the walk. For the second part, look at the first step of the walk.
:::

::: hint exr:invol-rotation
Let the first child $c$ of the root have the subtree $T_1$, and let $T_2$ be $T$ without $c$ and $T_1$. The contour of $T$ is $U P_1 D P_2$, where $P_1$ is the contour of $T_1$ and $P_2$ that of $T_2$. The node of $c$ has the binary tree of the children of $c$ on the left and that of the later children of the root on the right. Use induction on $n$.
:::

::: hint exr:invol-narayana-proof
Read a plane tree with $n$ edges in preorder and record the numbers $d_1, \dots, d_{n+1}$ of children. The steps $1 - d_{n+1}, \dots, 1 - d_1$, in reverse order, are at most 1 and sum to 1. Show that the sequences that come from plane trees are exactly the good ones. A leaf is a zero. Count the sequences of $n + 1$ nonnegative integers with the sum $n$ and exactly $k$ zeros, and apply the cycle lemma. You should get $\frac{1}{n+1}\binom{n+1}{k}\binom{n-1}{k-1}$, which equals the formula.
:::

::: hint exr:invol-kreweras
Show first that $K(K(\pi))$ is $\pi$ turned by one step around the circle, so $K$ is a bijection. For the count of blocks, draw the blocks of $\pi$ and of $K(\pi)$ as polygons, and use induction on $n$ by removing a block of $\pi$ that consists of consecutive points.
:::

::: hint exr:invol-cayley-hamilton
Expand the coefficients of the characteristic polynomial as signed sums over sets of disjoint cycles of a complete directed graph with loops, weighted by the entries of $A$. An entry of $A^k$ is a sum over walks of length $k$. The entry $(i, j)$ of $p_A(A)$ is then a signed sum of pairs of a walk from $i$ to $j$ and a set of cycles, with a total of $n$ edges. Find the first vertex that repeats on the walk or meets a cycle, and move a cycle from the walk to the set or back.
:::
