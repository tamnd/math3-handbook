---
title: The binomial theorem
---

Expand the powers of $a + b$ and look at the numbers in front of the terms:
$$ \begin{aligned} (a + b)^1 &= a + b, \\ (a + b)^2 &= a^2 + 2ab + b^2, \\ (a + b)^3 &= a^3 + 3a^2 b + 3ab^2 + b^3, \\ (a + b)^4 &= a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4 . \end{aligned} $$
The numbers are $1, 1$, then $1, 2, 1$, then $1, 3, 3, 1$, then $1, 4, 6, 4, 1$. Each inner number is the sum of the two numbers above it: $3 = 1 + 2$, and $6 = 3 + 3$. To see why, multiply $(a + b)^3$ by $a + b$. The term $a^2 b^2$ of the result comes from $a \cdot 3ab^2$ and from $b \cdot 3a^2 b$, so its number is $3 + 3$. This section turns the pattern into a recursive definition, and proves the formula for $(a + b)^n$ by induction.

## Pascal's rule

::: definition def:binomial-coefficient
The **binomial coefficients** $\binom{n}{k}$, for $n, k \in \mathbb{N}$, are defined by recursion on $n$:
$$ \binom{n}{0} = 1, \qquad \binom{0}{k + 1} = 0, \qquad \binom{n + 1}{k + 1} = \binom{n}{k} + \binom{n}{k + 1} . $$
We read $\binom{n}{k}$ as "$n$ choose $k$". The third equation is Pascal's rule.
:::

The values for one $n$ come from the values for $n - 1$, so the definition is a recursion on $n$ with a whole row of values at each step. Written in rows, the binomial coefficients make **Pascal's triangle**, @fig:pascal-triangle: row $n$ lists $\binom{n}{0}, \binom{n}{1}, \dots, \binom{n}{n}$, and each inner entry is the sum of the two entries above it.

::: figure fig:pascal-triangle {fig=f1-pascal-triangle width=0.64}
Pascal's triangle, rows 0 to 7. Each entry is the sum of the two entries above it; the marked entries show $\binom{4}{1} + \binom{4}{2} = 4 + 6 = 10 = \binom{5}{2}$.
:::

The triangle stops at the edge because the values beyond it are 0. This needs a proof, since the definition gives values for all $k$.

::: lemma lem:ind-choose-edge (The edges of the triangle)
For each $n \in \mathbb{N}$: $\binom{n}{k} = 0$ for each $k > n$, and $\binom{n}{n} = 1$.
:::

::: proof
By induction on $n$. For $n = 0$: $\binom{0}{0} = 1$, and $\binom{0}{k} = 0$ for $k \geq 1$, by the definition. Assume the claims for $n$. If $k > n + 1$, write $k = j + 1$ with $j > n$. Then $\binom{n+1}{j+1} = \binom{n}{j} + \binom{n}{j+1} = 0 + 0 = 0$, since $j > n$ and $j + 1 > n$. And $\binom{n+1}{n+1} = \binom{n}{n} + \binom{n}{n+1} = 1 + 0 = 1$.
:::

::: lean lem:ind-choose-edge
:::

## Two other faces of the same numbers

The binomial coefficients appear in two other ways: as a formula with factorials, and as a count of subsets.

::: proposition prop:ind-choose-factorial (The factorial formula)
For $0 \leq k \leq n$,
$$ \binom{n}{k} = \frac{n!}{k! \, (n - k)!} . $$
:::

For example, $\binom{5}{2} = 120 / (2 \cdot 6) = 10$, as in the triangle.

::: proof
By induction on $n$, with the statement "the formula holds for each $k$ with $0 \leq k \leq n$". For $n = 0$ the only case is $k = 0$, and both sides are 1.

Assume the statement for $n$, and let $0 \leq k \leq n + 1$. For $k = 0$ both sides are 1. For $k = n + 1$ both sides are 1, by @lem:ind-choose-edge. For $1 \leq k \leq n$, both $k - 1$ and $k$ are between 0 and $n$, so Pascal's rule and the induction hypothesis give
$$ \binom{n+1}{k} = \frac{n!}{(k-1)! \, (n-k+1)!} + \frac{n!}{k! \, (n-k)!} = \frac{n! \, k + n! \, (n + 1 - k)}{k! \, (n + 1 - k)!} = \frac{(n + 1)!}{k! \, (n + 1 - k)!} . $$
The middle step writes both fractions over the denominator $k! \, (n + 1 - k)!$, using $k! = k \cdot (k - 1)!$ and $(n + 1 - k)! = (n + 1 - k) \cdot (n - k)!$.
:::

The formula is good for computing one coefficient, and it shows the symmetry $\binom{n}{k} = \binom{n}{n - k}$ at a glance. The recursion is good for computing a whole row, and for proofs by induction.

::: proposition prop:ind-choose-subsets (Counting subsets)
For $n, k \in \mathbb{N}$, the set $\{1, 2, \dots, n\}$ has $\binom{n}{k}$ subsets with $k$ elements.
:::

For example, the subsets of $\{1, 2, 3, 4\}$ with 2 elements are $\{1, 2\}$, $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$, $\{2, 4\}$ and $\{3, 4\}$, and $\binom{4}{2} = 6$. This is the reason for the reading "$n$ choose $k$": $\binom{n}{k}$ counts the ways to choose $k$ things from $n$.

