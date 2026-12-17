---
title: Solutions
---

## Check yourself

::: answer chk:exsq-diagrams
1. Yes. $f(1) = 2 \neq 0$, so $f$ is one to one, and $\operatorname{im} f = \{0, 2\} = \ker g$, since $2x = 0$ in $\mathbb{Z}/4$ exactly for $x \in \{0, 2\}$.
2. The kernel is the set of $x$ with $9 \mid 6x$, that is $3 \mid x$, so it is $\{0, 3, 6\} \cong \mathbb{Z}/3$. The image is $6\mathbb{Z}/9\mathbb{Z} = \{0, 3, 6\}$, so the cokernel is $\mathbb{Z}/3$.
3. The square commutes when $b(2x) = 2 \cdot 3x$ for all $x$. So $b(1) = 3$, and $b$ is multiplication by $3$.
:::

::: answer chk:exsq-five
1. That $a$ and $c$ are onto. The proof that $b$ is one to one uses that $a$ and $c$ are one to one.
2. Yes. $c$ is onto, since $cg = g'b$ is onto. If $c(z) = 0$, write $z = g(y)$. Then $g'(b(y)) = 0$, so $b(y) = f'(a(x)) = b(f(x))$ for some $x$, so $y = f(x)$ and $z = g(f(x)) = 0$.
3. $a = 1$ has kernel and cokernel $0$. $b = 2$ on $\mathbb{Z}$ has kernel $0$ and cokernel $\mathbb{Z}/2$. $c: 0 \to \mathbb{Z}/2$ has kernel $0$ and cokernel $\mathbb{Z}/2$.
:::

::: answer chk:exsq-snake
1. Because $f'$ is one to one.
2. The middle module $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ is killed by $2$, so $b = 0$. In step 3, $b(y) = 0$, so $x = 0$ and $\delta(z) = 0$ for every $z$.
3. $d = \gcd(6, 4) = 2$, and the sequence is $0 \to 0 \to 0 \to \mathbb{Z}/2 \xrightarrow{\delta} \mathbb{Z}/4 \xrightarrow{6} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$.
:::

::: answer chk:exsq-split
1. Yes. Let $s(x) = 4x$. It is well defined, since $3 \cdot 4 = 12 = 0$ in $\mathbb{Z}/6$, and $g(s(1)) = 4 \bmod 3 = 1$.
2. No. A splitting $s: \mathbb{Z}/2 \to \mathbb{Z}$ has $2s(1) = s(0) = 0$, so $s(1) = 0$, and then $g(s(1)) = 0 \neq 1$.
3. $\mathbb{H} \cdot (0, 1)$. Every $(a, b)$ is $a(1, i) + (b - ai)(0, 1)$, and $a(1, i) = (0, c)$ forces $a = 0$.
:::

::: answer chk:exsq-extensions
1. With $e = 1$, $5e = 5$, and $f(c) = 10c = 5$ in $\mathbb{Z}/25$ means $2c \equiv 1 \pmod 5$. So $c = 3$.
2. There is only one such sequence, since $f(1) = 2$ and $g(x) = x \bmod 2$ are forced, and its invariant is $c = 1$. So there are $2$ classes: this one and the split one.
3. $s(1) = (1, 0)$ has $g(s(1)) = 1$ and $2s(1) = 0$, so $s$ is a splitting.
:::

::: answer chk:exsq-index
1. Multiplication by $4$ on $\mathbb{Z}/6$ has kernel $\{0, 3\}$ and image $\{0, 2, 4\}$, so its index is $1$. The map $\mathbb{Z}/3 \to \mathbb{Z}/6$ is one to one with image $\{0, 2, 4\}$, so its index is $2 = 6/3$, as @prop:exsq-index-endomorphism says.
2. The kernel contains $(2, -1)$ and all its multiples, so it is infinite, and the index is not defined. The cokernel is $\mathbb{Z}/2$.
3. $\ker f = 0$. The cokernel is $\mathbb{Z}^2 / \langle (3, 1), (0, 2) \rangle$, of order $|\det| = 6$, and $(1, 0)$ has order $6$ in it. So $\operatorname{coker} f \cong \mathbb{Z}/6$ and $i(f) = 6$.
:::

