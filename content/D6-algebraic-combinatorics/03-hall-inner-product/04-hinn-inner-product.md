---
title: The Hall inner product
---

The $h_\lambda$ over all partitions $\lambda$ form a $\mathbb{Z}$-basis of $\Lambda$, by @cor:symf-complete-generators. The $m_\mu$ form another one, by @prop:symf-ring-basis. A bilinear map is fixed by its values on a pair of bases, and we may choose these values freely.

::: definition def:hinn-hall-inner-product (Hall inner product) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
The **Hall inner product** is the $\mathbb{Z}$-bilinear map $\langle \cdot , \cdot \rangle \colon \Lambda \times \Lambda \to \mathbb{Z}$ with

$$ \langle h_\lambda, m_\mu \rangle = \begin{cases} 1 & \text{if } \lambda = \mu , \\ 0 & \text{if } \lambda \ne \mu , \end{cases} $$

for all partitions $\lambda$ and $\mu$. The same rule defines a $\mathbb{Q}$-bilinear map $\Lambda_{\mathbb{Q}} \times \Lambda_{\mathbb{Q}} \to \mathbb{Q}$, which agrees with the first one on $\Lambda$.
:::

Three facts follow at once. First, if $f \in \Lambda^a$ and $g \in \Lambda^b$ with $a \ne b$, then $\langle f, g \rangle = 0$. Second, for $g = \sum_\mu c_\mu m_\mu$ we get $\langle h_\lambda, g \rangle = c_\lambda$, the coefficient of $m_\lambda$ in $g$. This is the coefficient of $x^\lambda$ in $g$. Third, $\langle f, g \rangle \in \mathbb{Z}$ for $f, g \in \Lambda$. The definition treats its two arguments in different ways. That the form is symmetric is a theorem, and we prove it in @cor:hinn-isometry. Until then we keep the order of the arguments.

A8 put an inner product on the class functions of a finite group (@def:chor-inner-product). Chapter 8 shows that the Hall inner product is that form in another language. Here we use no result of A8.

For example, $\langle h_\lambda, h_\mu \rangle$ is the coefficient of $m_\lambda$ in $h_\mu$, which is $N_{\mu\lambda}$ by @prop:hinn-transition. So the table numbers are inner products.

::: example ex:hinn-gram-three (A Gram matrix) {lean="none: a worked example"}
For $h_3, h_{21}, h_{111}$, the matrix of the values $\langle h_\lambda, h_\mu \rangle$ is the matrix $N$ of @ex:hinn-matrices-three:

$$ \begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 6 \end{pmatrix} , \qquad \det = 1 \cdot (12 - 9) - 1 \cdot (6 - 3) + 1 \cdot (3 - 2) = 1 . $$

Its determinant is $1$, so the matrix has an inverse with integer entries. The exercises show that this holds for every $n$.
:::

## Dual bases

Two families $(u_\lambda)$ and $(v_\lambda)$, indexed by the partitions of $n$, are dual bases of $\Lambda^n_{\mathbb{Q}}$ if both are bases and $\langle u_\lambda, v_\mu \rangle = 1$ for $\lambda = \mu$ and $0$ for $\lambda \ne \mu$. The bases $h_\lambda$ and $m_\lambda$ are dual by definition. The next theorem tests the property with one series. We first need a lemma on products in two sets of variables.

::: lemma lem:hinn-independent (Products are independent) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $f_1, \dots, f_r \in \Lambda_{\mathbb{Q}}$ be linearly independent over $\mathbb{Q}$, and let $g_1, \dots, g_s \in \Lambda_{\mathbb{Q}}$ be linearly independent. Then the $rs$ series $f_i(x) g_j(y)$ are linearly independent in $\mathbb{Q}[\![x, y]\!]$.
:::

::: proof
Let $\sum_{i,j} c_{ij} f_i(x) g_j(y) = 0$. Write $[x^\alpha] f$ for the coefficient of $x^\alpha$ in $f$. Fix an exponent $\beta$. The coefficient of $x^\alpha y^\beta$ gives $\sum_i d_i \, [x^\alpha] f_i = 0$ for all $\alpha$, where $d_i = \sum_j c_{ij} \, [y^\beta] g_j$. So $\sum_i d_i f_i = 0$, and $d_i = 0$ for all $i$. This holds for every $\beta$. So for each $i$ the series $\sum_j c_{ij} g_j$ has all coefficients $0$, and $c_{ij} = 0$ for all $j$.
:::

