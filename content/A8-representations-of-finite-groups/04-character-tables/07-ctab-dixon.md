---
title: Computing the table
---

## Burnside's method

The class constants give the table back, by linear algebra. For each class $C_i$, let $M_i$ be the $r \times r$ matrix with the entries $(M_i)_{jk} = a_{ijk}$. For $\chi \in \operatorname{Irr}(G)$, let $w^\chi$ be the vector with the entries $w^\chi_k = \omega_\chi(z_k) = |C_k|\chi(g_k)/\chi(1)$, so $w^\chi_1 = 1$.

1. The matrices $M_i$ commute with each other. The transpose of $M_i$ is the matrix of the map $u \mapsto z_iu$ on the center of $\mathbb{C}[G]$ in the basis $z_1, \dots, z_r$. These maps commute, since the $z_i$ do.
2. Each $w^\chi$ is an eigenvector of every $M_i$, with the eigenvalue $w^\chi_i$. Apply $\omega_\chi$ to $z_iz_j = \sum_k a_{ijk}z_k$. This gives $w^\chi_iw^\chi_j = \sum_k a_{ijk}w^\chi_k = (M_iw^\chi)_j$.
3. The vectors $w^\chi$ are linearly independent. The matrix with the rows $w^\chi$ is $D_1^{-1}XD$, where $X$ is the table, $D$ holds the class sizes and $D_1$ the degrees, and $X$ is invertible (Section 4.2).

So the $M_i$ have a common basis of eigenvectors. A common eigenspace is the set of the $v$ with $M_iv = \lambda_iv$ for all $i$, for a fixed list $\lambda$. Write $v$ in the basis $w^\chi$. Then only the $w^\chi$ with the eigenvalues $w^\chi_i = \lambda_i$ for all $i$ can occur, that is, $w^\chi = \lambda$. So each common eigenspace is a line. Burnside computed tables in this way: split $\mathbb{C}^r$ into eigenspaces of $M_2$, split each of them by $M_3$, and go on. At the end there are $r$ lines, one for each $\chi$.

From the line of $\chi$, scale $w$ so that $w_1 = 1$. Then $\chi(g_k) = \chi(1)w_k/|C_k|$, and the degree comes from the norm. Let $k^*$ be the class of $g_k^{-1}$. Then $w_{k^*} = |C_k|\overline{\chi(g_k)}/\chi(1)$, and $\langle \chi, \chi \rangle = 1$ becomes
$$ \chi(1)^2 = |G| \Big/ \sum_{k=1}^{r}\frac{w_kw_{k^*}}{|C_k|} . $$
@fig:ctab-dixon runs this for $S_4$. There, the matrix of the transpositions has five different eigenvalues, so it splits $\mathbb{C}^5$ into lines by itself.

::: figure fig:ctab-dixon {fig=a8-ctab-dixon width=0.95}
Left: the matrix $M$ of the class of transpositions of $S_4$, in the basis of the classes of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4)$. Right: its eigenvalues $6, -6, 0, 2, -2$, the eigenvectors with $w_1 = 1$, and the rows $\chi(1)w_k/|C_k|$ of the table.
:::

For $S_3$, with the classes $1$, $t$ and $c$ as in Section 4.6, the class constants give
$$ M_t = \begin{pmatrix} 0 & 1 & 0 \\ 3 & 0 & 3 \\ 0 & 2 & 0 \end{pmatrix} . $$
An eigenvector $(1, w_t, w_c)$ with the eigenvalue $\lambda$ has $w_t = \lambda$, $3 + 3w_c = \lambda^2$ and $2\lambda = \lambda w_c$. For $\lambda \ne 0$ this gives $w_c = 2$ and $\lambda = \pm 3$. For $\lambda = 0$ it gives $w = (1, 0, -1)$. The vectors $(1, 3, 2)$ and $(1, -3, 2)$ give $s = \sum_k w_kw_{k^*}/|C_k| = 6$, so $\chi(1) = 1$, and the rows $1, 1, 1$ and $1, -1, 1$. The vector $(1, 0, -1)$ gives $s = 1 + 0 + \frac{1}{2} = \frac{3}{2}$, so $\chi(1)^2 = 4$, and the row $2, 0, -1$.

## Dixon's method

The eigenvalues are algebraic numbers, and exact work with them is slow. Dixon in 1967 did the same steps modulo a prime $p$, and so gave the **Burnside-Dixon algorithm**. Let $e$ be the exponent of $G$. Each $\chi(g)$ is a sum of $e$-th roots of unity, so it lies in $\mathbb{Z}[\zeta_e]$ with $\zeta_e = e^{2\pi i/e}$. Choose a prime $p \equiv 1 \pmod{e}$ with $p^2 > 4|G|$. Every prime factor of $|G|$ divides $e$, so $p$ does not divide $|G|$.

