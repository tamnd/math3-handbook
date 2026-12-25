---
title: Inversions and the Lehmer code
---

An inversion is a pair of entries in the wrong order. A1 defines the sign of a permutation by the parity of its inversions, and D1 counts them to measure the work of insertion sort. This section finds their distribution. A code with one digit for each place turns the count into a product, and the product is the generating polynomial.

## Inversions

::: definition def:pst-inversion (Inversion)
An **inversion** of a permutation $w = w_1 \cdots w_n$ is a pair $(i, j)$ of places with $i < j$ and $w_i > w_j$. We write $\operatorname{inv}(w)$ for the number of inversions of $w$.
:::

::: lean def:pst-inversion
:::

The identity has no inversion. The permutation $n (n - 1) \cdots 1$ has all $\binom{n}{2}$ pairs as inversions, and it is the only one with so many. @fig:pst-inversion-diagram shows two pictures of the inversions of $w = 35142$. In the plot of $w$ each inversion is a pair of dots with the left dot higher. In the strings from the places to the values each inversion is a crossing, as in A1 (@def:permutation-sign).

::: figure fig:pst-inversion-diagram {fig=d2-pst-inversion-diagram width=1.0}
The six inversions of $w = 35142$, coloured. Left: the dots $(i, w_i)$; each inversion is a segment that falls from left to right. Right: the string from place $i$ to value $w_i$; two strings cross exactly when their places form an inversion.
:::

A1 defines $\operatorname{sgn} w = (-1)^{\operatorname{inv}(w)}$. D1 Chapter 8 writes $w$ as a product of cycles. The next proposition joins the two views.

