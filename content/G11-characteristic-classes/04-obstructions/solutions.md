---
title: Solutions
---

## Check yourself

::: answer chk:obst-mod-two

1. A section without zeros gives $e_2(E) = 0$, by part 5 of @prop:thsm-euler, which holds for $e_2$. But $e_2(E) = w_k(E) \neq 0$ by @prop:obst-top-class.
2. Orient $M$ and $TM$. Part 3 of @prop:thsm-euler gives $2 e(TM) = 0$, since $n$ is odd. The group $H^n(M; \mathbb{Z})$ has no torsion, so $e(TM) = 0$. Then $w_n(TM) = \rho \, e(TM) = 0$ by @prop:obst-top-class.
3. It is used to show that $S^n$ is connected, so that $H^0(S^n; \mathbb{Z}/2) = \mathbb{Z}/2$ and $p^*$ is onto. The space $\mathbb{R}P^0$ is a point, and $\gamma^1_0$ is the line $\mathbb{R}$ over it. Then $S(\gamma^1_0) = S^0$ has two points, $p^*$ is not onto, and $e_2(\gamma^1_0) = 0$, since the bundle has a section without zeros. Then $e_2 = \alpha$ is false, but $\alpha = 0$ in $H^1(\mathrm{pt})$, so the formula $e_2 = w_1$ still holds.
:::

::: answer chk:obst-obstruction

1. The proof uses $n \geq 2$ in four places. First, $[S^{n-1}] = \partial \iota_n$ generates $H_{n-1}(S^{n-1})$. Second, in @lem:obst-local-degree the boundary map of $(\mathbb{R}^n, \mathbb{R}^n \setminus 0)$ is injective in degree $n$. Third, the proof of @lem:obst-difference shows that the class $\mu$ generates $H_{n-1}(\partial W)$, and it uses that $S^{n-1}$ is path connected. Fourth, in Step 4 the Hopf degree theorem needs $n - 1 \geq 1$. For $n = 1$ the theorem is true for a simple reason. An oriented line bundle has a continuous choice of a positive unit vector in each fibre. So it has a section without zeros, and then $e(E) = 0$ by part 5 of @prop:thsm-euler. So both conditions always hold.
2. If $n = 1$, then $X$ is a discrete set, and we choose a nonzero vector in each fibre. If $n \geq 2$, then $X = X^{n-1}$. Give $E$ a metric, by @prop:clsp-cw-paracompact and @prop:clsp-metric. The construction of sections over $Q$ after @lem:obst-cells gives a unit section over $X^{n-1} = X$. That construction does not use the orientation.
3. The sphere $S^2$ is a CW complex of dimension $2$, so @thm:obst-sections gives a section without zeros. As in the example of plane bundles that are trivial in Section 4.4, the unit section $s$ and the vector $s^\perp$ form a frame, so $E$ is trivial.
:::

::: answer chk:obst-computing

1. By @prop:obst-index the Euler number is $-3$. So $E \cong E_f$ for a map $f$ of degree $-3$, with the orientation of $E$, by part 2 of @prop:clsp-over-s2 and @eq:obst-clutching. Without orientations, $E$ is also isomorphic to the bundle with the number $3$.
2. Here $\cup e = 0$, so $C^i = H^i(\mathbb{C}P^2)$ and $K^i = H^{i-1}(\mathbb{C}P^2)$. This gives $\mathbb{Z}$ in each of the degrees $0$ to $5$. The product $\mathbb{C}P^2 \times S^1$ has the same groups.
3. It is used in two places. First, @thm:coh-uct gives $H^2(M_g) \cong \operatorname{Hom}(H_2(M_g), \mathbb{Z})$ because $H_1(M_g)$ is free, so that $\sigma$ exists and $e(TM_g) = (2 - 2g) \sigma$. Second, the short exact sequences @eq:obst-sphere-split split because the groups $K^i$ are free, as subgroups of free groups of finite rank.
:::

## Exercises

::: solution exr:obst-top-sum
(a) By the Whitney formula, $w_{k+l}(E \oplus F) = \sum_{i + j = k + l} w_i(E) \, w_j(F)$. Since $w_i(E) = 0$ for $i > k$ and $w_j(F) = 0$ for $j > l$, only the term $i = k$, $j = l$ remains. The second way: by @prop:obst-top-class and part 4 of @prop:thsm-euler for $e_2$, $w_{k+l}(E \oplus F) = e_2(E \oplus F) = e_2(E) \cup e_2(F) = w_k(E) \, w_l(F)$.

(b) By (a) and $w_1(\gamma^1_n) = \alpha$, induction gives $w_m(m \gamma) = \alpha^m$. For $m \leq n$ this class is not $0$, by @thm:cup-projective. So $e_2(m \gamma) \neq 0$, and by part 5 of @prop:thsm-euler for $e_2$ there is no section without zeros. Let $m > n$. For $L \in \mathbb{R}P^n$ with a unit vector $v$, the vectors $v_l \, v$ for $l = 0, \dots, n$ do not depend on the sign of $v$, and they are not all $0$. So $L \mapsto (v_0 v, \dots, v_n v, 0, \dots, 0)$ is a section of $m \gamma$ without zeros.

