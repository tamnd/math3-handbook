---
title: Solutions
---

## Check yourself

::: answer chk:divr-opening
1. $u \theta^2 = \sigma(\theta)^2 u = (\theta^2 - 2)^2 u = (\theta^4 - 4\theta^2 + 4) u = (3 - \theta - \theta^2) u$, with $\theta^4 = 3\theta^2 - \theta - 1$.
2. By @ex:divr-opening-powers with $c = \theta^2$, $(\theta^2 u)^3 = 2 N(\theta^2) = 2 N(\theta)^2 = 2$.
3. $(z j)^2 = z \, j z \, j = z \bar z \, j^2 = -\lvert z \rvert^2$. This is never $1$, since it is a real number $\leq 0$.
:::

::: answer chk:divr-artin
1. $N(3 + \sqrt 2) = (3 + \sqrt 2)(3 - \sqrt 2) = 7$ and $\operatorname{Tr}(3 + \sqrt 2) = 6$.
2. For $G = \{1\}$ the fixed field is $K$, the theorem says $[K : K] = 1$, and $N(a) = \operatorname{Tr}(a) = a$.
3. $c_1 = 1$, $c_2 = -1$ with $\sigma_1 = \sigma_2 = 1$. The lemma asks for distinct automorphisms, and here the two are equal.
:::

::: answer chk:divr-crossed-product
1. With $\sigma = \tau = \rho$ and $\sigma^2 = 1$, the left side is $c(\sigma, \sigma) \, c(1, \sigma) = b$, and the right side is $\sigma(c(\sigma, \sigma)) \, c(\sigma, 1) = \sigma(b) = b$, since $b \in F$.
2. $u_{\sigma^{-1}} u_\sigma = c(\sigma^{-1}, \sigma) \, u_1 = c(\sigma^{-1}, \sigma) \, c(1, 1)$, a nonzero element of $K$. So the given element $v$ has $v u_\sigma = 1$. Then $y \mapsto u_\sigma y$ is one to one, since $u_\sigma y = 0$ gives $y = v u_\sigma y = 0$. Since $A$ has finite dimension, this map is also onto, so $u_\sigma z = 1$ for some $z$, and $v = v u_\sigma z = z$.
3. Without it the conclusion fails. For $n = 1$, $K = F$ and $G = \{1\}$, the algebra $A = M_2(F)$ is central simple and contains $K$, but it is not $(F, \{1\}, c) = F$. In the proof, $\dim_F A = n^2$ gives $C_A(K) = K$ through A6, @prop:csa-maximal-subfield, and it makes the $u_\sigma$ a basis.
:::

::: answer chk:divr-factor-sets
1. $c'(\sigma, \sigma) = d(\sigma) \, \sigma(d(\sigma)) \, d(1)^{-1} \, c_b(\sigma, \sigma) = a \, \sigma(a) \, b = N(a) \, b$. The other values stay $1$, for example $c'(1, \sigma) = d(1) \, d(\sigma) \, d(\sigma)^{-1} = 1$.
2. $\Phi(u_\sigma) = \sigma$ sends $1 \mapsto 1$ and $\sqrt 2 \mapsto -\sqrt 2$, so its matrix is $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.
3. A factor set takes values in $K^\times$, and $0 \notin K^\times$. With $b = 0$ the rules give $u^n = 0$. Then the span $K u + \dots + K u^{n-1}$ is a two-sided ideal, since $u^n = 0$, and it does not contain $1$. So for $n \geq 2$ the algebra is not simple. The tests check that `NewCyclic` refuses $b = 0$.
:::

::: answer chk:divr-cyclic
1. $1 = N(1)$ is a norm, so part 1 of @thm:divr-norm-criterion applies. Or directly: $c_1$ is the constant $1$, and @prop:divr-split applies.
2. For $f \in F^\times$ we have $N(f) = f^n$. So $b f^n = b N(f)$, and @eq:divr-change-b gives the isomorphism.
3. No. $2 = 1^2 + 1^2 = N(1 + i)$, so the algebra is isomorphic to $M_2(\mathbb{Q})$.
:::

