---
title: Dimension
---

A1 proved that two bases of a finite-dimensional space have the same number of vectors (@thm:dimension-well-defined). The proof used the exchange lemma (@thm:exchange), which adds, subtracts and divides by nonzero scalars and so works over any field. This section extends the result to infinite bases, with cardinality in place of the number of vectors, and then counts the subspaces of the spaces over a finite field.

## Two bases have the same size

::: theorem thm:fld-dimension-invariant (Invariance of dimension)
Any two bases of a vector space have the same cardinality.
:::

::: proof
Let $(b_i)_{i \in I}$ and $(c_j)_{j \in J}$ be bases of $V$. If one of them is finite, then $V$ is finite-dimensional, the other has at most as many vectors by the exchange lemma, and A1 gives the result. So let $I$ and $J$ both be infinite.

Each $c_j$ is a combination of finitely many $b_i$. Let $I_j$ be the finite set of the $i$ that appear in it. We claim that the union of the sets $I_j$ is all of $I$. Let $i_0$ be an index outside the union. Each $c_j$ is in the span of the $b_i$ with $i \neq i_0$. So is the span of all the $c_j$, which is $V$, and so is $b_{i_0}$. Then $b_{i_0}$ is a combination of other vectors of the basis, which contradicts independence.

So $I$ is the union of the finite sets $I_j$ for $j$ in $J$. Number the elements of each $I_j$ as $1, 2, \dots$. For each $i$ in $I$ choose one $j$ with $i$ in $I_j$, and let $m$ be the number of $i$ in $I_j$. The map $i \mapsto (j, m)$ from $I$ to $J \times \mathbb{N}$ is one to one, so the cardinality of $I$ is at most that of $J \times \mathbb{N}$. For an infinite set $J$, the set $J \times \mathbb{N}$ has the same cardinality as $J$. For a countable $J$ this is @prop:card-product-countable of F1. For larger sets it is a theorem of set theory that again uses the axiom of choice, and we take it from there. So $|I| \le |J|$. By symmetry $|J| \le |I|$, and the Schröder-Bernstein theorem (@thm:schroeder-bernstein) gives $|I| = |J|$.
:::

::: lean thm:fld-dimension-invariant
:::

The common cardinality is the dimension $\dim V$ of $V$, as in @def:dimension. A space is **infinite-dimensional** when its bases are infinite. Then $\dim V$ is an infinite cardinal: $F[x]$ has countable dimension, the cardinality of $\mathbb{N}$, and by @prop:fld-sequences-no-countable-basis the space $\mathbb{Q}^{\mathbb{N}}$ does not. Most of this volume works in finite dimension, and there the dimension is a number $n$ and $V$ is a copy of $F^n$.

The dimension depends on the field. As a space over $\mathbb{C}$, $\mathbb{C}$ has the basis $1$, so its dimension is 1. As a space over $\mathbb{R}$, it has the basis $1$, $i$ and dimension 2. When the field matters we write it as a subscript:
$$ \dim_{\mathbb{C}} \mathbb{C} = 1 , \qquad \dim_{\mathbb{R}} \mathbb{C} = 2 , \qquad \dim_{\mathbb{Q}} \mathbb{Q}(\sqrt{2}) = 2 . $$

## The real numbers over the rationals

The space $\mathbb{R}$ over $\mathbb{Q}$ is infinite-dimensional, and more is true.

::: proposition prop:fld-r-over-q (The reals have uncountable dimension over the rationals)
Every basis of $\mathbb{R}$ over $\mathbb{Q}$ is uncountable.
:::

::: proof
Suppose that $\mathbb{R}$ had a finite or countable basis over $\mathbb{Q}$. Then the proof of @prop:fld-sequences-no-countable-basis would show that $\mathbb{R}$ is countable. The combinations of the first $n$ vectors form a countable set for each $n$, and $\mathbb{R}$ would be the countable union of these sets. But $\mathbb{R}$ is uncountable by Cantor's diagonal argument (@thm:cantor-diagonal).
:::

::: lean prop:fld-r-over-q
:::

Finitely many real numbers span only a small part of $\mathbb{R}$, but that part can be dense. @fig:fld-q-span shows this for the span of $1$ and $\sqrt{2}$.

