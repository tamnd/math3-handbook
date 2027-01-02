---
title: Computing Tate groups
---

The package `examples/T6/tate` computes Tate groups in the degrees $-3$ to $3$ with integer matrices, Herbrand quotients, the transfer and normal elements.

## The complex

A group is given by its multiplication table, with the identity as element $0$. A module is $\mathbb{Z}^r$ modulo a sublattice $L$ that $G$ keeps, and each $g \in G$ acts by an integer matrix. For a lattice $L = 0$.

The program uses the normalized bar resolution $P$. Its module $P_k$ is free on the symbols $[g_1 | \cdots | g_k]$ with all $g_i \neq 1$, and it is a free resolution of $\mathbb{Z}$ by @exr:grco-normalized. We take the standard complete resolution $X(P)$ of @eq:tcoh-standard. By @prop:tcoh-agree and its proof, the complex $\operatorname{Hom}_G(X(P), M)$ has the following terms:

1. in degree $q \geq 0$, the normalized cochains $f(g_1, \dots, g_q)$, with the coboundary of @thm:grco-bar;
2. in degree $q = -k - 1 \leq -1$, the group $P_k \otimes_G M$, which is a sum of copies of $M$, one for each symbol;
3. between the degrees $-1$ and $0$, the norm $N_G\colon M \to M$, by @eq:tcoh-joint.