::: answer chk:divr-degree-three
1. $N(2 + 2\theta) = N(2) \, N(1 + \theta) = 8 \cdot (-1) = -8$, so $v_2 = 3$.
2. The reduction is $X^3 + X^2 + 1$, since $-2 \equiv 0$ and $-1 \equiv 1$. Its values at $0$ and at $1$ are $1$ and $1 + 1 + 1 = 1$ in $\mathbb{F}_2$.
3. Yes. $16 = 2 \cdot 8 = 2 \, N(2)$, so the algebra is isomorphic to $(K/\mathbb{Q}, \sigma, 2)$ by @eq:divr-change-b, and this is a division algebra by @prop:divr-degree-three.
:::

::: answer chk:divr-laurent
1. $t i t^{-1} = \sigma(i) = -i$, and $(1 + t)^{-1} = 1 - t + t^2 - t^3 + \cdots$.
2. The shift has order $3$. The sum $x_1 + x_2 + x_3$ and the product $x_1 x_2 x_3$ lie in the fixed field and not in $k$.
3. $\operatorname{ord}(f) + \operatorname{ord}(f^{-1}) = \operatorname{ord}(f f^{-1}) = \operatorname{ord}(1) = 0$.
:::

::: answer chk:divr-small-degree
1. $\mathbb{C} = \mathbb{R}(i)$ with $i^2 = -1$, so $a = -1$ and $b = -1$: $\mathbb{H} \cong (-1, -1)_{\mathbb{R}}$.
2. $F[x]$ is a subring of the division ring $D$, and a division ring has no zero divisors.
3. Yes. If $x^2 - 2y^2 = 3$ had a rational solution, clearing denominators would give integers with $x^2 - 2y^2 = 3z^2$ and no common factor. Modulo $3$ this is $x^2 + y^2 \equiv 0$, so $3$ divides $x$ and $y$, then $3$ divides $z$. So $3$ is not a norm, and part 3 of @thm:divr-norm-criterion applies.
:::

::: answer chk:divr-next
1. $\mathbb{C} \subseteq \mathbb{H}$ has degree $2$ over $\mathbb{R}$, and $\{1, \text{conjugation}\}$ is a group of $2$ automorphisms with fixed field $\mathbb{R}$. Indeed $\mathbb{H} = (\mathbb{C}/\mathbb{R}, \sigma, -1)$ by @ex:divr-hamilton.
2. $n = 8$, $9$ and $16$.
:::

## Exercises

::: solution exr:divr-cubic-product
$(1 + u)(1 + \theta) = 1 + \theta + u + u\theta = (1 + \theta) + u + (\theta^2 - 2) u = (1 + \theta) + (\theta^2 - 1) u$. So $a_0 = 1 + \theta$, $a_1 = \theta^2 - 1$ and $a_2 = 0$. The tests in `examples/A18/cyclic` check this product.
:::

::: solution exr:divr-center
Let $z = \sum_{i=0}^{n-1} z_i u^i$ be central. For $a \in K$, $z a = \sum_i z_i \sigma^i(a) u^i$ and $a z = \sum_i a z_i u^i$, so $z_i (\sigma^i(a) - a) = 0$. For $0 < i < n$ we have $\sigma^i \neq 1$, so some $a$ has $\sigma^i(a) \neq a$, and $z_i = 0$. So $z = z_0 \in K$. Then $u z_0 = \sigma(z_0) u$ and $z_0 u$ are equal, so $\sigma(z_0) = z_0$ and $z_0 \in F$. Conversely each $f \in F$ commutes with $K$ and with $u$, so with all of $A$. The center is $F$.
:::

::: solution exr:divr-three-squares
Suppose $3 = (x/z)^2 + (y/z)^2$ with integers $x, y, z$, $z > 0$. Then $x^2 + y^2 = 3z^2$, and we may take $x, y, z$ without a common prime factor. The squares modulo $3$ are $0$ and $1$, so $x^2 + y^2 \equiv 0$ forces $x \equiv y \equiv 0 \pmod 3$. Then $9$ divides $3z^2$, so $3$ divides $z$, which contradicts the choice of $x, y, z$.
:::

::: solution exr:divr-u-invertible
Since $b \in F$ is central and $u^n = b$, the element $v = b^{-1} u^{n-1}$ has $u v = b^{-1} u^n = 1$ and $v u = b^{-1} u^n = 1$. So $u^{-1} = b^{-1} u^{n-1}$. For $n = 1$ this reads $u^{-1} = b^{-1}$, which is right since $u = b$.
:::

