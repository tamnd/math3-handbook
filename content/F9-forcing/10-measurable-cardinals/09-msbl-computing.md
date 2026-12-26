---
title: Computing homogeneous sets
---

There is no measurable cardinal in a computer. But the proof of @thm:msbl-rowbottom is a list of steps, and we can follow them on a finite set if we replace the ultrafilter by counting. The programs are in `examples/F9/measurable`.

## Counting in place of the ultrafilter

Let $F$ be a coloring of the pairs of a finite set of numbers. For a point $a$ the ultrafilter chose a large set $H_a$ of points above $a$, to which $a$ has pairs of one color. In a finite set we take the most common color, and we go on only with the points of this color. At the end we again take the most common color, this time among the points $a$. For triples each point $a$ gives a coloring of pairs, and the algorithm calls itself.

::: algorithm alg:msbl-homogeneous (Finding a homogeneous set)
Input: a coloring $F$ of the $k$-element subsets of a finite set $S$ of numbers with $r$ colors. Output: a homogeneous set $H \subseteq S$.

1. If $k = 1$, give out the points of the most common color.
2. If $k > 1$, start with $R = S$, and repeat these steps until $R$ is empty:
   1. let $a$ be the least element of $R$, and let $F_a(x) = F(\{a\} \cup x)$;
   2. use this algorithm for $F_a$ and the points of $R$ above $a$, and let $H_a$ be the result;
   3. if $H_a$ has at least $k - 1$ points, write down for $a$ the color of $F_a$ on $H_a$, and if not, call $a$ *free*;
   4. replace $R$ by $H_a$.
3. Give out the points $a$ with the most common color, together with all free points.
:::

```go file=examples/F9/measurable/homogeneous.go region=steps
var taken, colors []int
for rest := points; len(rest) > 0; {
    a := rest[0]
    slice := func(x []int) int { return f(append([]int{a}, x...)) }
    rest = Homogeneous(k-1, r, rest[1:], slice) // the set H_a
    c := free
    if len(rest) >= k-1 {
        c = slice(rest[:k-1])
    }
    taken, colors = append(taken, a), append(colors, c)
}
return largestClass(r, taken, colors)
```

::: example ex:msbl-primes (Sums and prime numbers)
Take the numbers from $0$ to $9$. Color the pair $\{a, b\}$ *red* if $a + b$ is a prime number, and *blue* if not. For $a = 0$ the numbers $2, 3, 5, 7$ give red and $1, 4, 6, 8, 9$ give blue. So $H_0 = \{1, 4, 6, 8, 9\}$. For $a = 1$ the numbers $4$ and $6$ give red and $8$ and $9$ give blue. At a tie we choose blue, and $H_1 = \{8, 9\}$. For $a = 8$ only $9$ is left, and $8 + 9 = 17$ is red. The last point $9$ is free. So the list is $0$ (blue), $1$ (blue), $8$ (red), $9$ (free), and the result is $\{0, 1, 9\}$. There is a larger blue set: the odd numbers $\{1, 3, 5, 7, 9\}$.
:::

::: proposition prop:msbl-finite-bound (What the algorithm guarantees)
Let $S$ have $m \ge 1$ points, and let $r \ge 1$ be the number of colors. The output $H$ of @alg:msbl-homogeneous is homogeneous.

1. For pairs let $t(m)$ be given by $t(0) = 0$ and $t(m) = 1 + t(\lceil (m - 1) / r \rceil)$. Then $H$ has at least $h(m) = 1 + \lceil (t(m) - 1) / r \rceil$ points. For $r = 2$ we have $t(m) = 1 + \lfloor \log_2 m \rfloor$.
2. For triples and $m \ge 2$ let $u(0) = 0$, $u(1) = 1$ and $u(m) = 1 + u(h(m - 1))$. Then $H$ has at least $2 + \lceil (u(m) - 2) / r \rceil$ points.
:::

::: proof
*Homogeneous.* Let $a_1 < a_2 < \dots < a_t$ be the points that step 2 takes. For $i < l$ the point $a_l$ is in $H_{a_i}$, since the sets $R$ only become smaller. Let $x$ be a subset of $H$ with $k$ elements and with the least element $a$. The other $k - 1$ elements are in $H_a$. So $a$ is not free, and $F(x) = F_a(x \setminus \{a\})$ is the color of $a$. This is the most common color, for each such $x$.

*Pairs.* If $R$ has $m$ points, then the most common color of $F_a$ occurs at least $\lceil (m - 1) / r \rceil$ times. The function $t$ does not decrease, so by induction the loop takes at least $t(m)$ points. The last one is free, and at least $\lceil (t(m) - 1) / r \rceil$ others have the most common color. For $r = 2$ we have $\lceil (m - 1) / 2 \rceil = \lfloor m / 2 \rfloor$. So $t(m)$ is the number of times that we can halve $m$ until we get $0$.

*Triples.* By part 1 the set $H_a$ has at least $h(m - 1)$ points if $m \ge 2$. So the loop takes at least $u(m)$ points. For a nonempty set the algorithm gives out a nonempty set. So $H_a$ is empty for the last point $a$, and it has one element for the point before the last. Both points are free. The rest is as for pairs.
:::

In the program the function `Bound` computes these numbers, and the tests compare them with all colorings of few points and with many random ones.

## What we find

The table shows the result for random colorings with two colors. For each $n$ we took 20 colorings of the pairs and 20 of the triples of $n$ points, from a generator with fixed seeds.

| $n$ | pairs: proven | pairs: found | average | triples: proven | triples: found | average |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 3 | 3 to 5 | 3.80 | 3 | 3 to 4 | 3.70 |
| 100 | 4 | 5 to 8 | 5.95 | 3 | 3 to 5 | 4.35 |
| 1000 | 6 | 6 to 10 | 8.15 | 3 | 4 to 5 | 4.15 |
| 10000 | 8 | 8 to 12 | 9.85 | 3 | 4 to 5 | 4.30 |

For pairs the size grows like the logarithm of $n$. For triples it almost stands still. Three points are always homogeneous for triples, so the proven bound says nothing in this table. The first $m$ with a proven bound of $4$ is $m = 2^{15} + 1 = 32769$. For the bound $5$ we would need $1 + 2^{2^{65536} - 1}$ points.

This is what a finite set cannot show. In a finite set each step costs most of the points. After the step for one point $a$ only a part of size $1 / r$ is left, and for triples only a logarithm. In a measurable cardinal the steps cost nothing. We make $\kappa$ steps, and after all of them the diagonal intersection is still a set of measure $1$. On a finite set each ultrafilter is principal (@prop:club-finite-principal), and it sees only one point.

The coloring of @ex:msbl-sierpinski shows that $\omega_1$ is on the finite side too. There each point $\alpha$ still has an uncountable set $H_\alpha$ of one color. But by @thm:club-ulam no countably complete ultrafilter combines these choices. The table does not prove anything about infinite sets. It shows how much the word "$\kappa$-complete" contains.

::: check chk:msbl-computing
1. Use @alg:msbl-homogeneous for the pairs of $\{1, \dots, 8\}$, where $\{a, b\}$ is red if $b - a$ is odd and blue if $b - a$ is even. In a tie choose blue. Is the result as large as possible?
2. Compute $t(m)$ and $h(m)$ for $m = 100$ and three colors.
3. Each coloring of the pairs of six points with two colors has a homogeneous set with three points. What does @prop:msbl-finite-bound prove for $m = 6$?
:::
