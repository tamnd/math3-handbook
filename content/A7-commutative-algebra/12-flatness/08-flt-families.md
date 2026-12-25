---
title: Flat families
---

We return to families over the line, where flatness is easy to test.

::: proposition prop:flt-pid (Flatness over a principal ideal domain)
Let $A$ be a principal ideal domain and $M$ an $A$-module.

1. $M$ is flat exactly when it has no torsion elements except $0$. It is enough to check that multiplication by $\pi$ is injective on $M$ for every irreducible $\pi \in A$.
2. If $M$ is finitely generated, then $M$ is flat exactly when it is free.
:::

::: proof
1. The first sentence is A6, @thm:injf-flat-torsion-free. If $am = 0$ with $a \neq 0$, $m \ne 0$, write $a$ as a unit times a product $\pi_1\pi_2 \cdots$ of irreducible elements. Let $i$ be the least index with $\pi_i\pi_{i - 1} \cdots \pi_1 m = 0$. Then $\pi_i$ kills the nonzero element $\pi_{i - 1} \cdots \pi_1 m$.
2. A finitely generated module without torsion is free (A4, @cor:snf-torsion-free), and free modules are flat.
:::

::: lean prop:flt-pid
:::

The simplest module that is not flat over $k[t]$ is $k[t]/(t)$. It is a point over $t = 0$, with nothing over the rest of the line (@fig:flt-torsion). Torsion is a part of the family that sits over single points of the base and does not spread.

::: figure fig:flt-torsion {fig=a7-flt-torsion width=0.85}
Left: the module $k[t]/(t)$ as a single point over $t = 0$, with empty fibres elsewhere. Right: the family $k[x, t]/(xt)$. Its fibre is the point $x = 0$ for $t \neq 0$ and the whole line at $t = 0$, and the line is torsion: $t \cdot x = 0$.
:::

For a finitely generated module over $\mathbb{Z}$ or $\mathbb{Q}[t]$ the Smith normal form decides (A4, @thm:snf-smith). If $M$ has a presentation matrix with $l$ rows and Smith form $\operatorname{diag}(d_1, \dots, d_r)$, all $d_i \ne 0$, then $M \cong A/(d_1) \oplus \dots \oplus A/(d_r) \oplus A^{l - r}$. It is free exactly when all $d_i$ are units.

::: algorithm alg:flt-pid (Is a finitely presented module over $\mathbb{Z}$ or $\mathbb{Q}[t]$ flat?)
Input: an $l \times m$ matrix over $A = \mathbb{Z}$ or $A = \mathbb{Q}[t]$, whose columns are the relations of $M$. Output: whether $M$ is flat, its free rank, and an invariant factor that is neither $0$ nor a unit, when there is one.

```go file=examples/A7/flatness/flatness.go region=pid
// Flat decides whether the module with the presentation matrix a is flat.
// The rows of a are the generators and its columns the relations.
func Flat[T any](R smith.Domain[T], a [][]T) Verdict[T] {
    s := smith.Smith(R, a)
    v := Verdict[T]{Flat: true, Rank: len(a) - s.Rank}
    for _, d := range s.Diagonal() {
        if !R.IsZero(d) && !R.Equal(d, R.One()) {
            v.Flat, v.Torsion = false, d // A/(d) is a summand
            break
        }
    }
    return v
}
```
:::

The tests in `examples/A7/flatness` include three small modules. The matrix with rows $(2, 0)$ and $(0, 0)$ presents $\mathbb{Z}/2 \oplus \mathbb{Z}$, which is not flat. The column $(1, 2)$ presents a free module of rank $1$. The $1 \times 1$ matrix $(t)$ over $\mathbb{Q}[t]$ presents $\mathbb{Q}[t]/(t)$, which is not flat. On random matrices over $\mathbb{Z}$ the answer agrees with the Fitting ideals of @prop:flt-projective.

## Families of curves