::: solution exr:divr-norm-change
Let $w = a u$. Then $w x = a \, \sigma(x) u = \sigma(x) w$ for $x \in K$, and $w^n = N(a) \, b$ by @eq:divr-cu-power. Also $w^i = a \, \sigma(a) \cdots \sigma^{i-1}(a) \, u^i$ with a nonzero coefficient, so $1, w, \dots, w^{n-1}$ is a basis of $A$ over $K$, and the map $\chi(\sum_i x_i u'^i) = \sum_i x_i w^i$ is bijective and $F$-linear. In $A'$ the product of $x u'^i$ and $y u'^j$ is $x \sigma^i(y) u'^{i+j}$, with $u'^n = b N(a)$. In $A$ the product of $x w^i$ and $y w^j$ is $x \sigma^i(y) w^{i+j}$, with $w^n = b N(a)$. So $\chi$ is multiplicative, and it is an isomorphism. The tests check $\chi$ on random elements for $n = 3$.

A checker looks for the two facts that the proof needs: $w$ moves past $K$ by $\sigma$, and $1, w, \dots, w^{n-1}$ is a basis.
:::

::: solution exr:divr-opposite
Write $x * y = y x$ for the product of $A^{\mathrm{op}}$, where $A = (K/F, \sigma, b)$. The field $K$ is a subfield of $A^{\mathrm{op}}$, since it is commutative. Let $w = u^{-1}$. For $a \in K$, $a = u^{-1} \sigma(a) u$ gives $a u^{-1} = u^{-1} \sigma(a)$, that is,
$$ w * a = a u^{-1} = u^{-1} \sigma(a) = \sigma(a) * w . $$
The powers of $w$ in $A^{\mathrm{op}}$ are $w^{*i} = u^{-i}$, and $w^{*n} = u^{-n} = b^{-1}$. In $A^{\mathrm{op}}$ the left $K$-span of $u^{-i}$ is $\{u^{-i} a : a \in K\} = K u^{-i} = K u^{n-i}$, so $1, w, \dots, w^{*(n-1)}$ is a basis of $A^{\mathrm{op}}$ over $K$. As in @exr:divr-norm-change, $\sum_i x_i v^i \mapsto \sum_i x_i * w^{*i}$ is an isomorphism from $(K/F, \sigma, b^{-1})$ to $A^{\mathrm{op}}$. The tests check that $a u^i \mapsto v^{-i} a$ reverses products from $A$ to $(K/F, \sigma, b^{-1})$, which is the same statement.
:::

::: solution exr:divr-seventh-roots
Let $\zeta$ be a primitive $7$th root of $1$ and $\theta = \zeta + \zeta^{-1}$. Then $\theta^2 = \zeta^2 + 2 + \zeta^{-2}$ and $\theta^3 = \zeta^3 + 3\zeta + 3\zeta^{-1} + \zeta^{-3}$, so
$$ \theta^3 + \theta^2 - 2\theta - 1 = \zeta^{-3} + \zeta^{-2} + \zeta^{-1} + 1 + \zeta + \zeta^2 + \zeta^3 = \zeta^{-3} \, \frac{\zeta^7 - 1}{\zeta - 1} = 0 . $$
Since $7$ is prime, $\zeta^j$ is primitive for $j = 1, 2, 3$, so each $\theta_j$ is a root. The cosine is strictly decreasing on $[0, \pi]$, and $2\pi j/7$ lies in $(0, \pi)$ for $j = 1, 2, 3$, so the three roots are distinct. A cubic has at most three roots, so these are all of them. Finally $\theta_j^2 - 2 = \zeta^{2j} + \zeta^{-2j} = \theta_{2j}$, which gives $\theta_1 \mapsto \theta_2 \mapsto \theta_4 = \theta_3 \mapsto \theta_6 = \theta_1$.
:::

::: solution exr:divr-eight
Let $w = u/2$. By @eq:divr-cu-power, $w^3 = N(\tfrac12) \cdot 8 = \tfrac18 \cdot 8 = 1$. Since $w$ commutes with itself,
$$ \bigl(1 - \tfrac12 u\bigr)\bigl(1 + \tfrac12 u + \tfrac14 u^2\bigr) = 1 - w^3 = 0 , $$
and both factors are nonzero, since $1, u, u^2$ are independent over $K$. The tests check this product, and that the reduced norm of $1 - \tfrac12 u$ is $0$. By @thm:divr-norm-criterion, part 1, the algebra is $M_3(\mathbb{Q})$, since $8 = N(2)$.
:::

::: solution exr:divr-fixed-field
Each $\sigma \in G$ fixes $F$, so $F \subseteq K^G$. By @thm:divr-artin, $[K : K^G] = n$. By the tower law, $n = [K : F] = [K : K^G] \, [K^G : F] = n \, [K^G : F]$, so $[K^G : F] = 1$ and $F = K^G$.
:::

::: solution exr:divr-no-quaternions
By @prop:divr-laurent, $D \cong (L/Z, \sigma, s)$ with $L = \mathbb{C}((s))$, a central division algebra of dimension $4$ over $Z$. Suppose $I, J$ exist. A square in $Z$ has a positive leading coefficient, so $-1$ is not a square in $Z$, and $Z[I] \cong Z[X]/(X^2 + 1) \cong L$ is a field. The Skolem-Noether theorem (A6, @thm:csa-skolem-noether), applied to the two embeddings $L \to D$ with $i \mapsto i$ and $i \mapsto I$, gives a unit $g$ with $g i g^{-1} = I$. Replace $I, J$ by $g^{-1} I g = i$ and $g^{-1} J g$. So we may take $I = i$.

Write $J = \alpha + \beta t$ with $\alpha, \beta \in L$. Then $J i = \alpha i - i \beta t$ and $-i J = -i\alpha - i \beta t$, so $IJ = -JI$ gives $\alpha = 0$, and $J = \beta t$. Write $\beta = \beta_1 + i \beta_2$ with $\beta_1, \beta_2 \in \mathbb{R}((s))$. Then
$$ J^2 = \beta \, t \beta \, t = \beta \, \sigma(\beta) \, s = (\beta_1^2 + \beta_2^2) \, s . $$
So $J^2 = -1$ gives $\beta_1^2 + \beta_2^2 = -s^{-1}$. Here $\beta \neq 0$. The nonzero ones among $\beta_1^2$ and $\beta_2^2$ have even orders and positive leading coefficients, so no cancellation occurs. So $\beta_1^2 + \beta_2^2$ has an even order, the smallest of these orders. But $-s^{-1}$ has order $-1$. This contradiction shows that $D$ contains no copy of $\mathbb{H}$.

The step $I = i$ needs the fact that $Z[I]$ is a field isomorphic to $L$.
:::

::: solution exr:divr-square-element
Write $y = y_0 + p$ with $p = y_1 i + y_2 j + y_3 ij$. From $ji = -ij$ we get $(ij)^2 = -i^2 j^2 = -ab$, and $i(ij) + (ij)i = aj - aj = 0$, $j(ij) + (ij)j = -bi + bi = 0$, $ij + ji = 0$. So
$$ p^2 = a y_1^2 + b y_2^2 - ab y_3^2 \in F , \qquad y^2 = y_0^2 + p^2 + 2 y_0 p . $$
Since $1, i, j, ij$ are independent and $2 \neq 0$, $y^2 \in F$ exactly when $y_0 p = 0$. Now $y \notin F$ means $p \neq 0$. So $y \notin F$ and $y^2 \in F$ exactly when $y_0 = 0$ and $p \neq 0$. Then $y^2 = a y_1^2 + b y_2^2 - ab y_3^2$.
:::

::: solution exr:divr-zero-divisor-search
1. $5 = N(1 + 2i)$. With $u' = (1 + 2i)^{-1} u = \tfrac15 (1 - 2i) u$ we have $u'^2 = N(\tfrac15(1 - 2i)) \cdot 5 = 1$, so $(1 - u')(1 + u') = 0$. Multiplied by $25$:
$$ \bigl(5 - (1 - 2i) u\bigr)\bigl(5 + (1 - 2i) u\bigr) = 25 - (1 - 2i)(1 + 2i) \cdot 5 = 0 . $$
2. The test `TestSplitCases` in `examples/A18/cyclic` runs over the $5^4 = 625$ elements and finds no zero divisor. Its core is the loop below. Here `G` is $\mathbb{Q}(i)$ with complex conjugation, `q(3, 1)` is the rational number $3$, and `IsZeroDivisor` tests whether the matrix of $y \mapsto x y$ over $\mathbb{Q}$ has determinant $0$.

```go file=examples/A18/cyclic/cyclic_test.go region=search
C, _ := NewCyclic(G, q(3, 1))
found := 0
for a0 := int64(-2); a0 <= 2; a0++ {
    for a1 := int64(-2); a1 <= 2; a1++ {
        for b0 := int64(-2); b0 <= 2; b0++ {
            for b1 := int64(-2); b1 <= 2; b1++ {
                z := C.Zero()
                z[0], z[1] = G.FromInts(a0, a1), G.FromInts(b0, b1)
                if !C.IsZero(z) && C.IsZeroDivisor(z) {
                    found++
                }
            }
        }
    }
}
```

3. The search sees finitely many elements, and the algebra has infinitely many. @ex:divr-gaussian covers all of them. One can also see it by hand: $(\alpha + \beta u)(\sigma(\alpha) - \beta u) = N(\alpha) - 3 N(\beta)$ for $\alpha, \beta \in K$, and $N(\alpha) = 3 N(\beta)$ with $\beta \neq 0$ would make $3 = N(\alpha/\beta)$ a sum of two squares, which @exr:divr-three-squares rules out.
:::

::: solution exr:divr-tensor
1. The map is an $F$-algebra homomorphism, since $\tau$ is multiplicative. Its image is a $K$-subspace of $K^n$, since $(x \otimes 1)z$ maps to $x$ times the image of $z$. If the image were smaller than $K^n$, a nonzero $K$-linear form $(c_\tau)$ would vanish on it: $\sum_\tau c_\tau \, x \, \tau(y) = 0$ for all $x, y$. With $x = 1$ this contradicts @prop:divr-independence. So $\varphi$ is onto. Both sides have dimension $n^2$ over $F$, so $\varphi$ is bijective.
2. $e^2 = e$, since $(1, 0, \dots, 0)$ is idempotent. Both $(x \otimes 1) e$ and $(1 \otimes x) e$ map to $(x, 0, \dots, 0)$, since the component at $\tau = 1$ of $\varphi(1 \otimes x)$ is $x$.
3. Conjugation by $u^i \otimes u'^j$ acts on $K \otimes K$ as $\sigma^i \otimes \sigma^j$. Since $G$ is abelian, $\sigma^i(x) \, \tau\sigma^j(y) = \sigma^i\bigl(x \, \rho(y)\bigr)$ with $\rho = \sigma^{-i}\tau\sigma^j = \tau \sigma^{j-i}$. So the component at $\tau$ of $\varphi((\sigma^i \otimes \sigma^j) z)$ is $\sigma^i$ of the component of $\varphi(z)$ at $\tau\sigma^{j-i}$. For $z = e$ this is nonzero only for $\tau = \sigma^{i-j}$. Thus $(\sigma^i \otimes \sigma^j)(e) = e_{\sigma^{i-j}}$, the idempotent with the $1$ at $\sigma^{i-j}$. For $i = j$ this gives $w e w^{-1} = e$. For $i \neq j$, $e (u^i \otimes u'^j) e = e \, e_{\sigma^{i-j}} (u^i \otimes u'^j) = 0$, since $e \, e_{\sigma^{i-j}} = 0$.
4. $R$ is spanned over $K \otimes K$ by the $u^i \otimes u'^j$, and $e (K \otimes K) = (K \otimes 1) e$ by step 2. By step 3 only the terms with $i = j$ survive in $e R e$, and $u^i \otimes u'^i = w^i$. So $e R e$ is spanned over $(K \otimes 1) e$ by $e w^i$, $0 \leq i < n$, and $\dim_F e R e \leq n^2$. In the ring $e R e$ with identity $e$, the element $W = e w$ satisfies $W (x \otimes 1) e = (\sigma(x) \otimes 1) e \, W$ and $W^n = (u^n \otimes u'^n) e = b b' e$. So $\sum_i x_i v^i \mapsto \sum_i (x_i \otimes 1) e \, W^i$ is a homomorphism from $C$. It sends $1$ to $e \neq 0$, and $C$ is simple, so it is one to one. Since $\dim_F C = n^2 \geq \dim_F e R e$, it is an isomorphism.
5. $R$ is central simple over $F$ (A6, @thm:csa-tensor), so $R \cong M_r(D) = \operatorname{End}_D(V)$ with $V = D^r$, a right $D$-space. The idempotent $e$ becomes a projection $P$ with image $W \neq 0$ of dimension $k \geq 1$, and $V = W \oplus \ker P$. Restriction $g \mapsto g|_W$ is an isomorphism from $P \operatorname{End}_D(V) P$ to $\operatorname{End}_D(W)$, with inverse $h \mapsto h P$. So $C \cong e R e \cong M_k(D)$. Then $M_r(C) \cong M_{rk}(D) \cong M_k(R)$, and $R$ and $C$ are Brauer equivalent (A6, @def:csa-brauer-equivalence).

For $K = \mathbb{Q}(i)$ one finds $e = \tfrac12 (1 \otimes 1 - i \otimes i)$. The tests check steps 2 to 4 for $n = 2$ and six pairs $(b, b')$, among them $(-1, -1)$ and $(3, 5)$, with $\dim_{\mathbb{Q}} e R e = 4$.
:::

::: solution exr:divr-finite-field
By @thm:divr-crossed-product, $A = (K, G, c)$ is central simple over $F$ of dimension $n^2$, and by Wedderburn's theorem (A6, @thm:artw-wedderburn) $A \cong M_r(D)$ with a division ring $D$. Since $A$ is finite, $D$ is finite, and by Wedderburn's little theorem (A6, @thm:csa-little-wedderburn) $D$ is a field. The center of $M_r(D)$ is $D$, and the center of $A$ is $F$, so $D \cong F$ and $\dim_F D = 1$. So $n^2 = r^2$, $r = n$ and $A \cong M_n(F)$.
:::

::: solution exr:divr-reduced-norm
1. $R_x$ is $K$-linear, since $(a y) x = a (y x)$. With @eq:divr-cyclic-rules and $u^3 = b$:
$$ 1 \cdot x = a + p u + q u^2 , \quad u x = b \sigma(q) + \sigma(a) u + \sigma(p) u^2 , \quad u^2 x = b \sigma^2(p) + b \sigma^2(q) u + \sigma^2(a) u^2 . $$
So the matrix, with the images as rows, is
$$ \begin{pmatrix} a & p & q \\ b \sigma(q) & \sigma(a) & \sigma(p) \\ b \sigma^2(p) & b \sigma^2(q) & \sigma^2(a) \end{pmatrix} . $$
2. Expanding along the first row gives
$$ N(a) + b N(p) + b^2 N(q) - b \bigl( a \sigma(p) \sigma^2(q) + \sigma(a) \sigma^2(p) q + \sigma^2(a) p \sigma(q) \bigr) . $$
The last three terms are $y, \sigma(y), \sigma^2(y)$ for $y = a \sigma(p) \sigma^2(q)$, so their sum is $\operatorname{Tr}(y)$. Norms and traces lie in $F$, so $\operatorname{Nrd}(x) \in F$.
3. If $x$ is a unit, then $R_{x^{-1}}$ is the inverse of $R_x$, so $\operatorname{Nrd}(x) \neq 0$. If $\operatorname{Nrd}(x) \neq 0$, then $R_x$ is bijective, so $y x = 1$ for some $y$. Then $R_x(x y - 1) = x y x - x = 0$, and since $R_x$ is one to one, $x y = 1$.
4. For $b = 2$ the algebra is a division algebra by @prop:divr-degree-three. So every $x \neq 0$ is a unit, and $\operatorname{Nrd}(x) \neq 0$ by part 3. By part 2 this is the claim.

The tests compare the determinant over $K$ with the formula of part 2 on random elements. They also check that the determinant over $\mathbb{Q}$ of $R_x$ is $\operatorname{Nrd}(x)^3$.
:::

::: solution exr:divr-lean
```lean
example (x y : Quaternion ℝ) (h : x * y = 0) : x = 0 ∨ y = 0 := by
  have h2 : Quaternion.normSq x * Quaternion.normSq y = 0 := by
    rw [← map_mul Quaternion.normSq x y, h, map_zero]
  rcases mul_eq_zero.mp h2 with hx | hy
  · exact Or.inl (Quaternion.normSq_eq_zero.mp hx)
  · exact Or.inr (Quaternion.normSq_eq_zero.mp hy)
```

`Quaternion.normSq` is a homomorphism of monoids with zero, so `map_mul` turns the product of the norms into the norm of $x y$, and `map_zero` gives $0$. In $\mathbb{R}$ a product is $0$ only if a factor is $0$, which is `mul_eq_zero`. The norm of a quaternion is $0$ only for the quaternion $0$, which is `Quaternion.normSq_eq_zero`. Mathlib also has a division ring instance on `Quaternion ℝ`. With it `mul_eq_zero.mp h` gives the statement at once, but the exercise asks for the argument through the norm.
:::
