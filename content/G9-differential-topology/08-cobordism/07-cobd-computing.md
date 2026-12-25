---
title: Computing
---

The signature of a form, the size of a cobordism group and the class of a product of projective spaces are all easy to compute, if we compute with exact numbers. A signature from floating-point eigenvalues is a guess when an eigenvalue is near $0$.

## The signature of an integral form

A form is given by a symmetric matrix $A$ of integers. A change of the basis replaces $A$ by $C^\top A C$, and by the law of inertia (@thm:form-sylvester) the signs on the diagonal do not depend on the way in which we make $A$ diagonal.

::: algorithm alg:cobd-signature (Signature by exact reduction)
*Input.* A symmetric matrix $A$ of integers.

*Steps.* Work with rational numbers. Repeat until the matrix is empty or $0$:

1. If a diagonal entry $a_{rr}$ is not $0$, take it as the pivot. If the diagonal is $0$ and $a_{rc} \neq 0$, add the basis vector $c$ to the basis vector $r$. Then $a_{rr} = 2a_{rc} \neq 0$ is the pivot.
2. Count the sign of the pivot.
3. For each $i \neq r$ add $-a_{ir}/a_{rr}$ times the basis vector $r$ to the basis vector $i$. Now the row $r$ and the column $r$ are $0$ outside the diagonal. Delete them.

*Output.* The numbers of positive and of negative pivots.
:::

*Why it is correct.* Each step is a change of the basis over $\mathbb{Q}$, done in the rows and in the columns. At the end the matrix is diagonal with the pivots and with zeros. For a matrix with $n$ rows the row steps need about $n^3/3$ multiplications. The program does the column steps too, so it needs about $2n^3/3$. The numerators and denominators are bounded by minors of $A$, so they stay of moderate size.

```go file=examples/G9/cobordism/signature.go region=signature
// Signature returns the numbers of positive and of negative squares of the
// quadratic form with the symmetric matrix a. Their sum is the rank.
func Signature(a [][]int64) (pos, neg int, err error) {
    q, err := rational(a)
    if err != nil {
        return 0, 0, err
    }
    for len(q) > 0 {
        r, c := pivot(q)
        if r < 0 {
            return pos, neg, nil
        }
        if r != c {
            add(q, r, c, big.NewRat(1, 1))
        }
        p := q[r][r]
        if p.Sign() > 0 {
            pos++
        } else {
            neg++
        }
        for i := range q {
            if i != r {
                m := new(big.Rat).Quo(q[i][r], p)
                add(q, i, r, m.Neg(m))
            }
        }
        q = remove(q, r)
    }
    return pos, neg, nil
}

// pivot returns the place of a diagonal entry that is not 0. If there is
// none, it returns the place of another entry that is not 0, or -1, -1.
func pivot(q [][]*big.Rat) (r, c int) {
    r, c = -1, -1
    for i := range q {
        if q[i][i].Sign() != 0 {
            return i, i
        }
        for j := range i {
            if q[i][j].Sign() != 0 {
                r, c = i, j
            }
        }
    }
    return r, c
}

// add replaces the basis vector i by itself plus m times the basis vector j:
// first in the rows, then in the columns.
func add(q [][]*big.Rat, i, j int, m *big.Rat) {
    for k := range q {
        q[i][k] = new(big.Rat).Add(q[i][k], new(big.Rat).Mul(m, q[j][k]))
    }
    for k := range q {
        q[k][i] = new(big.Rat).Add(q[k][i], new(big.Rat).Mul(m, q[k][j]))
    }
}
```

::: example ex:cobd-signature (Three small forms)
For $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ the diagonal is $0$. Step 1 adds the second vector to the first one and gives $\begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$. The pivots are $2$ and $-\tfrac12$, so the signature is $0$. For
$$ A = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 0 & 3 \\ 2 & 3 & 1 \end{pmatrix} $$
the first pivot is $1$, in the corner below. The rest is $\begin{pmatrix} -4 & -5 \\ -5 & -9 \end{pmatrix}$ with the pivots $-4$ and $-\tfrac{11}{4}$. The signature is $-1$. The determinant is the product $1 \cdot (-4) \cdot (-\tfrac{11}{4}) = 11$, which is a check. For the matrix $E_8$ of @ex:hndl-e8 all eight pivots are positive and the signature is $8$.
:::

The tests of the program change the basis of 300 random forms by integral slides, and the signature stays the same. They also check the products and sums of @thm:cobd-signature for 100 pairs of forms.

## How large are the groups?