(c) By @prop:obst-top-class, $w_n(E) = \rho \, e(E)$. The class $\rho [M]$ restricts to the nonzero element of $H_n(M, M \setminus x; \mathbb{Z}/2)$ at each point, so it is the fundamental class modulo $2$ of part 2 of @thm:pdual-fundamental-class. Reduction modulo $2$ commutes with evaluation, already on cochains. So $\langle w_n(E), [M] \rangle = \langle \rho \, e(E), \rho [M] \rangle = \rho \langle e(E), [M] \rangle$. Over $S^2$ the bundle $E_m$ of Section 4.5 has $w_2(E_m) = 0$ exactly if $m$ is even. An example is $TS^2$, with $m = 2$, in agreement with $w(TS^2) = 1$.
:::

::: solution exr:obst-antiholomorphic
(a) By the computation before @eq:obst-riemann, a field that is $p(z)$ in the chart $z$ is $q(w) = -w^2 \, p(1/w)$ in the chart $w$, for $w \neq 0$. With $p(z) = \bar{z}$,
$$ q(w) = -\frac{w^2}{\bar{w}} = -\frac{w^3}{|w|^2} . $$
Since $|q(w)| = |w|$, the field extends continuously by $q(0) = 0$. So $V$ is a continuous field with the two zeros $z = 0$ and $w = 0$. Both charts are positive, and their coordinate frames give oriented trivializations. On a circle round $0$ the map $z \mapsto \bar{z}$ has the degree $-1$, as in Section 4.5 for $\bar{\zeta}^{|m|}$. The map $-w^3/|w|^2$ has the degree $3$: the positive factor $1/|w|^2$ does not change $F/|F|$, and the factor $-1$ is a rotation, which is homotopic to the identity. So the indices are $-1$ and $3$. Their sum is $2 = \langle e(TS^2), [S^2] \rangle$, as @prop:obst-index requires.

(b) The function $p(z) = \bar{z}^m / (1 + |z|^2)^{m-1}$ is continuous on $\mathbb{C}$. For $w \neq 0$, with $1/\bar{w}^m = w^m / |w|^{2m}$,
$$ q(w) = -w^2 \frac{\bar{w}^{-m}}{(1 + |w|^{-2})^{m-1}} = -w^2 \cdot \frac{w^m}{|w|^{2m}} \cdot \frac{|w|^{2m-2}}{(1 + |w|^2)^{m-1}} = -\frac{w^{m+2}}{|w|^2 (1 + |w|^2)^{m-1}} . $$
So $|q(w)| = |w|^m / (1 + |w|^2)^{m-1}$, which goes to $0$ as $w \to 0$, since $m \geq 1$. So $V_m$ is continuous on $S^2$. Its zeros are $z = 0$ and $w = 0$. As in (a), the positive factors do not change the degrees, so the indices are $-m$ and $m + 2$. Their sum is $2$, as @prop:obst-index requires. For each $m$ these fields show that one zero can have each negative index, if the other zero takes the rest.
:::

::: solution exr:obst-rpn
(a) This is Step 1 of the proof of @prop:obst-top-class. The map $(L, v) \mapsto v$ is a continuous bijection onto $S^n$ with the continuous inverse $v \mapsto (\mathbb{R} v, v)$, and $p$ becomes $v \mapsto \mathbb{R} v$.

(b) All groups have the coefficients $\mathbb{Z}/2$. With $k = 1$ the sequence of @thm:thsm-gysin reads
$$ \cdots \to H^j(S^n) \xrightarrow{p_!} H^j(\mathbb{R}P^n) \xrightarrow{\cup e_2} H^{j+1}(\mathbb{R}P^n) \xrightarrow{p^*} H^{j+1}(S^n) \to \cdots . $$
For $j = 0$: both spaces are connected, so $p^* \colon H^0(\mathbb{R}P^n) \to H^0(S^n)$ is onto. Exactness gives $p_! = 0$ on $H^0(S^n)$, so $\cup e_2$ is injective on $H^0$. It is onto $H^1$, since $H^1(S^n) = 0$ for $n \geq 2$. For $1 \leq j \leq n - 2$ the outer groups $H^j(S^n)$ and $H^{j+1}(S^n)$ are $0$. So $\cup e_2 \colon H^j \to H^{j+1}$ is an isomorphism for $0 \leq j \leq n - 2$. Induction gives $H^j(\mathbb{R}P^n) = \mathbb{Z}/2 \cdot e_2^j$ for $0 \leq j \leq n - 1$.

