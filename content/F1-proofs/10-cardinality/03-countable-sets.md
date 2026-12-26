---
title: Countable sets
---

The hotel of the opening has one room for each natural number. Which sets of guests fit into it, one guest per room? A finite set fits, and so does $\mathbb{N}$. @ex:card-integers puts $\mathbb{Z}$ into the hotel. This section shows that $\mathbb{N} \times \mathbb{N}$ and $\mathbb{Q}$ fit as well. The sets that fit are the smallest infinite sets, and they are the sets whose elements you can list in a sequence.

## Countable and countably infinite

::: definition def:countable (Countable set)
A set $A$ is **countably infinite** if $A \approx \mathbb{N}$. A set is **countable** if it is finite or countably infinite.
:::

::: lean def:countable
:::

A bijection $f \colon \mathbb{N} \to A$ is a list $f(0), f(1), f(2), \dots$ of the elements of $A$ in which each element appears exactly once. So a countably infinite set is a set whose elements you can list as a sequence. By @ex:card-even-numbers and @ex:card-integers, the even numbers and the integers are countably infinite. Some books use the word "countable" only for countably infinite sets, and some say "denumerable"; in this book countable sets include the finite ones.

The first fact is that $\mathbb{N}$ has no infinite subsets of a smaller size.

::: lemma lem:card-subset-nat (Infinite subsets of the natural numbers)
Each infinite subset $S$ of $\mathbb{N}$ is countably infinite. Hence each subset of $\mathbb{N}$ is countable.
:::

::: proof
We list the elements of $S$ in increasing order. By the well-ordering principle (@thm:well-ordering), each nonempty subset of $\mathbb{N}$ has a least element. Define $s \colon \mathbb{N} \to S$ by recursion:
$$ s(0) = \min S, \qquad s(k + 1) = \min \{x \in S \mid x > s(k)\} . $$
The set in the second formula is not empty: otherwise $S \subseteq \{0, 1, \dots, s(k)\}$, and $S$ would be finite by @prop:card-subset-finite. So $s$ is defined, and $s(k) < s(k + 1)$ for each $k$. Hence $s$ is strictly increasing, and so injective. By induction $s(k) \geq k$ for each $k$.

To prove that $s$ is surjective, let $x \in S$. Since $s(x) \geq x$, there is a least $k$ with $s(k) \geq x$. If $k = 0$, then $s(0) = \min S \leq x$, so $s(0) = x$. If $k > 0$, then $s(k - 1) < x$ by the choice of $k$, so $x$ lies in the set $\{y \in S \mid y > s(k - 1)\}$, whose least element is $s(k)$. Hence $s(k) \leq x$, and so $s(k) = x$. So $s$ is a bijection, and $S \approx \mathbb{N}$.
:::

::: lean lem:card-subset-nat
:::

## Three tests for countable sets

To prove that a set is countable, you do not need a bijection. An injection into $\mathbb{N}$ is enough, and so is a list in which the elements may repeat.

::: proposition prop:countable-iff-injection (Three forms of countable)
For a set $A$, the following are equivalent.

1. $A$ is countable.
2. There is an injective function $f \colon A \to \mathbb{N}$.
3. $A$ is empty, or there is a surjective function $g \colon \mathbb{N} \to A$.
:::

::: proof
(1) implies (2). If $A$ is countably infinite, a bijection $A \to \mathbb{N}$ is injective. If $A$ is finite, take a bijection $u \colon A \to \{1, \dots, n\}$; as a function into $\mathbb{N}$ it is injective.

(2) implies (1). The function $f$ is a bijection from $A$ onto its image $f(A)$, a subset of $\mathbb{N}$. By @lem:card-subset-nat, $f(A)$ is finite or $f(A) \approx \mathbb{N}$. In the first case $A$ is finite, and in the second $A \approx \mathbb{N}$, by @prop:card-equinumerous-equivalence.

(1) implies (3). If $A$ is countably infinite, a bijection $\mathbb{N} \to A$ is surjective. Let $A$ be finite and not empty, with a bijection $h \colon \{1, \dots, n\} \to A$, where $n \geq 1$. Define $g(k) = h(k)$ for $1 \leq k \leq n$, and $g(k) = h(1)$ for $k = 0$ and for $k > n$. Then $g$ takes each value of $h$, so it is surjective.