By @thm:cobd-ring a basis of $\mathfrak{N}_n$ is the set of monomials of degree $n$ in the $x_i$. Such a monomial is a partition of $n$ into parts that are not of the form $2^j - 1$. The rank of $\Omega_{4k}$ is the number $p(k)$ of all partitions of $k$. The generating functions are
$$ \sum_n \dim \mathfrak{N}_n \, t^n = \prod_{i \neq 2^j - 1} \frac{1}{1 - t^i} , \qquad \sum_k \operatorname{rank} \Omega_{4k} \, t^k = \prod_{i \geq 1} \frac{1}{1 - t^i} . $$ {#eq:cobd-ranks}

::: algorithm alg:cobd-ranks (Counting monomials)
*Input.* A number $n$ and the list of the degrees of the generators.

*Steps.* Start with the list $c = (1, 0, 0, \dots, 0)$ of the length $n + 1$. For each degree $d$ and for $m = d, d + 1, \dots, n$, in this order, replace $c_m$ by $c_m + c_{m-d}$.

*Output.* $c_m$ is the number of monomials of degree $m$, for $m \leq n$.
:::

*Why it is correct.* The inner loop multiplies the power series $\sum c_m t^m$ by $1/(1 - t^d)$: the new list $c'$ has $c'_m - c'_{m-d} = c_m$.

```go file=examples/G9/cobordism/rings.go region=ranks
// Monomials returns, for n = 0, ..., top, the number of monomials of degree n
// in generators that have the degrees in the list, one for each degree.
func Monomials(top int, degrees []int) []*big.Int {
    count := make([]*big.Int, top+1)
    for n := range count {
        count[n] = new(big.Int)
    }
    count[0].SetInt64(1)
    for _, d := range degrees {
        for n := d; n <= top; n++ {
            count[n].Add(count[n], count[n-d])
        }
    }
    return count
}
```

The next table shows the result, and @fig:cobd-ranks draws it. The odd groups are small, since the first odd generator is $x_5$.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\dim \mathfrak{N}_n$ | 1 | 0 | 1 | 0 | 2 | 1 | 3 | 1 | 5 | 3 | 8 | 5 | 12 |
| $\operatorname{rank} \Omega_n$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 3 |

::: figure fig:cobd-ranks {fig=g9-cobd-ranks width=0.9}
The dimension of $\mathfrak{N}_n$ over $\mathbb{F}_2$ for $n \leq 12$. The bars for odd $n$ are drawn in the second colour.
:::

For $n = 6$ the three monomials are $x_6$, $x_4x_2$ and $x_2^3$. In dimension $100$ there are already 2665125 of them, and $\Omega_{100}$ has the rank $p(25) = 1958$.

## Combinations of projective spaces

A product of complex projective spaces is an element of $\Omega_*$. If one factor is $\mathbb{C}P^m$ with $m$ odd, this factor has dimension $4j + 2$, so it has finite order, and the product is $0$ modulo torsion. The other products are monomials in the generators $[\mathbb{C}P^{2k}]$ of $\Omega_* \otimes \mathbb{Q}$. So to compare two sums we sort the factors and collect the coefficients.

```go file=examples/G9/cobordism/rings.go region=combination
// Term is an integer times a product of complex projective spaces. The list
// Factors has the complex dimensions of the factors.
type Term struct {
    Coeff   int64
    Factors []int
}

// Class returns the class of a sum of terms in the ring of Omega modulo
// torsion, as the coefficients of the monomials in the classes of CP^2, CP^4,
// and so on. The key of a monomial has one byte for each factor, in order.
func Class(sum []Term) map[string]int64 {
    class := map[string]int64{}
    for _, t := range sum {
        var key []byte
        torsion := false
        for _, m := range t.Factors {
            torsion = torsion || m%2 != 0
            if m > 0 {
                key = append(key, byte(m))
            }
        }
        if torsion {
            continue
        }
        sort.Slice(key, func(i, j int) bool { return key[i] < key[j] })
        class[string(key)] += t.Coeff
        if class[string(key)] == 0 {
            delete(class, string(key))
        }
    }
    return class
}
```

For $\mathbb{C}P^2 \times \mathbb{C}P^2 - \mathbb{C}P^4$ the answer has two coefficients, $1$ and $-1$. The signature is $0$, but the class is not. This rests on @thm:cobd-ring, which we did not prove, and the Pontryagin numbers show it directly.

::: example ex:cobd-hp2 (The class of the quaternionic plane)
The Pontryagin classes of $\mathbb{C}P^m$ are the coefficients of $(1 + a^2)^{m+1}$, where $a$ generates $H^2$ [@milnorstasheff1974, Section 15]. For a product we multiply. This gives the first two rows of the table. The third row is the quaternionic plane $\mathbb{H}P^2$, with $p_1 = 2u$ and $p_2 = 7u^2$ for a generator $u \in H^4$ [@milnorstasheff1974, Section 20].

| $M$ | $p_1^2$ | $p_2$ | $\frac{1}{45}(7p_2 - p_1^2)$ | $\sigma$ | $\chi$ |
|---|---|---|---|---|---|
| $\mathbb{C}P^2 \times \mathbb{C}P^2$ | 18 | 9 | 1 | 1 | 9 |
| $\mathbb{C}P^4$ | 25 | 10 | 1 | 1 | 5 |
| $\mathbb{H}P^2$ | 4 | 7 | 1 | 1 | 3 |

The determinant $18 \cdot 10 - 9 \cdot 25 = -45$ is not $0$, so the first two classes are independent. They are a basis of $\Omega_8 \otimes \mathbb{Q}$, which has dimension $2$. Now solve $18x + 25y = 4$ and $9x + 10y = 7$. The solution is $x = 3$, $y = -2$, so
$$ [\mathbb{H}P^2] = 3 [\mathbb{C}P^2 \times \mathbb{C}P^2] - 2 [\mathbb{C}P^4] \quad \text{in } \Omega_8 \otimes \mathbb{Q} . $$ {#eq:cobd-hp2}
The signatures agree: $1 = 3 - 2$. So a multiple of the 8-manifold $\mathbb{H}P^2 \sqcup 2\,\mathbb{C}P^4 \sqcup 3\,(-\mathbb{C}P^2 \times \mathbb{C}P^2)$ bounds a compact oriented 9-manifold. Nobody has to draw it.
:::

::: check chk:cobd-computing
1. Find the signature of $\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}$ with @alg:cobd-signature. Is the form nondegenerate?
2. List the monomials that form a basis of $\mathfrak{N}_8$.
3. Is $\mathbb{C}P^1 \times \mathbb{C}P^3$ zero in $\Omega_8 \otimes \mathbb{Q}$? Give a direct reason that it is zero even in $\Omega_8$.
:::