For $j = n - 1$ the sequence has $H^{n-1}(S^n) = 0$ on the left, so $\cup e_2 \colon H^{n-1} \to H^n$ is injective, and $e_2^n \neq 0$. The sequence does not decide $H^n$ and the higher groups. By @prop:cell-rpn, $H_j(\mathbb{R}P^n; \mathbb{Z}) = 0$ for $j > n$. Also $H_n$ is $\mathbb{Z}$ for odd $n$ and $0$ for even $n$, and $H_{n-1}$ is $0$ for odd $n$ and $\mathbb{Z}/2$ for even $n$. So @thm:coh-uct with $\mathbb{Z}/2$ gives $H^n(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2$ in both cases, from $\operatorname{Hom}(\mathbb{Z}, \mathbb{Z}/2)$ or from $\operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}/2)$, and $H^j = 0$ for $j > n$. So $e_2^n$ spans $H^n$, and $e_2^{n+1} = 0$. The ring homomorphism $\mathbb{Z}/2[t] \to H^*(\mathbb{R}P^n)$ with $t \mapsto e_2$ is onto, with the kernel $(t^{n+1})$. This proves $H^*(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2[e_2]/(e_2^{n+1})$.

(c) The class $e_2$ spans $H^1(\mathbb{R}P^n; \mathbb{Z}/2) = \{ 0, \alpha \}$, so $e_2 = \alpha$. By part 4 of @prop:thsm-euler for $e_2$, the sum of $m$ copies of $\gamma$ has $e_2 = \alpha^m$, and this is not $0$ for $m \leq n$. By part 5, this sum has no section without zeros.
:::

::: solution exr:obst-circle-cpn
(a) For $l \geq 1$ the map $g_l[z_0 : \cdots : z_n] = [z_0^l : \cdots : z_n^l]$ is well defined and continuous. It maps $\mathbb{C}P^1 = \{ z_2 = \cdots = z_n = 0 \}$ to itself, and there it is the map of Section 4.5, of degree $l$. The class $h = e(\gamma^*)$ of $\mathbb{C}P^n$ restricts to the class $h$ of $\mathbb{C}P^1$, by part 1 of @prop:thsm-euler. The restriction $H^2(\mathbb{C}P^n) \to H^2(\mathbb{C}P^1)$ is an isomorphism, by @thm:cup-projective. So, as in Section 4.5, $g_l^* h = l h$. For $k \geq 1$ take $E = g_k^* \gamma^*$, for $k \leq -1$ take $E = g_{|k|}^* \gamma$, since $e(\gamma) = -h$ by @eq:thsm-gamma, and for $k = 0$ take $\varepsilon^2$. Part 1 of @prop:thsm-euler gives $e(E) = k h$.

(b) The group $H^{2j}(\mathbb{C}P^n)$ is $\mathbb{Z}$ with the generator $h^j$ for $0 \leq j \leq n$, and the odd groups are $0$. So $\cup e$ is the multiplication by $k$ from $H^{2j}$ to $H^{2j+2}$ for $0 \leq j \leq n - 1$, and it is $0$ in all other degrees. In @eq:obst-sphere-split:

- $C^0 = \mathbb{Z}$, $C^{2j} = \mathbb{Z}/k$ for $1 \leq j \leq n$, and $C^i = 0$ for odd $i$ and for $i > 2n$;
- $K^{2j+1} = \ker(k \colon H^{2j} \to H^{2j+2}) = 0$ for $0 \leq j \leq n - 1$, $K^{2n+1} = H^{2n}(\mathbb{C}P^n) = \mathbb{Z}$, and $K^i = 0$ for even $i$.

The groups $H^j(\mathbb{C}P^n)$ are free, so $H^i(S(E)) \cong C^i \oplus K^i$. This gives the groups of (b). For $k = 0$ all maps are $0$, $C^{2j} = \mathbb{Z}$ for $0 \leq j \leq n$ and $K^{2j+1} = \mathbb{Z}$ for $0 \leq j \leq n$. So each group $H^i(S(E))$ with $0 \leq i \leq 2n + 1$ is $\mathbb{Z}$, as for $\mathbb{C}P^n \times S^1$.

(c) Since $K^{2j} = 0$, the map $p^* \colon H^{2j}(\mathbb{C}P^n) \to H^{2j}(S(E))$ is onto. So $p^*(h^j) = x^j$ generates $H^{2j}(S(E))$. By exactness of the Gysin sequence, $p^*$ is $0$ on the image of $\cup e$, so $k x = p^*(k h) = p^*(e(E)) = 0$. Also $x^{n+1} = p^*(h^{n+1}) = 0$, since $H^{2n+2}(\mathbb{C}P^n) = 0$.

(d) The program builds the ranks $1, 0, 1, 0, 1, 0, 1$ of $H^*(\mathbb{C}P^3)$ and the $1 \times 1$ matrices $k$ of $\cup e$. Its second loop is used in @exr:obst-s2xs2.

```go file=examples/G11/gysin/cmd/circles/main.go region=table
func main() {
    fmt.Println("over CP^3, e = k h; H^0 to H^7")
    for _, k := range []int{0, 1, 2, 6} {
        b := gysin.Bundle{Ranks: []int{1, 0, 1, 0, 1, 0, 1}, K: 2,
            Cup: map[int][][]int{0: {{k}}, 2: {{k}}, 4: {{k}}}}
        fmt.Printf("k = %d:         %s\n", k, row(b.SphereBundle()))
    }
    fmt.Println("over S^2 x S^2, e = a x + b y; H^0 to H^5")
    for _, ab := range [][2]int{{0, 0}, {1, 0}, {2, 0}, {1, 1}, {2, 4}, {6, 9}, {0, 5}} {
        a, b := ab[0], ab[1]
        bd := gysin.Bundle{Ranks: []int{1, 0, 2, 0, 1}, K: 2,
            Cup: map[int][][]int{0: {{a}, {b}}, 2: {{b, a}}}}
        fmt.Printf("a = %d, b = %d:  %s\n", a, b, row(bd.SphereBundle()))
    }
}
```

The command `go run ./G11/gysin/cmd/circles`, in the folder `examples`, prints:

```text
over CP^3, e = k h; H^0 to H^7
k = 0:         Z         Z         Z         Z         Z         Z         Z         Z
k = 1:         Z         0         0         0         0         0         0         Z
k = 2:         Z         0         Z/2       0         Z/2       0         Z/2       Z
k = 6:         Z         0         Z/6       0         Z/6       0         Z/6       Z
over S^2 x S^2, e = a x + b y; H^0 to H^5
a = 0, b = 0:  Z         Z         Z^2       Z^2       Z         Z
a = 1, b = 0:  Z         0         Z         Z         0         Z
a = 2, b = 0:  Z         0         Z + Z/2   Z         Z/2       Z
a = 1, b = 1:  Z         0         Z         Z         0         Z
a = 2, b = 4:  Z         0         Z + Z/2   Z         Z/2       Z
a = 6, b = 9:  Z         0         Z + Z/3   Z         Z/3       Z
a = 0, b = 5:  Z         0         Z + Z/5   Z         Z/5       Z
```

The first four rows agree with (b). For $k = \pm 1$ we get the groups of $S^7$. For $\gamma$, with $k = -1$, the space $S(\gamma)$ is $S^7$, by Section 3.5.
:::

::: solution exr:obst-circle-surface
(a) The groups of $M_g$ are $\mathbb{Z}$, $\mathbb{Z}^{2g}$ and $\mathbb{Z}$, and $e(E) = m \sigma$. The map $\cup e$ is the multiplication by $m$ from $H^0$ to $H^2$, and $0$ in all other degrees. In @eq:obst-sphere-split, $C^0 = \mathbb{Z}$, $C^1 = \mathbb{Z}^{2g}$, $C^2 = \mathbb{Z}/m$ and $C^3 = 0$. Also $K^0 = 0$, $K^1 = \ker(m \colon \mathbb{Z} \to \mathbb{Z})$, $K^2 = H^1(M_g) = \mathbb{Z}^{2g}$ and $K^3 = H^2(M_g) = \mathbb{Z}$. The groups of $M_g$ are free, so $H^i(S(E)) \cong C^i \oplus K^i$. For $m \neq 0$, $K^1 = 0$, and we get $\mathbb{Z}$, $\mathbb{Z}^{2g}$, $\mathbb{Z}^{2g} \oplus \mathbb{Z}/m$, $\mathbb{Z}$. For $m = 0$, $K^1 = \mathbb{Z}$ and $C^2 = \mathbb{Z}$, and we get $\mathbb{Z}$, $\mathbb{Z}^{2g+1}$, $\mathbb{Z}^{2g+1}$, $\mathbb{Z}$.

(b) If $m = 0$, then $e(E) = 0$, and $M_g$ is a CW complex of dimension $2$, by @prop:cell-surfaces. By @thm:obst-sections, $E$ has a section $s$ without zeros. With a metric, $s / |s|$ and the unit vector orthogonal to it on the positive side form a frame. This is the example of plane bundles that are trivial in Section 4.4. So $E \cong \varepsilon^2$ and $S(E) \cong M_g \times S^1$, whose groups are those of (a) for $m = 0$. For $m \neq 0$ the group $H^1(S(E)) = \mathbb{Z}^{2g}$ has the rank $2g$, and not $2g + 1$. So $S(E)$ has the groups of $M_g \times S^1$ exactly if $m = 0$. For $m = 2 - 2g$ and $g \neq 1$ the groups of (a) are those of $S(TM_g)$ in Section 4.5. For $g = 1$ both give the torus of dimension $3$.

(c) Since $K^1 = 0$ and $C^1 = H^1(M_g)$, the map $p^*$ in @eq:obst-sphere-split is an isomorphism $H^1(M_g) \to H^1(S(E))$. In degree $2$, $p^*$ maps $C^2 = \mathbb{Z}/m$ injectively into $H^2(S(E))$, and the class of $\sigma$ generates $C^2$. So $p^* \sigma$ has the order $|m|$.
:::

::: solution exr:obst-stable-mod-two
(a) Both maps have the derivatives $\operatorname{diag}(1, -1)$ and $I$, and both fix the vector $\mathbf{e}_1$. The group acts freely and properly discontinuously, so $K$ is a smooth surface, and the constant field $\mathbf{e}_1$ gives a smooth field on $K$ without zeros. It has no zeros, so the sum of its indices is $0$, and $\chi(K) = 0$ by @thm:oint-poincare-hopf. The space $K$ is the Klein bottle, and the field shows that $e_2(TK) = 0$ and $w_2(TK) = 0$.

(b) By @prop:cell-rpn, $\mathbb{R}P^n$ has one cell in each dimension from $0$ to $n$, so $\chi(\mathbb{R}P^n) = \sum_{j=0}^n (-1)^j = 1$ for even $n$. By @cor:obst-top-number, $\langle w_n(T\mathbb{R}P^n), [\mathbb{R}P^n] \rangle = 1$, so $e_2(T\mathbb{R}P^n) = w_n(T\mathbb{R}P^n) \neq 0$. By part 5 of @prop:thsm-euler for $e_2$, each tangent field has a zero. By @lem:obst-mod-two-zeros, a transverse field has $\langle e_2, [\mathbb{R}P^n] \rangle = 1$ zeros modulo $2$, that is, an odd number. This agrees with @prop:swhc-projective: $w_n(T\mathbb{R}P^n) = \binom{n+1}{n} \alpha^n = (n + 1) \alpha^n = \alpha^n$.

(c) The Whitney formula and $w(\varepsilon^1) = 1$ give $w(E) = w(E \oplus \varepsilon^1) = w(TM \oplus \varepsilon^1) = w(TM)$. So $w_n(E) = w_n(TM)$, and $\langle w_n(TM), [M] \rangle = \chi(M) \bmod 2 = 1$ by @cor:obst-top-number. So $e_2(E) = w_n(E) \neq 0$, and $E$ has no section without zeros. The Euler class gives nothing here. We have $e(E \oplus \varepsilon^1) = 0$ for every $E$, and @exr:thsm-stable shows that $E \oplus \varepsilon^1$ does not determine $e(E)$.
:::

::: solution exr:obst-odd-rank
(a) The space $X$ is a closed manifold, so it is a base. Let $L_1 = \mathrm{pr}_1^* \gamma$ and $L_2 = \mathrm{pr}_2^* \gamma$. By naturality, $w_1(L_1) = a$ and $w_1(L_2) = b$. By @prop:swhc-line-bundles, $w_1(L_1 \otimes L_2) = a + b$. The Whitney formula gives $w_1(E) = a + b + (a + b) = 0$. By @prop:swhc-orientable, $E$ is orientable.

(b) The Whitney formula gives $w(E) = (1 + a)(1 + b)(1 + a + b)$. Its part of degree $3$ is $a b (a + b) = a^2 b + a b^2$. By @cor:swhc-kunneth with the field $\mathbb{Z}/2$ and $F = \mathbb{R}P^2$, and the basis $1, \alpha, \alpha^2$ of $H^*(\mathbb{R}P^2)$ from @thm:cup-projective, the classes $a^i b^j$ with $0 \leq i, j \leq 2$ form a basis of $H^*(X; \mathbb{Z}/2)$. So $a^2 b + a b^2 \neq 0$.

(c) By @prop:obst-top-class, $\rho \, e(E) = w_3(E) \neq 0$, so $e(E) \neq 0$. The rank $3$ is odd, so $2 e(E) = 0$ by part 3 of @prop:thsm-euler. By part 5, $E$ has no section without zeros. So $H^3(X; \mathbb{Z})$ has an element of order $2$, and the Euler class can be such an element.
:::

::: solution exr:obst-low-dim
(a) Give $E$ a metric, by @prop:clsp-cw-paracompact and @prop:clsp-metric. If $r = 1$, then $d = 0$, $X$ is discrete, and a nonzero vector in each fibre is a section without zeros. If $r \geq 2$, then $X = X^{r-1}$, and the construction of sections over $Q$ after @lem:obst-cells, with $n = r$, gives a unit section $s$ over $X$. It does not use an orientation. The orthogonal complement of $s$ is a bundle $E_1$ of rank $r - 1$ with $E \cong E_1 \oplus \varepsilon^1$, by part 3 of @prop:clsp-metric. If $r - 1 > d$, apply the same argument to $E_1$. After $r - d$ steps we get $E \cong E' \oplus \varepsilon^{r-d}$ with $E'$ of rank $d$.

(b) The sphere $S^2$ is a CW complex of dimension $2 < k$. By (a), $E \cong E' \oplus \varepsilon^{k-2}$ with $E'$ of rank $2$. By part 2 of @prop:clsp-over-s2, $E'$ is orientable. With an orientation, $E' \cong E_f$ for a clutching map $f$ of some degree $m$, as Section 4.5 explains, and $E_f = E_m$ has the Euler number $m$ by @eq:obst-clutching.

(c) The Whitney formula and $w(\varepsilon^{k-2}) = 1$ give $w_2(E_m \oplus \varepsilon^{k-2}) = w_2(E_m)$. By @prop:obst-top-class, $w_2(E_m) = \rho \, e(E_m) = m \, \rho \sigma$, where $\rho \sigma$ is the nonzero element of $H^2(S^2; \mathbb{Z}/2)$. So if $m - m'$ is odd, the two bundles have different classes $w_2$, and they are not isomorphic. Now let $m - m'$ be even. By @thm:swhc-w2, an oriented bundle of rank $k \geq 3$ over $S^2 = (S^2)^2$ is trivial exactly if $w_2 = 0$. So for even $m$, $E_m \oplus \varepsilon^{k-2}$ is trivial. By part 2 of @prop:clsp-over-s2 there are only two oriented bundles of rank $k$. All $E_m \oplus \varepsilon^{k-2}$ with odd $m$ are not trivial, so they are all the other one. So the bundles are isomorphic exactly if $m - m'$ is even. For $TS^2 \oplus \varepsilon^1 = E_2 \oplus \varepsilon^1$ this gives the trivial bundle, as part 4 of @prop:clsp-over-s2 says.
:::

::: solution exr:obst-linear-forms
(a) The vector $\ell(v) v$ does not change if we replace $v$ by $-v$, so $s_\ell$ is well defined. Let $L_0 = \mathbb{R} v_0$, and use the chart $u \mapsto \mathbb{R}(v_0 + u)$ on $v_0^\perp$, with the frame $f(u) = v_0 + u$ of $\gamma$. Since $u \perp v_0$, $|f(u)|^2 = 1 + |u|^2$, and the unit vector is $f / |f|$. So
$$ s_\ell(\mathbb{R}(v_0 + u)) = \frac{\ell(v_0 + u)}{1 + |u|^2} \, f(u) , $$
and the coordinate of $s_\ell$ is smooth. The section $s$ is $0$ at $L$ exactly if $\ell_i(v) = 0$ for $i = 1, \dots, m$, that is, if $v_{n-m+1} = \cdots = v_n = 0$. These lines form the subspace $\mathbb{R}P^{n-m}$.

(b) Let $L_0 = \mathbb{R} v_0$ be a zero. Then $\ell_i(v_0) = 0$, and in the chart and the frame of (a), repeated $m$ times, the section is
$$ \sigma(u) = \frac{1}{1 + |u|^2} \bigl( \ell_1(u), \dots, \ell_m(u) \bigr) . $$
Its derivative at $u = 0$ is $u \mapsto (\ell_1(u), \dots, \ell_m(u))$ on $v_0^\perp$. The vectors $\mathbf{e}_{n-m+1}, \dots, \mathbf{e}_n$ lie in $v_0^\perp$, and $\ell_i(\mathbf{e}_{n-m+j})$ is $1$ for $i = j$ and $0$ otherwise. So the derivative is onto, and $s$ is transverse to the zero section.

(c) By @lem:obst-mod-two-zeros, $e_2(m \gamma) \frown [\mathbb{R}P^n] = i_* [\mathbb{R}P^{n-m}]$ in $H_{n-m}(\mathbb{R}P^n; \mathbb{Z}/2)$. This class is not $0$. Indeed, let $\beta$ be the generator of $H^1(\mathbb{R}P^{n-m}; \mathbb{Z}/2)$ and $\alpha$ that of $\mathbb{R}P^n$. Then $i^* \alpha = \beta$, since $\gamma$ restricts to the tautological bundle of $\mathbb{R}P^{n-m}$. By part 1 of @prop:pdual-cap-cup,
$$ \langle \alpha^{n-m}, i_* [\mathbb{R}P^{n-m}] \rangle = \langle \beta^{n-m}, [\mathbb{R}P^{n-m}] \rangle = 1 , $$
because $\beta^{n-m}$ is the nonzero element of $H^{n-m}(\mathbb{R}P^{n-m}; \mathbb{Z}/2)$ by @thm:cup-projective. Evaluation on the nonzero class of part 2 of @thm:pdual-fundamental-class is an isomorphism $H^{n-m} \to \mathbb{Z}/2$, by @thm:coh-uct over the field $\mathbb{Z}/2$. So $w_m(m \gamma) = e_2(m \gamma) \neq 0$, by @prop:obst-top-class. For $m = n$ the zero set is $\mathbb{R}P^0$, one point $\mathbb{R} \mathbf{e}_0$, so $\langle w_n(n \gamma), [\mathbb{R}P^n] \rangle = 1$. The Whitney formula gives $w(m \gamma) = (1 + \alpha)^m$, with the top class $\alpha^m$, which agrees.
:::

::: solution exr:obst-s2xs2
(a) By @cor:swhc-kunneth with $R = \mathbb{Z}$ and $F = S^2$, the group $H^*(S^2 \times S^2)$ is free with the basis $1, x, y, x y$, in the degrees $0, 2, 2, 4$. Also $x^2 = \mathrm{pr}_1^*(\sigma^2) = 0$ and $y^2 = 0$. The map $\cup e$ is $1 \mapsto a x + b y$ from $H^0$ to $H^2$, with the matrix $\binom{a}{b}$, and $x \mapsto b \, x y$, $y \mapsto a \, x y$ from $H^2$ to $H^4$, with the matrix $(b \ \ a)$. Both matrices have the Smith normal form $d$, if $(a, b) \neq (0, 0)$. By @eq:obst-sphere-split, $H^i(S(E)) \cong C^i \oplus K^i$:

| $i$ | $C^i$ | $K^i$ | $H^i(S(E))$ |
| --- | --- | --- | --- |
| $0$ | $\mathbb{Z}$ | $0$ | $\mathbb{Z}$ |
| $1$ | $0$ | $\ker \binom{a}{b} = 0$ | $0$ |
| $2$ | $\mathbb{Z}^2 / \mathbb{Z}(a, b) \cong \mathbb{Z} \oplus \mathbb{Z}/d$ | $0$ | $\mathbb{Z} \oplus \mathbb{Z}/d$ |
| $3$ | $0$ | $\ker (b \ \ a) \cong \mathbb{Z}$ | $\mathbb{Z}$ |
| $4$ | $\mathbb{Z} / d \mathbb{Z}$ | $0$ | $\mathbb{Z}/d$ |
| $5$ | $0$ | $H^4 = \mathbb{Z}$ | $\mathbb{Z}$ |

For $(a, b) = (0, 0)$ all maps are $0$, and the groups are $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}^2, \mathbb{Z}, \mathbb{Z}$, as for $S^2 \times S^2 \times S^1$.

