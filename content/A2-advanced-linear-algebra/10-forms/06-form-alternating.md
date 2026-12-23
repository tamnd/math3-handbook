---
title: Alternating forms
---

## Alternating and skew-symmetric forms

The signed area $u_1v_2 - u_2v_1$ of the plane gives 0 when $u = v$. Forms with this property have no orthogonal bases, but they have a normal form of their own, and it is simpler than Sylvester's law.

::: definition def:form-alternating (Alternating form)
A bilinear form $B$ on $V$ is an **alternating form** when $B(v, v) = 0$ for every $v$ in $V$.
:::

::: lean def:form-alternating
:::

An alternating form is skew-symmetric. To see this, expand $0 = B(u + v, u + v) = B(u, u) + B(u, v) + B(v, u) + B(v, v) = B(u, v) + B(v, u)$. Conversely, a skew-symmetric form has $B(v, v) = -B(v, v)$, so $2B(v, v) = 0$, and it is alternating when $1 + 1 \neq 0$. In characteristic 2 skew-symmetric means symmetric, and the alternating forms are the symmetric forms with zero diagonal. In matrices, $B$ is alternating exactly when $A^{\mathsf T} = -A$ and every diagonal entry is 0.

Here are three examples.

- The signed area on $F^2$, with the matrix $J_1 = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. It is the determinant of the matrix with the columns $u$ and $v$.
- The standard form on $F^{2m}$, $\omega(x, y) = \sum_{k=1}^{m} (x_ky_{m+k} - x_{m+k}y_k)$, with the matrix $J_m = \begin{pmatrix} 0 & I_m \\ -I_m & 0 \end{pmatrix}$. In mechanics $x_k$ is a position and $x_{m+k}$ is the matching momentum, and $\omega$ adds the signed areas of the $m$ planes of these pairs.
- For a fixed $a$ in $\mathbb{R}^3$, the form $B(u, v) = a \cdot (u \times v)$, the volume of the box on $a$, $u$ and $v$. Since $B(u, v) = v \cdot (a \times u)$, the vector $u$ is in the radical exactly when $a \times u = 0$. So for $a \neq 0$ the radical is the line through $a$.

## Symplectic bases

::: definition def:form-symplectic-basis (Symplectic basis)
Let $B$ be an alternating form on $V$. A **symplectic basis** for $B$ is a basis $e_1, \dots, e_m, f_1, \dots, f_m, z_1, \dots, z_r$ of $V$ with $B(e_k, f_k) = 1$ for each $k$, and $B(x, y) = 0$ for every other pair of basis vectors $x$ and $y$ with $x$ listed before $y$.
:::

::: lean def:form-symplectic-basis
:::

Since $B$ is skew-symmetric, $B(f_k, e_k) = -1$. In a symplectic basis the matrix of $B$ is $J_m$ with $r$ zero rows and columns added, and the vectors $z_j$ span the radical.

::: theorem thm:form-symplectic-basis (Symplectic bases) {lean="none: Mathlib has the symplectic group, but not the symplectic basis of an alternating form"}
Every alternating form $B$ on a finite-dimensional space $V$ over any field has a symplectic basis. So the rank of $B$ is an even number $2m$, and two alternating forms on $V$ have congruent matrices exactly when they have the same rank.
:::

::: proof
We use induction on $\dim V$. If $B = 0$, every basis is symplectic with $m = 0$. Otherwise take $u$ and $w$ with $B(u, w) \neq 0$, and put $e_1 = u$ and $f_1 = w/B(u, w)$. Then $B(e_1, f_1) = 1$, and $e_1$ and $f_1$ are independent, because $B(e_1, ce_1) = 0$ for every $c$. Let $W$ be the set of vectors $v$ with $B(e_1, v) = 0$ and $B(f_1, v) = 0$. For each $v$ in $V$, the vector
$$ v' = v - B(v, f_1)e_1 + B(v, e_1)f_1 $$ {#eq:form-symplectic-step}
lies in $W$. Indeed $B(e_1, v') = B(e_1, v) + B(v, e_1) = 0$ and $B(f_1, v') = B(f_1, v) + B(v, f_1) = 0$, by skew-symmetry. So $V = \operatorname{span}(e_1, f_1) + W$. The sum is direct, because $B(e_1, ae_1 + bf_1) = b$ and $B(f_1, ae_1 + bf_1) = -a$. By induction $W$ has a symplectic basis for $B$ restricted to $W$, and adding $e_1$ and $f_1$ gives one for $V$. The rank is the rank of the matrix $J_m$ with zero rows and columns, which is $2m$. Two forms of the same rank both have this matrix in suitable bases, so their matrices are congruent.
:::

So an alternating form has only one invariant, its rank, and the field plays no part. In particular, a nondegenerate alternating form exists only on a space of even dimension. Over a field with $1 + 1 \neq 0$ this gives a short fact about matrices: a skew-symmetric matrix of odd order is singular (@exr:form-odd-skew).

The proof is again an algorithm. Each step finds a pair with $B(u, w) \neq 0$ among the vectors that are left, and moves the other vectors into $W$ by @eq:form-symplectic-step.