::: figure fig:fld-q-span {fig=a2-fld-q-span width=0.95}
The numbers $a + b\sqrt{2}$ in $[0, 1]$ with whole numbers $a$ and $b$ and $|b| \le 1$, $3$, $8$ and $20$, one row for each bound. They come closer and closer together. The span of $1$ and $\sqrt{2}$ over $\mathbb{Q}$ is dense in the line, but it is countable, so it misses almost every real number.
:::

## Counting subspaces over a finite field

Over a field $\mathbb{F}_q$ with $q$ elements, the space $\mathbb{F}_q^n$ is finite, with $q^n$ vectors, and we can count its subspaces. The lines of the plane over $\mathbb{F}_3$ were a first case: $\mathbb{F}_3^2$ has 4 subspaces of dimension 1.

::: proposition prop:fld-count-subspaces (The number of subspaces) {lean="none: Mathlib has no count of the subspaces of a given dimension of a finite vector space, the Gaussian binomial coefficient"}
Let $q$ be the number of elements of a finite field $F$. The number of subspaces of dimension $k$ in $F^n$ is
$$ \binom{n}{k}_{q} = \frac{(q^n - 1)(q^n - q) \cdots (q^n - q^{k - 1})}{(q^k - 1)(q^k - q) \cdots (q^k - q^{k - 1})} . $$ {#eq:fld-gaussian-binomial}
:::

::: proof
Count the lists $(v_1, \dots, v_k)$ of independent vectors in $F^n$ in two ways. First directly. The vector $v_1$ can be any of the $q^n - 1$ nonzero vectors. When $v_1, \dots, v_j$ are chosen and independent, their span has $q^j$ vectors, and $v_{j + 1}$ can be any vector outside it, so there are $q^n - q^j$ choices. This gives the numerator.

Second, each independent list of $k$ vectors is a basis of the subspace it spans, a subspace of dimension $k$. Each subspace of dimension $k$ is a copy of $F^k$, so by the same count with $n = k$ it has the denominator as its number of ordered bases. So the number of lists is the number of subspaces times the denominator.
:::

The number @eq:fld-gaussian-binomial is the [Gaussian binomial coefficient]{.idx}. It is a polynomial in $q$, and at $q = 1$ it becomes the ordinary binomial coefficient $\binom{n}{k}$ [@stanley2012, Section 1.7]. For $n = 4$, $k = 2$ and $q = 2$:
$$ \binom{4}{2}_{2} = \frac{(16 - 1)(16 - 2)}{(4 - 1)(4 - 2)} = \frac{15 \cdot 14}{3 \cdot 2} = 35 . $$
So $\mathbb{F}_2^4$ has 35 planes through the origin. The Go code computes the formula and checks it by brute force: it runs over all lists of $k$ vectors, keeps those of rank $k$, and counts their different reduced row echelon forms. Two lists span the same subspace exactly when their matrices have the same reduced form.

```go file=examples/A2/field/count.go region=gaussian
num, den := int64(1), int64(1)
qn, qk, qi := pow(q, n), pow(q, k), int64(1)
for i := 0; i < k; i++ {
    num *= qn - qi // choices for the next vector of a basis of the subspace
    den *= qk - qi // bases of one subspace of dimension k
    qi *= q
}
return num / den
```

```go file=examples/A2/field/count.go region=count
seen := map[string]bool{}
total := pow(p, n*k) // the number of lists of k vectors in F_p^n
for code := int64(0); code < total; code++ {
    a := make([][]int64, k)
    c := code
    for i := range a { // read the list from the digits of code in base p
        a[i] = make([]int64, n)
        for j := range a[i] {
            a[i][j] = c % p
            c /= p
        }
    }
    r, piv := RREF[int64](f, a)
    if len(piv) == k {
        seen[fmt.Sprint(r)] = true
    }
}
return len(seen)
```

The brute force looks at $q^{nk}$ lists, $2^{18}$ for $q = 2$, $n = 6$ and $k = 3$, while the formula costs $k$ steps. The tests compare the two for eleven triples $(q, n, k)$.

::: check chk:fld-dimension
1. What is $\dim_{\mathbb{R}} \mathbb{C}^3$? What is $\dim_{\mathbb{Q}} \mathbb{Q}(\sqrt{2})^2$?
2. How many lines through the origin does $\mathbb{F}_2^3$ have? How many planes?
3. Is the set of numbers $a + b\sqrt{2}$ with rational $a$ and $b$ countable?
:::
