---
title: The two meanings of a binomial coefficient
---

The symbol $\binom{n}{k}$ has met us twice. F1 Chapter 7 defined it by a rule: $\binom{n}{0} = 1$, $\binom{0}{k+1} = 0$, and Pascal's rule
$$ \binom{n+1}{k+1} = \binom{n}{k} + \binom{n}{k+1} . $$ {#eq:bin-pascal-rule}
Chapter 2 used it for a count, the number of $k$-subsets of an $n$-set, and found the formula $n!/(k!\,(n-k)!)$ for that count. Two definitions of one symbol are safe only when they give the same numbers. This section proves that they do, and the proof is a model for the rest of the chapter.

## Rule and count agree

::: theorem thm:choose-counts-subsets (Binomial coefficients count subsets)
Let $A$ be a finite set with $n$ elements, and let $k \ge 0$ be an integer. The number of $k$-subsets of $A$ is the binomial coefficient $\binom{n}{k}$ of Pascal's rule.
:::

::: proof
Write $s(A, k)$ for the number of $k$-subsets of $A$. By @prop:cnt-same-size, a bijection $A \to B$ maps the $k$-subsets of $A$ one to one onto the $k$-subsets of $B$. So $s(A, k)$ depends only on $n = \lvert A \rvert$, and we may write $s(n, k)$. We show that $s$ obeys the three equations of the rule; then $s(n, k) = \binom{n}{k}$ for all $n$ and $k$, by induction on $n$.

Each set has exactly one subset with 0 elements, the empty set, so $s(n, 0) = 1$. The empty set has no subset with $k + 1$ elements, so $s(0, k + 1) = 0$.

For Pascal's rule, let $A$ have $n + 1$ elements and fix one of them, $a$. Split the $(k+1)$-subsets $S$ of $A$ into two classes. If $a \notin S$, then $S$ is a $(k+1)$-subset of $A \setminus \{a\}$, a set with $n$ elements; there are $s(n, k+1)$ such $S$. If $a \in S$, then $S \setminus \{a\}$ is a $k$-subset of $A \setminus \{a\}$, and the map $S \mapsto S \setminus \{a\}$ is a bijection onto the $k$-subsets of $A \setminus \{a\}$, with inverse $T \mapsto T \cup \{a\}$. There are $s(n, k)$ such $S$. The two classes are disjoint and cover all $(k+1)$-subsets, so the sum rule gives $s(n+1, k+1) = s(n, k) + s(n, k+1)$.
:::

::: lean thm:choose-counts-subsets
:::

F1 Chapter 7 proved the same fact for the set $\{1, \dots, n\}$, with $n + 1$ as the fixed element. The proof above works for any finite set, which is the form we use. The idea of the proof, to fix one element and ask whether a subset contains it, is the first tool for binomial identities. @fig:subset-layers shows it for $n + 1 = 3$ and $a = 3$. Of the three 2-subsets, one lies on the grey face and avoids 3, and two lie on the coloured face and contain 3, so $\binom{3}{2} = \binom{2}{2} + \binom{2}{1}$.

Three facts now follow at once. First, @thm:count-combinations of Chapter 2 gives
$$ \binom{n}{k} = \frac{n^{\underline{k}}}{k!} = \frac{n!}{k!\,(n-k)!} \qquad (0 \le k \le n) , $$ {#eq:bin-factorial-formula}
a second proof of the factorial formula of F1 Chapter 7, by counting instead of induction. Second, for $k > n$ an $n$-set has no $k$-subsets, so $\binom{n}{k} = 0$. Third, the subsets of an $n$-set fall into the classes of size $0, 1, \dots, n$, so the sum rule and @thm:count-subsets give the sum of row $n$.

::: corollary cor:bin-row-sum (The sum of a row)
For each $n \ge 0$,
$$ \sum_{k=0}^{n} \binom{n}{k} = 2^n . $$
:::

::: lean cor:bin-row-sum
:::

So row 4 sums to 16, as the opening found. In the sums of this chapter, an index that runs over "all $k$" runs over all integers, and we put $\binom{n}{k} = 0$ for $k < 0$ and for $k > n$. With this convention Pascal's rule @eq:bin-pascal-rule holds for all integers $k$, and many sums need no limits.

## Three ways to read one number

Each meaning of $\binom{n}{k}$ suggests its own type of proof.

1. As a count, $\binom{n}{k}$ is the number of $k$-subsets of an $n$-set, or of lattice paths with $k$ steps E and $n - k$ steps N (@prop:sel-lattice-paths). An identity follows when both sides count one set.
2. As a rule, $\binom{n}{k}$ is an entry of Pascal's triangle. An identity follows by induction on $n$ with @eq:bin-pascal-rule.
3. As a coefficient, $\binom{n}{k}$ is the coefficient of $x^k$ in $(1 + x)^n$, by the binomial theorem. An identity follows when we compare coefficients, or put a value in for $x$.

The three readings are equivalent, so the choice of proof is a matter of taste and of insight. A proof by counting often says why an identity holds; a proof by algebra is often shorter and needs no idea. A good habit is to look for both.

::: example ex:bin-two-proofs (One identity, two proofs)
We show $\binom{n}{2} + \binom{n+1}{2} = n^2$ for $n \ge 1$. By algebra: $\frac{n(n-1)}{2} + \frac{(n+1)n}{2} = \frac{n(2n)}{2} = n^2$. By counting: $n^2$ counts the pairs $(i, j)$ in $[n] \times [n]$. Those with $i < j$ are the 2-subsets of $[n]$, $\binom{n}{2}$ of them. Those with $i \ge j$ match the 2-subsets $\{j, i + 1\}$ of $[n + 1]$, since $j < i + 1$, and this map is a bijection; so there are $\binom{n+1}{2}$ of them.
:::

A program builds the rows by the rule, with additions only, as in F1 Chapter 7:

```go file=examples/D1/binomial/binomial.go region=pascal
rows := make([][]uint64, n+1)
for m := 0; m <= n; m++ {
    row := make([]uint64, m+1)
    row[0], row[m] = 1, 1
    for k := 1; k < m; k++ {
        row[k] = rows[m-1][k-1] + rows[m-1][k] // Pascal's rule
    }
    rows[m] = row
}
return rows
```

The tests of `examples/D1/binomial` compare each entry up to row 60 with the factorial formula, computed with big integers. They also check the symmetry of each row and the row sums $2^n$, and the identities of the next two sections.

::: check chk:bin-meanings
1. Use @thm:choose-counts-subsets to explain why $\binom{5}{2} = \binom{4}{1} + \binom{4}{2}$, with $A = \{1, \dots, 5\}$ and $a = 5$.
2. How many subsets of $\{1, \dots, 10\}$ have at most 2 elements?
3. Read $\binom{6}{2}$ in each of the three ways: as a count of subsets, as a count of paths, and as a coefficient.
:::
