---
title: Well-orders
---

Write the natural numbers in a row: $0, 1, 2, 3$ and so on. Now put a new point $\infty$ at the end of the row, after all of them. The new order still has a first element, and each element except the last has a next one. Each nonempty part of it has a least element, as in $\mathbb{N}$. So the order behaves like $\mathbb{N}$, but it is longer. This section defines the orders with this property, the well-orders, and gives the first examples.

## Strict linear orders

In F1, Section 6.6, a partial order (@def:partial-order) is a relation $\le$ that is reflexive, antisymmetric and transitive. In this chapter it is easier to work with the strict relation $<$.

A *strict linear order* on a set $W$ is a relation $<$ on $W$ with three properties, for all $x, y, z \in W$:

1. it is irreflexive: $x \not< x$;
2. it is transitive: if $x < y$ and $y < z$, then $x < z$;
3. any two elements are comparable: $x < y$ or $x = y$ or $y < x$.

From a total order $\le$ of F1 (@def:total-order) you get a strict linear order: $x < y$ when $x \le y$ and $x \ne y$. In the other direction, $x \le y$ when $x < y$ or $x = y$. So the two forms carry the same information, and we use both. By irreflexivity and transitivity, at most one of the three cases of property 3 holds.

## Well-orders

::: definition def:wo-well-order (Well-order)
A **well-order** on a set $W$ is a strict linear order $<$ on $W$ such that each nonempty subset of $W$ has a least element. The pair $(W, <)$ is then a *well-ordered set*.
:::

::: lean def:wo-well-order
:::

The least element of a subset $S$ is an element $m \in S$ with $m \le s$ for each $s \in S$ (@def:least-element). By comparability it is the same as an element $m \in S$ with no $s \in S$ below it. The least element of $S$ is unique.

::: example ex:wo-first-examples (Well-orders)
1. Each strict linear order on a finite set is a well-order. A nonempty finite subset has a least element: compare its elements one by one.
2. The set $\mathbb{N}$ with its usual order is a well-order. This is the well-ordering principle of F1 (@thm:well-ordering).
3. Let $W = \mathbb{N} \cup \{\infty\}$, where $n < \infty$ for each $n \in \mathbb{N}$. A nonempty subset $S$ of $W$ contains a natural number, and then its least natural number is its least element, or $S = \{\infty\}$. So $W$ is a well-order.
4. Let $W = \{0, 1\} \times \mathbb{N}$, where $(i, m) < (j, n)$ when $i < j$, or $i = j$ and $m < n$. This is two copies of $\mathbb{N}$, one after the other. A nonempty subset $S$ has a least element: if $S$ meets the first copy, take the least element there; if not, take the least element of $S$ in the second copy.
:::

We draw a well-order as a row of points that goes from left to right. A copy of $\mathbb{N}$ is drawn with the point $n$ at the place $1 - 2^{-n}$ of an interval of length 1. Then the points crowd toward the right end of the interval, and each point has a next one. @fig:wo-opening in the chapter opening draws four well-orders in this way. They are $\mathbb{N}$, then $\mathbb{N}$ with one point after it, then two copies of $\mathbb{N}$, and last a copy of $\mathbb{N}$ for each natural number, one after the other.

## Orders that are not well-orders

::: example ex:wo-not-well (Orders that are not well-orders)
1. The integers $\mathbb{Z}$ with the usual order. The set of negative integers has no least element: below $-n$ there is $-n - 1$.
2. The rational numbers in $[0, 1]$ with the usual order. The set $\{1, \tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{8}, \dots\}$ has no least element. Here the whole set has a least element, 0, but a subset does not.
3. The set $\mathbb{N}$ with the reverse order, in which $m$ comes before $n$ when $m > n$. The whole set has no least element in this order.
:::

@fig:wo-not-well draws the first two examples.

::: figure fig:wo-not-well {fig=f3-wo-not-well width=0.95}
Two linear orders that are not well-orders. Top: in $\mathbb{Z}$ the negative integers, in colour, have no least element. Bottom: in the rationals of $[0, 1]$ the points $1, \tfrac{1}{2}, \tfrac{1}{4}$ and so on, in colour, crowd toward 0 and have no least element, although 0 is the least element of the whole set.
:::

Example 2 shows that it is not enough to check the whole set: the definition asks for a least element of each nonempty subset.

::: pitfall
A well-order is not the same as an order in which each element has only finitely many elements below it. In $\mathbb{N} \cup \{\infty\}$, the element $\infty$ has infinitely many elements below it, and the order is still a well-order. What a well-order forbids is an infinite descent, not an infinite ascent.
:::

## Facts about well-orders

::: proposition prop:wo-basic-facts (Facts about well-orders)
Let $(W, <)$ be a well-ordered set.

1. Each subset $A$ of $W$ is well-ordered by the restriction of $<$ to $A$.
2. If $W$ is nonempty, it has a least element.
3. Each element $x$ that is not the greatest element of $W$ has an immediate successor: an element $x' > x$ with no element strictly between $x$ and $x'$.
4. There is no sequence $x_0 > x_1 > x_2 > \dots$ in $W$.
:::