(b) By exactness, $p^* \circ (\cup e) = 0$, so $p^*(a x + b y) = a x' + b y' = 0$. The map $p^*$ is a ring homomorphism, so $x'^2 = p^*(x^2) = 0$ and $y'^2 = 0$. In degree $4$, $K^4 = 0$, so $p^* \colon H^4(S^2 \times S^2) \to H^4(S(E))$ is onto, and $x' y' = p^*(x y)$ generates $H^4(S(E)) \cong \mathbb{Z}/d$.

(c) Let $E = \mathrm{pr}_1^* E_f$, with the bundle $E_f$ of Section 4.5 for $m = a$. By part 1 of @prop:thsm-euler and @eq:obst-clutching, $e(E) = \mathrm{pr}_1^*(a \sigma) = a x$. The same with $\mathrm{pr}_2$ gives $b y$. The formula of (a) holds for each bundle with $e(E) = a x + b y$.

The second part of the output of the program in the solution of @exr:obst-circle-cpn lists the groups for seven pairs $(a, b)$. Each row agrees with (a), with $d = \gcd(a, b)$, and the test `TestS2xS2` of the package checks three of the rows. For $d = 1$ the space $S(E)$ has the groups of $S^2 \times S^3$.
:::

::: solution exr:obst-self-intersection
(a) Let $\pi \colon E \to M$ be the projection, and identify $M$ with the zero section. At a point $0_b$ the tangent space of $E$ is $E_b \oplus T_bM$. Here $E_b$ is the tangent space of the fibre, that is, the vertical vectors, and $T_bM$ is the tangent space of the zero section. So the vertical vectors form a normal bundle $\nu$ of $M$ in $E$, and the identity map $\nu_{0_b} = E_b$ is an isomorphism $\nu \cong E$ of bundles over $M$. Orient $\nu$ by this isomorphism. By the choice of the orientation of the total space, a positive basis of $\nu_{0_b}$ followed by a positive basis of $T_bM$ is positive. So the rule @eq:thsm-normal-first gives $M$ its own orientation, and $M \cdot M = \langle e(\nu), [M] \rangle = \langle e(E), [M] \rangle$. For $\gamma$ over $\mathbb{C}P^1$, with the complex orientations, the two orders of the factors give the same orientation, since both factors have an even dimension. So @eq:thsm-gamma gives $M \cdot M = -1$, as in Section 3.6.