::: algorithm alg:form-symplectic-basis (Symplectic basis)
1. input: the matrix $A$ of an alternating form on $F^n$
2. $R \leftarrow (e_1, \dots, e_n)$, the standard basis
3. while some $u$, $w$ in $R$ have $B(u, w) \neq 0$:
4. | $e \leftarrow u$, $f \leftarrow w/B(u, w)$, and remove $u$ and $w$ from $R$
5. | for each $v$ in $R$: $v \leftarrow v - B(v, f)e + B(v, e)f$
6. | add $e$ to the list of $e$'s and $f$ to the list of $f$'s
7. return the $e$'s, the $f$'s, and $R$, which spans the radical
:::

As written, the search in line 3 can evaluate $B$ on $O(n^2)$ pairs, at $O(n^2)$ operations each. If we keep the matrix of $B$ on the vectors of $R$ and update it after each pass, as elimination does, the total cost is $O(n^3)$ operations in $F$. The Go function `SymplecticBasis` follows the algorithm over any field of the package `field`.

```go file=examples/A2/forms/forms.go region=symplectic
for {
    i, j := -1, -1 // find a pair with B(v_i, v_j) != 0
    for x := 0; x < len(rest) && i < 0; x++ {
        for y := x + 1; y < len(rest); y++ {
            if !f.IsZero(form(f, a, rest[x], rest[y])) {
                i, j = x, y
                break
            }
        }
    }
    if i < 0 {
        break // B is zero on the span of the rest: the radical
    }
    e := rest[i]
    c := f.Inv(form(f, a, e, rest[j]))
    g := make([]E, n) // g = v_j / B(e, v_j), so B(e, g) = 1
    for k := range g {
        g[k] = f.Mul(c, rest[j][k])
    }
    es, fs = append(es, e), append(fs, g)
    var next [][]E
    for k, v := range rest {
        if k == i || k == j {
            continue
        }
        s, t := f.Neg(form(f, a, v, g)), form(f, a, v, e)
        w := make([]E, n) // w = v - B(v, g) e + B(v, e) g
        for l := range w {
            w[l] = f.Add(v[l], f.Add(f.Mul(s, e[l]), f.Mul(t, g[l])))
        }
        next = append(next, w)
    }
    rest = next
}
```

::: example ex:form-symplectic (A symplectic basis of $\mathbb{Q}^4$)
Let $B$ have the matrix
$$ A = \begin{pmatrix} 0 & 1 & 1 & 2 \\ -1 & 0 & 2 & 1 \\ -1 & -2 & 0 & 1 \\ -2 & -1 & -1 & 0 \end{pmatrix} . $$
Since $B(v_1, v_2) = 1$, the first pair is $e_1 = v_1$ and $f_1 = v_2$. Step 5 replaces $v_3$ by $v_3 + 2e_1 - f_1 = (2, -1, 1, 0)$ and $v_4$ by $v_4 + e_1 - 2f_1 = (1, -2, 0, 1)$. These two vectors give $B = 4$, so $e_2 = (2, -1, 1, 0)$ and $f_2 = \frac14(1, -2, 0, 1)$. The form has rank 4 and is nondegenerate.
:::

The number 4 in the example is not an accident. For a $4 \times 4$ alternating matrix the number $\operatorname{Pf}(A) = a_{12}a_{34} - a_{13}a_{24} + a_{14}a_{23}$ is the [Pfaffian]{.idx}, here $1 - 1 + 4 = 4$, and $\det A = \operatorname{Pf}(A)^2 = 16$. Every alternating matrix of even order $2m$ has a Pfaffian, a polynomial of degree $m$ in its entries with $\det A = \operatorname{Pf}(A)^2$ and $\operatorname{Pf}(P^{\mathsf T}AP) = \det P \cdot \operatorname{Pf}(A)$. So the determinant of an alternating matrix is always a square. We do not prove these facts here.

@fig:form-symplectic shows the case $n = 2$.

::: figure fig:form-symplectic {fig=a2-form-symplectic width=0.95}
The signed area on $\mathbb{R}^2$. Left: $B(u, v)$ is the area of the parallelogram on $u$ and $v$ (coloured), positive because the turn from $u$ to $v$ is counterclockwise. The pair $v$, $u$ gives the same area with the sign $-$. Right: three symplectic bases $e$, $f$ (coloured, grey and black). Their parallelograms have different shapes but the same area 1, and every matrix $P$ that takes one of them to another has $\det P = 1$.
:::

In dimension 2 a change of basis $P$ keeps the signed area exactly when $\det P = 1$. In dimension $2m$ the matrices with $P^{\mathsf T}J_mP = J_m$ form the [symplectic group]{.idx}. For $m \ge 2$ they are fewer than the matrices of determinant 1: they keep the sum $\omega$ of the $m$ areas, and the flow of a mechanical system without friction keeps it too.

::: check chk:form-alternating
Find a symplectic basis and the rank of the form $B(x, y) = x_1y_3 - x_3y_1 + 2x_2y_3 - 2x_3y_2$ on $\mathbb{Q}^3$.
:::