::: example ex:flt-families (Four families over a line)
1. Let $f \in k[x, y]$ be a nonconstant polynomial, and send $t$ to $f$. Then $k[t] \to k[x, y]$ is flat. Indeed $k[x, y]$ is a domain and $k[t] \to k[x, y]$ is injective, since $f$ is transcendental over $k$. So there is no torsion. The fibres are the curves $f = c$. For $f = xy$ this is the family of @sec:flt-opening.
2. The map $k[x] \to k[x, y]/(xy)$ is not flat, because $x \cdot y = 0$ and $y \neq 0$. The fibre over $x = a$ is $k[y]/(ay)$, one point for $a \neq 0$ and a line for $a = 0$. The two axes are a member of the flat family $xy = t$, but over the $x$-axis they are not a flat family.
3. In the family $k[t] \to k[x, t]/(x^2 - t)$ the ring is free with basis $1, x$. The fibre over $t = c$ is $k[x]/(x^2 - c)$. In characteristic different from $2$ and with $k$ algebraically closed it consists of two points for $c \ne 0$. For $c = 0$ it is one point with fibre ring $k[x]/(x^2)$, still of dimension $2$ over $k$. In characteristic $2$ every fibre is of this kind, since $x^2 - c = (x - \sqrt{c})^2$. A flat family keeps this count when points come together.
4. The blow-up chart @eq:flt-blow-up has a base of dimension $2$. Here torsion is no test: $k[x, u]$ is a domain that contains $k[x, xu]$, so it is torsion-free over $k[x, y]$. It is still not flat, by the dimension formula (@ex:flt-dimension).
:::

The dimension of a fibre can be computed by machine when the map is given by monomials.

::: algorithm alg:flt-fibres (The fibre of a monomial map over a rational point)
Input: monomials $x^{e_1}, \dots, x^{e_l}$ in $x_1, \dots, x_m$, the images of $y_1, \dots, y_l$, and a point $c \in \mathbb{Q}^l$. Output: the equations $x^{e_j} = c_j$ of the fibre, and its dimension over an algebraic closure of $\mathbb{Q}$, or $-1$ when it is empty.

```go file=examples/A7/flatness/flatness.go region=fibres
// FibreOf returns the fibre over the point c of the map given by the monomials
// with the exponents e[j] in m variables. It panics when a relation between the
// monomials needs a power c[j]^n with c[j] not 1 and |n| > 1000.
func FibreOf(m int, e [][]int64, c []*big.Rat) Fibre {
    f := Fibre{Equations: equations(e, c), Dim: -1}
    for z := range 1 << m { // the variables in the set z are 0, the others not
        if !zerosFit(e, c, z) {
            continue // some monomial is 0 and c[j] is not, or the other way
        }
        if rank, ok := solvable(e, c); ok {
            f.Dim = max(f.Dim, m-bits.OnesCount(uint(z))-rank)
        }
    }
    return f
}

// solvable looks at the equations with c[j] not 0, in nonzero variables. It
// returns the rank of their exponents, and whether each relation between the
// monomials also holds between the numbers c[j].
func solvable(e [][]int64, c []*big.Rat) (int, bool) {
    var rows [][]int64
    var values []*big.Rat
    for j := range e {
        if c[j].Sign() != 0 {
            rows, values = append(rows, e[j]), append(values, c[j])
        }
    }
    s := smith.Smith(smith.Int{}, smith.Ints(rows))
    for _, relation := range s.P[s.Rank:] { // these rows of P kill the exponents
        product := big.NewRat(1, 1)
        for j, n := range relation {
            product.Mul(product, power(values[j], n)) // panics if n is too large
        }
        if product.Cmp(big.NewRat(1, 1)) != 0 {
            return s.Rank, false
        }
    }
    return s.Rank, true
}
```
:::

For each set of variables that vanish, the remaining equations are solved in nonzero values of the other variables. They have a solution exactly when every multiplicative relation among the monomials also holds among the $c_j$. The dimension of the solution set is then the number of nonzero variables minus the rank of the exponents.

To see this, let $E$ be the exponent matrix, with a row for each $c_j \neq 0$ and a column for each nonzero variable. Let $PEQ = D$ be its Smith form, of rank $r$. Since $Q$ is invertible over $\mathbb{Z}$, it gives new nonzero coordinates $z_i$. Since $P$ is invertible, its rows combine the equations into an equivalent system: $z_i^{d_i} = c'_i$ for $i \le r$ and $1 = c'_i$ for $i > r$, with $c'_i = \prod_j c_j^{P_{ij}}$. The program tests the equations $1 = c'_i$. The first $r$ equations have finitely many solutions and at least one, and the other $z_i$ can be any nonzero numbers.

The $P_{ij}$ can be large even when the exponents are not. The program stops with a message when it needs a power $c_j^{P_{ij}}$ with $c_j \neq 1$ and $\lvert P_{ij} \rvert > 1000$.

For $y_1 = x$, $y_2 = xu$ the program finds a line over $(0, 0)$, a point over $(1, 2)$ and an empty fibre over $(0, 1)$. Source and base both have dimension $2$, so by @eq:flt-height a flat map would have no fibre of dimension $1$.