::: proposition prop:pst-sign-inversions (The sign by inversions and by cycles)
For each $w \in S_n$,
$$ \operatorname{sgn} w = (-1)^{\operatorname{inv}(w)} = (-1)^{n - \operatorname{cyc}(w)} . $$ {#eq:pst-sign}
:::

::: proof
The first equation is the definition of A1. For the second, let $w'$ be $w$ with the entries in places $a$ and $b$ exchanged, so $w' = w \circ (a \; b)$. By @lem:sign-exchange, $(-1)^{\operatorname{inv}(w')} = -(-1)^{\operatorname{inv}(w)}$. We show that $\operatorname{cyc}(w') = \operatorname{cyc}(w) \pm 1$.

If $a$ and $b$ lie in the same cycle of $w$, write it as $(a \; x_1 \cdots x_r \; b \; y_1 \cdots y_s)$. Then $w'(a) = w(b) = y_1$ and $w'(b) = w(a) = x_1$, and $w'$ agrees with $w$ elsewhere. So $w'$ has the two cycles $(a \; y_1 \cdots y_s)$ and $(b \; x_1 \cdots x_r)$ in place of one. If $a$ and $b$ lie in different cycles, the same computation read backwards joins them into one cycle. In both cases $(-1)^{n - \operatorname{cyc}}$ changes sign.

Any $w$ arises from the identity by exchanges of two entries, for example by a sort. Both sides of the second equation are 1 at the identity, and both change sign at each exchange. So they agree for all $w$.
:::

::: lean prop:pst-sign-inversions
:::

The proposition says that the sign of $w$ is the parity of $n$ minus the number of cycles, so a cycle of length $\ell$ contributes $(-1)^{\ell - 1}$. For $w = 35142$ the cycles are $(1 \; 3)(2 \; 5)(4)$, and $5 - 3 = 2$ and $\operatorname{inv}(w) = 6$ are both even.

## The Lehmer code

::: definition def:pst-lehmer-code (Lehmer code)
The **Lehmer code** of $w \in S_n$ is the sequence $L(w) = (c_1, \dots, c_n)$ in which $c_i$ is the number of places $j > i$ with $w_j < w_i$.
:::

::: lean def:pst-lehmer-code
:::

So $c_i$ counts the inversions with the left end at place $i$, and
$$ \operatorname{inv}(w) = c_1 + c_2 + \dots + c_n . $$ {#eq:pst-inv-code}
There are $n - i$ places after $i$, so $0 \le c_i \le n - i$. For $w = 35142$ the code is $(2, 3, 0, 1, 0)$: after the 3 come the smaller entries 1 and 2, after the 5 come 1, 4 and 2, and so on.

::: proposition prop:pst-lehmer-bijection (The Lehmer code is a bijection) {lean="none: no Lehmer code in Mathlib; injectivity is a long proof"}
The map $w \mapsto L(w)$ is a bijection from $S_n$ to the set of sequences $(c_1, \dots, c_n)$ of integers with $0 \le c_i \le n - i$.
:::

::: proof
Both sets have $n!$ elements, since there are $n - i + 1$ choices for $c_i$. So it is enough to recover $w$ from $c = L(w)$. The entries $w_i, w_{i+1}, \dots, w_n$ are the values not used by $w_1, \dots, w_{i-1}$. Among them, exactly $c_i$ are smaller than $w_i$, namely those that come after place $i$. So $w_i$ is the value with exactly $c_i$ smaller unused values, and $c$ determines $w_1$, then $w_2$, and so on.
:::

The proof is an algorithm. @fig:pst-lehmer runs it on $c = (2, 3, 0, 1, 0)$.

::: algorithm alg:pst-lehmer (A permutation from its Lehmer code)
1. input: a sequence $(c_1, \dots, c_n)$ with $0 \le c_i \le n - i$
2. $F \leftarrow (1, 2, \dots, n)$, the free values in increasing order
3. for $i = 1, 2, \dots, n$:
4. | $w_i \leftarrow$ the entry of $F$ in position $c_i + 1$
5. | remove $w_i$ from $F$
6. return $w_1 \cdots w_n$
:::

```go file=examples/D2/permstat/permstat.go region=lehmer
free := make([]int, n) // the values not used yet, in increasing order
for i := range free {
    free[i] = i + 1
}
w := make([]int, n)
for i, ci := range c {
    w[i] = free[ci] // the value with ci smaller free values
    free = append(free[:ci], free[ci+1:]...)
}
```

::: figure fig:pst-lehmer {fig=d2-pst-lehmer width=0.95}
Decoding the Lehmer code $(2, 3, 0, 1, 0)$. Row $i$ shows the free values; the coloured box has $c_i$ free values to its left and becomes $w_i$. The result is $w = 35142$.
:::

The code also keeps the order. If $w$ comes before $v$ in lexicographic order, then $L(w)$ comes before $L(v)$. Indeed, the first place where $w$ and $v$ differ is the first place where their codes differ, and the smaller entry there has fewer smaller free values. So the rank of $w$ in the lexicographic list of $S_n$, counted from 0, is
$$ c_1 (n - 1)! + c_2 (n - 2)! + \dots + c_{n-1} 1! , $$
which writes the rank in the [factorial number system]{.idx}. The test `TestLehmer` checks the bijection, @eq:pst-inv-code and the order for $n \le 7$.

## The generating polynomial

::: theorem thm:pst-inversion-gf (The inversion polynomial) {lean="none: needs the insertion bijection on `Perm (Fin n)`"}
For each $n \ge 1$,
$$ \sum_{w \in S_n} q^{\operatorname{inv}(w)} = (1)(1 + q)(1 + q + q^2) \cdots (1 + q + \dots + q^{n-1}) . $$ {#eq:pst-inversion-gf}
:::

::: proof
By @eq:pst-inv-code and @prop:pst-lehmer-bijection,
$$ \sum_{w \in S_n} q^{\operatorname{inv}(w)} = \sum_{c_1 = 0}^{n-1} \sum_{c_2 = 0}^{n-2} \cdots \sum_{c_n = 0}^{0} q^{c_1 + c_2 + \dots + c_n} = \prod_{i=1}^{n} \bigl(1 + q + \dots + q^{n-i}\bigr) . $$
The factor for $i$ has $n - i + 1$ terms. Read from $i = n$ down to $i = 1$, the factors are those of @eq:pst-inversion-gf.
:::

For $n = 4$ the product is $(1 + q)(1 + q + q^2)(1 + q + q^2 + q^3) = 1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$, the row sizes of @fig:pst-opening. The polynomial is symmetric: the coefficients of $q^k$ and $q^{\binom{n}{2} - k}$ agree. The map $w \mapsto w_n \cdots w_1$ shows this, since it turns each pair in order into a pair out of order. The test `TestInversionAndMajor` compares the product with the count over $S_n$ for $n \le 9$.

## Bubble sort

[Bubble sort]{.idx} passes through the list again and again and exchanges two neighbours whenever they are out of order. @fig:pst-bubble-sort shows it on $4132$.

```go file=examples/D2/permstat/permstat.go region=bubble
for pass := len(a) - 1; pass > 0; pass-- {
    for i := 0; i < pass; i++ {
        if a[i] > a[i+1] { // an inversion of neighbours
            a[i], a[i+1] = a[i+1], a[i]
            swaps++
        }
    }
}
```

::: figure fig:pst-bubble-sort {fig=d2-pst-bubble-sort width=1.0}
Bubble sort on $4132$, drawn as bars of heights $w_i$. The coloured bars change places next. Each exchange removes one inversion, so there are $\operatorname{inv}(4132) = 4$ exchanges.
:::

An exchange of two neighbours $w_i > w_{i+1}$ removes the inversion $(i, i + 1)$ and changes no other pair, as in the proof of @lem:sign-exchange. So bubble sort makes exactly $\operatorname{inv}(w)$ exchanges, the same number as the shifts of insertion sort in @prop:asy-insertion-cost. No method that exchanges only neighbours can do better, since each such exchange changes $\operatorname{inv}$ by 1. So $\operatorname{inv}(w)$ is the least number of exchanges of neighbours that sort $w$. In the language of groups, it is the length of $w$ as a product of the transpositions $(i \; i + 1)$.

::: check chk:pst-inversions
1. Find the Lehmer code of $w = 2413$ and check @eq:pst-inv-code.
2. Which permutation of $[5]$ has the Lehmer code $(4, 0, 2, 0, 0)$? How many inversions does it have?
3. Check @eq:pst-sign for $w = 2413$: count its cycles.
:::