In $P_k \otimes_G M$ we have $g_1[g_2 | \cdots | g_k] \otimes m = [g_2 | \cdots | g_k] \otimes g_1^{-1}m$, since $pg = g^{-1}p$. So the boundary is
$$ \begin{aligned} [g_1 | \cdots | g_k] \otimes m \mapsto {} & [g_2 | \cdots | g_k] \otimes g_1^{-1}m + \sum_{j=1}^{k-1} (-1)^j [\cdots | g_jg_{j+1} | \cdots] \otimes m \\ & + (-1)^k [g_1 | \cdots | g_{k-1}] \otimes m , \end{aligned} $$ {#eq:tcoh-boundary}
where a symbol with an entry $1$ is $0$. The function `Differential` in the region `complex` of `tate.go` returns the matrix of the map from degree $q$ to degree $q + 1$. It numbers the tuples as numbers in base $\lvert G \rvert - 1$.

The term of degree $q$ has the rank $r(\lvert G \rvert - 1)^{k}$, with $k = q$ for $q \geq 0$ and $k = -q - 1$ for $q < 0$. The groups in the degrees $-3$ to $3$ use the terms of the degrees $-4$ to $3$ for a lattice. A module with relations also uses the term of degree $4$. For $G = Q_8$ this term has the rank $2401r$, and the term of degree $5$ would have $16807r$, so the program stops at the degree $\pm 3$.

## The groups

::: algorithm alg:tcoh-tate (Tate groups of a lattice)
Input: a finite group $G$, a lattice $M$ given by the matrices of the action, and a degree $q$ with $-3 \leq q \leq 3$. Output: the invariant factors $d_1 \mid d_2 \mid \cdots$ with $\widehat{H}^q(G, M) \cong \bigoplus_i \mathbb{Z}/d_i$.

1. Build the matrix $D$ of the map from degree $q - 1$ to degree $q$.
2. Compute the Smith normal form of $D$.
3. Return the diagonal entries that are greater than $1$.
:::

Why is the algorithm correct? Let $Z$ be the kernel of the map out of degree $q$, and $B$ the image of $D$. The group $Z$ is saturated: if $mx \in Z$ with $m \neq 0$, then $x \in Z$. The quotient $Z/B = \widehat{H}^q(G, M)$ is killed by $\lvert G \rvert$ (@cor:tcoh-killed). So $Z$ consists of the vectors $x$ with a multiple in $B$, and $Z/B$ is the torsion part of the cokernel of $D$. By @thm:fab-smith this torsion part is $\bigoplus \mathbb{Z}/d_i$ over the diagonal entries $d_i > 1$. For a module with relations $L \neq 0$ the program computes the quotient of the lattices $\{x : \partial x \in L'\}$ and $B + L$. Here $L'$ is the lattice of relations in the next degree, and the program uses integer echelon forms and a Smith normal form.

```go file=examples/T6/tate/tate.go region=tate
// TateGroup returns the invariant factors d_1 | d_2 | ... of \hat H^q(G, M) = Z/d_1 + Z/d_2 + ..., for -3 <= q <= 3.
// For a lattice, \hat H^q is finite and the kernel in degree q is a saturated sublattice, so \hat H^q is the torsion
// part of the cokernel of the map into degree q; its invariant factors are the Smith invariants greater than 1.
func TateGroup(g Group, m Module, q int) ([]int64, error) {
    if q < -3 || q > 3 {
        return nil, errors.New("tate: the degree must lie between -3 and 3")
    }
    if m.Rel == nil {
        var out []int64
        for _, d := range smith(toBig(Differential(g, m, q-1))) {
            if d.Cmp(big.NewInt(1)) > 0 {
                out = append(out, d.Int64())
            }
        }
        return out, nil
    }
    return homology(Differential(g, m, q-1), Differential(g, m, q), relations(g, m, q), relations(g, m, q+1))
}

```

The tests check that the composite of two differentials is $0$, that induced modules give $0$ in all seven degrees, and that the two routes agree on lattices. The next table lists the groups $\widehat{H}^q(G, \mathbb{Z})$ with the trivial action. An entry $2^2$ means $(\mathbb{Z}/2)^2$, and $0$ means the zero group.

| $G$ | $q = -3$ | $q = -2$ | $q = -1$ | $q = 0$ | $q = 1$ | $q = 2$ | $q = 3$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $C_n$, $2 \leq n \leq 5$ | $0$ | $\mathbb{Z}/n$ | $0$ | $\mathbb{Z}/n$ | $0$ | $\mathbb{Z}/n$ | $0$ |
| $(\mathbb{Z}/2)^2$ | $\mathbb{Z}/2$ | $2^2$ | $0$ | $\mathbb{Z}/4$ | $0$ | $2^2$ | $\mathbb{Z}/2$ |
| $S_3$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/6$ | $0$ | $\mathbb{Z}/2$ | $0$ |
| $Q_8$ | $0$ | $2^2$ | $0$ | $\mathbb{Z}/8$ | $0$ | $2^2$ | $0$ |

The column $q = -2$ is $G^{\mathrm{ab}}$ (@prop:grco-h1-homology). The row of $(\mathbb{Z}/2)^2$ has no period $2$. The row of $Q_8$ fits the pattern of @exr:tcoh-period-four.

## Herbrand quotients

The function `Herbrand` divides the order of $\widehat{H}^0$ by the order of $\widehat{H}^1$. The tests confirm the values of @ex:tcoh-herbrand-first, @ex:tcoh-units-gaussian and @ex:tcoh-units-sqrt2. They also find $h = 2$ for $\mathbb{Z}[G/C_2]$ with $G = C_4$, and $h = 1/2$ for $\mathbb{Z}[\sqrt 3]^\times$. For $0 \to \mathbb{Z} \to \mathbb{Z}[C_2] \to \mathbb{Z}^- \to 0$ they find the orders $2, 1, 1$ in degree $0$ and $1, 1, 2$ in degree $1$, as in @fig:tcoh-hexagon.

## The transfer

::: algorithm alg:tcoh-transfer (The transfer by coset representatives)
Input: a finite group $G$, the elements of a subgroup $H$, and $x \in G$. Output: $\operatorname{Ver}(x)$ in $H$, up to commutators of $H$.

1. List representatives $T$ of the right cosets $Ht$, with $1$ first.
2. For each $t \in T$, find the $s \in T$ with $tx\,s^{-1} \in H$, and put $h(x, t) = tx\,s^{-1}$.
3. Return the product of the $h(x, t)$ in the order of $T$.
:::

```go file=examples/T6/tate/tate.go region=transfer
// RightCosets returns representatives t with G the disjoint union of the cosets Ht. The first one is 1.
func RightCosets(g Group, h []int) []int {
    seen := make([]bool, g.Order())
    var reps []int
    for t := range g.Order() {
        if !seen[t] {
            reps = append(reps, t)
            for _, x := range h {
                seen[g.Mul[x][t]] = true
            }
        }
    }
    return reps
}

// Transfer returns V(x), the product of the elements h(x, t) of H, where t x = h(x, t) t' for the representatives t
// and t'. The product is taken in the order of the representatives; its class modulo [H, H] does not depend on it.
func Transfer(g Group, h []int, reps []int, x int) int {
    inH := make([]bool, g.Order())
    for _, y := range h {
        inH[y] = true
    }
    v := 0
    for _, t := range reps {
        tx := g.Mul[t][x]
        for _, s := range reps {
            if hx := g.Mul[tx][g.Inv[s]]; inH[hx] { // t x = hx s
                v = g.Mul[v][hx]
            }
        }
    }
    return v
}

```

The algorithm is @eq:tcoh-transfer. The tests confirm @ex:tcoh-transfer-s3 and @ex:tcoh-transfer-q8 on all elements. They also check that $\operatorname{Ver}$ is a homomorphism for $Q_8$, and that $\operatorname{Ver}(x) = x^{[G : H]}$ for three pairs of an abelian group $G$ and a subgroup $H$.

## Normal bases

The function `NormalElements` counts the normal elements of $\mathbb{F}_{2^n}$ over $\mathbb{F}_2$ by Gaussian elimination over $\mathbb{F}_2$. It finds $3$ of them in $\mathbb{F}_8$, as in @ex:tcoh-normal-basis-f8, and $8$ in $\mathbb{F}_{16}$. The function `CyclotomicNormalDet` gives the determinants of @ex:tcoh-normal-basis-zeta.

::: check chk:tcoh-computing
1. What is the rank of the term of degree $-3$ of the complex for $G = S_3$ and $M = \mathbb{Z}$?
2. Compute the matrix of the map from degree $-2$ to degree $-1$ by @eq:tcoh-boundary for $G = C_2$ and $M = \mathbb{Z}$, and find $\widehat{H}^{-1}$ and $\widehat{H}^{-2}$ by hand.
3. Check the value $h = 1/2$ for $\mathbb{Z}[\sqrt 3]^\times$ by hand, with the fundamental unit $2 + \sqrt 3$ of norm $1$.
:::