(b) Let $z^{(d)} = (z_0^d, z_1^d, z_2^d)$. The fibre of $L_d$ at $[z]$ is the dual of the line $\mathbb{C} z^{(d)}$. If we replace $z$ by $\lambda z$, both $z^{(d)}$ and $F(z)$ are multiplied by $\lambda^d$, so $s_F$ is well defined. In the chart $z_2 = 1$ the map $(z_0, z_1) \mapsto (z_0^d, z_1^d, 1)$ is a smooth complex frame of $g_d^* \gamma$. In the dual frame, $s_F$ has the coordinate
$$ \sigma(z_0, z_1) = z_0^d + z_1^d + 1 . $$
This is holomorphic, with the complex derivative $(u, v) \mapsto d z_0^{d-1} u + d z_1^{d-1} v$. This linear map is onto $\mathbb{C}$ unless $z_0 = z_1 = 0$, and there $\sigma = 1 \neq 0$. So $s_F$ is transverse to the zero section in this chart. The polynomial $F$ is symmetric in $z_0, z_1, z_2$, so the same holds in the charts $z_0 = 1$ and $z_1 = 1$.

(c) Let $i$ be the inclusion of $C$. By part 2 of @thm:thsm-zeros, $ds$ is an isomorphism $\nu_C \to L_d|_C$ that preserves the orientations. So $e(\nu_C) = i^* e(L_d)$ by parts 1 and 2 of @prop:thsm-euler. By Section 4.5, $g_d^* h = d h$, so $e(L_d) = d h$ by part 1 of @prop:thsm-euler. By part 3 of @thm:thsm-zeros, $i_*[C] = e(L_d) \frown [\mathbb{C}P^2]$. With part 2 of @prop:pdual-cap-cup and (c) of @exr:thsm-hyperplane,
$$ C \cdot C = \langle i^* e(L_d), [C] \rangle = \langle e(L_d), e(L_d) \frown [\mathbb{C}P^2] \rangle = \langle (d h)^2, [\mathbb{C}P^2] \rangle = d^2 . $$
For $d = 1$, $C$ is the line $z_0 + z_1 + z_2 = 0$. A linear change of the coordinates maps it to the line $S$ of Section 3.6, and $C \cdot C = 1 = S \cdot S$.
:::

