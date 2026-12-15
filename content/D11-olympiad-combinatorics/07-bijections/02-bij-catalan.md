---
title: Catalan objects
---

D1 Chapter 7 defined the [[catalan-number|Catalan number]] $C_n$ as the number of binary trees with $n$ nodes (@def:catalan-number). It showed that $C_n$ also counts the Dyck paths of length $2n$ (@prop:gf-dyck-count), the bracketings of a product of $n + 1$ factors, and the triangulations of a convex polygon with $n + 2$ corners (@prop:gf-triangulations). Each proof cut an object into two smaller objects of the same family and found the recurrence @eq:gf-catalan-rule. The recurrence proves that the counts agree, but it does not say which path belongs to which triangulation. This section gives direct maps, and then counts the Dyck paths with no recurrence at all.

## Four families, one object

Take a convex polygon with the corners $0, 1, \dots, n + 1$ in order around it, and call the side from $0$ to $n + 1$ the base. In a triangulation the base lies in exactly one triangle. Let $k$ be its third corner. The triangle cuts off the polygon $0, 1, \dots, k$ on its left side and the polygon $k, \dots, n + 1$ on its right side, and the other triangles triangulate these two smaller polygons. A polygon with two corners is a single side, with no triangle.

Send the triangle on the base to the root of a binary tree. Its left subtree is the tree of the left polygon, and its right subtree is the tree of the right polygon. This is the dual tree of the opening figure. Each triangle gives one node, so a triangulation of a polygon with $n + 2$ corners gives a tree with $n$ nodes. The inverse map reads the root first. If the left subtree has $\ell$ nodes, the third corner of the triangle on the base is $k = \ell + 1$, and the two subtrees give the triangulations of the polygons $0, \dots, k$ and $k, \dots, n + 1$. Both maps work by induction on $n$, and each undoes the other.

The bracketings fit the same picture. Write the letters $a, b, c, \dots$ on the sides from $0$ to $1$, from $1$ to $2$, and so on, up to the side from $n$ to $n + 1$. Then go up from the small triangles to the base: when a triangle has products $X$ and $Y$ on its left and right sides, write $(XY)$ on its third side. Each diagonal gets the product of the letters on the sides that it cuts off, and the base gets a bracketing of the whole product. This is the map from trees to bracketings of D1 Chapter 7, with the leaves of the tree on the sides of the polygon. @fig:bij-catalan-family shows all four families for $n = 3$, in columns that match under the maps.

::: figure fig:bij-catalan-family {fig=d11-bij-catalan-family}
The five Catalan objects of each kind for $n = 3$. Each column holds a Dyck path of length 6, its binary tree, its bracketing of $abcd$, and its triangulation of a pentagon. The corners of each pentagon are $0, 1, 2, 3, 4$ from the lower left, clockwise, and the base is the bottom side.
:::

A bijection is also an algorithm, and a program can check it on all small cases. The program `examples/D11/catalan` builds the tree of a Dyck word, the triangulation of a tree and the tree of a triangulation. Its central step cuts a Dyck word at its first return to the axis, as in the proof of @prop:gf-dyck-count:

```go file=examples/D11/catalan/catalan.go region=parse
if w == "" {
    return nil
}
h := 0
for i, c := range w {
    if c == 'U' {
        h++
    } else {
        h--
    }
    if h == 0 { // the first return: w = U w[1:i] D w[i+1:]
        return &Tree{L: Parse(w[1:i]), R: Parse(w[i+1:])}
    }
}
```

The tests run through all 16796 Dyck words of length 20. For each word they check that the tree gives the word back and that the triangulation has $n$ triangles with diagonals that do not cross. They also check that no triangulation comes twice, and that the triangulation gives the same tree back.

## The cycle lemma

Chapter 5 proved a cycle lemma for integers with sum 1 around a circle: exactly one start gives only positive partial sums (@lem:php-cycle). When all the numbers are at most 1, the same argument counts the good starts for any positive sum.

Let $x_0, x_1, \dots, x_{m-1}$ be integers around a circle, with the indices taken modulo $m$. A start $s$ is good when the $m$ partial sums $x_s$, $x_s + x_{s+1}$, ..., $x_s + \dots + x_{s+m-1}$ are all positive. Let $P_0 = 0$ and $P_j = x_0 + \dots + x_{j-1}$, and extend this to all integers $j$ by $P_{j+m} = P_j + k$, where $k$ is the sum of the $x_i$. As in Chapter 5, the partial sums from $s$ are $P_{s+j} - P_s$ for $j = 1, \dots, m$. @fig:bij-cycle-lemma draws the walk $P_0, P_1, P_2, \dots$ for a sequence with $m = 7$ and $k = 3$.

::: figure fig:bij-cycle-lemma {fig=d11-bij-cycle-lemma}
The walk of the partial sums of $1, -1, 1, 1, -1, 1, 1$, taken twice around the circle. After one turn the walk is 3 units higher. The good starts are $s = 2, 5, 6$, the places in the first turn where the walk is at its level for the last time. The dashed lines show that the walk stays above each of them.
:::

::: theorem thm:bij-cycle-lemma (The cycle lemma)
Let $x_0, \dots, x_{m-1}$ be integers around a circle, each at most 1, with the sum $k \ge 1$. Then exactly $k$ of the $m$ starts are good [@dvoretzky1947].
:::

