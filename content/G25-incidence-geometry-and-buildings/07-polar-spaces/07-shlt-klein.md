---
title: Two families and the Klein quadric
---

In the grid of @sec:shlt-opening the lines fall into two classes, the rows and the columns. Two rows do not meet, a row and a column meet in one point, and each point is on one line of each class. In this section we show that the same happens for the quadric $x_1 y_1 + \dots + x_n y_n$ in each dimension and over each field. Then we look at the case $n = 3$, the Klein quadric. Its points are the lines of a projective space of dimension $3$, and its two classes of planes are the points and the planes of that space.

## Perps in a nondegenerate space

We need some linear algebra first. A bilinear form $B$ on $V$ that is symmetric or alternating is nondegenerate if $0$ is the only vector that is orthogonal to all of $V$. For a subset $X$ of $V$ let $X^\perp$ be the set of the vectors $v$ with $B(x, v) = 0$ for all $x \in X$.

::: lemma lem:shlt-perp-dim (Dimensions of perps) {lean="none: this library has not stated it yet"}
Let $B$ be a nondegenerate symmetric or alternating bilinear form on a space $V$ of finite dimension $m$, and let $X$, $Y$ be subspaces. Then:

1. $\dim X^\perp = m - \dim X$;
2. $(X^\perp)^\perp = X$;
3. $(X \cap Y)^\perp = X^\perp + Y^\perp$.
:::

::: proof
1. Let $x_1, \dots, x_k$ be a basis of $X$. Then $X^\perp$ is the set of the solutions $v$ of the $k$ linear equations $B(x_i, v) = 0$. Suppose that $\sum_i c_i B(x_i, v) = 0$ for all $v$. Then $B(\sum_i c_i x_i, v) = 0$ for all $v$, so $\sum_i c_i x_i = 0$ and all $c_i$ are $0$. So the $k$ equations are independent, and their solutions form a subspace of dimension $m - k$.
2. Each $x \in X$ is orthogonal to each vector of $X^\perp$, so $X \subseteq (X^\perp)^\perp$. By part 1 both have the dimension $\dim X$.
3. A vector is orthogonal to $X^\perp + Y^\perp$ if and only if it is orthogonal to $X^\perp$ and to $Y^\perp$. By part 2 this gives $(X^\perp + Y^\perp)^\perp = X \cap Y$. We apply $\perp$ to both sides and use part 2 again.
:::

## Two families

In this part $F$ is a field, $n \ge 1$, and $Q = x_1 y_1 + \dots + x_n y_n$ on $V = F^{2n}$. Let $e_i$ and $f_i$ be the unit vectors of $x_i$ and $y_i$. Then $B(e_i, f_i) = 1$, and all other values of $B$ on the unit vectors are $0$. So a vector that is orthogonal to all unit vectors is $0$, and $B$ is nondegenerate. The subspaces $\langle e_1, \dots, e_n \rangle$ and $\langle f_1, \dots, f_n \rangle$ are totally singular of dimension $n$, and by part 3 of @lem:shlt-split, applied $n$ times, $n$ is the largest dimension of a totally singular subspace. Let $\mathcal{M}$ be the set of the totally singular subspaces of dimension $n$.

Let $n \ge 2$. By @thm:shlt-forms and @thm:shlt-maximal, the members of $\mathcal{M}$ are the maximal singular subspaces of the polar space of $Q$. Each totally singular subspace lies in a member of $\mathcal{M}$. For $n = 1$ the set $\mathcal{M}$ has the two members $\langle e_1 \rangle$ and $\langle f_1 \rangle$, and the only totally singular subspace of dimension $0$ is $0$. For $U \in \mathcal{M}$ we have $U \subseteq U^\perp$, since $U$ is totally singular, and $\dim U^\perp = n$ by @lem:shlt-perp-dim. So $U^\perp = U$.

