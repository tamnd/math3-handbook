---
title: The Jordan form
---

When the characteristic polynomial splits, each elementary divisor is a power $(x - \lambda)^e$, and each summand $F[x]/((x - \lambda)^e)$ has a basis in which $x$ acts as a Jordan block. This gives the Jordan form of A2, Chapter 6, from the structure theorem.

::: theorem thm:canf-jordan (The Jordan form from the elementary divisors)
Let $A$ be an $n \times n$ matrix over a field $F$, and let $\chi_A$ split over $F$. Then each elementary divisor of $A$ is $(x - \lambda)^e$ for an eigenvalue $\lambda$ and an $e \geq 1$, and $A$ is similar to the direct sum of the [[jordan-block|Jordan blocks]] $J_e(\lambda)$, one for each elementary divisor $(x - \lambda)^e$. Two such direct sums are similar exactly when they have the same blocks, up to their order.
:::

::: proof
The invariant factors multiply to $\chi_A$, up to a unit (@sec:canf-presentation), so their irreducible factors are factors of $\chi_A$. Since $\chi_A$ splits, these are the $x - \lambda$ with $\chi_A(\lambda) = 0$. So the elementary divisors are powers $(x - \lambda)^e$.

By @thm:snf-elementary, $V_A$ is the direct sum of the modules $F[x]/((x - \lambda)^e)$ over its elementary divisors. In one summand, put $b_j = (x - \lambda)^{e - j}$ for $j = 1, \dots, e$. These classes form a basis over $F$, since the polynomials $(x - \lambda)^{e-j}$ have the degrees $0, \dots, e - 1$, as in @lem:canf-companion-basis. Now
$$ x b_j = \lambda b_j + (x - \lambda)^{e - j + 1} = \lambda b_j + b_{j-1}, $$
with $b_0 = (x - \lambda)^e = 0$ in the quotient. So column $j$ of the matrix of $x$ has $\lambda$ on the diagonal and $1$ directly above it. This is $J_e(\lambda)$. The bases of all the summands together give a basis of $V_A$ in which $x$, that is $A$, has the block diagonal matrix of the theorem.

For the last claim, the elementary divisors of the single block $J_e(\lambda)$ are $(x - \lambda)^e$, by the basis above read backwards. So the blocks of a direct sum give its elementary divisors, and @thm:snf-uniqueness with @thm:canf-similarity completes the proof.
:::

Over an algebraically closed field such as $\mathbb{C}$, every $\chi_A$ splits, so every matrix has a Jordan form. The theorem gives the existence of the Jordan form (@thm:jor-existence) and its uniqueness (@thm:jor-uniqueness) as corollaries. A2 built chains of vectors inside each generalized eigenspace. Here the chains are the bases $b_1, \dots, b_e$, and the structure theorem finds them.

The uniqueness proof of Chapter 9 also counts the blocks. For $p = x - \lambda$, the number $c_k(p) = \dim p^{k-1}T / p^k T$ of that proof is a difference of ranks.

::: proposition prop:canf-block-count (Blocks from ranks)
Let $A$ be an $n \times n$ matrix over a field $F$, let $\lambda \in F$, and let $r_k = \operatorname{rank}\, (A - \lambda I)^k$, with $r_0 = n$. Then the number of elementary divisors $(x - \lambda)^e$ of $A$ with $e \geq k$ is $r_{k-1} - r_k$. The number with $e = k$ is $r_{k-1} - 2r_k + r_{k+1}$. If $\chi_A$ splits, these are the numbers of blocks $J_e(\lambda)$ of the Jordan form with $e \geq k$ and with $e = k$.
:::

::: proof
Let $p = x - \lambda$. In $V_A$, the submodule $p^k V_A$ is the image of $(A - \lambda I)^k$, of dimension $r_k$ over $F$. So
$$ \dim_F\, p^{k-1}V_A / p^k V_A = r_{k-1} - r_k . $$
Here $F[x]/(p) \cong F$ by $f \mapsto f(\lambda)$, so this is the number $c_k(p)$ in the proof of @thm:snf-uniqueness. That proof showed that $c_k(p)$ is the number of elementary divisors $p^e$ with $e \geq k$. The number with $e = k$ is $c_k(p) - c_{k+1}(p)$. The last claim is @thm:canf-jordan.
:::

