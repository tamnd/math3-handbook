---
title: Derivations
---

Section 1.2 found the product rule $(fg)' = f'g + fg'$ for the map $z \mapsto [x, z]$. This section studies all linear maps with this rule. They form a Lie algebra, and a linear system finds them.

## Derivations and inner derivations

::: definition def:lalg-derivation (Derivation)
A **derivation of a Lie algebra** $L$ is a linear map $D : L \to L$ with
$$ D[x, y] = [Dx, y] + [x, Dy] \qquad \text{for all } x, y \in L . $$
We write $\operatorname{Der} L$ for the set of derivations of $L$.
:::

$\operatorname{Der} L$ is a subspace of $\mathfrak{gl}(L)$. It is not closed under composition, as $(fg)'' = f''g + 2f'g' + fg''$ shows, but the bracket removes the extra term.

::: proposition prop:lalg-der-subalgebra (Derivations form a Lie algebra)
For every Lie algebra $L$, $\operatorname{Der} L$ is a Lie subalgebra of $\mathfrak{gl}(L)$.
:::

::: proof
Let $D, D' \in \operatorname{Der} L$. Apply the rule twice:
$$ DD'[x, y] = D([D'x, y] + [x, D'y]) = [DD'x, y] + [D'x, Dy] + [Dx, D'y] + [x, DD'y] . $$
Swap $D$ and $D'$ and subtract. The two middle terms appear in both expansions and cancel, which leaves
$$ (DD' - D'D)[x, y] = [(DD' - D'D)x, y] + [x, (DD' - D'D)y] . $$
So $[D, D'] = DD' - D'D$ is a derivation.
:::

For $x \in L$ we write $\operatorname{ad} x$ for the linear map $L \to L$, $y \mapsto [x, y]$. The form @eq:lalg-jacobi-leibniz of the Jacobi identity says $\operatorname{ad} x \, [y, z] = [\operatorname{ad} x \, y, z] + [y, \operatorname{ad} x \, z]$. So $\operatorname{ad} x$ is a derivation.

::: definition def:lalg-inner-derivation (Inner derivation)
A derivation of $L$ is an **inner derivation** if it equals $\operatorname{ad} x$ for some $x \in L$.
:::

The inner derivations form the image of the linear map $\operatorname{ad} : L \to \operatorname{Der} L$. Its kernel is the set of $x$ with $[x, y] = 0$ for all $y$, which is the center $Z(L)$. So the inner derivations have dimension $\dim L - \dim Z(L)$. They form an ideal of $\operatorname{Der} L$. For $D \in \operatorname{Der} L$ and $x, y \in L$,
$$ [D, \operatorname{ad} x](y) = D[x, y] - [x, Dy] = [Dx, y] = (\operatorname{ad} Dx)(y) , $$ {#eq:lalg-der-ad}
so $[D, \operatorname{ad} x] = \operatorname{ad}(Dx)$ is inner again.

::: example ex:lalg-outer-derivations (Derivations that are not inner)
In the Heisenberg algebra, let $D$ be the linear map with $Dx = x$, $Dy = 0$ and $Dz = z$. On the pair $(x, y)$, $D[x, y] = Dz = z$ and $[Dx, y] + [x, Dy] = z$. On $(x, z)$ and $(y, z)$ both sides are $0$. So $D$ is a derivation. It is not inner, since every $\operatorname{ad} u$ kills $z$, since $z$ is central, while $Dz = z$.

In $\mathfrak{gl}_2$ over a field of characteristic other than $2$, put $D(x) = (\operatorname{tr} x) I$. Then $D[x, y] = 0$, and $[Dx, y] + [x, Dy] = (\operatorname{tr} x)[I, y] + (\operatorname{tr} y)[x, I] = 0$. So $D$ is a derivation, and it is not inner, since every $\operatorname{ad} u$ kills the central element $I$ while $D(I) = 2I$.
:::

## Derivations by linear algebra

Let $L$ have a basis $x_1, \dots, x_n$ with structure constants $c_{ij}^{k}$. A linear map $D$ is given by its matrix entries $d_{ab}$, with $D x_a = \sum_b d_{ab} x_b$. Expand $D[x_i, x_j] = [Dx_i, x_j] + [x_i, Dx_j]$ with the structure constants, and compare the coefficients of $x_l$:
$$ \sum_{k=1}^{n} c_{ij}^{k} d_{kl} - \sum_{a=1}^{n} c_{aj}^{l} d_{ia} - \sum_{a=1}^{n} c_{ia}^{l} d_{ja} = 0 \qquad (1 \le i, j, l \le n) . $$ {#eq:lalg-der-system}
These are $n^3$ linear equations in the $n^2$ unknowns $d_{ab}$, and $\operatorname{Der} L$ is the space of their solutions.

::: algorithm alg:lalg-derivations (The derivations of a Lie algebra)
Input: structure constants $c_{ij}^{k}$ of a Lie algebra $L$ with basis $x_1, \dots, x_n$. Output: a basis of $\operatorname{Der} L$, as $n \times n$ matrices $(d_{ab})$.

1. For each triple $(i, j, l)$, write the equation @eq:lalg-der-system as a row of $n^2$ coefficients, one for each unknown $d_{ab}$.
2. Bring the matrix of these $n^3$ rows to reduced row echelon form over $\mathbb{Q}$.
3. For each free unknown, set it to $1$ and the other free unknowns to $0$, and solve for the pivot unknowns. Return the solutions.
:::

Step 2 costs at most about $n^7$ operations, and for $n \le 8$ the run takes less than a second.

```go file=examples/A9/brackets/brackets.go region=derivations
n := len(t)
var rows [][]*big.Rat // one equation for each i, j and each coordinate l
for i := range n {
    for j := range n {
        for l := range n {
            r := make([]*big.Rat, n*n)
            for k := range r {
                r[k] = new(big.Rat)
            }
            for k := range n { // D[x_i, x_j] = sum_k C[i][j][k] D x_k
                r[k*n+l].Add(r[k*n+l], t[i][j][k])
            }
            for a := range n { // minus [D x_i, x_j] and minus [x_i, D x_j]
                r[i*n+a].Sub(r[i*n+a], t[a][j][l])
                r[j*n+a].Sub(r[j*n+a], t[i][a][l])
            }
            rows = append(rows, r)
        }
    }
}
return kernel(rows, n)
```

The program gives the following dimensions. It computes the center as the common kernel of the maps $\operatorname{ad} x_i$.

| Lie algebra $L$ | $\dim L$ | $\dim Z(L)$ | inner | $\dim \operatorname{Der} L$ |
|---|---|---|---|---|
| $[x, y] = y$ | $2$ | $0$ | $2$ | $2$ |
| Heisenberg | $3$ | $1$ | $2$ | $6$ |
| $\mathfrak{b}_2$ | $3$ | $1$ | $2$ | $4$ |
| $\mathfrak{sl}_2$ | $3$ | $0$ | $3$ | $3$ |
| $\mathfrak{gl}_2$ | $4$ | $1$ | $3$ | $4$ |
| $\mathfrak{sl}_3$ | $8$ | $0$ | $8$ | $8$ |

In the algebra with $[x, y] = y$, in $\mathfrak{sl}_2$ and in $\mathfrak{sl}_3$, every derivation is inner, and Exercise @exr:lalg-der-two proves this for the first one. The Heisenberg algebra has four extra dimensions, which Exercise @exr:lalg-heisenberg-der finds. In $\mathfrak{gl}_2$ the extra dimension is $x \mapsto (\operatorname{tr} x) I$. Chapter 4 explains the rows of $\mathfrak{sl}_2$ and $\mathfrak{sl}_3$: every derivation of a semisimple Lie algebra over $\mathbb{C}$ is inner.

::: check chk:lalg-derivations
1. Show that a derivation $D$ maps the center $Z(L)$ into itself.
2. Show that a derivation maps the derived algebra $[L, L]$ into itself.
3. In an abelian Lie algebra of dimension $n$, what is $\operatorname{Der} L$, and which derivations are inner?
:::