For $U, U' \in \mathcal{M}$ let $c(U, U') = n - \dim(U \cap U')$. We call $U$ and $U'$ adjacent if $c(U, U') = 1$. In the grid, $c$ is $0$ for a line and itself, $1$ for a row and a column, and $2$ for two rows or two columns. The plan:

1. A totally singular subspace $K$ of dimension $n - 1$ lies in exactly two members of $\mathcal{M}$, because $K^\perp / K$ is a hyperbolic plane with two singular points.
2. If we go from a member of $\mathcal{M}$ to an adjacent one, the number $c$ to a fixed third member changes by exactly $1$.
3. Any two members of $\mathcal{M}$ are joined by a chain of adjacent members.
4. So the parity of $c(U_0, U)$ for a fixed $U_0$ divides $\mathcal{M}$ into two classes.

::: theorem thm:shlt-two-families (Two families of maximal subspaces) {lean="none: this library has not stated it yet"}
Let $F$ be a field, $n \ge 1$, and $Q = x_1 y_1 + \dots + x_n y_n$ on $F^{2n}$, with $\mathcal{M}$ and $c$ as above.

1. Each totally singular subspace of dimension $n - 1$ lies in exactly two members of $\mathcal{M}$.
2. The relation "$c(U, U')$ is even" is an equivalence relation on $\mathcal{M}$ with exactly two classes.
3. Each totally singular subspace of dimension $n - 1$ lies in one member of each class.
4. Two members $U$, $U'$ of $\mathcal{M}$ with $U \cap U' = 0$ are in the same class if and only if $n$ is even.
:::

::: proof
Step 1. Let $K$ be totally singular of dimension $n - 1$. By the remarks above, $K$ lies in a member $U_1$ of $\mathcal{M}$. Each member of $\mathcal{M}$ that contains $K$ lies in $K^\perp$, and $\dim K^\perp = n + 1$ by @lem:shlt-perp-dim. On the space $\bar{V} = K^\perp / K$ of dimension $2$ let $\bar{Q}(v + K) = Q(v)$. This is well defined, since $Q(v + k) = Q(v) + B(v, k) + Q(k) = Q(v)$ for $v \in K^\perp$ and $k \in K$. Its bilinear form is $\bar{B}(v + K, w + K) = B(v, w)$. If $v \in K^\perp$ and $B(v, K^\perp) = 0$, then $v \in (K^\perp)^\perp = K$. So $\bar{B}$ is nondegenerate. The members of $\mathcal{M}$ that contain $K$ correspond to the singular points of $\bar{V}$, by $U \mapsto U / K$. One of these points is $\langle \bar{u} \rangle = U_1 / K$. Choose $\bar{w}$ with $\bar{B}(\bar{u}, \bar{w}) = 1$, and replace $\bar{w}$ by $\bar{w} - \bar{Q}(\bar{w}) \bar{u}$. Then $\bar{Q}(\bar{w}) = 0$ and
$$ \bar{Q}(\alpha \bar{u} + \beta \bar{w}) = \alpha \beta. $$
So $\bar{V}$ has exactly two singular points, $\langle \bar{u} \rangle$ and $\langle \bar{w} \rangle$. This proves part 1.

Step 2. Let $U_1, U_2 \in \mathcal{M}$ be adjacent, let $K = U_1 \cap U_2$, and let $U' \in \mathcal{M}$. We show that $c(U_1, U')$ and $c(U_2, U')$ differ by exactly $1$. Let $J = K \cap U'$. Then $(U_i \cap U') \cap K = J$, and $K$ is a hyperplane of $U_i$. So the subspace $U_i \cap U'$ has the dimension $\dim J$ or $\dim J + 1$.

Suppose that both dimensions are $\dim J + 1$. Choose $p_i \in (U_i \cap U') \setminus K$ for $i = 1, 2$. Then $B(p_1, p_2) = 0$, since both lie in $U'$, and $B(p_2, K) = 0$, since both lie in $U_2$. So $p_2$ is orthogonal to $U_1 = K + \langle p_1 \rangle$. Then $U_1 + \langle p_2 \rangle$ is totally singular, since $Q(u + t p_2) = Q(u) + t B(u, p_2) + t^2 Q(p_2) = 0$ for $u \in U_1$. But $p_2 \notin U_1$, since $p_2 \notin K = U_1 \cap U_2$. This gives a totally singular subspace of dimension $n + 1$, which is impossible.

Suppose that both dimensions are $\dim J$. Then $U_1 \cap U' = J = U_2 \cap U'$. By @lem:shlt-perp-dim and $U'^\perp = U'$,
$$ (U' \cap K^\perp)^\perp = U' + K, \qquad \dim (U' + K) = n + (n - 1) - \dim J. $$
So $\dim (U' \cap K^\perp) = 2n - \dim(U' + K) = \dim J + 1$. Choose $u \in U' \cap K^\perp$ with $u \notin J$. Then $u \notin K$, since $u \in U'$. The subspace $K + \langle u \rangle$ is totally singular of dimension $n$, as in the last paragraph, and it contains $K$. By Step 1 it is $U_1$ or $U_2$. So $u \in U_i \cap U' = J$, which is false.

Step 3. Let $U, U' \in \mathcal{M}$ with $U \ne U'$. Choose $p \in U' \setminus U$. Since $p \notin U = U^\perp$, the linear map $B(p, \cdot)$ is not $0$ on $U$, and its kernel $H = U \cap p^\perp$ is a hyperplane of $U$. It contains $U \cap U'$, since $p \in U'$. The subspace $W = H + \langle p \rangle$ is totally singular of dimension $n$, and $W \cap U = H$, so $W$ is adjacent to $U$. Also $W \cap U'$ contains $(U \cap U') + \langle p \rangle$, so $c(W, U') < c(U, U')$. By induction on $c(U, U')$ there is a chain $U = W_0, W_1, \dots, W_k = U'$ in which $W_{i - 1}$ and $W_i$ are adjacent for each $i$.

Step 4. Fix $U_0 \in \mathcal{M}$ and let $\varepsilon(U) \in \{0, 1\}$ be the remainder of $c(U_0, U)$ modulo $2$. Let $U, U' \in \mathcal{M}$, with a chain $W_0, \dots, W_k$ from $U$ to $U'$ as in Step 3. By Step 2, the number $c(U, W_i)$ changes by $1$ at each step, and it begins with $c(U, U) = 0$. So $c(U, U') \equiv k \pmod 2$. In the same way $c(U_0, U') \equiv c(U_0, U) + k \pmod 2$. Together,
$$ c(U, U') \equiv \varepsilon(U) + \varepsilon(U') \pmod 2. $$
So $c(U, U')$ is even if and only if $\varepsilon(U) = \varepsilon(U')$. This is an equivalence relation with at most two classes. Each totally singular $K$ of dimension $n - 1$ lies in exactly two members $U_1, U_2$ of $\mathcal{M}$ by Step 1. They meet in $K$, so $c(U_1, U_2) = 1$ is odd, and $U_1$, $U_2$ are in different classes. A hyperplane of $U_0$ is such a $K$, so there are exactly two classes. This proves parts 2 and 3. For part 4, $c(U, U') = n$ if $U \cap U' = 0$.
:::

For $n \ge 2$ we call the two classes the **two families of maximal singular subspaces** of the polar space of $Q$. For the grid, $n = 2$. The two families are the rows and the columns, and two disjoint lines are in the same family, as part 4 says. The function `Families` of the program computes the classes from the rule of part 2. It returns an error if the rule does not give an equivalence relation:

```go file=examples/G25/polar/polar.go region=families
// Families splits the maximal subspaces m of a polar space of rank n over a field with q elements: class[i] is the
// parity of n - dim(m[0] ∩ m[i]). It returns an error if "n - dim(M ∩ M') is even" is not the relation "same class".
func Families(m [][]int, n, q int) ([]int, error) {
    class := make([]int, len(m))
    for i := range m {
        class[i] = (n - Dim(common(m[0], m[i]), q)) % 2
    }
    for i := range m {
        for j := range m {
            if ((n-Dim(common(m[i], m[j]), q))%2 == 0) != (class[i] == class[j]) {
                return nil, fmt.Errorf("the subspaces %d and %d break the rule", i, j)
            }
        }
    }
    return class, nil
}
```

The tests run it for $n = 2, 3$ over $\mathbb{F}_2$ and $\mathbb{F}_3$ and for $n = 4$ over $\mathbb{F}_2$. In each case the two classes have the same size, and each totally singular subspace of dimension $n - 1$ lies in one member of each class.

::: example ex:shlt-planes-meet (The planes of the quadric in $\mathbf{P}^5(\mathbb{F}_2)$)
Take $Q = x_1 y_1 + x_2 y_2 + x_3 y_3$ over $\mathbb{F}_2$. By @ex:shlt-count-examples there are $30$ singular planes, and the program finds two families of $15$ planes. Fix one plane $U$. Two different planes of the same family have an even $c$, so $c = 2$, and they meet in a point. Planes of different families have $c = 1$ or $c = 3$. So they meet in a line, or they are disjoint. The program finds that $14$ planes meet $U$ in a point, $7$ planes meet it in a line, and $8$ planes are disjoint from it. The number $7$ also follows from part 3: each of the $7$ lines of $U$ lies in exactly one plane of the other family.
:::

## The Klein correspondence

Now let $E = F^4$ with the unit vectors $e_1, \dots, e_4$. The lines of $\mathbf{P}^3(F) = \mathbf{P}(E)$ are the subspaces of dimension $2$ of $E$. We use the exterior square $\Lambda^2 E$. It has dimension $6$, with the basis $e_{ij} = e_i \wedge e_j$ for $i < j$ (@thm:wedge-basis). For a line $L = \langle u, v \rangle$ the vector
$$ u \wedge v = \sum_{i < j} (u_i v_j - u_j v_i) \, e_{ij} $$
is not $0$, and another basis of $L$ multiplies it by a nonzero number. So it gives a point $\kappa(L) = \langle u \wedge v \rangle$ of $\mathbf{P}(\Lambda^2 E)$. Its coordinates $x_{ij} = u_i v_j - u_j v_i$ are the Plücker coordinates of $L$, and $\kappa$ is one-to-one (@def:wedge-decomposable, @prop:wedge-subspace). On $\Lambda^2 E$ let
$$ Q(x) = x_{12} x_{34} - x_{13} x_{24} + x_{14} x_{23}. $$ {#eq:shlt-klein}
In the coordinates $x_{12}, -x_{13}, x_{14}$ and $x_{34}, x_{24}, x_{23}$ this is the form $x_1 y_1 + x_2 y_2 + x_3 y_3$. So @thm:shlt-two-families applies with $n = 3$. The polar space of $Q$ is the Klein quadric. It has rank $3$, and its maximal singular subspaces are planes. We call the map $\kappa$ the **Klein correspondence**.

Let $e_{1234} = e_1 \wedge e_2 \wedge e_3 \wedge e_4$, and let $B$ be the bilinear form of $Q$. We use the identity
$$ \omega \wedge \omega' = B(\omega, \omega') \, e_{1234} \qquad \text{for } \omega, \omega' \in \Lambda^2 E. $$ {#eq:shlt-wedge-form}
To prove it, we compute both sides for $\omega = \sum x_{ij} e_{ij}$ and $\omega' = \sum x'_{ij} e_{ij}$. By part 4 of @prop:wedge-product-rules, $e_{ij} \wedge e_{kl} = 0$ if $\{i, j\}$ and $\{k, l\}$ meet, and
$$ e_{12} \wedge e_{34} = e_{1234}, \qquad e_{13} \wedge e_{24} = -e_{1234}, \qquad e_{14} \wedge e_{23} = e_{1234}. $$
By part 2 of the same proposition, $e_{kl} \wedge e_{ij} = e_{ij} \wedge e_{kl}$. So the left side of @eq:shlt-wedge-form is
$$ \big( x_{12} x'_{34} + x_{34} x'_{12} - x_{13} x'_{24} - x_{24} x'_{13} + x_{14} x'_{23} + x_{23} x'_{14} \big) \, e_{1234}, $$
and the factor is $Q(\omega + \omega') - Q(\omega) - Q(\omega')$.

The next theorem translates meeting lines of $\mathbf{P}^3(F)$ into collinear points of the Klein quadric. @fig:shlt-klein shows its part 3. The lines through a point $p$ in a plane $W$ go to the points of one line of the quadric.

::: figure fig:shlt-klein {fig=g25-shlt-klein width=0.85}
A flat pencil and its image. Left: the lines $pa$, $pc$ and $pb$ go through the point $p$ and lie in the plane $W$, so they are members of $[p, W]$. Right: their images under $\kappa$ lie on one line of the Klein quadric, and $\kappa([p, W])$ is this whole line.
:::

::: theorem thm:shlt-klein (The Klein correspondence) {lean="none: this library has not stated it yet"}
Let $F$ be a field, $E = F^4$, and $Q$ as in @eq:shlt-klein.

1. The map $\kappa$ is a bijection from the lines of $\mathbf{P}^3(F)$ to the singular points of $Q$.
2. Two lines $L$ and $L'$ meet if and only if $B(\kappa(L), \kappa(L')) = 0$, that is, if and only if $\kappa(L)$ and $\kappa(L')$ are collinear in the Klein quadric.
3. For a point $p$ and a plane $W$ of $\mathbf{P}^3(F)$ with $p \in W$, let $[p, W]$ be the set of the lines $L$ with $p \in L \subseteq W$. The lines of the Klein quadric are the sets $\kappa([p, W])$.
4. Let the star $\mathrm{St}(p)$ be the set of the lines through a point $p$, and let the plane set $\mathrm{Pl}(W)$ be the set of the lines in a plane $W$. The singular planes of the Klein quadric are the sets $\kappa(\mathrm{St}(p))$ and $\kappa(\mathrm{Pl}(W))$. The two kinds are the two families.
:::

::: proof
1. By @thm:wedge-decomposable with $n = 4$, a vector $\omega \ne 0$ of $\Lambda^2 E$ has the form $u \wedge v$ if and only if $Q(\omega) = 0$. Here $u, v$ are independent by @thm:wedge-independence. So the image of $\kappa$ is the set of the singular points, and $\kappa$ is one-to-one.
2. Let $L = \langle u, v \rangle$ and $L' = \langle u', v' \rangle$. The lines meet if and only if $u, v, u', v'$ are dependent. By @thm:wedge-independence this holds if and only if $u \wedge v \wedge u' \wedge v' = 0$. By @eq:shlt-wedge-form and associativity this is $B(u \wedge v, u' \wedge v') \, e_{1234}$, and $e_{1234} \ne 0$. The second form of the statement is part 2 of @thm:shlt-forms.
3. We use the same letter for a vector and for the point that it spans. Let $W = \langle p, a, b \rangle$. The lines in $[p, W]$ are the lines $\langle p, s a + t b \rangle$, one for each point $\langle s a + t b \rangle$ of the line $\langle a, b \rangle$. Their images are the points $\langle p \wedge (s a + t b) \rangle = \langle s \, (p \wedge a) + t \, (p \wedge b) \rangle$. These are all the points of the subspace $\langle p \wedge a, p \wedge b \rangle$ of dimension $2$, which is totally singular. Conversely, a line of the Klein quadric contains two different points $\kappa(L)$ and $\kappa(L')$. By part 2 the lines $L$ and $L'$ meet in a point $p$, and they span a plane $W$. Then the line of the quadric is $\kappa([p, W])$, by the first part of this proof with $L = \langle p, a \rangle$ and $L' = \langle p, b \rangle$.
4. The map $a \mapsto p \wedge a$ is linear from $E$ to $\Lambda^2 E$, with the kernel $\langle p \rangle$ by @thm:wedge-independence. So its image is a subspace of dimension $3$. All its vectors have the form $p \wedge a$, so they are singular, and the image is $\kappa(\mathrm{St}(p))$ together with $0$. Let $W$ have the basis $w_1, w_2, w_3$, and extend it to a basis $w_1, \dots, w_4$ of $E$. The vectors $w_1 \wedge w_2$, $w_1 \wedge w_3$, $w_2 \wedge w_3$ are part of the basis of $\Lambda^2 E$ of @thm:wedge-basis for this basis, so they are independent. Each vector of their span is a 2-vector of $\Lambda^2 W$. By @thm:wedge-decomposable for $W$, with $n = 3$, it is decomposable, since there are no four indices in $\{1, 2, 3\}$. So this span of dimension $3$ is totally singular, and its points are the images of the lines in $W$. Conversely, let $T$ be a singular plane of the Klein quadric. It contains three points $\kappa(L_1)$, $\kappa(L_2)$, $\kappa(L_3)$ that do not lie on a line of the quadric. The lines $L_1, L_2, L_3$ meet in pairs, and they do not lie in one set $[p, W]$, by part 3. Let $p = L_1 \cap L_2$. If $p \in L_3$, then all three lie in $\mathrm{St}(p)$, and $T = \kappa(\mathrm{St}(p))$, since both are subspaces of dimension $3$ of $\Lambda^2 E$ that contain three independent vectors. If $p \notin L_3$, then $L_3$ meets $L_1$ and $L_2$ in two different points, so it lies in the plane $W = \langle L_1, L_2 \rangle$, and in the same way $T = \kappa(\mathrm{Pl}(W))$.

For the families we compute $c$. Two different stars $\mathrm{St}(p)$ and $\mathrm{St}(p')$ have the one common line $pp'$, and two different planes $\mathrm{Pl}(W)$ and $\mathrm{Pl}(W')$ have the one common line $W \cap W'$. So in both cases $c = 3 - 1 = 2$. A star $\mathrm{St}(p)$ and a plane $\mathrm{Pl}(W)$ have the common lines $[p, W]$ if $p \in W$, and no common line if $p \notin W$. So $c = 1$ or $c = 3$. By @thm:shlt-two-families the stars form one family and the planes the other.
:::

The function `Plucker` computes the coordinates $x_{ij}$, and `Klein` is the form @eq:shlt-klein. `Lines` lists the lines of $\mathbf{P}^3(\mathbb{F}_q)$, each with the basis in reduced echelon form:

```go file=examples/G25/polar/polar.go region=klein
// Lines returns the lines of P^3(F_q), each as the two rows of its reduced echelon basis.
func Lines(f Field) [][2][]int {
    var lines [][2][]int
    for _, piv := range [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}} {
        // the free places: after the pivot of the row, and not the pivot of the other row
        var free [][2]int
        for r := range 2 {
            for c := piv[r] + 1; c < 4; c++ {
                if c != piv[0] && c != piv[1] {
                    free = append(free, [2]int{r, c})
                }
            }
        }
        vals := make([]int, len(free))
        for {
            u, v := make([]int, 4), make([]int, 4)
            u[piv[0]], v[piv[1]] = 1, 1
            for i, fc := range free {
                if fc[0] == 0 {
                    u[fc[1]] = vals[i]
                } else {
                    v[fc[1]] = vals[i]
                }
            }
            lines = append(lines, [2][]int{u, v})
            i := len(vals) - 1
            for i >= 0 && vals[i] == f.Q-1 {
                vals[i] = 0
                i--
            }
            if i < 0 {
                break
            }
            vals[i]++
        }
    }
    return lines
}

// Plucker returns (p12, p13, p14, p23, p24, p34) with pij = u_i v_j - u_j v_i.
func Plucker(f Field, u, v []int) []int {
    var p []int
    for i := range 4 {
        for j := i + 1; j < 4; j++ {
            p = append(p, f.Add(f.Mul(u[i], v[j]), f.Neg(f.Mul(u[j], v[i]))))
        }
    }
    return p
}

// Klein is the quadratic form x12 x34 - x13 x24 + x14 x23 on F^6.
func Klein(f Field) Form {
    c := grid(6, 6)
    c[0][5], c[1][4], c[2][3] = 1, f.Neg(1), 1
    return Quadratic(f, c)
}
```

Over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_4$ the tests check parts 1, 2 and 4 of the theorem. Over $\mathbb{F}_2$ the Klein quadric has $35$ points and $30$ planes, and $\mathbf{P}^3(\mathbb{F}_2)$ has $35$ lines, $15$ points and $15$ planes. This is the agreement that we saw at the end of @sec:shlt-counts.

::: example ex:shlt-regulus (The lines that meet three skew lines)
Take the lines $L_1 = \langle e_1, e_2 \rangle$, $L_2 = \langle e_3, e_4 \rangle$ and $L_3 = \langle e_1 + e_3, e_2 + e_4 \rangle$ of $\mathbf{P}^3(F)$. Their images are
$$ \kappa(L_1) = \langle e_{12} \rangle, \qquad \kappa(L_2) = \langle e_{34} \rangle, \qquad \kappa(L_3) = \langle e_{12} + e_{14} - e_{23} + e_{34} \rangle, $$
since $(e_1 + e_3) \wedge (e_2 + e_4) = e_{12} + e_{14} + e_3 \wedge e_2 + e_{34}$. By @eq:shlt-wedge-form the value of $B$ on two of these vectors is the coefficient of $e_{1234}$ in their wedge. For each pair this is $1$, so the three lines are skew. A line $L$ with coordinates $x_{ij}$ meets all three if and only if
$$ x_{34} = 0, \qquad x_{12} = 0, \qquad x_{12} + x_{34} - x_{14} + x_{23} = 0. $$
So $x_{23} = x_{14}$, and $Q = 0$ becomes $x_{14}^2 = x_{13} x_{24}$. If $x_{13} \ne 0$ we scale to $x_{13} = 1$, and if $x_{13} = 0$, then $x_{14} = 0$. So the solutions are the points with $(x_{13}, x_{14}, x_{23}, x_{24}) = (s^2, st, st, t^2)$ for $(s : t) \in \mathbf{P}^1(F)$. These are the images of the lines
$$ M_{(s : t)} = \langle s e_1 + t e_2, \; s e_3 + t e_4 \rangle, $$
since $(s e_1 + t e_2) \wedge (s e_3 + t e_4) = s^2 e_{13} + st \, e_{14} + st \, e_{23} + t^2 e_{24}$. So exactly $|F| + 1$ lines meet $L_1$, $L_2$ and $L_3$ if $F$ is finite, and the program confirms this for $q = 2, 3, 4$. The points $(\alpha s, \alpha t, \beta s, \beta t)$ of these lines satisfy $x_1 x_4 = x_2 x_3$. With $u_1 = x_1$, $v_1 = x_4$, $u_2 = x_2$ and $v_2 = x_3$ this is the grid @eq:shlt-grid. The lines $M_{(s : t)}$ form one family of lines of the grid, and $L_1$, $L_2$, $L_3$ are in the other one.
:::

## The line space over a division ring

The geometry of the lines of $\mathbf{P}^3$ makes sense over a division ring $D$ as well, with no form at all. We follow Cameron [@cameronpps, Section 8.2]. Let $\mathbf{P}^3(D) = \mathbf{P}(D^4)$ for the right vector space $D^4$. It is a synthetic projective space of dimension $3$ (@prop:vebl-linear, @prop:vebl-linear-dimension). So two different planes meet in a line, a line that does not lie in a plane meets it in one point, and two lines in a plane meet, by @eq:vebl-dimension. The sets $[p, W]$, $\mathrm{St}(p)$ and $\mathrm{Pl}(W)$ are defined as in @thm:shlt-klein.

::: proposition prop:shlt-line-space (The line space) {lean="none: this library has not stated it yet"}
Let $D$ be a division ring. Take the lines of $\mathbf{P}^3(D)$ as points and the sets $[p, W]$ as lines. Then:

1. this is an axiomatic polar space, and two of its points are collinear if and only if the two lines of $\mathbf{P}^3(D)$ meet;
2. its singular subspaces are $\emptyset$, the sets $\{L\}$, the sets $[p, W]$, the sets $\mathrm{St}(p)$ and the sets $\mathrm{Pl}(W)$, and its rank is $3$;
3. each line $[p, W]$ lies in exactly two maximal singular subspaces, $\mathrm{St}(p)$ and $\mathrm{Pl}(W)$.
:::

::: proof
1. A set $[p, W]$ corresponds to the points of a line of $W$ that does not contain $p$, so it has at least three members. Two different lines $L$, $L'$ of $\mathbf{P}^3(D)$ lie in a common set $[p, W]$ only if they meet. Then $p = L \cap L'$ and $W = \langle L, L' \rangle$ are fixed by them, so the geometry is a partial linear space. If $L$ and $L'$ meet in $p$, they lie in $[p, \langle L, L' \rangle]$, so collinear means meeting.

For P2 let $L$ be a line of $\mathbf{P}^3(D)$ that is not in $[p, W]$. There are three cases.

- If $p \in L$, then $L$ meets all lines of $[p, W]$.
- If $p \notin L$ and $L \subseteq W$, then $L$ meets all lines of $[p, W]$, since they lie in the plane $W$.
- If $p \notin L$ and $L \not\subseteq W$, then $L$ meets $W$ in one point $z \ne p$. A line $K$ of $[p, W]$ lies in $W$, so it meets $L$ if and only if $z \in K$, that is, if and only if $K = pz$.

So $L$ meets one line of $[p, W]$ or all of them.

For P3, each line $L$ has a skew line: choose a basis $v_1, \dots, v_4$ of $D^4$ with $L = \langle v_1, v_2 \rangle$, and take $\langle v_3, v_4 \rangle$. There is a line $[p, W]$, so the geometry is an axiomatic polar space.

2. Each of the sets in the list is singular: its members meet in pairs, and with two members $L$, $L'$ it contains the set $[L \cap L', \langle L, L' \rangle]$. First we show a fact on three lines $L_1$, $L_2$, $L_3$ that meet in pairs and do not lie in one set $[p, W]$. Let $p = L_1 \cap L_2$ and $W = \langle L_1, L_2 \rangle$.

Case $p \in L_3$. Then $L_3 \not\subseteq W$. Let $L$ be a line that meets $L_1$, $L_2$ and $L_3$. If $p \notin L$, then $L$ meets $L_1$ and $L_2$ in two different points, so $L \subseteq W$. In the same way $L \subseteq \langle L_1, L_3 \rangle$. These two planes are different and both contain $L_1$, so $L = L_1$, against $p \notin L$. So each such $L$ is in $\mathrm{St}(p)$.

Case $p \notin L_3$. Then $L_3$ meets $L_1$ and $L_2$ in two different points, so $L_3 \subseteq W$, and the three lines are the sides of a triangle in $W$. A line $L \not\subseteq W$ meets $W$ in one point, and this point cannot be on all three sides. So each line that meets $L_1$, $L_2$ and $L_3$ is in $\mathrm{Pl}(W)$.

Now let $S$ be a singular subspace with at least two members. It contains two lines $L_1$, $L_2$ that meet in a point $p$, and so it contains $[p, W]$ with $W = \langle L_1, L_2 \rangle$. If $S = [p, W]$ we are done. Otherwise let $L_3 \in S \setminus [p, W]$. By the fact, $S \subseteq \mathrm{St}(p)$ or $S \subseteq \mathrm{Pl}(W)$.

Let $S \subseteq \mathrm{St}(p)$. Then $L_3$ goes through $p$, and $L_3 \not\subseteq W$, since $L_3 \notin [p, W]$. Let $K$ be a line through $p$. If $K = L_3$, then $K \in S$. Otherwise the plane $\langle K, L_3 \rangle$ meets $W$ in a line $K'$ through $p$, and $K' \ne L_3$. Here $K' \in [p, W] \subseteq S$, and $K \in [p, \langle K', L_3 \rangle] \subseteq S$. So $S = \mathrm{St}(p)$.

Let $S \subseteq \mathrm{Pl}(W)$, with $L_3 \subseteq W$ and $p \notin L_3$, and let $K$ be a line of $W$. If $p \in K$, then $K \in [p, W] \subseteq S$. Otherwise let $a = K \cap L_1$, so $a \ne p$, and let $r = L_2 \cap L_3$. Then $r \notin L_1$, since the three lines do not go through one point, so $a \ne r$. The set $S$ contains $[r, W]$, since $L_2, L_3 \in S$, and so it contains the line $ar$. Now $L_1$ and $ar$ are two members of $S$ through $a$, so $S$ contains $[a, W]$, and $K \in [a, W]$. So $S = \mathrm{Pl}(W)$.

So the list is complete. A chain of different nonempty singular subspaces has the form $\{L\} \subset [p, W] \subset T$ with $T = \mathrm{St}(p)$ or $T = \mathrm{Pl}(W)$, or it is a part of such a chain. No star lies in a set $\mathrm{Pl}(W')$ or in another star, and no set $\mathrm{Pl}(W)$ lies in a star or in another set $\mathrm{Pl}(W')$. So the rank is $3$.

3. By part 2 the maximal singular subspaces are the stars and the sets $\mathrm{Pl}(W)$. A star $\mathrm{St}(p')$ contains $[p, W]$ if and only if $p' = p$, and $\mathrm{Pl}(W')$ contains it if and only if $W' = W$.
:::

For a field, @thm:shlt-klein shows that this polar space is the Klein quadric. Cameron notes two facts [@cameronpps, Section 8.2]. A classical polar space, in the sense of @sec:shlt-classification, in which each line lies in exactly two planes is a hyperbolic quadric. For a division ring that is not commutative, the line space is one of the exceptional polar spaces of rank $3$ of @sec:shlt-classification. For a $D$ that is not isomorphic to its opposite ring he also gives a reason. The plane $\mathrm{St}(p)$ is a projective plane over $D$, and the plane $\mathrm{Pl}(W)$ is the dual of a projective plane over $D$, which is a plane over the opposite ring. If $D$ is not isomorphic to its opposite ring, then the polar space has planes that are not isomorphic, and this cannot happen in a classical polar space.

::: check chk:shlt-klein
1. Over $\mathbb{F}_2$, how many lines of $\mathbf{P}^3(\mathbb{F}_2)$ meet a given line $L$ in one point? Count it in $\mathbf{P}^3(\mathbb{F}_2)$, and then in the Klein quadric with @prop:shlt-residue and @ex:shlt-residue-grid.
2. Compute $B(e_{12}, e_{13})$ and $B(e_{12}, e_{34})$ from @eq:shlt-klein. Which lines of $\mathbf{P}^3(F)$ do the three vectors give, and which of them meet?
3. In @thm:shlt-two-families with $n = 1$, what are $\mathcal{M}$ and the two classes?
4. Over $\mathbb{F}_3$ the quadric $x_1 y_1 + x_2 y_2 + x_3 y_3$ has $80$ singular planes. How many of them meet a fixed singular plane $U$ in a line?
:::