## Hilbert polynomials

Projective families have finer invariants than the dimension. Let $A$ be a Noetherian domain and $S = A[x_0, \dots, x_m]/J$ with a homogeneous ideal $J$, every $x_i$ of degree $1$. For a prime $\mathfrak{p}$ of $A$ the ring $S(\mathfrak{p}) = S \otimes_A k(\mathfrak{p})$ is a graded algebra over the field $k(\mathfrak{p})$, which describes the fibre over $\mathfrak{p}$. By @thm:hsam-hilbert it has a Hilbert polynomial $P_{\mathfrak{p}}$.

::: proposition prop:flt-hilbert (Flat graded rings have constant Hilbert functions)
Let $A$, $J$ and $S$ be as above.

1. If $S$ is flat over $A$, then for each $n$ the number $\dim_{k(\mathfrak{p})} S(\mathfrak{p})_n$ is the same for all primes $\mathfrak{p}$ of $A$.
2. If $A$ is a principal ideal domain and these numbers are the same for all $\mathfrak{p}$ and each $n$, then $S$ is flat over $A$.
:::

::: proof
The degree $n$ part $S_n$ is a finitely generated $A$-module, spanned by the monomials of degree $n$, and $S = \bigoplus_n S_n$.

1. $S_n$ is a summand of $S$, so it is flat. By @thm:flt-local-free, $(S_n)_{\mathfrak{p}}$ is free of some rank $r_{\mathfrak{p}}$, and $S(\mathfrak{p})_n = S_n \otimes_A k(\mathfrak{p})$ has dimension $r_{\mathfrak{p}}$. Localize further at the prime $(0) \subseteq \mathfrak{p}$. This shows that $r_{\mathfrak{p}} = r_{(0)}$.
2. $S_n$ is a direct sum of a free module $A^r$ and finitely many modules $A/(d_i)$ with $d_i$ neither $0$ nor a unit. If there is a $d_1$, the fibre over a prime $\mathfrak{p}$ that contains $d_1$ has larger dimension than the fibre over $(0)$, which has dimension $r$. So there is none, and $S_n$ is free.
:::

::: lean prop:flt-hilbert
:::

The geometric statement asks less. The projective family $X$ of $S$ is flat over $A$ when, for each $i$, the elements of degree $0$ in the localization $S_{x_i}$ form a flat $A$-module. The following theorem is [@hartshorne1977, Theorem III.9.9]. We state it without proof, for use in G13.

::: theorem thm:flt-hilbert-polynomial (Hilbert polynomials in flat families)
Let $A$ be a Noetherian domain and $S = A[x_0, \dots, x_m]/J$ with $J$ homogeneous. The projective family of $S$ is flat over $A$ if and only if the Hilbert polynomials $P_{\mathfrak{p}}$ of the fibres are the same for all primes $\mathfrak{p}$ of $A$.
:::

::: lean thm:flt-hilbert-polynomial
:::

We check it on two families over $A = k[t]$. The first is $S = k[t][x, y, z]/(xy - tz^2)$, the projective form of $xy = t$. Every fibre ring is a polynomial ring in three variables modulo a nonzero form of degree $2$, whatever the value of $t$. By @eq:hsam-hypersurface-series its Hilbert series is $(1 + T)/(1 - T)^2$, so $P_{\mathfrak{p}}(n) = 2n + 1$ for every $\mathfrak{p}$. By @prop:flt-hilbert, $S$ is flat, so the family is flat too. For $t \ne 0$ the fibre is a smooth conic, for $t = 0$ a pair of lines, and both have the same polynomial.

The second is $S = k[t][x, y]/(tx)$. The fibre over $(t)$ is the projective line, with $P(n) = n + 1$, and all other fibres are $k(\mathfrak{p})[x, y]/(x)$, a point with $P(n) = 1$. The polynomials differ. The family is not flat: in degree $0$ of $S_y$ the element $x/y$ is not $0$, and $t \cdot x/y = 0$.

::: check chk:flt-families
1. Is $k[t] \to k[x, y, t]/(x^2 - ty)$ flat? Which fibre is not reduced?
2. For which integers $n$ is $\mathbb{Z}[x]/(nx - 1)$ flat over $\mathbb{Z}$? For which is it faithfully flat?
3. A $\mathbb{Z}$-module has a presentation matrix with $3$ rows and Smith form $\operatorname{diag}(1, 1)$. Is it flat, and what is its rank?
:::
