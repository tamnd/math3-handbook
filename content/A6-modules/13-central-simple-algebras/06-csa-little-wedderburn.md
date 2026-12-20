---
title: Wedderburn's little theorem
---

Over $\mathbb{R}$ there is a division algebra that is not commutative, the quaternions. Over a finite field there is none. This section gives two proofs: one counts with the class equation, and the other uses the Skolem-Noether theorem.

::: theorem thm:csa-little-wedderburn (Wedderburn's little theorem)
Each finite division ring is commutative, so it is a field.
:::

This is **Wedderburn's little theorem** [@wedderburn1905]. A4 gave a guided proof as @exr:rng-wedderburn. The first proof below follows the same path.

## A proof by counting

Let $D$ be a finite division ring with center $Z$. Then $Z$ is a field with $q \geq 2$ elements, and $D$ is a vector space over $Z$ of some dimension $n$, so $|D| = q^n$. For $x \in D$, the centralizer $C_D(x) = \{ y \in D : xy = yx \}$ is a division ring that contains $Z$, so $|C_D(x)| = q^{d}$ for some $d = d(x)$. If $x \notin Z$, then $C_D(x)$ contains $Z$ and $x$, so $d > 1$. Also $d < n$, since $x$ is not central.

**Step 1: $d$ divides $n$.** By Lagrange's theorem, the order $q^d - 1$ of the group $C_D(x)^\times$ divides the order $q^n - 1$ of $D^\times$. Write $n = sd + r$ with $0 \leq r < d$. Then $q^n - 1 = q^r(q^{sd} - 1) + (q^r - 1)$, and $q^d - 1$ divides $q^{sd} - 1$. So $q^d - 1$ divides $q^r - 1 < q^d - 1$, which forces $r = 0$.

**Step 2: the class equation.** Apply @thm:act-class-equation to the group $G = D^\times$. Its center is $Z^\times$, with $q - 1$ elements, and the centralizer of $x$ in $G$ is $C_D(x)^\times$. So
$$ q^n - 1 = (q - 1) + \sum_{i=1}^{m} \frac{q^n - 1}{q^{d_i} - 1} , $$ {#eq:csa-class-equation}
where each $d_i$ divides $n$ and $1 < d_i < n$.

**Step 3: a polynomial that divides each term.** For $n \geq 1$ let
$$ \Phi_n(t) = \prod_{\zeta} (t - \zeta) , $$
the product over the complex numbers $\zeta$ of order exactly $n$ under the product. Each root of $t^n - 1$ has an order that divides $n$, so $t^n - 1 = \prod_{e \mid n} \Phi_e(t)$. By induction on $n$, $\Phi_n$ has integer coefficients: it is $t^n - 1$ divided by the monic integer polynomial $\prod_{e \mid n,\, e < n} \Phi_e$, and long division by a monic polynomial stays in $\mathbb{Z}[t]$. For a prime $p$, $\Phi_p(t) = t^{p-1} + \dots + t + 1$, as in @prop:irrt-cyclotomic-prime.

Let $d \mid n$ with $d < n$. The factors $\Phi_e$ of $t^d - 1$ have $e \mid d$, so they appear among the factors of $t^n - 1$ other than $\Phi_n$. Hence
$$ \frac{t^n - 1}{t^d - 1} = \Phi_n(t) \cdot \prod_{e \mid n,\ e \nmid d,\ e < n} \Phi_e(t) , $$
and $\Phi_n(q)$ divides the integer $(q^n - 1)/(q^d - 1)$. It also divides $q^n - 1$. By @eq:csa-class-equation, the integer $\Phi_n(q)$ divides $q - 1$.

**Step 4: the bound.** Let $n \geq 2$, and let $\zeta \neq 1$ have $|\zeta| = 1$. Then $\operatorname{Re} \zeta < 1$, and $|q - \zeta|^2 = q^2 - 2q \operatorname{Re}\zeta + 1 > (q - 1)^2$. So $|\Phi_n(q)|$ is a product of factors larger than $q - 1 \geq 1$, and $|\Phi_n(q)| > q - 1$. This contradicts Step 3. So $n = 1$ and $D = Z$.

::: example ex:csa-class-equation (A class equation that cannot hold)
Suppose a division ring had center $\mathbb{F}_2$ and $2^6 = 64$ elements. The possible $d_i$ are $2$ and $3$, so @eq:csa-class-equation would read $63 = 1 + 21a + 9b$ with integers $a, b \geq 0$. Here $\Phi_6(t) = t^2 - t + 1$ and $\Phi_6(2) = 3$. The number $3$ divides $63$, $21$ and $9$, so it would divide $1$. No such ring exists.
:::

@fig:csa-class-equation compares $|\Phi_n(q)|$ with $q - 1$ for $q = 2, 3$ and small $n$.

::: figure fig:csa-class-equation {fig=a6-csa-class-equation width=0.95}
The values $\Phi_n(q)$ for $n = 2, \dots, 6$, with $q = 2$ on the left and $q = 3$ on the right, on a scale of logarithms. The dashed line is $q - 1$. Each value lies above the line: for $q = 2$ the values are $3, 7, 5, 31, 3$, and for $q = 3$ they are $4, 13, 10, 121, 7$.
:::

## A proof with maximal subfields

Let $D$ be a finite division ring with center $Z = \mathbb{F}_q$, of degree $n$ over $Z$ (@prop:csa-dimension-square). Let $K$ be a maximal subfield. By @prop:csa-maximal-subfield, $[K : Z] = n$, so $|K| = q^n$. Each $x \in D$ lies in the subfield $Z[x]$, and so in some maximal subfield.

The $q^n - 1$ elements of $K^\times$ are roots of $t^{q^n - 1} - 1$. So $K$ is generated over $Z$ by the roots of $t^{q^n} - t$, and it is a splitting field of this polynomial. Two maximal subfields $K$, $K'$ are thus isomorphic by a map that fixes $Z$ (@cor:splf-unique-over-k). By @thm:csa-skolem-noether, this map is a conjugation, and $K' = uKu^{-1}$ for a unit $u$. So
$$ D^\times = \bigcup_{u \in D^\times} u K^\times u^{-1} . $$
A finite group $G$ is never the union of the conjugates of a subgroup $H \neq G$. There are at most $[G : H]$ conjugates, since $gHg^{-1}$ depends on the coset $gH$. They all contain $1$. So their union has at most $[G : H](|H| - 1) + 1 = |G| - [G : H] + 1 < |G|$ elements. Hence $K^\times = D^\times$, and $D = K$ is commutative.

## The Brauer group of a finite field

A central division algebra over $\mathbb{F}_q$ is a finite division ring, so it is a field by @thm:csa-little-wedderburn. Its center is $\mathbb{F}_q$, so it is $\mathbb{F}_q$. Thus
$$ \operatorname{Br}(\mathbb{F}_q) = 0 , $$
and each central simple algebra over $\mathbb{F}_q$ is a matrix ring $M_n(\mathbb{F}_q)$. For $q = p$ odd, each $(a, b)_{\mathbb{F}_p}$ is $M_2(\mathbb{F}_p)$. The norm of $x + yi + j$ is $x^2 - ay^2 - b$ by @eq:csa-norm, and the counting argument of @sec:csa-quaternions finds a zero: the sets $\{x^2\}$ and $\{b + ay^2\}$ each have $(p + 1)/2$ elements, so they meet. The next algorithm turns the zero into matrices.

::: algorithm alg:csa-split (Splitting a quaternion algebra over a prime field)
Input: an odd prime $p$ and $a, b \in \mathbb{F}_p$ with $a, b \neq 0$. Output: $x, y \in \mathbb{F}_p$ with $x^2 - ay^2 = b$, and matrices $I, J \in M_2(\mathbb{F}_p)$ that give an isomorphism $(a, b)_{\mathbb{F}_p} \to M_2(\mathbb{F}_p)$ with $i \mapsto I$, $j \mapsto J$.

1. for $x = 0, 1, \dots, p - 1$ and $y = 0, 1, \dots, p - 1$: stop at the first pair with $x^2 - ay^2 = b$
2. put $I = \begin{bmatrix} 0 & a \\ 1 & 0 \end{bmatrix}$ and $J = \begin{bmatrix} x & -ay \\ y & -x \end{bmatrix}$
3. check $I^2 = a$, $J^2 = b$, $IJ = -JI$, that $1, I, J, IJ$ are linearly independent, and that the map is multiplicative on the $16$ pairs of basis vectors; return $x, y, I, J$
:::

Step 1 ends by the counting argument, after at most $p^2$ trials. In step 2, $J^2 = (x^2 - ay^2) \cdot 1 = b$, and $IJ = \begin{bmatrix} ay & -ax \\ x & -ay \end{bmatrix} = -JI$. So @lem:csa-quaternion-maps gives the map, and it is injective by @prop:csa-quaternion-simple. For $a = b = -1$ the matrices are those of @eq:csa-fp-matrices. The function `Split` of `examples/A6/quaternion` follows the algorithm.

```go file=examples/A6/quaternion/quaternion.go region=split
// Split returns an isomorphism (a, b)_{F_p} -> M_2(F_p) for an odd prime p
// and a, b nonzero mod p. It searches for x, y with x^2 - a y^2 = b, puts
//
//    I = [0 a; 1 0],  J = [x -ay; y -x],
//
// and checks I^2 = a, J^2 = b, IJ = -JI, that 1, I, J, IJ are linearly
// independent, and that the map is multiplicative on the basis.
func Split(p, a, b int64) (*Splitting, error) {
    f, err := NewFp(p)
    if err != nil {
        return nil, err
    }
    h, err := New[int64](f, f.red(a), f.red(b))
    if err != nil {
        return nil, err
    }
    a, b = h.A, h.B
    s := &Splitting{H: h, F: f, X: -1}
search:
    for x := range p {
        for y := range p {
            if f.Sub(f.Mul(x, x), f.Mul(a, f.Mul(y, y))) == b {
                s.X, s.Y = x, y
                break search
            }
        }
    }
    if s.X < 0 {
        return nil, fmt.Errorf("quaternion: no zero of the norm form mod %d", p)
    }
    x, y := s.X, s.Y
    s.I = Mat{{0, a}, {1, 0}}
    s.J = Mat{{x, f.red(-a * y)}, {y, f.red(-x)}}
    s.IJ = f.matMul(s.I, s.J)
    return s, s.check()
}
```

The tests run `Split` for each odd prime $p < 60$, for each $a$ and several $b$, and compare the images of random products with the products of the images. They also give `check` a wrong $J$ and a wrong $y$, and it reports both. @exr:csa-compute-split asks for the table of zeros for $p < 50$.

::: check chk:csa-little-wedderburn
1. Find $\Phi_4(t)$ and $\Phi_4(3)$.
2. Write the class equation @eq:csa-class-equation that a division ring with center $\mathbb{F}_3$ and dimension $4$ would have, and show it fails.
3. Find $x, y \in \mathbb{F}_5$ with $x^2 - 2y^2 = 3$.
:::