::: solution exr:obst-one-zero
(a) Let $Q = M^{n-1}$. Give $E$ a metric. The construction of sections over $Q$ after @lem:obst-cells gives a unit section $s$ over $Q$. On the one $n$-cell $\alpha$ take the cone $g_\alpha(x) = |x| \, f_\alpha(x/|x|)$ for $x \neq 0$ and $g_\alpha(0) = 0$. @lem:obst-cells with $A = Q$ and $Y = M$ gives a section $\bar{s}$ over $M$. On $Q$ it has no zeros. On the open cell, $\bar{s}(\Phi_\alpha(x))$ corresponds to $g_\alpha(x)$ under a linear isomorphism of the fibre, so its only zero is at $x = 0$.

(b) The section $\bar{s}$ is continuous with one zero, at $z = \Phi_\alpha(0)$. By @prop:obst-index, $\operatorname{ind}_z(\bar{s}) = \langle e(E), [M] \rangle = m$.

(c) Write $j_* \colon H_n(M) \to H_n(M, Q)$. By @lem:cell-skeleta, $H_n(M, Q)$ is free with the basis $e_\alpha$, and $H_n(Q) = 0$. So $j_*$ is injective, by the exact sequence of the pair. By part 1 of @thm:pdual-fundamental-class, $H_n(M) \cong \mathbb{Z}$ with the generator $[M]$. So $j_*[M] = c \, e_\alpha$ with $c \neq 0$. Then $c \, \partial e_\alpha = \partial j_* [M] = 0$ in $H_{n-1}(Q)$. This group is a subgroup of the free group $H_{n-1}(Q, M^{n-2})$, by @lem:cell-skeleta, so it has no torsion, and $\partial e_\alpha = 0$. So $e_\alpha$ lies in the image of $j_*$, and $c = \pm 1$. Now @eq:obst-obstruction-euler and @eq:obst-obstruction-cells give
$$ m = \langle e(E), [M] \rangle = \langle j^* o(s), [M] \rangle = \langle o(s), j_*[M] \rangle = \pm \langle o(s), e_\alpha \rangle = \pm \epsilon_n \deg f_\alpha . $$
So $|\deg f_\alpha| = |m|$. The index of the one zero and the degree of the section on the boundary of the cell agree up to sign. For $TM_g$ the number is $|2 - 2g|$.
:::

