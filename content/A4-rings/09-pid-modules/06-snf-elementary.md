---
title: The structure theorem, elementary divisor form
---

The invariant factors can be split further. The Chinese remainder theorem of Chapter 7 breaks a cyclic module $R/(d)$ into pieces, one for each irreducible factor of $d$.

::: proposition prop:snf-crt-split (Splitting a cyclic module)
Let $R$ be a principal ideal domain, and let $d = u p_1^{e_1} \cdots p_k^{e_k}$ with $u$ a unit, $p_1, \dots, p_k$ irreducible and no two of them associates, and $e_i \geq 1$. Then
$$ R/(d) \cong R/(p_1^{e_1}) \oplus \dots \oplus R/(p_k^{e_k}) $$
as $R$-modules, by $a + (d) \mapsto (a + (p_1^{e_1}), \dots, a + (p_k^{e_k}))$.
:::

::: proof
For $i \neq j$ the elements $p_i^{e_i}$ and $p_j^{e_j}$ have no irreducible factor in common, so by unique factorization they have the gcd $1$. By @prop:ufd-pid-bezout, $(p_i^{e_i}) + (p_j^{e_j}) = R$, so the ideals are pairwise coprime. Their product is $(p_1^{e_1} \cdots p_k^{e_k}) = (d)$. By @thm:rcrt-crt the map of the statement is an isomorphism of rings $R/(d) \to R/(p_1^{e_1}) \times \dots \times R/(p_k^{e_k})$. It preserves sums and multiplication by elements of $R$, so it is an isomorphism of $R$-modules, and the product of finitely many modules is their direct sum.
:::

::: lean prop:snf-crt-split
:::

::: definition def:snf-elementary-divisors (Elementary divisors of a module)
Let $M$ be a finitely generated $R$-module with the invariant factors $d_1, \dots, d_t$. Write each $d_i$ as a unit times a product of powers $p^e$, $e \geq 1$, of irreducible elements, no two of them associates. The powers $p^e$ that occur, for all $i$ together and counted with repetition, are the **elementary divisors of a module** $M$. Each is defined up to a unit.
:::

::: theorem thm:snf-elementary (The elementary divisor form)
Let $M$ be a finitely generated module over a principal ideal domain $R$, of rank $s$.

1. $M \cong R^s \oplus R/(q_1) \oplus \dots \oplus R/(q_l)$, where $q_1, \dots, q_l$ are the elementary divisors of $M$.
2. Let $q_1, \dots, q_l$ be any powers $p^e$, $e \geq 1$, of irreducible elements. For each irreducible $p$, up to associates, list the exponents of the powers of $p$ among the $q_j$ as $a_1(p) \geq a_2(p) \geq \dots$, with $a_i(p) = 0$ past the end of the list. Let $t$ be the largest length of such a list, and put
$$ d_{t + 1 - i} = \prod_p p^{a_i(p)} \qquad (1 \leq i \leq t) . $$
Then $d_1 \mid d_2 \mid \dots \mid d_t$, no $d_i$ is a unit, and $R/(q_1) \oplus \dots \oplus R/(q_l) \cong R/(d_1) \oplus \dots \oplus R/(d_t)$.
:::

::: proof
Part 1. By @thm:snf-structure, $M \cong R^s \oplus R/(d_1) \oplus \dots \oplus R/(d_t)$. Split each $R/(d_i)$ by @prop:snf-crt-split.

Part 2. For each $p$ the exponents decrease, so $a_{i+1}(p) \leq a_i(p)$, and $d_{t - i}$ divides $d_{t + 1 - i}$. Some $p$ has a list of length $t$, so $a_i(p) \geq 1$ for all $i \leq t$, and $p$ divides every $d_i$. So no $d_i$ is a unit. By @prop:snf-crt-split, $R/(d_{t + 1 - i})$ is the direct sum of the $R/(p^{a_i(p)})$ with $a_i(p) \geq 1$. Taking all $i$ together, each $q_j$ appears exactly once.
:::

So the two forms carry the same information. To pass from invariant factors to elementary divisors, factor each $d_i$. To pass back, write the powers of each prime in a row, longest powers on the right, and multiply the columns. @fig:snf-two-forms-table shows this for a group of order $720$.

::: figure fig:snf-two-forms-table {fig=a4-snf-two-forms-table width=0.75}
From elementary divisors to invariant factors, for the abelian group with the elementary divisors $2, 2, 4, 3, 3, 5$. Each row holds the powers of one prime, with the largest on the right, and an empty place counts as $1$. The products of the three columns are the invariant factors $2$, $6$ and $60$, and $2 \cdot 6 \cdot 60 = 720$.
:::