(3) implies (2). If $A$ is empty, the empty function is injective. Otherwise let $g \colon \mathbb{N} \to A$ be surjective. For $a \in A$ the set $g^{-1}(\{a\})$ is a nonempty subset of $\mathbb{N}$, so it has a least element by @thm:well-ordering. Let $f(a)$ be this least element. Then $g(f(a)) = a$ for each $a \in A$. So $g$ is a left inverse of $f$, and $f$ is injective by @prop:left-inverse-injective.
:::

::: lean prop:countable-iff-injection
:::

Form (3) is the list form: $g(0), g(1), g(2), \dots$ is a list of the elements of $A$ in which each element appears at least once. The last step of the proof removes the repeats: it keeps each element at its first place in the list. This choice of "first place" is a rule, so the proof needs no axiom of choice.

::: corollary cor:card-subset-countable (Subsets of countable sets)
Each subset of a countable set is countable.
:::

::: proof
Let $S \subseteq A$ and let $f \colon A \to \mathbb{N}$ be injective. Then $f$ restricted to $S$ is injective, so $S$ is countable by @prop:countable-iff-injection.
:::

::: lean cor:card-subset-countable
:::

::: corollary cor:card-image-countable (Images of countable sets)
Let $A$ be countable and $f \colon A \to B$ surjective. Then $B$ is countable.
:::

::: proof
If $A$ is empty, so is $B$. Otherwise there is a surjection $g \colon \mathbb{N} \to A$. Then $f \circ g \colon \mathbb{N} \to B$ is surjective by @prop:comp-surjective, so $B$ is countable by @prop:countable-iff-injection.
:::

::: lean cor:card-image-countable
:::

## The pairs of natural numbers

The set $\mathbb{N} \times \mathbb{N}$ looks larger than $\mathbb{N}$: it is a whole grid, with one copy of $\mathbb{N}$ in each row. If you list the row $m = 0$ first, you never reach the second row. The trick is to list the grid along its diagonals, as in @fig:pairing-zigzag. The diagonal $m + n = d$ holds the $d + 1$ pairs $(d, 0), (d - 1, 1), \dots, (0, d)$. The diagonals before it hold $1 + 2 + \dots + d$ pairs. Let
$$ T(d) = 0 + 1 + 2 + \dots + d = \frac{d(d + 1)}{2} , $$
the triangular numbers $0, 1, 3, 6, 10, 15, \dots$, by @prop:gauss-sum. Then the diagonal $d$ starts at the place $T(d)$ of the list, and $(m, n)$ is at the place $T(m + n) + n$.

::: figure fig:pairing-zigzag {fig=f1-pairing-zigzag width=0.62}
The Cantor pairing. The pair $(m, n)$ sits at the point with coordinates $m$ and $n$, and its number is its place in the list. The list runs along the diagonals $m + n = 0, 1, 2, \dots$, each one from the axis of $m$ to the axis of $n$. The pair $(3, 4)$ has the number $T(7) + 4 = 32$.
:::

::: proposition prop:card-pairing (Cantor pairing)
The function $\pi \colon \mathbb{N} \times \mathbb{N} \to \mathbb{N}$, $\pi(m, n) = T(m + n) + n$, is a bijection. Hence $\mathbb{N} \times \mathbb{N}$ is countably infinite.
:::

::: proof
For $d \in \mathbb{N}$, let $B_d$ be the block of natural numbers $p$ with $T(d) \leq p < T(d + 1)$. Since $T(d + 1) = T(d) + d + 1$, the block $B_d$ holds the $d + 1$ numbers $T(d), T(d) + 1, \dots, T(d) + d$. Since $T(0) = 0$ and $T$ is strictly increasing, the blocks are disjoint, and each natural number $p$ lies in exactly one block: the block $B_d$ for the largest $d$ with $T(d) \leq p$.

If $m + n = d$, then $0 \leq n \leq d$, so $\pi(m, n) = T(d) + n$ lies in $B_d$.

Injective: let $\pi(m, n) = \pi(m', n') = p$. Then $p$ lies in $B_{m + n}$ and in $B_{m' + n'}$, so $m + n = m' + n' = d$. Then $n = p - T(d) = n'$, and $m = d - n = m'$.

Surjective: let $p \in \mathbb{N}$, and let $B_d$ be its block. Put $n = p - T(d)$, which lies in $\{0, \dots, d\}$, and $m = d - n \geq 0$. Then $\pi(m, n) = T(d) + n = p$.
:::

::: lean prop:card-pairing
:::

