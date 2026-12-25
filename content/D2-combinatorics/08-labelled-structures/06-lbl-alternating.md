---
title: Alternating permutations
---

The constructions so far put parts side by side with no relation between their labels. Some labelled objects split at their largest label, and the parts on each side of it must have smaller labels. The alternating permutations are the classic case. Their series is $\sec x + \tan x$, and a triangle of numbers, the boustrophedon, computes them with additions only.

## Up and down

::: definition def:lbl-alternating (Alternating permutation)
A permutation $w = w_1 w_2 \cdots w_n$ of $[n]$ in one-line notation is an **alternating permutation**, or up-down, if
$$ w_1 < w_2 > w_3 < w_4 > \cdots , $$
so that $w_i < w_{i+1}$ for odd $i$ and $w_i > w_{i+1}$ for even $i$. The **Euler zigzag number** $E_n$ is the number of alternating permutations of $[n]$, with $E_0 = E_1 = 1$.
:::

::: lean def:lbl-alternating
:::

A permutation is down-up if $w_1 > w_2 < w_3 > \cdots$. The map $w_i \mapsto n + 1 - w_i$ turns the up-down permutations into the down-up ones, so there are $E_n$ of each kind. For $n \ge 2$ no permutation is of both kinds. The first values are
$$ E_0, \dots, E_{10} = 1, \ 1, \ 1, \ 2, \ 5, \ 16, \ 61, \ 272, \ 1385, \ 7936, \ 50521 . $$
@fig:lbl-alternating draws the 16 alternating permutations of $[5]$.

::: figure fig:lbl-alternating {fig=d2-lbl-alternating width=1.0}
The 16 alternating permutations of $[5]$, each drawn as a zigzag through the points $(i, w_i)$. Each zigzag goes up, down, up, down. They are coloured by the position of the largest entry 5, which is 2 or 4.
:::

## Splitting at the largest label