::: answer chk:exsq-homology
1. $H_1 = \ker 2 = 0$ and $H_0 = \mathbb{Z}/2$.
2. $r_1 = 0$ and $r_2 = 1$, with Smith entry $2$. So $H_0 = \mathbb{Z}^2$, $H_1 = \mathbb{Z} \oplus \mathbb{Z}/2$, and $H_2 = \mathbb{Z}$, spanned by $e_2$.
3. Exactness means $\ker d_k = \operatorname{im} d_{k+1}$ at each place, so each $H_k$ is $0$.
:::

## Exercises

::: solution exr:exsq-z3-exact
At the first $\mathbb{Z}$: $3n = 0$ forces $n = 0$. At $\mathbb{Z}/3$: $g$ is onto. In the middle, $\operatorname{im} f = 3\mathbb{Z} = \ker g$. It does not split: a splitting $s: \mathbb{Z}/3 \to \mathbb{Z}$ has $3s(1) = s(0) = 0$, so $s(1) = 0$.
:::

::: solution exr:exsq-ker-coker
1. $\det A = 16 - 24 = -8 \neq 0$, so $A$ is one to one over $\mathbb{Q}$ and $\ker A = 0$.
2. The gcd of the entries is $2$, and the product of the two invariant factors is $|\det A| = 8$ (@prop:snf-minors). So the Smith normal form is $\operatorname{diag}(2, 4)$, and the cokernel is $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
3. The cokernel has $8 = |\det A|$ elements.
:::

::: solution exr:exsq-alternating
Let $K_j$ be the image of $V_{j-1} \to V_j$, with $K_1 = K_{n+1} = 0$. The sequences $0 \to K_j \to V_j \to K_{j+1} \to 0$ are exact, so $\dim V_j = \dim K_j + \dim K_{j+1}$. In $\sum_j (-1)^j \dim V_j$ each $\dim K_j$ with $2 \le j \le n$ occurs twice with opposite signs, so the sum is $0$.
:::

::: solution exr:exsq-commute
The left square needs $\beta \cdot 2x = 2 \cdot \alpha x$, so $\beta = \alpha$. The right square needs $c(x \bmod 2) = \beta x \bmod 2$, so $c$ is multiplication by $\beta$ modulo $2$: the identity for $\beta$ odd and $0$ for $\beta$ even. So the diagram commutes exactly when $\alpha = \beta$ and $c = \beta \bmod 2$.
:::

::: solution exr:exsq-homology-small
$\det d_1 = -2 \neq 0$, so $H_1 = \ker d_1 = 0$. The gcd of the entries is $1$, so the Smith form is $\operatorname{diag}(1, 2)$ and $H_0 = \mathbb{Z}^2 / \operatorname{im} d_1 \cong \mathbb{Z}/2$.
:::

::: solution exr:exsq-not-split
$f$ and $g$ are $k[x]$-linear: $f(x \cdot a) = 0 = a x^2 = x f(a)$, and $g(xp) = 0 = x \cdot g(p)$. $f$ is one to one, $g$ is onto, and $\operatorname{im} f = kx = \ker g$. A splitting $s$ would have $x s(1) = s(x \cdot 1) = s(0) = 0$. The elements of $k[x]/(x^2)$ killed by $x$ are those of $kx$, so $s(1) \in kx$ and $g(s(1)) = 0 \neq 1$. As $k$-modules it splits, by @prop:exsq-division-ring-splits, with $s(1) = 1$.
:::