::: solution exr:obst-cp2-split
Give $T\mathbb{C}P^2$ a metric. A subbundle $A$ then has the orthogonal complement $B$, and $T\mathbb{C}P^2 \cong A \oplus B$. Orient $\mathbb{C}P^2$ as a complex manifold. By @thm:thsm-tangent, $\langle e(T\mathbb{C}P^2), [\mathbb{C}P^2] \rangle = \chi(\mathbb{C}P^2) = 3$, since the groups of $\mathbb{C}P^2$ are $\mathbb{Z}, 0, \mathbb{Z}, 0, \mathbb{Z}$.

*Rank $1$ or $3$.* Then $A$ or $B$ is a line bundle. By @thm:cup-projective, $H^1(\mathbb{C}P^2; \mathbb{Z}/2) = 0$, so the line bundle is trivial by @prop:swhc-line-bundles. So $T\mathbb{C}P^2$ has a section without zeros, and $e(T\mathbb{C}P^2) = 0$ by part 5 of @prop:thsm-euler. This contradicts the number $3$.

*Rank $2$.* Then $A$ and $B$ have the rank $2$. Their classes $w_1$ lie in $H^1(\mathbb{C}P^2; \mathbb{Z}/2) = 0$, so both are orientable, by @prop:swhc-orientable. Orient $A$, and orient $B$ so that the isomorphism $A \oplus B \cong T\mathbb{C}P^2$ preserves the orientations. Write $e(A) = a h$ and $e(B) = b h$, with integers $a$ and $b$. By parts 1 and 4 of @prop:thsm-euler, $e(T\mathbb{C}P^2) = a b \, h^2$. By @exr:thsm-hyperplane, $\langle h^2, [\mathbb{C}P^2] \rangle = 1$, so $a b = 3$. Hence $a$ and $b$ are odd.

Now restrict to the line $S = \{ z_2 = 0 \} \cong \mathbb{C}P^1$, with the inclusion $i$. Then $T\mathbb{C}P^2|_S \cong TS \oplus \nu_S$. The classes $w_1$ over $S \cong S^2$ are $0$. By the Whitney formula and @prop:obst-top-class,
$$ w_2(T\mathbb{C}P^2|_S) = w_2(TS) + w_2(\nu_S) = \rho \, e(TS) + \rho \, e(\nu_S) . $$
Here $\langle e(TS), [S] \rangle = 2$ and $\langle e(\nu_S), [S] \rangle = 1$, by Section 3.6. So $w_2(T\mathbb{C}P^2|_S)$ is the nonzero element of $H^2(S; \mathbb{Z}/2)$. On the other side,
$$ w_2(A|_S \oplus B|_S) = \rho \, i^* e(A) + \rho \, i^* e(B) = (a + b) \, \rho \, i^* h = 0 , $$
since $a + b$ is even. This is a contradiction. So $T\mathbb{C}P^2$ has no subbundle of rank $1$, $2$ or $3$. @cor:obst-indecomposable proves the same for $TS^{2m}$.
:::