::: lemma lem:lbl-zigzag-recurrence (The zigzag recurrence) {lean="none: needs a bijection on alternating permutations, long"}
For $n \ge 1$,
$$ 2 E_{n+1} = \sum_{k=0}^{n} \binom{n}{k} E_k \, E_{n-k} . $$ {#eq:lbl-zigzag-recurrence}
:::

::: proof
Count the permutations of $[n + 1]$ that are up-down or down-up. For $n \ge 1$ the two kinds do not meet, so there are $2 E_{n+1}$ of them. Write such a permutation as $w = u \, (n + 1) \, v$, where $u$ has $k$ entries and $v$ has $n - k$.

Since $n + 1$ is the largest entry, it is a peak: $u_k < n + 1 > v_1$. Read $v$ from left to right after this descent. It must go up, then down and so on, so $v$ is up-down as a word: $v_1 < v_2 > v_3 < \cdots$. Read $u$ from right to left after the ascent $u_k < n + 1$. It must go up from $u_k$ to $u_{k-1}$, then down and so on, so the reverse of $u$ is up-down. Conversely, if $v$ and the reverse of $u$ are up-down, then $w$ alternates.

Choose the set of the $k$ entries of $u$ in $\binom{n}{k}$ ways. By relabelling, there are $E_k$ choices of $u$ on this set and $E_{n-k}$ choices of $v$ on the rest. Sum over $k$.
:::

The proof is a split by the largest label, and it builds a [decreasing binary tree]{.idx}: $n + 1$ is the root, and the same split of $u$ and $v$ gives the two subtrees. @exr:lbl-andre turns the split into a bijection with these trees.

## The series $\sec x + \tan x$

We use the formal series of the cosine and the sine,
$$ \cos x = \sum_{m \ge 0} (-1)^m \frac{x^{2m}}{(2m)!} , \qquad \sin x = \sum_{m \ge 0} (-1)^m \frac{x^{2m+1}}{(2m+1)!} , $$
and the series $\sec x = 1/\cos x$ and $\tan x = \sin x/\cos x$, which exist because $\cos x$ has the constant term 1. Term by term, $(\sin x)' = \cos x$ and $(\cos x)' = -\sin x$. So $(\cos^2 x + \sin^2 x)' = 0$, and $\cos^2 x + \sin^2 x = 1$, since a series with the derivative 0 is its constant term. In N1 these series are the functions of the same names.

::: theorem thm:lbl-andre (André's theorem) {lean="none: rests on the zigzag recurrence and the series of `sec` and `tan`"}
The Euler zigzag numbers have the exponential generating function
$$ \sum_{n \ge 0} E_n \frac{x^n}{n!} = \sec x + \tan x . $$ {#eq:lbl-andre}
So $E_{2m}$ is $(2m)!$ times the coefficient of $x^{2m}$ in $\sec x$, and $E_{2m+1}$ is $(2m+1)!$ times the coefficient of $x^{2m+1}$ in $\tan x$.
:::

::: proof
Let $Y(x) = \sum_n E_n x^n/n!$. The coefficient of $x^n/n!$ in $Y'$ is $E_{n+1}$, and in $Y^2$ it is $\sum_k \binom{n}{k} E_k E_{n-k}$ by @thm:lbl-product. So @eq:lbl-zigzag-recurrence says that $2Y'$ and $Y^2$ agree in the terms with $n \ge 1$. For $n = 0$, $2E_1 = 2$ and $E_0^2 = 1$. So
$$ 2 Y' = 1 + Y^2 , \qquad Y(0) = 1 . $$
The coefficient of $x^n$ on the left is $2 (n + 1) y_{n+1}$, and on the right it depends only on $y_0, \dots, y_n$. So the equation and $y_0 = 1$ fix all the coefficients, and only one series satisfies them.

Let $Z = \sec x + \tan x = (1 + \sin x)/\cos x$. By the rule for a quotient and $\cos^2 x + \sin^2 x = 1$,
$$ Z' = \frac{\cos^2 x + (1 + \sin x) \sin x}{\cos^2 x} = \frac{1 + \sin x}{\cos^2 x} , \qquad 1 + Z^2 = \frac{\cos^2 x + (1 + \sin x)^2}{\cos^2 x} = \frac{2 + 2 \sin x}{\cos^2 x} . $$
So $2Z' = 1 + Z^2$, with $Z(0) = 1$, and $Y = Z$. The series $\sec x$ has only even powers, since $\cos x$ has, and $\tan x$ has only odd powers. This gives the last claim.
:::

The numbers $E_{2m}$ are the [secant numbers]{.idx} $1, 1, 5, 61, 1385$, and the numbers $E_{2m+1}$ are the [tangent numbers]{.idx} $1, 2, 16, 272, 7936$. In `examples/D2/labelled` the function `ZigzagSeries` divides $1 + \sin x$ by $\cos x$ over the rationals, and its coefficients times $n!$ are the values above.

## The boustrophedon

The series needs a division. A triangle of additions gives the same numbers, and it splits $E_n$ by the first entry.

::: proposition prop:lbl-boustrophedon (The boustrophedon) {lean="none: a long bijection"}
For $0 \le k \le n$, let $T(n, k)$ be the number of down-up permutations of $[n + 1]$ with the first entry $k + 1$. Then $T(0, 0) = 1$, $T(n, 0) = 0$ for $n \ge 1$, and
$$ T(n, k) = T(n, k - 1) + T(n - 1, n - k) \qquad (1 \le k \le n) . $$ {#eq:lbl-boustrophedon}
Moreover $T(n, n) = E_n$ and $\sum_{k} T(n, k) = E_{n+1}$.
:::

::: proof
For $n \ge 1$ a down-up permutation starts with a descent, so it cannot start with 1, and $T(n, 0) = 0$.

Let $1 \le k \le n$, and let $w$ be down-up with $w_1 = k + 1$. First let $w_2 \ne k$. Swap the values $k$ and $k + 1$ in $w$. No other value lies between them, and they are not next to each other, so every comparison of neighbours stays the same. The result is down-up and starts with $k$. Each down-up $w'$ with $w'_1 = k$ arises once in this way, since $w'_2 < k$ and so $w'_2 \ne k + 1$. This gives the term $T(n, k - 1)$.

Now let $w_2 = k$. Remove $w_1$. The rest is up-down on $[n + 1] \setminus \{k + 1\}$ and starts with $k$. Lower each value above $k + 1$ by 1. This gives an up-down permutation of $[n]$ that starts with $k$. Apply $w_i \mapsto n + 1 - w_i$, and get a down-up permutation of $[n]$ that starts with $n + 1 - k$. Each step can be undone, so there are $T(n - 1, n - k)$ of these.

For the last claims, a down-up permutation of $[n + 1]$ that starts with $n + 1$ is $n + 1$ followed by an up-down permutation of $[n]$, so $T(n, n) = E_n$. The sum over $k$ counts all down-up permutations of $[n + 1]$, which are $E_{n+1}$.
:::

In @eq:lbl-boustrophedon, row $n$ is built from left to right, and each step adds an entry of row $n - 1$ read from right to left. So the rows are read like a [boustrophedon]{.idx}, the old way of writing in which the lines run left and right in turn, as @fig:lbl-boustrophedon shows.

::: figure fig:lbl-boustrophedon {fig=d2-lbl-boustrophedon width=0.85}
The boustrophedon triangle for $n \le 6$, with the even rows written from left to right and the odd rows from right to left. Each row after the first starts with 0, and each later entry is the entry before it in its row plus the entry above it on the same side. The arrows show the order of the entries, and the last entry of each row, coloured, is $E_n$.
:::

::: algorithm alg:lbl-boustrophedon (The boustrophedon)
1. input: a number $N \ge 1$
2. $T(0, 0) \gets 1$
3. for $n = 1, \dots, N$:
4. | $T(n, 0) \gets 0$
5. | for $k = 1, \dots, n$: $T(n, k) \gets T(n, k - 1) + T(n - 1, n - k)$
6. return $E_n = T(n, n)$ for $n = 0, \dots, N$
:::

The algorithm uses about $N^2/2$ additions, with no products and no division. In `examples/D2/labelled` each row is a new slice, and the row above is read backwards:

```go file=examples/D2/labelled/labelled.go region=boustrophedon
for n := 1; n < size; n++ {
    row := zeros(n + 1) // row[0] = T(n, 0) = 0
    for k := 1; k <= n; k++ {
        row[k].Add(row[k-1], prev[n-k]) // read the row above backwards
    }
    e[n].Set(row[n])
    prev = row
}
```

The test checks the results against the coefficients of $\sec x + \tan x$ for $n \le 12$, and against a list of all permutations for $n \le 8$.

::: check chk:lbl-alternating
1. List the five alternating permutations of $[4]$.
2. Use @eq:lbl-zigzag-recurrence with $n = 4$ to compute $E_5$ from $E_0, \dots, E_4$.
3. Write rows 4 and 5 of the boustrophedon, and read off $E_4$, $E_5$ and $E_6$.
:::