::: solution exr:exsq-extension-pq
Let $0 \to \mathbb{Z}/p \xrightarrow{f} E \xrightarrow{g} \mathbb{Z}/q \to 0$ be exact, and let $g(e) = 1$. Then $g(qe) = 0$, so $qe = f(c)$. Since $q$ is a unit modulo $p$, there is $a$ with $qa = -c$ in $\mathbb{Z}/p$. Then $e' = e + f(a)$ has $g(e') = 1$ and $qe' = f(c + qa) = 0$. So $s(j) = je'$ is a well defined homomorphism $\mathbb{Z}/q \to E$ with $gs = \mathrm{id}$. There is one class, the split one, while for $q = p$ there are $p$ classes.
:::

::: solution exr:exsq-snake-three
Here $m = 6$, $n = 3$ and $d = 3$. Multiplication by $3$ on $\mathbb{Z}$ has kernel $0$ and cokernel $\mathbb{Z}/3$. On $\mathbb{Z}/6$ its kernel is $\{0, 2, 4\}$ and its image is $\{0, 3\}$, so its cokernel is $\mathbb{Z}/3$. The sequence is $0 \to 0 \to 0 \to \{0, 2, 4\} \xrightarrow{\delta} \mathbb{Z}/3 \xrightarrow{6} \mathbb{Z}/3 \to \mathbb{Z}/3 \to 0$, where the map $6$ is $0$, so $\delta$ is an isomorphism. For $\delta(2)$: lift $2$ to $y = 2 \in \mathbb{Z}$; then $b(y) = 6 = f'(1)$, so $x = 1$ and $\delta(2) = 1 + 3\mathbb{Z}$.
:::

::: solution exr:exsq-index-matrix
$\det A = 6 \neq 0$, so $\ker A = 0$. The entries have gcd $1$, so the Smith form is $\operatorname{diag}(1, 6)$ and the cokernel is $\mathbb{Z}/6$. The index is $6$.
:::

::: solution exr:exsq-four-lemma
1. The four steps of the proof of part 1 use exactness of the top row at $A_2$ and $A_3$ and of the bottom row at $B_2$. They also use that $\delta$ and $\beta$ are one to one and that $\alpha$ is onto. They never use $A_5$, $B_5$ or $\varepsilon$.
2. If the rows $A_2 \to A_3 \to A_4 \to A_5$ and $B_2 \to B_3 \to B_4 \to B_5$ are exact, $\beta$ and $\delta$ are onto and $\varepsilon$ is one to one, then $\gamma$ is onto.
3. The rows are exact: the top row has $A_1 = A_4 = 0$, and in the bottom row $\ker 0 = \mathbb{Z} = \operatorname{im} 1$ and $\ker 1 = 0 = \operatorname{im} 0$. The square from $A_2$ to $B_3$ gives $\gamma \circ 1 = 0 \circ \beta = 0$, so $\gamma = 0$, which is not one to one. Here $\beta$ and $\delta: 0 \to \mathbb{Z}$ are one to one, but $\alpha: 0 \to \mathbb{Z}$ is not onto.
:::

::: solution exr:exsq-compute-homology
Both products are $0$; for the plane, $(-1, 1, 0)$ and $(1, -1, 0)$ are orthogonal to both columns $(1, 1, -1)$ and $(1, 1, 1)$.

Torus: $r_1 = 0$, and $d_2$ has rank $1$ with Smith form $\operatorname{diag}(1, 0)$. So $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}^{3 - 0 - 1} = \mathbb{Z}^2$ and $H_2 = \mathbb{Z}^{2 - 1} = \mathbb{Z}$.

Plane: $d_1$ has rank $1$ and Smith entry $1$. The $2 \times 2$ minors of $d_2$ are $0$, $2$ and $2$, so its Smith form is $\operatorname{diag}(1, 2)$ and $r_2 = 2$. So $H_0 = \mathbb{Z}^{2 - 1} = \mathbb{Z}$, $H_1 = \mathbb{Z}^{3 - 1 - 2} \oplus \mathbb{Z}/2 = \mathbb{Z}/2$, and $H_2 = \mathbb{Z}^{2 - 2} = 0$. These are the values that `TestHomology` checks.
:::