::: example ex:card-pairing-compute (Pairing by hand)
For $(3, 4)$: $d = 7$ and $T(7) = 28$, so $\pi(3, 4) = 28 + 4 = 32$. In the other direction, take $p = 100$. The triangular numbers near 100 are $T(13) = 91$ and $T(14) = 105$, so $p$ lies in the block $B_{13}$. Then $n = 100 - 91 = 9$ and $m = 13 - 9 = 4$, so $\pi(4, 9) = 100$.
:::

The proof of surjectivity is a method to compute the inverse of $\pi$. It finds the block of $p$ by trying $d = 0, 1, 2, \dots$ in turn.

::: algorithm alg:pairing (Cantor pairing and its inverse)
1. to compute $\pi(m, n)$: let $d = m + n$, and return $d(d + 1)/2 + n$
2. to compute the inverse at $p$: let $d = 0$
3. while $(d + 1)(d + 2)/2 \leq p$
4. | $d = d + 1$
5. let $n = p - d(d + 1)/2$ and $m = d - n$, and return $(m, n)$
:::

The Go programs of this volume follow the algorithm line by line:

```go file=examples/F1/pairing/pairing.go region=pair
d := m + n           // the diagonal of (m, n)
return d*(d+1)/2 + n // the places of the earlier diagonals, then n
```

```go file=examples/F1/pairing/pairing.go region=unpair
d := uint64(0)
for (d+1)*(d+2)/2 <= p { // the diagonal d+1 starts at or before p
    d++
}
n = p - d*(d+1)/2 // the place of p on its diagonal
m = d - n
return m, n
```

The loop runs about $\sqrt{2p}$ times, since $T(d)$ is close to $d^2/2$. A program for large numbers computes $d$ from a square root instead (@exr:card-pairing-compute).

## The rational numbers

::: theorem thm:rationals-countable (The rational numbers are countable)
The set $\mathbb{Q}$ is countably infinite.
:::

::: proof
Let $P = \{1, 2, 3, \dots\}$. The function $q \colon \mathbb{Z} \times P \to \mathbb{Q}$, $q(a, b) = a / b$, is surjective, since each rational number is a fraction of an integer and a positive integer. The set $\mathbb{Z} \times P$ is countably infinite: with the bijection $z \colon \mathbb{N} \to \mathbb{Z}$ of @ex:card-integers, the function $(m, n) \mapsto (z(m), n + 1)$ is a bijection from $\mathbb{N} \times \mathbb{N}$ to $\mathbb{Z} \times P$, and $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ by @prop:card-pairing. So $\mathbb{Q}$ is countable by @cor:card-image-countable. It is infinite by @prop:card-nat-infinite, since $\mathbb{N} \subseteq \mathbb{Q}$. A countable infinite set is countably infinite.
:::

::: lean thm:rationals-countable
:::

The proof lists each rational number many times, since $\frac12 = \frac24 = \frac36$, and @prop:countable-iff-injection removes the repeats. @fig:rationals-grid does the same by hand for the positive rationals. It writes $a/b$ in column $a$ and row $b$, walks along the diagonals, and skips each fraction that is not in lowest terms. The list begins
$$ 1, \ \tfrac12, \ 2, \ 3, \ \tfrac13, \ \tfrac14, \ \tfrac23, \ \tfrac32, \ 4, \ 5, \ \tfrac15, \ \dots $$
If $r_1, r_2, r_3, \dots$ is this list, then $0, r_1, -r_1, r_2, -r_2, \dots$ lists all of $\mathbb{Q}$, each number once.

::: figure fig:rationals-grid {fig=f1-rationals-grid width=0.62}
The positive fractions $a/b$, with $a$ along the top and $b$ down the side. The path walks the diagonals $a + b = 2, 3, 4, \dots$, and takes each fraction in lowest terms. The grey fractions, such as $\frac22$ and $\frac42$, are repeats of earlier ones, and the path skips them.
:::

This is the surprise that Cantor found in 1874 [@cantor1874]. Between any two rational numbers there are infinitely many others, so $\mathbb{Q}$ looks much larger than $\mathbb{N}$, whose elements are far apart. But the order on the line plays no role in the size of a set. A list of the rationals jumps back and forth on the line.

## A list with no repeats: the Calkin-Wilf tree

The grid needs a test for lowest terms at each step. In 2000 Neil Calkin and Herbert Wilf found a list of the positive rationals that has no repeats at all [@calkin2000]. Build a tree: the root is $\frac11$, and each fraction $\frac ab$ has two children, $\frac{a}{a + b}$ on the left and $\frac{a + b}{b}$ on the right. @fig:calkin-wilf-tree shows the first four levels.