::: proof
A start $s$ is good exactly when $P_t > P_s$ for all $t > s$. The condition for $s < t \le s + m$ is the definition. For larger $t$ it follows by induction on $t$, since $P_t = P_{t-m} + k > P_{t-m}$ and $t - m > s$. So we may treat all integers $s$ as starts, and the starts $s$ and $s + m$ are good together.

Since $P_{j+m} = P_j + k$ with $k \ge 1$, the walk tends to $+\infty$ to the right and to $-\infty$ to the left. So for each integer $v$ the set of indices $t$ with $P_t \le v$ is not empty and has a largest element. Call it $t(v)$. Then $P_{t(v)+1} > v$, and a step goes up by at most 1, so $P_{t(v)} \ge P_{t(v)+1} - 1 \ge v$. Hence $P_{t(v)} = v$, and $P_t > v$ for all $t > t(v)$. So $t(v)$ is a good start. Conversely, if $s$ is a good start, then $s$ is the last index with $P_t \le P_s$, so $s = t(P_s)$.

So the good starts are the indices $t(v)$, one for each integer $v$. Different levels give different starts, and $t(v) < t(v + 1)$, since $P_t \le v$ implies $P_t \le v + 1$. Also $t(v + k) = t(v) + m$, since the walk after $m$ steps is the same walk moved up by $k$. Let $t(v_0)$ be the least good start with $t(v_0) \ge 0$. Then $t(v_0 - 1) < 0$, so $t(v_0 + k - 1) = t(v_0 - 1) + m < m$, while $t(v_0 + k) = t(v_0) + m \ge m$. So the good starts in $0, 1, \dots, m - 1$ are exactly $t(v_0), \dots, t(v_0 + k - 1)$, and there are $k$ of them.
:::

The condition that each $x_i$ is at most 1 was used once, for the step from $P_{t(v)+1}$ down to $P_{t(v)}$. It cannot be dropped: the sequence $3, -1$ has the sum 2, but only the start 0 is good. For the sum $k = 1$ the condition is not needed, and the theorem becomes @lem:php-cycle.

## Counting the good words

The cycle lemma counts good starts on one circle. To count good words, we count pairs, as in Chapter 6.

::: proposition prop:bij-good-words (Words with positive partial sums)
Let $a > b \ge 0$. Among the $\binom{a+b}{a}$ words with $a$ letters $+1$ and $b$ letters $-1$, exactly
$$ \frac{a - b}{a + b} \binom{a + b}{a} $$
have all their partial sums positive.
:::

::: proof
Let $m = a + b$, and call a word good when all its partial sums are positive, that is, when the start 0 is good. Count the pairs $(x, s)$, where $x$ is a word with $a$ letters $+1$ and $b$ letters $-1$, and $s$ is a good start of $x$ read around a circle. Each word has the sum $a - b \ge 1$, so by @thm:bij-cycle-lemma there are $(a - b) \binom{a+b}{a}$ pairs.

Send the pair $(x, s)$ to the word $y = x_s x_{s+1} \cdots x_{s+m-1}$, the rotation of $x$ that starts at $s$. Then $y$ is good. For a good word $y$ and each $s$ in $0, \dots, m - 1$ there is exactly one word $x$ whose rotation from $s$ is $y$, and $s$ is a good start of that $x$. So the map is $m$ to 1 onto the good words, and the number of good words is $(a - b) \binom{a+b}{a} / m$.
:::

The proof never asks whether the $m$ rotations of a word are different. The word $+1, +1, -1, +1, +1, -1$ has only three different rotations, yet the count of pairs is still right, since the pairs record the start $s$ and not only the rotated word. The proposition is the ballot theorem of D1 Chapter 3 (@thm:ballot): a count of the votes in which $A$ stays strictly ahead is a good word, with $+1$ for a vote for $A$. D1 proved it with the reflection principle. The cycle lemma gives a second proof, and it extends to steps of other sizes, where no reflection is available.

::: example ex:bij-catalan-rotation (The Catalan numbers by rotation)
Take $a = n + 1$ and $b = n$. A good word starts with $+1$, and the rest of it has partial sums at least 0 and the sum 0. So the rest is a Dyck path of length $2n$, with $+1$ for $U$ and $-1$ for $D$, and each Dyck path arises once. By @prop:bij-good-words,
$$ C_n = \frac{1}{2n + 1} \binom{2n + 1}{n} = \frac{1}{2n + 1} \cdot \frac{(2n + 1)!}{n! \, (n + 1)!} = \frac{1}{n + 1} \binom{2n}{n} . $$
This is a third proof of the Catalan formula @thm:catalan-formula, after the generating function and the reflection of D1. For $n = 2$ the $\binom{5}{2} = 10$ words split into 2 classes of 5 rotations, and the good words are $+1 +1 -1 +1 -1$ and $+1 +1 +1 -1 -1$, the Dyck paths $UDUD$ and $UUDD$ with $+1$ in front.
:::

The same count works for trees in which each node has $r$ children. Read the tree in a fixed order and write $1$ for each leaf and $1 - r$ for each inner node. The sum is 1, and a good start picks one tree out of each class of rotations. @exr:bij-ternary carries this out for $r = 3$. G. N. Raney used the cycle lemma in this way to find the coefficients of the inverse of a power series [@raney1960].

::: check chk:bij-catalan
1. In @fig:bij-catalan-family, find the triangulation of the path $UUDDUD$ and check that the side from 0 to 2 carries the product $(ab)$.
2. Find the good starts of $1, 1, -1, 1, -1, 1$ and check @thm:bij-cycle-lemma.
3. How many words with four letters $+1$ and two letters $-1$ have all partial sums positive? List them.
:::