::: example ex:snf-order-720 (The abelian groups of order 720)
Since $720 = 2^4 \cdot 3^2 \cdot 5$, an abelian group of order $720$ has elementary divisors whose powers of $2$ have exponents that add to $4$, whose powers of $3$ have exponents that add to $2$, and one power $5$. There are $5$ partitions of $4$ and $2$ of $2$, so there are $10$ such groups, as @prop:fab-count-p-power of A3 counts. The table gives both forms of each.

| elementary divisors | invariant factors |
| --- | --- |
| $16, 9, 5$ | $720$ |
| $16, 3, 3, 5$ | $3, 240$ |
| $2, 8, 9, 5$ | $2, 360$ |
| $2, 8, 3, 3, 5$ | $6, 120$ |
| $4, 4, 9, 5$ | $4, 180$ |
| $4, 4, 3, 3, 5$ | $12, 60$ |
| $2, 2, 4, 9, 5$ | $2, 2, 180$ |
| $2, 2, 4, 3, 3, 5$ | $2, 6, 60$ |
| $2, 2, 2, 2, 9, 5$ | $2, 2, 2, 90$ |
| $2, 2, 2, 2, 3, 3, 5$ | $2, 2, 6, 30$ |

The group is cyclic only in the first row. @sec:snf-uniqueness shows that the ten groups are pairwise not isomorphic.
:::

Over $F[x]$ the elementary divisors are powers of irreducible polynomials. Over $\mathbb{C}$ every irreducible polynomial is $x - \lambda$, up to a unit, so the elementary divisors of $V_A$ are the powers $(x - \lambda)^e$. Each gives a Jordan block of size $e$ for the eigenvalue $\lambda$, which is how Chapter 10 recovers the Jordan form.

## Computing the structure

Over $\mathbb{Z}$ the whole computation is mechanical.

::: algorithm alg:snf-structure (The structure of a module over the integers)
Input: an $n \times k$ matrix $A$ of integers. Output: the rank, the invariant factors and the elementary divisors of $\mathbb{Z}^n / A\mathbb{Z}^k$.

1. find the Smith normal form $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ of $A$ by @alg:snf-smith
2. the rank is $s = n - r$
3. the invariant factors are the $d_i$ with $d_i > 1$
4. factor each invariant factor into prime powers; these are the elementary divisors
:::

The function `StructureOf` of the package carries it out. It factors by trial division, which suits examples with small invariant factors.

```go file=examples/A4/smith/structure.go region=structure
// StructureOf reads the structure of Z^n / A Z^k from the Smith form of A.
func StructureOf(a [][]int64) Structure {
    n := len(a)
    s := Smith[*big.Int](Int{}, Ints(a))
    st := Structure{Free: n - s.Rank}
    for _, d := range s.Diagonal() {
        if d.Cmp(big.NewInt(1)) == 0 {
            continue // Z/(1) = 0 adds nothing
        }
        st.Invariant = append(st.Invariant, d)
        for _, pe := range primePowers(d) {
            st.Elementary = append(st.Elementary, pe)
        }
    }
    sort.Slice(st.Elementary, func(i, j int) bool {
        x, y := st.Elementary[i], st.Elementary[j]
        if c := x[0].Cmp(y[0]); c != 0 {
            return c < 0
        }
        return x[1].Cmp(y[1]) < 0
    })
    return st
}

// primePowers splits d > 1 into the prime powers p^e of the Chinese
// remainder theorem, by trial division.
func primePowers(d *big.Int) [][2]*big.Int {
    var out [][2]*big.Int
    m := new(big.Int).Set(d)
    for p := big.NewInt(2); new(big.Int).Mul(p, p).Cmp(m) <= 0; p = new(big.Int).Add(p, big.NewInt(1)) {
        e := 0
        for new(big.Int).Mod(m, p).Sign() == 0 {
            m.Quo(m, p)
            e++
        }
        if e > 0 {
            out = append(out, [2]*big.Int{new(big.Int).Set(p), big.NewInt(int64(e))})
        }
    }
    if m.Cmp(big.NewInt(1)) > 0 {
        out = append(out, [2]*big.Int{m, big.NewInt(1)})
    }
    return out
}
```

For $A = \operatorname{diag}(4, 6)$ it returns the rank $0$, the invariant factors $2, 12$ and the elementary divisors $2, 4, 3$, listed as the pairs $(2, 1)$, $(2, 2)$ and $(3, 1)$.

::: check chk:snf-elementary
1. Find the invariant factors and the elementary divisors of $\mathbb{Z}/12 \oplus \mathbb{Z}/18$.
2. Find the invariant factors of the abelian group with the elementary divisors $2, 4, 8, 3, 9$, and check its order.
3. Find the elementary divisors of the $\mathbb{Q}[x]$-module $\mathbb{Q}[x]/(x^3 - x)$.
:::