::: solution exr:exsq-lean-exact
Unfold `Function.Exact` with `intro y`. The goal is then `(y : ZMod 3) = 0 ↔ y ∈ Set.range (fun n => 3 * n)`. Rewrite both sides, so that it says $3 \mid y$ exactly when $y = 3c$ for some $c$, and prove each direction from the witness $c$.

```lean
example : Function.Exact (fun n : ℤ => 3 * n) (fun n : ℤ => (n : ZMod 3)) := by
  intro y
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd, Set.mem_range]
  constructor
  · rintro ⟨c, rfl⟩
    exact ⟨c, by norm_num⟩
  · rintro ⟨c, rfl⟩
    exact ⟨c, by norm_num⟩
```
:::

::: solution exr:exsq-five-onto
Let $u \in B_3$. Since $\delta$ is onto, $g_3(u) = \delta(v)$ for some $v \in A_4$. Then $\varepsilon(f_4(v)) = g_4(\delta(v)) = g_4(g_3(u)) = 0$, and $\varepsilon$ is one to one, so $f_4(v) = 0$ and $v = f_3(w)$ for some $w \in A_3$. Now $g_3(u - \gamma(w)) = \delta(v) - \delta(f_3(w)) = 0$, so $u - \gamma(w) = g_2(t)$ for some $t \in B_2$, and $t = \beta(s)$ since $\beta$ is onto. Then $\gamma(f_2(s)) = g_2(\beta(s)) = u - \gamma(w)$, so $u = \gamma(w + f_2(s))$.
:::