The group $\mathbb{F}_p^\times$ is cyclic of order $p - 1$, so it has an element $z$ of order $e$. Then $z$ is a root of the cyclotomic polynomial $\Phi_e$ in $\mathbb{F}_p$. The polynomial $\Phi_e$ is irreducible (A5, Chapter 7), so $\mathbb{Z}[\zeta_e] \cong \mathbb{Z}[x]/(\Phi_e)$, and there is a ring homomorphism $\theta: \mathbb{Z}[\zeta_e] \to \mathbb{F}_p$ with $\theta(\zeta_e) = z$. It extends to the fractions $a/b$ with $p \nmid b$. Apply $\theta$ to all of the above.

- Each $\chi(1)$ is less than $p/2$, since $\chi(1)^2 \le |G| < p^2/4$. Each $|C_k|$ divides $|G|$. So $p$ divides neither, and the $\theta(w^\chi)$ are defined. They are common eigenvectors of the matrices $M_i$ modulo $p$.
- They are independent over $\mathbb{F}_p$. The row relation $XDX^* = |G|I$ gives $\det X \cdot \overline{\det X} \cdot \prod_k|C_k| = |G|^r$, and the right side is not $0$ modulo $p$. So $\theta(\det X) \ne 0$.
- As over $\mathbb{C}$, each common eigenspace modulo $p$ is a line.

From the line we get $d = \chi(1)$ as the root of $d^2 = |G|/s$ in $\mathbb{F}_p$ with $d < p/2$, and then $x_k = \theta(\chi(g_k)) = dw_k/|C_k|$. The last step lifts $x_k$ back to $\mathbb{Z}[\zeta_e]$. Let $g = g_k$, and let $m_t$ be the number of eigenvalues $\zeta_e^t$ of $\rho(g)$, so that $\chi(g) = \sum_t m_t\zeta_e^t$. Summing a geometric series gives
$$ m_t = \frac{1}{e}\sum_{l=0}^{e-1}\chi(g^l)\zeta_e^{-tl} . $$
Apply $\theta$. Since $0 \le m_t \le \chi(1) < p$, the residue of $m_t$ fixes $m_t$. The values $\chi(g^l)$ need the power map: the class of $g_k^l$ for each $k$ and $l$.

::: algorithm alg:ctab-dixon (The Burnside and Dixon algorithm)
Input: a finite group $G$ by its multiplication table. Output: the character table of $G$, with values in $\mathbb{Z}[\zeta_e]$.

1. Compute the classes with the class of $1$ first, the class constants $a_{ijk}$, the exponent $e$, the power maps, and the least prime $p \equiv 1 \pmod e$ with $p^2 > 4|G|$.
2. Start with the list of one space, $\mathbb{F}_p^r$. For $i = 2, \dots, r$, replace each space of dimension above $1$ by its eigenspaces for $M_i$ modulo $p$. Fail unless $r$ lines remain.
3. For each line, choose $w$ with $w_1 = 1$. Compute $s = \sum_k w_kw_{k^*}/|C_k|$ and the root $d < p/2$ of $d^2 = |G|/s$ modulo $p$.
4. Set $x_k = dw_k/|C_k|$. For each class $k$ and each $t < e$, compute $m_t = \frac{1}{e}\sum_l x_{k,l}z^{-tl}$ modulo $p$, where $x_{k,l}$ is the value $x$ at the class of $g_k^l$. Return $\chi(g_k) = \sum_t m_t\zeta_e^t$.
:::

The package `examples/A8/chartab` follows these steps. It counts the pairs for $a_{ijk}$ over the multiplication table. Step 2 is the following loop, where `eigenspace` returns a basis of the eigenspace of $M_i$ for $\lambda$ inside the span of `B`.

```go file=examples/A8/chartab/chartab.go region=dixon
start := make([][]int64, r)
for k := range start {
    start[k] = make([]int64, r)
    start[k][k] = 1
}
spaces := [][][]int64{start}
for i := 1; i < r; i++ {
    var next [][][]int64
    for _, B := range spaces {
        if len(B) == 1 {
            next = append(next, B)
            continue
        }
        for lambda := int64(0); lambda < p; lambda++ {
            if E := eigenspace(a[i], B, lambda, p); len(E) > 0 {
                next = append(next, E)
            }
        }
    }
    spaces = next
}
```