The proposition holds over every field, and it does not need the Jordan form. A2 proved the same count (@thm:jor-uniqueness) by restricting $A - \lambda I$ to the generalized eigenspace. The ranks fall as $k$ grows, and they stop falling at the exponent of $x - \lambda$ in $m_A$.

::: example ex:canf-ranks (Reading the blocks from ranks)
Let
$$ A = \begin{pmatrix} 0 & 1 & -1 & 0 \\ -2 & 3 & -1 & 0 \\ 2 & -1 & 3 & 0 \\ 1 & 1 & -1 & -1 \end{pmatrix} . $$
Its invariant factors are $x - 2$ and $(x - 2)^2(x + 1)$, so $\chi_A = (x - 2)^3(x + 1)$. For $\lambda = 2$,
$$ A - 2I = \begin{pmatrix} -2 & 1 & -1 & 0 \\ -2 & 1 & -1 & 0 \\ 2 & -1 & 1 & 0 \\ 1 & 1 & -1 & -3 \end{pmatrix}, \qquad (A - 2I)^2 = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ -9 & 0 & 0 & 9 \end{pmatrix} , $$
and a short computation gives $(A - 2I)^3 = -3(A - 2I)^2$. So the ranks are $r_0, r_1, r_2, r_3 = 4, 2, 1, 1$. The drops $2, 1, 0$ say: two blocks of size at least $1$, one of size at least $2$, and none of size at least $3$. So the blocks for $2$ are $J_2(2)$ and $J_1(2)$. For $\lambda = -1$ the ranks are $4, 3, 3$, so there is one block $J_1(-1)$. The Jordan form is $J_2(2) \oplus J_1(2) \oplus J_1(-1)$, with the elementary divisors $(x - 2)^2$, $x - 2$ and $x + 1$. @fig:canf-ranks shows the ranks for $\lambda = 2$.
:::

::: figure fig:canf-ranks {fig=a4-canf-ranks width=0.8}
The ranks $r_k$ of $(A - 2I)^k$ for the matrix of @ex:canf-ranks, for $k = 0, 1, 2, 3$. The drops between neighbours, $2$, $1$ and $0$, are the numbers of Jordan blocks for the eigenvalue $2$ of size at least $1$, $2$ and $3$.
:::

For a nilpotent matrix all elementary divisors are powers of $x$. A list of block sizes $e_1 \geq e_2 \geq \dots$ with sum $n$ is a partition of $n$, and we draw it as a diagram with a row of $e_i$ boxes for each block. Column $k$ of the diagram has $r_{k-1} - r_k$ boxes. So the rows are the blocks, and the columns are the drops in rank, as in @fig:canf-jordan-blocks. The similarity classes of nilpotent $n \times n$ matrices correspond to the partitions of $n$ (@cor:jor-nilpotent-classes). This diagram is the [[dot-diagram|dot diagram]] of A2, turned on its side.

::: figure fig:canf-jordan-blocks {fig=a4-canf-jordan-blocks width=0.9}
Left: the nilpotent $6 \times 6$ matrix $N = J_3(0) \oplus J_1(0) \oplus J_1(0) \oplus J_1(0)$, with its blocks shaded. Right: the diagram of the block sizes $3, 1, 1, 1$, one row for each block. The ranks of $N^0, N^1, N^2, N^3$ are $6, 2, 1, 0$, and the drops $4, 1, 1$ are the lengths of the columns.
:::

The rank method needs the eigenvalues in $F$. Over $\mathbb{Q}$ we find the rational roots of $m_A = d_s$ by the rational root test. For each root $\lambda$, we compute the ranks of $(A - \lambda I)^k$ until they stop falling, and read off the blocks.

::: algorithm alg:canf-jordan (The Jordan form over the rationals)
Input: an $n \times n$ matrix $A$ over $\mathbb{Q}$. Output: the Jordan blocks of $A$ at its rational eigenvalues, and whether they fill $\mathbb{Q}^n$.