::: solution exr:exsq-snake-ends
At $\ker b$: the composite $\ker a \to \ker b \to \ker c$ is $gf = 0$. If $y \in \ker b$ and $g(y) = 0$, then $y = f(x)$, and $f'(a(x)) = b(f(x)) = 0$, so $a(x) = 0$ since $f'$ is one to one. At $\operatorname{coker} b$: $\bar g' \bar f' = 0$ since $g'f' = 0$. If $\bar g'$ sends the class of $y'$ to $0$, then $g'(y') = c(z)$ for some $z = g(y)$, since $g$ is onto. So $g'(y' - b(y)) = 0$, $y' - b(y) = f'(x')$, and the class of $y'$ is $\bar f'$ of the class of $x'$. The map $\ker a \to \ker b$ is a restriction of $f$, so it is one to one when $f$ is. If $g'$ is onto, every class in $\operatorname{coker} c$ is the class of some $g'(y')$, so $\bar g'$ is onto.
:::

::: solution exr:exsq-extensions-z4
Let $g(e) = 1$. Then $4e \in \ker g$, so $4e = f(c)$ with $c \in \mathbb{Z}/2$, and $c$ does not change when $e$ becomes $e + f(a)$, since $4f(a) = f(4a) = 0$. The proof of @prop:exsq-zp-extensions, with $4$ in place of $p$ in the second and third steps, shows that two extensions are equivalent exactly when they have the same $c$. For $c = 0$ the map $s(j) = je$ splits the sequence, and $E \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$. For $c = 1$ the element $4e = f(1)$ has order $2$, so $e$ has order $8 = |E|$, and $E \cong \mathbb{Z}/8$ with $f(1) = 4$ and $g(x) = x \bmod 4$. So there are $2$ classes.
:::

::: solution exr:exsq-index-det
1. By @thm:snf-smith there are $P$, $Q$ with integer inverses and $PAQ = D = \operatorname{diag}(d_1, \dots, d_n)$. Then $\det P, \det Q = \pm 1$, so $\prod d_i = \pm \det A \neq 0$. $D$ is one to one, so $A = P^{-1} D Q^{-1}$ is too. The maps $P$ and $Q$ are isomorphisms of $\mathbb{Z}^n$, so $\mathbb{Z}^n / A\mathbb{Z}^n \cong \mathbb{Z}^n / D\mathbb{Z}^n = \bigoplus \mathbb{Z}/d_i$, of order $|\prod d_i| = |\det A|$.
2. $i(A) = |\det A| / 1$.
3. $AB$ has $\det \neq 0$ too, so $|\det AB| = i(AB) = i(A) \, i(B) = |\det A| \, |\det B|$.
:::

::: solution exr:exsq-three-by-three
1. Let $v_j: B_j \to C_j$ be the column maps. They are onto with kernels the images of $A_j$. The snake lemma for the map from row $B$ to row $C$ gives the exact sequence $0 \to \ker v_1 \to \ker v_2 \to \ker v_3 \to \operatorname{coker} v_1 = 0$. The maps $\ker v_j \to \ker v_{j+1}$ are restrictions of $B_j \to B_{j+1}$, and the squares between rows $A$ and $B$ commute, so under $A_j \cong \ker v_j$ they are the maps of row $A$. So row $A$ is short exact.
2. $C_2 \to C_3$ is onto, since $B_2 \to B_3 \to C_3$ is onto and equals $B_2 \to C_2 \to C_3$. The composite $C_1 \to C_3$ is $0$, since every element of $C_1$ comes from $B_1$ and $B_1 \to B_3$ is $0$. One to one: let $z = v_1(b)$ go to $0$ in $C_2$. The image $b_2$ of $b$ in $B_2$ has $v_2(b_2) = 0$, so it comes from $a_2 \in A_2$. The image of $a_2$ in $A_3$ goes to $0$ in $B_3$, and $A_3 \to B_3$ is one to one, so $a_2$ comes from $a_1 \in A_1$. Then $a_1$ and $b$ have the same image in $B_2$, and $B_1 \to B_2$ is one to one, so $b$ comes from $a_1$ and $z = 0$. Exactness at $C_2$: let $z_2 = v_2(b_2)$ go to $0$ in $C_3$. The image of $b_2$ in $B_3$ comes from $a_3 \in A_3$, and $a_3$ comes from $a_2 \in A_2$. Then $b_2$ minus the image of $a_2$ goes to $0$ in $B_3$, so it comes from $b_1 \in B_1$, and $z_2$ is the image of $v_1(b_1)$.
:::

::: solution exr:exsq-mod-two
1. Each $C_k$ is free, so $2: C_k \to C_k$ is one to one, and its cokernel is $C_k / 2C_k$. It is a chain map since $d(2x) = 2d(x)$, and $d$ induces the boundary maps of $C/2C$.
2. In the long exact sequence $H_k(C) \xrightarrow{2} H_k(C) \to H_k(C/2C) \xrightarrow{\delta} H_{k-1}(C) \xrightarrow{2} H_{k-1}(C)$ the maps $2$ are induced by multiplication by $2$. The map $H_k(C) \to H_k(C/2C)$ has kernel $2H_k(C)$, and $\delta$ has image $H_{k-1}(C)[2]$, the kernel of $2$. This gives the short exact sequences.
3. With $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$ and $H_2 = 0$: in degree $0$, $\mathbb{Z}/2$ and $0$; in degree $1$, $\mathbb{Z}/2$ and $\mathbb{Z}[2] = 0$; in degree $2$, $0$ and $(\mathbb{Z}/2)[2] = \mathbb{Z}/2$. So each $H_k(C/2C)$ has dimension $1$. Modulo $2$, $d_1 = \begin{pmatrix} 1 & 1 & 0 \\ 1 & 1 & 0 \end{pmatrix}$ and $d_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \\ 1 & 1 \end{pmatrix}$ both have rank $1$, so the dimensions are $2 - 1 = 1$, $3 - 1 - 1 = 1$ and $2 - 1 = 1$.
:::