Steps 3 and 4 for one vector `w` read as follows. Here `z` has the order $e$ modulo $p$, `pow[k][l]` is the class of $g_k^l$, and the value is stored as a polynomial in $\zeta_e$, as in Chapter 3.

```go file=examples/A8/chartab/chartab.go region=values
s := int64(0)
for k := range w {
    s = mod(s+w[k]*w[inv[k]]%p*inverse(int64(cl.Size[k]), p), p)
}
d2 := order % p * inverse(s, p) % p
d := int64(1)
for d < p && d*d%p != d2 {
    d++
}
x := make([]int64, r) // chi(Rep[k]) modulo p
for k := range x {
    x[k] = d * w[k] % p * inverse(int64(cl.Size[k]), p) % p
}
for k := range x {
    v := characters.Int(e, 0)
    for t := 0; t < e; t++ {
        m := int64(0)
        for l := 0; l < e; l++ {
            m = mod(m+x[pow[k][l]]*power(z, int64((e-t)*l%e), p), p)
        }
        m = m * inverse(int64(e), p) % p
        v.C[t].SetInt64(m)
    }
    T[n] = append(T[n], v)
}
```

A table should be checked before it is used. The second algorithm tests a table against the facts of Chapters 3 and 4.

::: algorithm alg:ctab-check (Checking a table)
Input: the classes of $G$ and a table $T$ with values in $\mathbb{Q}(\zeta_m)$. Output: success, or the first failed test.

1. Test that the rows are orthonormal, with @alg:chor-inner.
2. Test that $\sum_\chi \chi(g_c)\overline{\chi(g_d)} = \delta_{cd}|G|/|C_c|$ for all classes $c$ and $d$.
3. Test that each degree is a positive integer that divides $|G|$, and that the squares of the degrees add up to $|G|$.
:::

```go file=examples/A8/chartab/chartab.go region=check
for i := range T {
    for j := range T {
        want := characters.Int(m, 0)
        if i == j {
            want = characters.Int(m, 1)
        }
        if !characters.Equal(characters.Inner(cl, T[i], T[j]), want) {
            return fmt.Errorf("the rows %d and %d are not orthonormal", i, j)
        }
    }
}
for c := range r {
    for d := range r {
        s, want := characters.Int(m, 0), characters.Int(m, 0)
        for _, chi := range T {
            s = s.Add(chi[c].Mul(chi[d].Conj()))
        }
        if c == d {
            want = characters.Int(m, int64(n/cl.Size[c]))
        }
        if !characters.Equal(s, want) {
            return fmt.Errorf("the columns %d and %d fail column orthogonality", c, d)
        }
    }
}
sum := int64(0)
for _, chi := range T {
    q, ok := chi[cl.Of[0]].Rational()
    if !ok || !q.IsInt() || q.Sign() <= 0 || int64(n)%q.Num().Int64() != 0 {
        return fmt.Errorf("the degree %v does not divide %d", chi[cl.Of[0]].C, n)
    }
    sum += q.Num().Int64() * q.Num().Int64()
}
if sum != int64(n) {
    return fmt.Errorf("the squares of the degrees add up to %d, not %d", sum, n)
}
```

The divisibility in step 3 is a theorem of Chapter 7, and here it is one more test. The tests run the algorithm on the groups of this book and check each result. The primes are $7$ for $S_3$, $13$ for $S_4$ and $\mathrm{SL}_2(\mathbb{F}_3)$, $31$ for $A_5$, $61$ for $S_5$ and $73$ for $\mathrm{GL}_2(\mathbb{F}_3)$. The table of $S_4$ is the one of Section 4.1. For $A_5$ the program finds $\varphi$ as $1 + \zeta_{30}^6 + \zeta_{30}^{24}$, and it checks $\varphi^2 = \varphi + 1$. The degrees are $1, 1, 4, 4, 5, 5, 6$ for $S_5$, $1, 1, 1, 2, 2, 2, 3$ for $\mathrm{SL}_2(\mathbb{F}_3)$, and $1, 1, 2, 2, 2, 3, 3, 4$ for $\mathrm{GL}_2(\mathbb{F}_3)$. The tests also confirm that $D_4$ and $Q_8$ give the same table.

::: check chk:ctab-dixon
1. Why is the eigenvalue of $M_i$ on $w^\chi$ equal to the entry $w^\chi_i$?
2. For $A_5$, find $e$ and check that $p = 31$ satisfies both conditions.
3. In @fig:ctab-dixon, compute $\chi(1)$ from the eigenvector $(1, 2, -1, 0, -2)$.
:::