::: figure fig:calkin-wilf-tree {fig=f1-calkin-wilf-tree width=1.0}
The first four levels of the Calkin-Wilf tree. The left child of $\frac ab$ is $\frac{a}{a + b}$, which is less than 1, and the right child is $\frac{a + b}{b}$, which is more than 1. Read level by level, from left to right, the tree lists each positive rational number exactly once.
:::

::: proposition prop:card-calkin-wilf (The Calkin-Wilf tree)
Each fraction in the Calkin-Wilf tree is in lowest terms, and each positive rational number appears in the tree exactly once.
:::

::: proof
Lowest terms. The root $\frac11$ is in lowest terms. Let $\frac ab$ be in lowest terms. A common divisor of $a$ and $a + b$ divides $(a + b) - a = b$, so it divides both $a$ and $b$, and it is 1. So $\frac{a}{a + b}$ is in lowest terms, and $\frac{a + b}{b}$ is in lowest terms in the same way. By induction on the level, each fraction of the tree is in lowest terms.

Each rational appears. Let $\frac ab$ be in lowest terms, with $a, b \geq 1$. We use strong induction on $a + b$ (@thm:strong-induction). If $a = b$, then $a = b = 1$, and $\frac11$ is the root. If $a < b$, then $\frac{a}{b - a}$ is in lowest terms (a common divisor of $a$ and $b - a$ divides $b$) and has the smaller sum $b$. By the hypothesis it appears in the tree, and its left child is $\frac{a}{a + (b - a)} = \frac ab$. If $a > b$, then $\frac{a - b}{b}$ appears in the same way, and its right child is $\frac ab$.

Each rational appears once. A left child $\frac{a}{a + b}$ is less than 1, a right child $\frac{a + b}{b}$ is more than 1, and the root equals 1. So $\frac11$ appears only at the root, a fraction less than 1 appears only as a left child, and a fraction more than 1 appears only as a right child. Suppose that some fraction appears at two places in the tree, and take one, $\frac ab$, with $a + b$ as small as possible. It is not $\frac11$. Say $a < b$. Then both places are left children, and their parents both hold $\frac{a}{b - a}$. The two parents are different places, since one place has one left child. So $\frac{a}{b - a}$ appears twice, with the smaller sum $b$. This contradicts the choice of $\frac ab$. The case $a > b$ is the same, with right children.
:::

::: lean prop:card-calkin-wilf
:::

Read the tree level by level: $\frac11, \frac12, \frac21, \frac13, \frac32, \frac23, \frac31, \frac14, \frac43, \frac35, \dots$ This is a bijection from $\mathbb{N}$ to the positive rationals. To compute it, keep a list. Start with the root, and for each fraction of the list in turn, put its two children at the end.

::: algorithm alg:calkin-wilf (The first n positive rationals of the Calkin-Wilf list)
1. let the list be $\frac11$, and let $i = 0$
2. while the list has fewer than $n$ entries
3. | let $\frac ab$ be entry $i$ of the list
4. | put $\frac{a}{a + b}$ and then $\frac{a + b}{b}$ at the end of the list
5. | $i = i + 1$
6. return the first $n$ entries of the list
:::

```go file=examples/F1/calkinwilf/calkinwilf.go region=levels
list := []Frac{{1, 1}} // the root
for i := 0; len(list) < n; i++ {
    a, b := list[i].A, list[i].B
    list = append(list, Frac{a, a + b}, Frac{a + b, b}) // the children of list[i]
}
return list[:n]
```

The tests of the program check the first ten fractions above, and they check on the first 4095 entries that no fraction repeats and that each fraction $\frac ab$ in lowest terms with $a + b \leq 13$ appears.

::: pitfall pit:card-list-order
A list of a countable set need not respect any order of the set. The rationals have no least positive element, so no list of them can be in increasing order. A proof that a set is countable must not assume that the list is increasing.
:::

::: pitfall pit:card-row-by-row
Listing $\mathbb{N} \times \mathbb{N}$ row by row, $(0, 0), (0, 1), (0, 2), \dots$, gives a sequence that never reaches $(1, 0)$. So it is not a list of $\mathbb{N} \times \mathbb{N}$. Each element must appear at some finite place.
:::

::: check chk:card-countable
1. Compute $\pi(2, 5)$, and find the pair at the place 20.
2. Find the parent of $\frac57$ in the Calkin-Wilf tree, and its parent in turn, up to the root.
3. Why is the set of positive odd numbers countable?
:::
