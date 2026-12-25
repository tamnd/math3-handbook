---
title: Curves, and orders by machine
---

## Divisors on curves

Let $X$ be a normal curve over a field $k$ as in Chapter 6: integral, normal, separated, of finite type and of dimension $1$. Its prime divisors are the closed points. The local ring at a closed point is a discrete valuation ring, so $X$ is locally factorial and $\operatorname{Pic}(X) \cong \operatorname{Cl}(X)$. If $k$ is algebraically closed and $X$ is projective, this is the class group of G7 (@def:cdiv-class-group).

Over a general field $k$ a closed point $x$ has a residue field of finite degree over $k$. The *degree* of a divisor is
$$ \deg \sum_x n_x x = \sum_x n_x\,[\kappa(x) : k] . $$ {#eq:lbd-degree}
If $X$ is proper over $k$, then principal divisors have the degree $0$. For algebraically closed $k$ this is @cor:cdiv-degree-zero. For $\mathbb{P}^1_k$ it is @thm:lbd-class-pn with $n = 1$, because the point $V_+(F)$ has the degree $\deg F$. The general case is [@stacksproject2026, Tag 02RU], and we do not prove it. So for a proper normal curve the degree is a homomorphism $\operatorname{Pic}(X) \to \mathbb{Z}$.

::: example ex:lbd-elliptic (A cubic over the rational numbers)
Let $E$ be the curve $y^2 = x^3 - x$ of @ex:lbd-ample-elliptic over $k = \mathbb{Q}$, with the point $Q$ at infinity and $P = (0, 0)$. At $P$ the function $y$ generates the maximal ideal, since $x(x^2 - 1) = y^2$ and $x^2 - 1$ is a unit. So $v_P(x) = 2$ and
$$ \operatorname{div} x = 2P - 2Q . $$
Suppose that $P - Q = \operatorname{div} g$. Then $g$ would have a pole of order $1$ at $Q$ and no other pole. In @ex:lbd-ample-elliptic we saw that such a $g$ does not exist. So the class of $P - Q$ has the order $2$ in $\operatorname{Cl}(E)$, and its degree is $0$. In particular $\deg : \operatorname{Cl}(E) \to \mathbb{Z}$ is not injective, in contrast to $\mathbb{P}^1$.

The function $x - 2$ has only one zero. It is the closed point $R$ with $x = 2$ and $y^2 = 6$, and $\kappa(R) = \mathbb{Q}(\sqrt{6})$. So $\operatorname{div}(x - 2) = R - 2Q$, and the degree is $2 - 2 = 0$.
:::

## The order along a line

For a rational function $f/g$ on $\mathbb{A}^2$ over $\mathbb{F}_p$ the order along the line $\ell = 0$ is the number of factors $\ell$ in $f$ minus the number in $g$. We can count without any division of polynomials.

::: algorithm alg:lbd-order (The order along a line)
*Input:* a prime $p$, a polynomial $f \neq 0$ over $\mathbb{F}_p$ in $x$ and $y$, and a line $\ell = ax + by + c = 0$ with $(a, b) \neq (0, 0)$. *Output:* the order of $f$ along the line.

1. If $a = 0$, exchange $x$ and $y$.
2. Compute $h(x, y) = f(x - (by + c)/a, y)$.
3. Return the least exponent of $x$ in the monomials of $h$.
:::

*Why it is correct.* The substitution is an automorphism of $\mathbb{F}_p[x, y]$ and maps $\ell$ to $ax$. So the order of $f$ along $\ell = 0$ is the order of $h$ along $x = 0$, the largest $n$ for which $x^n$ divides $h$.

```go file=examples/G13/divisors/divisors.go region=order
// Order returns the order of the polynomial f along the line ax + by + c = 0 over F_p, for f and (a, b) not 0.
func Order(f Poly, a, b, c, p int) int {
    x, y := Poly{{1, 0}: 1}, Poly{{0, 1}: 1}
    if a == 0 {
        f, a, b = f.Compose(y, x, p), b, a // exchange x and y
    }
    r := inverse(a, p)
    x[[2]int{0, 1}] = (p - b) * r % p // x becomes x - (by + c)/a
    x[[2]int{0, 0}] = (p - c) * r % p
    n := -1
    for e := range f.Compose(x, y, p) {
        if n < 0 || e[0] < n {
            n = e[0]
        }
    }
    return n
}
```

The line at infinity of $\mathbb{P}^2$ needs no program: there $f/g$ has the order $\deg g - \deg f$, by the proof of @thm:lbd-class-pn. This gives a test. If $f$ and $g$ are products of linear polynomials, then the orders along the $p^2 + p$ lines over $\mathbb{F}_p$ and along the line at infinity have the sum $0$. For other $f$ there are prime divisors that are not lines, and the sum of the orders along the lines need not be $0$.

## The class group from a matrix

::: proposition prop:lbd-class-open (Generators and relations) {lean="none: the statement uses the class group of a scheme, which this library has not stated yet"}
Let $X$ be a Noetherian integral normal scheme and $U$ a nonempty open subset with $\operatorname{Cl}(U) = 0$. Let $Z_1, \dots, Z_r$ be the irreducible components of codimension $1$ of $X \setminus U$. Then $\operatorname{Cl}(X)$ is the quotient of $\bigoplus_i \mathbb{Z}Z_i$ by the subgroup of the divisors $\operatorname{div} f$ with $f \in \mathcal{O}_X(U)^\times$.
:::

::: proof
By @prop:lbd-open the group $\bigoplus_i \mathbb{Z}Z_i$ maps onto $\operatorname{Cl}(X)$. An element of it is in the kernel if it is $\operatorname{div} f$ for some $f$ in the function field. Then $f$ has the order $0$ along each prime divisor that meets $U$. So $f$ is a unit on $U$ by @cor:lbd-codim-one. Conversely, for a unit $f$ on $U$ only the $Z_i$ occur in $\operatorname{div} f$.
:::

If finitely many units $f_1, \dots, f_m$ and units with the divisor $0$ generate $\mathcal{O}_X(U)^\times$, then $\operatorname{Cl}(X)$ is the quotient of $\mathbb{Z}^r$ by the rows of the matrix $(v_{Z_j}(f_i))$. Steps with integral row and column operations bring it to a diagonal form.

::: algorithm alg:lbd-class-group (Divisors modulo principal divisors)
*Input:* a number $r$ and finitely many rows in $\mathbb{Z}^r$. *Output:* the quotient of $\mathbb{Z}^r$ by the rows, as $\mathbb{Z}^s \oplus \mathbb{Z}/d_1 \oplus \mathbb{Z}/d_2 \oplus \cdots$ with $1 < d_1 \mid d_2 \mid \cdots$.

1. Move an entry $d \neq 0$ of the least absolute value to the first place.
2. Subtract multiples of the first row and the first column to make the other entries of the first column and the first row as small as possible. If one of them is not $0$, go to step 1.
3. If $d$ does not divide some entry in a later row, add this row to the first one and go to step 2.
4. Write down $|d|$, and go on with the matrix without the first row and the first column until it is $0$ or empty.
5. The numbers $|d| > 1$ are the $d_i$, and $s$ is $r$ minus the number of all $d$.
:::

*Why it is correct.* Row operations do not change the subgroup, and column operations change the basis of $\mathbb{Z}^r$. After each return to step 1 or 2 the least absolute value becomes smaller within two rounds. So the algorithm stops. The result is the Smith normal form. The function `pivot` does steps 1 to 3.

```go file=examples/G13/divisors/divisors.go region=classgroup
// ClassGroup returns the quotient of Z^r by the rows as Z^free + Z/d_1 + Z/d_2 + ..., where 1 < d_1 | d_2 | ...
func ClassGroup(r int, rows [][]int) (free int, d []int) {
    free = r
    for t := 0; t < min(r, len(rows)) && pivot(rows, t); t++ {
        free--
        if rows[t][t] > 1 {
            d = append(d, rows[t][t])
        }
    }
    return free, d
}

// pivot looks at the rows and columns from t on. It makes the entry at (t, t) positive, the rest of its row and
// column 0, and all later entries multiples of it. It returns false if there are only zeros.
func pivot(a [][]int, t int) bool {
    for {
        i0, j0 := -1, -1 // the place of the smallest absolute value that is not 0
        for i := t; i < len(a); i++ {
            for j := t; j < len(a[i]); j++ {
                if a[i][j] != 0 && (i0 < 0 || abs(a[i][j]) < abs(a[i0][j0])) {
                    i0, j0 = i, j
                }
            }
        }
        if i0 < 0 {
            return false
        }
        a[t], a[i0] = a[i0], a[t]
        for _, row := range a {
            row[t], row[j0] = row[j0], row[t]
        }
        if clear(a, t) {
            a[t][t] = abs(a[t][t])
            return true
        }
    }
}
```

::: example ex:lbd-cone-n (The cones uv = w^n)
Let $X_n = \operatorname{Spec} k[u, v, w]/(uv - w^n)$ with $n \geq 1$. It is integral and normal (@exr:lbd-cone-n). On $U = D(w)$ we have $v = w^n/u$. So $U = \operatorname{Spec} k[u, u^{-1}, w, w^{-1}]$, the spectrum of a unique factorization domain. Its units are the $cu^aw^b$ with $c \in k^\times$. The complement $w = 0$ has the two components $L = V(u, w)$ and $M = V(v, w)$. Near a general point of $L$ the function $v$ is a unit and $u = w^n/v$. So
$$ \operatorname{div} u = nL, \qquad \operatorname{div} w = L + M, \qquad \operatorname{div} v = nM . $$ {#eq:lbd-cone-n}
The matrix with the rows $(n, 0)$ and $(1, 1)$ gives $\operatorname{Cl}(X_n) = \mathbb{Z}/n$, generated by $L$ with $M \sim -L$. For $n = 1$ the scheme is the plane, and for $n = 2$ we get @prop:lbd-cone again (@fig:lbd-classes shows $n = 3$). The program finds $\mathbb{Z}/n$ for $n = 1, \dots, 12$, and $\mathbb{Z}$ for the projective cone of @ex:lbd-projective-cone, with the generators $L$, $M$, $H$ and the rows $(2, 0, -1)$ and $(1, 1, -1)$ of $u/z$ and $w/z$.
:::

::: figure fig:lbd-classes {fig=g13-lbd-classes width=0.8}
The divisors $aL + bM$ on the cone $uv = w^3$ as points of a lattice. The filled points are the principal divisors, generated by $\operatorname{div} u = 3L$ and $\operatorname{div} w = L + M$. The shaded parallelogram has the area $3$. So there are three classes, and $0$, $L$ and $2L$ represent them.
:::

::: check chk:lbd-computing
1. Find the degree of the closed point $V_+(x_0^2 + x_0x_1 + x_1^2)$ of $\mathbb{P}^1_{\mathbb{F}_2}$, and a function with this point as its only zero, of order $1$.
2. For the curve $E$ of the example find the divisors of $y$ and of $(x - 1)/x$.
3. Use @prop:lbd-class-open for $X = \mathbb{P}^n_k$ and $U = D_+(x_0 \cdots x_n)$. Which matrix do you get, and which group?
4. What does @alg:lbd-class-group return for the rows $(2, 4)$ and $(6, 8)$?
:::
