---
title: Group algebras by hand
---

## Cyclic groups over the rationals and the reals

For a finite group $G$ and a field $k$ with $\operatorname{char} k \nmid |G|$, Maschke's theorem says that $k[G]$ is semisimple [@maschke1899]. Chapter 10 stated it, and A8 proves it. So $k[G]$ is a product of matrix rings by @thm:artw-artin-wedderburn. This section finds the product for small groups, by hand and with the programs of `examples/A6/wedderburn`.

For a cyclic group, @thm:ssm-cyclic-group gives $\mathbb{Q}[C_n] \cong \prod_{d \mid n} \mathbb{Q}[x]/(\Phi_d)$. Since $\Phi_d$ is the minimal polynomial of $\zeta_d$ (@thm:cycl-irreducible), each factor is a field:
$$ \mathbb{Q}[C_n] \cong \prod_{d \mid n} \mathbb{Q}(\zeta_d) , \qquad n = \sum_{d \mid n} \varphi(d) . $$ {#eq:artw-qcn}
All the $n_i$ are $1$, and the $D_i$ are fields. For $n = 12$ the degrees are $1, 1, 2, 2, 2, 4$ (@fig:artw-qcn). The fields $\mathbb{Q}(\zeta_3)$ and $\mathbb{Q}(\zeta_6)$ are equal, since $\zeta_6 = -\zeta_3^2$. Still they are two factors, for two simple modules that are not isomorphic: a generator $g$ of $C_{12}$ acts on one as $\zeta_3$ and on the other as $\zeta_6$. So the $D_i$ in @thm:artw-artin-wedderburn can repeat.

::: figure fig:artw-qcn {fig=a6-artw-qcn width=1.0}
The ring $\mathbb{Q}[C_{12}]$ as a product of six fields $\mathbb{Q}(\zeta_d)$, one for each divisor $d$ of $12$, with $\zeta_1 = 1$, $\zeta_2 = -1$ and $\zeta_4 = i$. The width of each box is the degree $\varphi(d)$, and the widths add up to $12$.
:::

Over $\mathbb{R}$ the polynomial $x^n - 1$ has the real roots $1$, and $-1$ when $n$ is even. The other roots form pairs $\zeta, \bar\zeta$, each with the irreducible factor $x^2 - 2\cos(2\pi j/n) x + 1$, and $\mathbb{R}[x]$ modulo such a factor is $\mathbb{C}$. By the Chinese remainder theorem (@thm:rcrt-crt),
$$ \mathbb{R}[C_n] \cong \mathbb{R}^a \times \mathbb{C}^b , \qquad a + 2b = n , $$
with $a = 1$ for odd $n$ and $a = 2$ for even $n$. For example $\mathbb{R}[C_{12}] \cong \mathbb{R}^2 \times \mathbb{C}^5$. Each factor $\mathbb{Q}(\zeta_d)$ with $d \geq 3$ of @eq:artw-qcn gives $\varphi(d)/2$ factors $\mathbb{C}$.

## The symmetric group $S_3$

Let $S_3$ permute the coordinates of $k^3$, and let $V = \{ v \in k^3 : v_1 + v_2 + v_3 = 0 \}$, with the standard basis $b_1, b_2, b_3$ of $k^3$ and the basis $u_1 = b_1 - b_2$, $u_2 = b_2 - b_3$ of $V$. For the transposition $t = (1\,2)$ and the $3$-cycle $c = (1\,2\,3)$, we get $tu_1 = -u_1$, $tu_2 = u_1 + u_2$, $cu_1 = u_2$ and $cu_2 = -u_1 - u_2$. So
$$ \rho(t) = \begin{bmatrix} -1 & 1 \\ 0 & 1 \end{bmatrix} , \qquad \rho(c) = \begin{bmatrix} 0 & -1 \\ 1 & -1 \end{bmatrix} , \qquad \rho(tc) = \begin{bmatrix} 1 & 0 \\ 1 & -1 \end{bmatrix} . $$
The other two modules have dimension $1$. On the trivial module $\varepsilon(g) = 1$ for all $g$, and on the sign module $g$ acts as $\operatorname{sgn}(g) = \pm 1$.

::: proposition prop:artw-cs3 (The group algebra of $S_3$) {lean="none: the isomorphism needs explicit matrices for the representation of dimension 2 and a dimension count, a long computation that is not in Lean yet"}
Let $k$ be $\mathbb{Q}$, $\mathbb{R}$ or $\mathbb{C}$. The map $\theta : x \mapsto (\varepsilon(x), \operatorname{sgn}(x), \rho(x))$ is an isomorphism
$$ k[S_3] \cong k \times k \times M_2(k) . $$
The trivial, sign and $2$-dimensional modules are the simple $k[S_3]$-modules, and $6 = 1^2 + 1^2 + 2^2$.
:::

::: proof
The map $\theta$ is a ring homomorphism, since $\varepsilon$, $\operatorname{sgn}$ and $\rho$ respect products. Let $e_1 = \tfrac{1}{6} \sum_g g$, $e_2 = \tfrac{1}{6} \sum_g \operatorname{sgn}(g) g$ and $e_3 = 1 - e_1 - e_2 = \tfrac{1}{3}(2 - c - c^2)$. For $v \in V$, the vector $w = \sum_g gv$ is fixed by $c$, so $w_1 = w_2 = w_3$, and $w = 0$ since $w \in V$. So $\rho(\sum_g g) = 0$. In the same way $w = \sum_g \operatorname{sgn}(g) gv$ has $hw = \operatorname{sgn}(h) w$, so $c$ fixes $w$ and $w = 0$. With $\sum_g \operatorname{sgn}(g) = 0$ this gives
$$ \theta(e_1) = (1, 0, 0) , \qquad \theta(e_2) = (0, 1, 0) , \qquad \theta(e_3) = (0, 0, I) . $$
The matrices $I$, $\rho(t)$, $\rho(c)$, $\rho(tc)$ are linearly independent: as vectors $(a_{11}, a_{12}, a_{21}, a_{22})$ their determinant is $-3 \neq 0$. So $\rho$ maps $k[S_3]$ onto $M_2(k)$, and $\theta(e_3 x) = (0, 0, \rho(x))$ fills the third factor. With $\theta(e_1)$ and $\theta(e_2)$, the map $\theta$ is onto. Both sides have dimension $6$, so $\theta$ is an isomorphism. The simple modules of the product are $k$, $k$ and $k^2$ (@thm:artw-artin-wedderburn), and they are the three modules above.
:::

Over $\mathbb{C}$ this is the picture of @fig:artw-opening. The proof also shows that $V$ is simple, since $M_2(k)$ acts on $k^2$ without invariant lines. The idempotents need $1/6$, so they fail over $\mathbb{F}_2$ and $\mathbb{F}_3$. Over $\mathbb{F}_3$ the determinant $-3$ is also $0$, so the four matrices are no longer a basis. In fact $\mathbb{F}_2[S_3]$ and $\mathbb{F}_3[S_3]$ are not semisimple (@sec:artw-nilpotent).

## The quaternion group

Let $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ be the quaternion group (@def:cos-quaternion), and write $z = -1 \in Q_8$. In $\mathbb{R}[Q_8]$ the element $z$ is a basis vector, not the number $-1$. It is central with $z^2 = 1$, and the idempotents $\tfrac{1}{2}(1 \pm z)$ split the algebra into two parts (@fig:artw-rq8).

::: proposition prop:artw-rq8 (The real group algebra of $Q_8$) {lean="none: the isomorphism needs the quaternion representation and a dimension count, a long computation that is not in Lean yet"}
$\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$. So $\mathbb{R}[Q_8]$ has five simple modules: four of dimension $1$, and $\mathbb{H}$ of dimension $4$.
:::

::: proof
Let $e_{\pm} = \tfrac{1}{2}(1 \pm z)$. These are central idempotents with $e_+ + e_- = 1$ and $e_+ e_- = 0$, so $\mathbb{R}[Q_8] = \mathbb{R}[Q_8] e_+ \times \mathbb{R}[Q_8] e_-$ as rings. The map $g \mapsto g$ from $Q_8$ into the quaternions extends to an algebra map $\psi : \mathbb{R}[Q_8] \to \mathbb{H}$, which sends $z$ to the number $-1$. It is onto, since $1, i, j, k$ lie in the image, and $\psi(e_+) = 0$. Now $e_-(zg) = -e_- g$, so $\mathbb{R}[Q_8] e_-$ is spanned by $e_-$, $e_- i$, $e_- j$, $e_- k$. So $\psi$ maps this factor of dimension at most $4$ onto $\mathbb{H}$, and it is an isomorphism.

The other factor is $\mathbb{R}[Q_8] e_+ \cong \mathbb{R}[Q_8/\langle z \rangle]$, since $g \mapsto g\langle z \rangle$ is onto with kernel $\mathbb{R}[Q_8] e_-$. The quotient is $C_2 \times C_2$, generated by the images of $i$ and $j$. Its four sign characters $\chi$, with $\chi(i), \chi(j) \in \{\pm 1\}$, give a map $\mathbb{R}[C_2 \times C_2] \to \mathbb{R}^4$. Its matrix is a $4 \times 4$ matrix of signs with orthogonal rows, so it is invertible, and $\mathbb{R}[Q_8] e_+ \cong \mathbb{R}^4$.
:::

::: figure fig:artw-rq8 {fig=a6-artw-rq8 width=0.85}
The five factors of $\mathbb{R}[Q_8]$. The idempotent $e_+$ gives four copies of $\mathbb{R}$, one for each choice of signs for $i$ and $j$. The idempotent $e_-$ gives $\mathbb{H}$, of dimension $4$.
:::

The dihedral group $D_4$ of the square also has order $8$, and @exr:artw-d4-q8 shows $\mathbb{R}[D_4] \cong \mathbb{R}^4 \times M_2(\mathbb{R})$. So the two real group algebras differ: $M_2(\mathbb{R})$ has the nonzero nilpotent $E_{12}$, and $\mathbb{R}^4 \times \mathbb{H}$ has none. Over $\mathbb{C}$ the difference goes away, as the next theorem shows.

## The sum of squares

::: theorem thm:artw-sum-of-squares (The sum of squares)
Let $G$ be a finite group. Then $\mathbb{C}[G] \cong M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C})$, where $r$ is the number of conjugacy classes of $G$, and
$$ |G| = n_1^2 + \dots + n_r^2 . $$ {#eq:artw-sum-of-squares}
The class sums $z_C = \sum_{g \in C} g$, one for each class $C$, form a basis of the center of $\mathbb{C}[G]$.
:::

::: proof
By Maschke's theorem $\mathbb{C}[G]$ is a semisimple $\mathbb{C}$-algebra. By @cor:artw-closed it is $\prod_{i=1}^{r} M_{n_i}(\mathbb{C})$ for some $r$, with $|G| = \sum n_i^2$. The center of $M_n(\mathbb{C})$ is $\mathbb{C} I$ (@prop:rng-matrix-center), so the center of the product has dimension $r$. Let $x = \sum_g a_g g$. For $h \in G$, $hxh^{-1} = \sum_g a_g \, hgh^{-1}$. Since $G$ spans $\mathbb{C}[G]$, $x$ is central exactly when it commutes with each $h \in G$. As $G$ is a basis, this holds exactly when $a_{hgh^{-1}} = a_g$ for all $g$ and $h$, that is, when $g \mapsto a_g$ is constant on each conjugacy class (@def:act-conjugacy-class). The class sums are a basis of these $x$, so $r$ is the number of classes.
:::

::: lean thm:artw-sum-of-squares
:::

The trivial module gives one $n_i = 1$. For $S_3$, with $3$ classes, $6 = 1 + n_2^2 + n_3^2$ forces $1 + 1 + 4$. The groups $D_4$ and $Q_8$ both have $5$ classes, of sizes $1, 1, 2, 2, 2$. Then $8 = 1 + n_2^2 + \dots + n_5^2$ forces $8 = 1 + 1 + 1 + 1 + 4$, so
$$ \mathbb{C}[D_4] \cong \mathbb{C}[Q_8] \cong \mathbb{C}^4 \times M_2(\mathbb{C}) . $$
The groups are not isomorphic, since $D_4$ has $5$ elements of order $2$ and $Q_8$ has one (@fig:artw-dimensions). So the complex group algebra does not determine the group.

::: figure fig:artw-dimensions {fig=a6-artw-dimensions width=0.95}
The groups $D_4$ and $Q_8$. On the left, the sizes $1, 1, 2, 2, 2$ of their conjugacy classes. On the right, the blocks of $\mathbb{C}[G]$: four $1 \times 1$ blocks and one $2 \times 2$ block. The two rows agree, though $D_4$ has $5$ elements of order $2$ and $Q_8$ has $1$.
:::

## Two algorithms

The proof of @thm:artw-sum-of-squares gives the center of a group algebra from the classes. It works over $\mathbb{Q}$ as well.

::: algorithm alg:artw-center (The center of a group algebra) {lean="none: the proof that the method is correct needs that the class sums form a basis of the center of the group algebra, which is not in Lean yet"}
Input: the multiplication table of a finite group $G$. Output: a basis of the center of $\mathbb{Q}[G]$.

1. split $G$ into conjugacy classes $C_1, \dots, C_r$
2. for each $j$, form the class sum $z_j = \sum_{g \in C_j} g$
3. return $z_1, \dots, z_r$
:::

The method `Center` of `examples/A6/wedderburn` follows the algorithm. It also checks that each class sum commutes with each $h \in G$, and that $r$ is the dimension of the center, computed as a rank:

```go file=examples/A6/wedderburn/wedderburn.go region=center
var sums []Elem
for _, c := range g.Classes() {
    z := g.Zero()
    for _, a := range c {
        z[a].SetInt64(1) // the coefficients are constant on the class
    }
    for h := range g.Elems {
        if !Equal(g.Prod(g.Basis(h), z), g.Prod(z, g.Basis(h))) {
            panic("wedderburn: a class sum is not central")
        }
    }
    sums = append(sums, z)
}
if g.CenterDim() != len(sums) {
    panic("wedderburn: the center has the wrong dimension")
}
return sums
```

For an abelian group $G = C_{n_1} \times \dots \times C_{n_k}$ the ring $\mathbb{Q}[G]$ is commutative, so all its factors are fields. Each factor $K$ is spanned by the image of $G$, a finite subgroup of $K^\times$. This subgroup is cyclic (@prop:fab-field-cyclic), say of order $d$, so $K = \mathbb{Q}(\zeta)$ for a primitive $d$-th root of unity $\zeta \in K$. As $\Phi_d$ is irreducible (@thm:cycl-irreducible), $K \cong \mathbb{Q}(\zeta_d)$. Count the ring maps $\mathbb{Q}[G] \to \mathbb{C}$. They are the group maps $G \to \mathbb{C}^\times$, which send each generator of $C_{n_i}$ to an $n_i$-th root of unity. So they form a group isomorphic to $G$, and the maps with image of order $d$ are as many as the elements of order $d$. On the other side, each such map factors through one field $\mathbb{Q}(\zeta_d)$, which has $\varphi(d)$ embeddings in $\mathbb{C}$. So $\mathbb{Q}(\zeta_d)$ occurs $a_d$ times, where $a_d \varphi(d)$ is the number of elements of order $d$ in $G$.

::: algorithm alg:artw-blocks (Blocks of small group algebras) {lean="none: the proof needs the splitting of the rational group algebra of a cyclic group by cyclotomic polynomials, a long argument that is not in Lean yet"}
Input: an abelian group $G = C_{n_1} \times \dots \times C_{n_k}$, or $G = S_3$. Output: the factors of $\mathbb{Q}[G]$.

1. if $G$ is abelian: for each $d$, let $a_d$ be the number of elements of order $d$ divided by $\varphi(d)$, and return the factors $\mathbb{Q}(\zeta_d)^{a_d}$
2. if $G = S_3$: form $e_1 = \tfrac{1}{6} \sum_g g$, $e_2 = \tfrac{1}{6} \sum_g \operatorname{sgn}(g) g$ and $e_3 = 1 - e_1 - e_2$, and return the blocks $\mathbb{Q}[S_3] e_i$
3. check the result: for abelian $G$, $a_d$ is also the number of cyclic subgroups of order $d$, since each has $\varphi(d)$ generators; for $G = S_3$, the dimensions add up to $|G|$
:::

The function `AbelianQ` does step 1. For $C_3 \times C_3$ it returns $\mathbb{Q} \times \mathbb{Q}(\zeta_3)^4$, since $8$ elements have order $3$ and $\varphi(3) = 2$. For step 3 it counts the cyclic subgroups separately and compares the two sorted lists of degrees $\varphi(d)$. `CyclicQ` compares the sorted degrees with those from `Dims` of `examples/A6/semisimple`.

```go file=examples/A6/wedderburn/wedderburn.go region=abelian
order := 1
for _, n := range ns {
    order *= n
}
count := map[int]int{} // count[d] = the number of elements of order d
for x := range order {
    count[elemOrder(x, ns)]++
}
blocks := map[int]int{}
for d, c := range count {
    if c%phi(d) != 0 {
        panic("wedderburn: phi(d) does not divide the count")
    }
    blocks[d] = c / phi(d)
}
err := sameDegrees(degrees(blocks), degrees(cyclicSubgroups(ns)))
if err != nil {
    panic(err)
}
return blocks
```

The function `S3Blocks` does step 2. It checks that the $e_i$ are central orthogonal idempotents, and it finds the dimensions $1, 1, 4$ of the blocks as ranks:

```go file=examples/A6/wedderburn/wedderburn.go region=s3
e[0], e[1], e[2] = g.Zero(), g.Zero(), g.Basis(0)
for a, p := range g.Elems {
    e[0][a].SetFrac64(1, 6)
    e[1][a].SetFrac64(int64(sign(p)), 6)
}
for a := range e[2] {
    e[2][a].Sub(e[2][a], new(big.Rat).Add(e[0][a], e[1][a]))
}
total := 0
for i := range 3 {
    for j := range 3 {
        want := g.Zero()
        if i == j {
            want = e[i]
        }
        if !Equal(g.Prod(e[i], e[j]), want) {
            panic("wedderburn: the idempotents are not orthogonal")
        }
    }
    for h := range g.Elems {
        if !Equal(g.Prod(g.Basis(h), e[i]), g.Prod(e[i], g.Basis(h))) {
            panic("wedderburn: an idempotent is not central")
        }
    }
    dims[i] = g.LeftRank(e[i])
    total += dims[i]
}
if dims != [3]int{1, 1, 4} || total != g.Order() {
    panic("wedderburn: the blocks of Q[S_3] are not 1, 1, 4")
}
return e, dims
```

::: check chk:artw-group-algebras
1. Write $\mathbb{Q}[C_8]$ and $\mathbb{R}[C_8]$ as products of fields.
2. How many conjugacy classes does a group of order $10$ with $\mathbb{C}[G] \cong \mathbb{C}^2 \times M_2(\mathbb{C})^2$ have? Is $G$ abelian?
3. Why can no group of order $12$ have exactly $2$ conjugacy classes?
:::