::: proof
Let $s(n, k)$ be the number of subsets of $\{1, \dots, n\}$ with $k$ elements. We show that $s$ obeys the three equations of @def:binomial-coefficient. Then $s(n, k) = \binom{n}{k}$, by induction on $n$, as in @prop:recursion-unique.

Each set has one subset with 0 elements, the empty set, so $s(n, 0) = 1$. The empty set has no subset with $k + 1$ elements, so $s(0, k + 1) = 0$. For the third equation, split the subsets of $\{1, \dots, n + 1\}$ with $k + 1$ elements into two kinds. Those without $n + 1$ are the subsets of $\{1, \dots, n\}$ with $k + 1$ elements, and there are $s(n, k + 1)$ of them. Those with $n + 1$ are $A \cup \{n + 1\}$, where $A$ is a subset of $\{1, \dots, n\}$ with $k$ elements, and there are $s(n, k)$ of them. So $s(n + 1, k + 1) = s(n, k) + s(n, k + 1)$.
:::

This proof uses the size of a finite set as you know it from counting. Chapter 10 makes "the number of elements" precise, and D1 Discrete Mathematics builds the art of counting on it.

## The binomial theorem

::: theorem thm:binomial-theorem (The binomial theorem)
Let $a$ and $b$ be real numbers. For each $n \in \mathbb{N}$,
$$ (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} . $$
:::

For $n = 4$ the sum is $b^4 + 4ab^3 + 6a^2b^2 + 4a^3b + a^4$, which is the expansion at the start of the section.

::: proof
By induction on $n$. For $n = 0$ both sides are 1.

Assume the formula for $n$. Multiply it by $a + b$:
$$ (a + b)^{n+1} = \sum_{k=0}^{n} \binom{n}{k} a^{k+1} b^{n-k} + \sum_{k=0}^{n} \binom{n}{k} a^k b^{n+1-k} . $$
In the first sum, write $j = k + 1$; it becomes $\sum_{j=1}^{n+1} \binom{n}{j-1} a^j b^{n+1-j}$. In the second sum, write $j$ for $k$; it is $\sum_{j=0}^{n} \binom{n}{j} a^j b^{n+1-j}$. Now collect the terms with the same power $a^j b^{n+1-j}$.

- For $j = 0$ only the second sum has a term, $\binom{n}{0} b^{n+1} = \binom{n+1}{0} b^{n+1}$.
- For $j = n + 1$ only the first sum has a term, $\binom{n}{n} a^{n+1} = \binom{n+1}{n+1} a^{n+1}$, by @lem:ind-choose-edge.
- For $1 \leq j \leq n$ both sums have a term, and the number in front is $\binom{n}{j-1} + \binom{n}{j} = \binom{n+1}{j}$, by Pascal's rule.

So $(a + b)^{n+1} = \sum_{j=0}^{n+1} \binom{n+1}{j} a^j b^{n+1-j}$, which is the formula for $n + 1$.
:::

The proof is the computation of the start of the section, done once for each $n$. Pascal's rule is there because each term of the product gets one share from $a$ times the row above and one share from $b$ times the row above.

::: corollary cor:ind-row-sums (Row sums)
For each $n \in \mathbb{N}$, $\sum_{k=0}^{n} \binom{n}{k} = 2^n$, and for each $n \geq 1$, $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$.
:::

::: proof
Put $a = b = 1$ in @thm:binomial-theorem for the first sum, and $a = -1$, $b = 1$ for the second; for $n \geq 1$ the left side is $0^n = 0$.
:::

The first sum also counts: by @prop:ind-choose-subsets it is the number of all subsets of $\{1, \dots, n\}$, so a set with $n$ elements has $2^n$ subsets. This is @prop:sets-power-set-size of Chapter 4, now with a proof by induction. The second sum says that a set with at least one element has as many subsets of even size as of odd size. Check it on row 4: $1 + 6 + 1 = 4 + 4$.

## Computing the triangle

A program computes the rows of the triangle as the definition does, each row from the row before. The two end entries are 1, and each inner entry comes from Pascal's rule:

```go file=examples/F1/recursion/recursion.go region=pascal
row := []uint64{1} // row 0
for m := 1; m <= n; m++ {
    next := make([]uint64, m+1)
    next[0], next[m] = 1, 1 // C(m, 0) = C(m, m) = 1
    for k := 1; k < m; k++ {
        next[k] = row[k-1] + row[k] // Pascal's rule
    }
    row = next
}
return row
```

The program does only additions, and it never forms the large factorials of @prop:ind-choose-factorial. The entries stay as small as they can be. With 64-bit words, the rows up to row 67 fit.

::: pitfall pit:ind-freshman-power
The binomial theorem shows that $(a + b)^2 = a^2 + b^2$ is false unless $2ab = 0$, and that $(a + b)^n = a^n + b^n$ is false in general for $n \geq 2$: the inner terms $\binom{n}{k} a^k b^{n-k}$ with $0 < k < n$ are missing. For example, $(1 + 1)^3 = 8$, but $1^3 + 1^3 = 2$. The same mistake appears as $\sqrt{a + b} = \sqrt{a} + \sqrt{b}$, which fails for $a = b = 1$. When you see a power of a sum, expand it with the binomial theorem.
:::

::: check chk:ind-binomial
1. Write row 8 of Pascal's triangle from row 7 in @fig:pascal-triangle.
2. Compute $\binom{10}{3}$ with the factorial formula, and $\binom{7}{9}$ with @lem:ind-choose-edge.
3. Expand $(x + 2)^4$.
4. How many subsets with 3 elements does a set with 6 elements have? How many subsets in all?
:::
