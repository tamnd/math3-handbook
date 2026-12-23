---
title: Computing
---

A root datum is a finite list of integers. So a program can find the fundamental group and the center without any matrix group. We choose a basis of $X$ and the dual basis of $X^\vee$. Then roots and coroots are vectors in $\mathbb{Z}^r$, and the pairing is the standard scalar product.

::: algorithm alg:ccls-lattice-invariants (Fundamental group and center from a root datum)
Input: the rank $r$, the simple roots $\alpha_1, \dots, \alpha_\ell$ and their coroots, as vectors in $\mathbb{Z}^r$. Output: $\pi_1(G)$, $Z(G)$ and the dual datum.

1. Write the coroots into the rows of an $\ell \times r$ matrix. Find the diagonal entries $d_1 \mid d_2 \mid \dots \mid d_\ell$ of its [[smith-normal-form|Smith normal form]].
2. Then $\pi_1(G) \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_\ell \times \mathbb{Z}^{r - \ell}$.
3. Do step 1 with the simple roots. If the diagonal entries are $c_1, \dots, c_\ell$, then $Z(G) \cong \mathbb{Z}/c_1 \times \dots \times \mathbb{Z}/c_\ell \times U(1)^{r - \ell}$.
4. For the dual datum exchange the two matrices.
:::

The method is correct, because the simple coroots generate $\mathbb{Z}\Phi^\vee$ (@lem:ccls-simply-connected-lattice), and the Smith normal form gives the quotient of $\mathbb{Z}^r$ by the span of the rows (@cor:snf-quotient-of-stacked). Step 3 is @thm:ccls-center.

```go file=examples/G12/rootdata/datum.go region=invariants
// Quotient describes Z^rank modulo the span of the rows: the orders of its
// finite cyclic parts, and the rank of its free part.
func Quotient(rank int, rows [][]int) (finite []int, free int) {
    diagonal := Smith(rows)
    for _, d := range diagonal {
        if d > 1 {
            finite = append(finite, d)
        }
    }
    return finite, rank - len(diagonal)
}

// Pi1 gives the fundamental group. Center gives the orders of the finite
// cyclic parts of the center, and the dimension of its torus part.
func (d Datum) Pi1() ([]int, int)    { return Quotient(d.Rank, d.Coroots) }
func (d Datum) Center() ([]int, int) { return Quotient(d.Rank, d.Roots) }
func (d Datum) Dual() Datum          { return Datum{d.Rank, d.Coroots, d.Roots} }
```

For the simply connected group of a type we use the basis $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ of $X^\vee$. Then the matrix of the coroots is the unit matrix, and the matrix of the roots is the Cartan matrix. The program found the centers of all simple types up to rank $8$ in this way, and they agree with @prop:ccls-centers. It also finds all lattices between $\mathbb{Z}\Phi$ and $P$. Some results:

| Datum | Simple roots | Simple coroots | $\pi_1$ | Center |
|---|---|---|---|---|
| $SU(2) \times U(1)$ | $(2, 0)$ | $(1, 0)$ | $\mathbb{Z}$ | $\mathbb{Z}/2 \times U(1)$ |
| $U(2)$ | $(1, -1)$ | $(1, -1)$ | $\mathbb{Z}$ | $U(1)$ |
| $SO(5)$ | $(1, -1)$, $(0, 1)$ | $(1, -1)$, $(0, 2)$ | $\mathbb{Z}/2$ | $0$ |
| $Sp(2)$ | $(1, -1)$, $(0, 2)$ | $(1, -1)$, $(0, 1)$ | $0$ | $\mathbb{Z}/2$ |

## Octonions

The step from $\mathbb{H}$ to $\mathbb{O}$ is the same as the one from $\mathbb{R}$ to $\mathbb{C}$ and from $\mathbb{C}$ to $\mathbb{H}$. So one short function multiplies in all four algebras.

::: algorithm alg:ccls-octonion (Octonions and their derivations)
Input: $x, y \in \mathbb{R}^n$ with $n = 1, 2, 4$ or $8$. Output: the product $xy$, and the dimension of the Lie algebra of $\operatorname{Aut}(\mathbb{R}^n)$.

1. If $n = 1$, multiply the numbers. If not, cut $x = (a, b)$ and $y = (c, d)$ into halves, and compute $(ac - \bar db, da + b\bar c)$ by the same rule for $n/2$.
2. Take the $n^2$ entries of a matrix $D$ as unknowns. For all pairs of units write down the $n$ linear equations in $D(e_ie_j) = D(e_i)e_j + e_iD(e_j)$.
3. Compute the rank $\rho$ of this system with exact fractions. The dimension is $n^2 - \rho$.
:::

```go file=examples/G12/rootdata/octonion.go region=octonion
// Mul multiplies two vectors of length 1, 2, 4 or 8 as real numbers, complex
// numbers, quaternions or octonions.
func Mul(x, y []int) []int {
    n := len(x) / 2
    if n == 0 {
        return []int{x[0] * y[0]}
    }
    a, b, c, d := x[:n], x[n:], y[:n], y[n:]
    first := add(Mul(a, c), Mul(Conj(d), b), -1)
    second := add(Mul(d, a), Mul(b, Conj(c)), 1)
    return append(first, second...)
}
```

For $n = 8$ there are $512$ equations for $64$ unknowns. Their rank is $50$, so the derivations have the dimension $14$, as @thm:ccls-g2 says. With the condition $D(e_4) = 0$ the dimension is $8 = \dim SU(3)$. For $n = 4$ it is $3 = \dim SO(3)$, and for $n = 2$ it is $0$.

::: check chk:ccls-computing
1. Use @alg:ccls-lattice-invariants for the datum with the simple root $(1, 1)$ and the simple coroot $(2, 0)$. Which group of @prop:ccls-one-root is it?
2. What does the algorithm return for a torus of dimension $r$?
3. Which dimension do you expect for the derivations $D$ with $D(e_1) = D(e_2) = 0$?
:::