::: theorem thm:hinn-dual-bases (Dual bases and the kernel) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For each partition $\lambda$, let $u_\lambda$ and $v_\lambda$ lie in $\Lambda^{\lvert \lambda \rvert}_{\mathbb{Q}}$.

1. The families $(u_\lambda)_{\lambda \vdash n}$ and $(v_\lambda)_{\lambda \vdash n}$ are dual bases of $\Lambda^n_{\mathbb{Q}}$ for every $n \ge 0$ if and only if, in $\mathbb{Q}[\![x, y]\!]$,
$$ \sum_{\lambda} u_\lambda(x) \, v_\lambda(y) = \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} . $$ {#eq:hinn-dual-kernel}
2. If they are dual bases and all $u_\lambda$ and $v_\lambda$ lie in $\Lambda$, then for each $n$ both families are $\mathbb{Z}$-bases of $\Lambda^n$.
:::

The sum on the left of @eq:hinn-dual-kernel makes sense for the same reason as in @thm:hinn-cauchy-kernel: its part of bidegree $(n, n)$ is the finite sum over $\lambda \vdash n$.

::: proof
The plan of the proof has four steps:

1. write both families in the bases $h_\rho$ and $m_\sigma$, with two square matrices $A$ and $B$;
2. express the inner products by $A B^{\mathsf{T}}$;
3. express the part of bidegree $(n, n)$ of the series by $A^{\mathsf{T}} B$, with @lem:hinn-independent;
4. compare, and use that a one-sided inverse of a square matrix is two-sided.

Fix $n$ and index the rows and columns of all matrices by the partitions of $n$. Write $u_\lambda = \sum_\rho a_{\lambda\rho} h_\rho$ and $v_\mu = \sum_\sigma b_{\mu\sigma} m_\sigma$. This is possible because the $h_\rho$ and the $m_\sigma$ with $\rho, \sigma \vdash n$ are bases of $\Lambda^n_{\mathbb{Q}}$. Let $A = (a_{\lambda\rho})$ and $B = (b_{\mu\sigma})$.

By bilinearity and the definition, $\langle u_\lambda, v_\mu \rangle = \sum_\rho a_{\lambda\rho} b_{\mu\rho}$. This is the entry $(\lambda, \mu)$ of $A B^{\mathsf{T}}$. If $A B^{\mathsf{T}} = I$, then $A$ and $B$ are invertible, so both families are bases. Hence the families are dual bases if and only if $A B^{\mathsf{T}} = I$.

The part of bidegree $(n, n)$ of the left side of @eq:hinn-dual-kernel is

$$ \sum_{\lambda \vdash n} u_\lambda(x) \, v_\lambda(y) = \sum_{\rho, \sigma \vdash n} \Bigl( \sum_{\lambda} a_{\lambda\rho} b_{\lambda\sigma} \Bigr) h_\rho(x) \, m_\sigma(y) = \sum_{\rho, \sigma \vdash n} (A^{\mathsf{T}} B)_{\rho\sigma} \, h_\rho(x) \, m_\sigma(y) . $$

By @thm:hinn-cauchy-kernel, the part of bidegree $(n, n)$ of the right side is $\sum_{\rho} h_\rho(x) m_\rho(y)$. The parts of bidegree $(a, b)$ with $a \ne b$ are $0$ on both sides. By @lem:hinn-independent the series $h_\rho(x) m_\sigma(y)$ are linearly independent. So @eq:hinn-dual-kernel holds in bidegree $(n, n)$ if and only if $A^{\mathsf{T}} B = I$.

For square matrices, $A^{\mathsf{T}} B = I$ means that $B$ is the inverse of $A^{\mathsf{T}}$. Then also $B A^{\mathsf{T}} = I$, and the transpose of this is $A B^{\mathsf{T}} = I$. The converse is the same argument read backwards. So the two conditions agree for each $n$, and part 1 follows.

For part 2, the $h_\rho$ and the $m_\sigma$ are $\mathbb{Z}$-bases of $\Lambda^n$. If $u_\lambda, v_\mu \in \Lambda$, then $A$ and $B$ have integer entries. From $A B^{\mathsf{T}} = I$ we get $\det A \cdot \det B = 1$ with two integers, so $\det A = \pm 1$. Then $A^{-1}$ has integer entries, by the formula with the adjugate. So the $h_\rho$ are integer combinations of the $u_\lambda$, and the $u_\lambda$ form a $\mathbb{Z}$-basis. The same holds for $B$ and the $v_\mu$.
:::

## The power sums are orthogonal

::: corollary cor:hinn-isometry (Power sums, symmetry and omega) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
On $\Lambda_{\mathbb{Q}}$ the Hall inner product has these properties.

1. $\langle p_\lambda, p_\mu \rangle = z_\lambda$ if $\lambda = \mu$, and $\langle p_\lambda, p_\mu \rangle = 0$ if $\lambda \ne \mu$.
2. It is symmetric: $\langle f, g \rangle = \langle g, f \rangle$ for all $f, g \in \Lambda_{\mathbb{Q}}$.
3. It is positive definite: $\langle f, f \rangle > 0$ for every $f \ne 0$ in $\Lambda_{\mathbb{Q}}$.
4. The involution $\omega$ is an isometry: $\langle \omega f, \omega g \rangle = \langle f, g \rangle$.
:::

::: proof
By @eq:hinn-kernel-p, the families $u_\lambda = p_\lambda$ and $v_\lambda = p_\lambda / z_\lambda$ satisfy @eq:hinn-dual-kernel, and $p_\lambda \in \Lambda^{\lvert \lambda \rvert}$. By @thm:hinn-dual-bases they are dual bases. So $\langle p_\lambda, p_\mu \rangle = z_\mu \langle p_\lambda, p_\mu / z_\mu \rangle$ is $z_\lambda$ for $\lambda = \mu$ and $0$ otherwise. This is part 1.

The values in part 1 do not change when we exchange $\lambda$ and $\mu$. Both sides of part 2 are bilinear in $(f, g)$, and they agree on the basis $p_\lambda$ of $\Lambda_{\mathbb{Q}}$. So they agree everywhere. For part 3, write $f = \sum_\lambda c_\lambda p_\lambda$, a finite sum with not all $c_\lambda = 0$. Then $\langle f, f \rangle = \sum_\lambda z_\lambda c_\lambda^2 > 0$, since each $z_\lambda > 0$.

For part 4, extend $\omega$ to $\Lambda_{\mathbb{Q}}$ by linearity. By @eq:symf-power-expansions, $\omega(p_\lambda) = \varepsilon_\lambda p_\lambda$ with $\varepsilon_\lambda = \pm 1$. So $\langle \omega p_\lambda, \omega p_\mu \rangle = \varepsilon_\lambda \varepsilon_\mu \langle p_\lambda, p_\mu \rangle$. This is $\varepsilon_\lambda^2 z_\lambda = z_\lambda$ for $\lambda = \mu$, and $0$ otherwise. Both sides of part 4 are bilinear, so they agree everywhere.
:::

In the power sum basis the form is easy to compute. If $f = \sum_\lambda a_\lambda p_\lambda$ and $g = \sum_\lambda b_\lambda p_\lambda$, then $\langle f, g \rangle = \sum_\lambda z_\lambda a_\lambda b_\lambda$. The package `symfun` stores a symmetric function by its coefficients in the $p_\lambda$, and computes the form in this way:

```go file=examples/D6/symfun/inner.go region=inner
s := new(big.Rat)
for k, a := range f.t {
    b, ok := g.t[k]
    if !ok {
        continue
    }
    c := new(big.Rat).Mul(a.coeff, b.coeff)
    c.Mul(c, new(big.Rat).SetInt(Z(a.part)))
    s.Add(s, c)
}
```

::: check chk:hinn-inner-product
1. Compute $\langle h_2, h_2 \rangle$, $\langle h_2, e_2 \rangle$ and $\langle e_2, e_2 \rangle$ with the power sums.
2. Show that $\langle p_n, h_n \rangle = 1$ and $\langle p_n, e_n \rangle = (-1)^{n-1}$ for $n \ge 1$.
3. Let $u_\lambda = h_\lambda$. Which family $v_\lambda$ makes @eq:hinn-dual-kernel true? Why is it unique?
:::