1. find the invariant factors of $A$ by @alg:canf-rational, and the rational roots of the last one, $d_s = m_A$
2. for each root $\lambda$
3. | $r_0 \gets n$, $k \gets 1$
4. | $r_k \gets \operatorname{rank}\, (A - \lambda I)^k$; if $r_k < r_{k-1}$, increase $k$ and repeat step 4
5. | for each $k$, add $(r_{k-1} - r_k) - (r_k - r_{k+1})$ blocks $J_k(\lambda)$
6. return the blocks, and whether their sizes add up to $n$
:::

The sizes add up to $n$ exactly when $\chi_A$ splits over $\mathbb{Q}$. The tests of the package build random direct sums of Jordan blocks with small eigenvalues, hide them by a random similarity, and check that the algorithm finds the blocks again. They also compare its result with the elementary divisors read from the invariant factors.

```go file=examples/A4/canonical/jordan.go region=jordan
// Jordan returns the Jordan blocks of a, for each rational root lambda of
// the minimal polynomial in increasing order and with the larger blocks
// first. The number of blocks of size at least k is r_{k-1} - r_k, where r_k
// is the rank of (a - lambda I)^k. The second result is false when the
// sizes add up to less than n, that is when the characteristic polynomial
// of a does not split over Q; then the blocks cover only the part of Q^n
// that belongs to the rational eigenvalues.
func Jordan(a Matrix) ([]Block, bool) {
    n := len(a)
    ds := InvariantFactors(a)
    var blocks []Block
    total := 0
    for _, lam := range RationalRoots(ds[len(ds)-1]) {
        b := Zero(n) // b = a - lambda I
        for i := range n {
            for j := range n {
                b[i][j].Set(a[i][j])
            }
            b[i][i].Sub(b[i][i], lam)
        }
        ranks := []int{n}
        power := b
        for {
            r := Rank(power)
            if r == ranks[len(ranks)-1] {
                break
            }
            ranks = append(ranks, r)
            power = Mul(power, b)
        }
        // atLeast[k] = r_{k-1} - r_k blocks have size at least k.
        atLeast := make([]int, len(ranks)+1)
        for k := 1; k < len(ranks); k++ {
            atLeast[k] = ranks[k-1] - ranks[k]
        }
        for k := len(ranks) - 1; k >= 1; k-- {
            for range atLeast[k] - atLeast[k+1] {
                blocks = append(blocks, Block{Lambda: lam, Size: k})
                total += k
            }
        }
    }
    return blocks, total == n
}
```

When $\chi_A$ does not split, $A$ has no Jordan form over $F$, but it has one over a larger field in which $\chi_A$ splits. The blocks over the larger field are the Jordan form of $A$ over it, and by @prop:canf-field-extension the rational form stays the same.

::: example ex:canf-field-change (A real matrix with a complex Jordan form)
The matrix $A = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ of @ex:canf-field-extension has $\chi_A = x^2 - 2x + 2$, with no real root. It has no real eigenvector: it turns each vector of $\mathbb{R}^2$ by $45$ degrees and stretches it by $\sqrt{2}$. Over $\mathbb{C}$, the elementary divisors are $x - (1 + i)$ and $x - (1 - i)$, so the Jordan form is $\operatorname{diag}(1 + i, 1 - i)$, with the eigenvectors $(1, -i)$ and $(1, i)$. @fig:canf-field-change shows both views. The [[real-jordan-form|real Jordan form]] of A2 (@thm:jor-real) keeps the matrix real by using $C(x^2 - 2x + 2)$ or a rotation block in place of the two complex blocks.
:::

::: figure fig:canf-field-change {fig=a4-canf-field-change width=0.9}
The real matrix $A$ of @ex:canf-field-change. Left: $A$ acting on $\mathbb{R}^2$, where it turns each vector by $45$ degrees and stretches it by $\sqrt{2}$, so no line through $0$ is mapped to itself. Right: its eigenvalues $1 + i$ and $1 - i$ in the complex plane, which give the Jordan form $\operatorname{diag}(1 + i, 1 - i)$ over $\mathbb{C}$.
:::

::: check chk:canf-jordan
1. A matrix over $\mathbb{C}$ has the elementary divisors $(x - 3)^2$, $x - 3$ and $(x + 1)^3$. Write down its Jordan form and its invariant factors.
2. For a nilpotent $5 \times 5$ matrix, the ranks of $N^k$ are $5, 2, 0$. Find the block sizes.
3. Explain why $r_{k-1} - r_k$ never increases as $k$ grows.
:::