::: proof
1. The restriction is a strict linear order, and a nonempty subset of $A$ is a nonempty subset of $W$, so it has a least element.
2. Take $S = W$ in the definition.
3. The set $\{y \in W : y > x\}$ is nonempty, since $x$ is not the greatest element. Its least element $x'$ is greater than $x$, and an element $y$ with $x < y < x'$ would be in the set and below its least element.
4. The set $\{x_0, x_1, x_2, \dots\}$ would have a least element $x_k$, and $x_{k+1} < x_k$ is also in the set.
:::

::: lean prop:wo-basic-facts
:::

Part 3 has no partner for predecessors. In $\mathbb{N} \cup \{\infty\}$, the element $\infty$ has no immediate predecessor: below it are the natural numbers, and there is no greatest one. Points of this kind are the limits of @sec:wo-burali-forti.

The converse of part 4 is true too: a linear order with no infinite descending sequence is a well-order. Its proof chooses the terms of a descending sequence one after the other, and it uses a weak form of the axiom of choice, which Chapter 7 states (@exr:wo-descending).

## Lexicographic products

Example 4 above is a case of a general rule. Let $(A, <_A)$ and $(B, <_B)$ be strict linear orders. The *lexicographic order* on $A \times B$ is
$$ (a, b) < (a', b') \iff a <_A a', \text{ or } a = a' \text{ and } b <_B b' . $$ {#eq:wo-lex}
It compares the first coordinates, and it looks at the second coordinates only when the first ones agree, as a dictionary does with the letters of two words.

::: proposition prop:wo-lex-product (Products of well-orders)
If $A$ and $B$ are well-ordered, then $A \times B$ with the lexicographic order is well-ordered.
:::

::: proof
The order is a strict linear order: each property follows from the same property of $<_A$ and $<_B$. Let $S \subseteq A \times B$ be nonempty. Let $a_0$ be the least element of the set of first coordinates $\{a : (a, b) \in S \text{ for some } b\}$. Let $b_0$ be the least element of $\{b : (a_0, b) \in S\}$, which is nonempty. Then $(a_0, b_0) \in S$. Each $(a, b) \in S$ has $a_0 \le a$, and if $a = a_0$, then $b_0 \le b$. So $(a_0, b_0)$ is the least element of $S$.
:::

::: lean prop:wo-lex-product
:::

For $\mathbb{N} \times \mathbb{N}$, the order goes through the whole row of $(0, n)$ before it reaches $(1, 0)$, as @fig:wo-lex-plane shows. The point $(1, 0)$ has infinitely many points below it, and each point $(m, 0)$ with $m \ge 1$ has no immediate predecessor. This is the fourth row of @fig:wo-opening.

::: figure fig:wo-lex-plane {fig=f3-wo-lex-plane width=0.8}
The set $\mathbb{N} \times \mathbb{N}$ in the lexicographic order. The pair $(m, n)$ is at column $n$ of row $m$. The order runs along row 0 through infinitely many points, and only then does it go to row 1, along the dashed arrow. Each row is a copy of $\mathbb{N}$, and the rows come one after the other.
:::

## Checking a finite well-order

For a relation on a finite set, the definition gives a test. A strict linear order on a finite set lists its elements in increasing order, and a well-order does the same. So we look for a least element, remove it, and repeat.

::: algorithm alg:wo-check (Is a finite relation a well-order?)
1. let $R$ be a relation on the finite set $W$, and let $L$ be an empty list
2. while $W$ is nonempty
3. | find $x \in W$ with $x \mathrel{R} y$ and not $y \mathrel{R} x$ for each $y \in W$ with $y \ne x$, and not $x \mathrel{R} x$
4. | if there is no such $x$: return "not a well-order"
5. | append $x$ to $L$, and remove $x$ from $W$
6. return $L$, the elements in increasing order
:::

If the algorithm returns a list, then $R$ holds exactly from each element of the list to each later element: it is the order of the list, which is a well-order. If $R$ is a well-order, then step 3 finds the least element of what is left, so the algorithm returns a list. Each round checks at most $n^2$ pairs, so the time is at most $n^3$ steps for $n$ elements. The package `examples/F3/wellorder` keeps a relation on $\{0, 1, \dots, N - 1\}$ as a table `Less` of booleans. The loop is:

```go file=examples/F3/wellorder/wellorder.go region=check
rest := make([]int, r.N)
for i := range rest {
    rest[i] = i
}
var list []int
for len(rest) > 0 {
    x, ok := r.least(rest)
    if !ok {
        return nil, false // this nonempty set has no least element
    }
    list = append(list, x)
    next := rest[:0]
    for _, y := range rest {
        if y != x {
            next = append(next, y)
        }
    }
    rest = next
}
```

The position of an element in the list $L$ is the number of elements below it. @sec:wo-order-types calls this number the order type of the segment below the element.

::: check chk:wo-well-orders
1. Is the set $\{1 - \tfrac{1}{n} : n \ge 1\}$ with the usual order of $\mathbb{Q}$ a well-order? Is $\{\tfrac{1}{n} : n \ge 1\}$?
2. In $\{0, 1\} \times \mathbb{N}$ with the lexicographic order, which element is the immediate successor of $(0, 5)$? Which elements have no immediate predecessor?
3. Run @alg:wo-check by hand on the relation $2 \mathrel{R} 0$, $2 \mathrel{R} 1$, $0 \mathrel{R} 1$ on $\{0, 1, 2\}$.
:::
