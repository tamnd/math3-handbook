---
title: Solutions
---

## Check yourself

::: answer chk:tnsm-balanced
1. No. Changing $a$ by $4$ changes $ab$ by $4b$, which need not be a multiple of $3$. For $b = 1$, the representatives $a = 1$ and $a = 5$ of the same class give $1$ and $5 \equiv 2$ modulo $3$.
2. A balanced map has $\beta(0, n) = 0$, but $0 + 1 = 1 \neq 0$. The map $5mn$ is additive in each variable, and over $\mathbb{Z}$ this is enough (case 3 of @ex:tnsm-balanced).
3. The product $xy$ is additive in $x$ and in $y$, and $(xB)y = x(By)$ by the associative law for matrix products.
4. Put $g = \beta(1, 1)$, so that $\beta(a, b) = ab\, g$. Then $2g = \beta(2, 1) = \beta(0, 1) = 0$ and $3g = \beta(1, 3) = \beta(1, 0) = 0$, so $g = 3g - 2g = 0$.
:::

::: answer chk:tnsm-construction
1. The relation of the second kind for $m = 1$ and $n = n' = 0$ is $[1, 0 + 0] - [1, 0] - [1, 0] = -[1, 0]$. So $[1, 0] = -\bigl([1, 0 + 0] - [1, 0] - [1, 0]\bigr)$.
2. The relations give $(-m) \otimes n' = -(m \otimes n')$ and $m \otimes (-n) = -(m \otimes n)$. So $(-m) \otimes (-n) = -(m \otimes (-n)) = -(-(m \otimes n)) = m \otimes n$.
3. Each pure tensor is $a \otimes b = ab\,(1 \otimes 1)$. Here $3(1 \otimes 1) = 3 \otimes 1 = 0$ and $5(1 \otimes 1) = 1 \otimes 5 = 0$, so $1 \otimes 1 = 2 \cdot 3(1 \otimes 1) - 5(1 \otimes 1) = 0$.
4. $4 \otimes 5 \mapsto 4 \cdot 5 = 20 \equiv 2$ in $\mathbb{Z}/6$.
:::

::: answer chk:tnsm-over-z
1. $\mathbb{Z}/6 \otimes \mathbb{Z}/15 \cong \mathbb{Z}/3$, and $2 \otimes 5 \mapsto 10 \equiv 1$, which has order $3$.
2. $\mathbb{Q} \otimes \mathbb{Z} \cong \mathbb{Q}$ by @prop:tnsm-unit. With @prop:tnsm-direct-sums and @prop:tnsm-q-torsion, $\mathbb{Q} \otimes (\mathbb{Z} \oplus \mathbb{Z}/5) \cong \mathbb{Q} \oplus 0 = \mathbb{Q}$.
3. Take $R = \mathbb{Z}[x]$, $I = (x)$ and $M = \mathbb{Z}[x]/(x - 2)$. Evaluation at $2$ gives $M \cong \mathbb{Z}$, and $x$ acts on $M$ as multiplication by $2$. So $IM = xM$ goes to $2\mathbb{Z}$, and $M/IM \cong \mathbb{Z}/2$. In the same way, $R/(I + J) = \mathbb{Z}[x]/(x, x - 2) = \mathbb{Z}[x]/(x, 2) \cong \mathbb{Z}/2$.
4. $\gcd(2, 6) = 2$ and $\gcd(4, 6) = 2$, so the invariant factors are $2, 2$.
:::

::: answer chk:tnsm-right-exact
1. By @prop:tnsm-unit and @prop:tnsm-cyclic-groups the sequence becomes $\mathbb{Z}/3 \xrightarrow{3} \mathbb{Z}/3 \to \mathbb{Z}/3 \to 0$. Multiplication by $3$ on $\mathbb{Z}/3$ is the zero map, and the second map is an isomorphism. The sequence is exact, but with $0 \to$ in front it fails at the first term, since the zero map is not one to one.
2. It becomes $\mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/2 \to \mathbb{Z}/3 \otimes \mathbb{Z}/2 = 0 \to 0$. Multiplication by $3$ on $\mathbb{Z}/2$ is the identity, so $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0 \to 0$ is exact.
3. $(1, 2) \otimes (3, 1) = 3\, e_1 \otimes f_1 + e_1 \otimes f_2 + 6\, e_2 \otimes f_1 + 2\, e_2 \otimes f_2$.
4. $\mathbb{Z} \otimes \mathbb{Z}/6 \oplus \mathbb{Z}/3 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/6 \oplus \mathbb{Z}/3$.
:::

::: answer chk:tnsm-scalars
1. Over $\mathbb{Q}$: $0 \oplus \mathbb{Q} = \mathbb{Q}$, by @prop:tnsm-q-torsion. Over $\mathbb{F}_3$: $\mathbb{Z}/\gcd(3, 6) \oplus \mathbb{F}_3 \cong \mathbb{F}_3^2$.
2. The determinant is $4 - 6 = -2$, so the base change is invertible exactly when $p \neq 2$.
3. With $a + bi \mapsto (a + 2b, a - 2b)$, $2 + i \mapsto (4, 0)$ and $2 - i \mapsto (0, 4)$. Their product is $(0, 0)$, and indeed $(2 + i)(2 - i) = 5 = 0$ in $\mathbb{Z}[i]/(5)$.
:::

::: answer chk:tnsm-algebras
1. The inclusions $\mathbb{Q} \to \mathbb{Q}[x]$ and $\mathbb{Z}[x] \to \mathbb{Q}[x]$ give, by part 3 of @thm:tnsm-algebra, a ring homomorphism $h$ with $h(q \otimes p) = qp$. The group $\mathbb{Z}[x]$ is free on the powers $x^j$, so the elements $1 \otimes x^j$ are a basis of $\mathbb{Q} \otimes \mathbb{Z}[x]$ over $\mathbb{Q}$ (@thm:tnsm-free, for any rank). They go to the basis $x^j$ of $\mathbb{Q}[x]$, so $h$ is an isomorphism. This is the case $A = \mathbb{Q}$, $R = \mathbb{Z}$ of the last remark of @ex:tnsm-polynomials.
2. The row is $(2 - 1) \cdot 2 + 1 = 3$ and the column is $(1 - 1) \cdot 2 + 2 = 2$, so $\kappa(E_{21} \otimes E_{12}) = E_{32}$.
3. $\psi(i \otimes 1 - 1 \otimes i) = (i, i) - (i, -i) = (0, 2i)$ and $\psi(i \otimes 1 + 1 \otimes i) = (2i, 0)$. The product is $(0 \cdot 2i, 2i \cdot 0) = (0, 0)$.
:::

::: answer chk:tnsm-fields
1. Here $f = x^2 + 1$ has no real root, so it is irreducible over $\mathbb{R}$, and $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{R} \cong \mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$, a field.
2. If $(a + b\sqrt 3)^2 = 2$ with rational $a$ and $b$, then $2ab = 0$ and $a^2 + 3b^2 = 2$, and neither $a = 0$ nor $b = 0$ works. So $x^2 - 2$ is irreducible over $\mathbb{Q}(\sqrt 3)$, and the tensor product is a field by @thm:tnsm-fields. In a field, $e^2 = e$ gives $e(e - 1) = 0$, so $e = 0$ or $e = 1$.
3. With $s = -1$ the roots are $\gamma_{ij} = \alpha_i - \alpha_j$, and $\gamma_{ii} = 0$ for each of the $m \geq 2$ values of $i$. So $0$ is a repeated root of $h$.
:::

## Exercises

::: solution exr:tnsm-cyclic-pairs
1. By @prop:tnsm-cyclic-groups: $\mathbb{Z}/4$, $0$ and $\mathbb{Z}/5$.
2. $3 \otimes 5 \mapsto 15 \equiv 3$ in $\mathbb{Z}/4$, of order $4$.
3. The tensor $a \otimes b$ is $0$ when $4 \mid ab$. If $a \in \{0, 4\}$, all $12$ values of $b$ work; if $a \in \{2, 6\}$, the $6$ even $b$ work; if $a$ is odd, the $3$ multiples of $4$ work. So $2 \cdot 12 + 2 \cdot 6 + 4 \cdot 3 = 48$ of them are $0$.
:::

::: solution exr:tnsm-q-qz
1. Each element $c/n + \mathbb{Z}$ of $\mathbb{Q}/\mathbb{Z}$ has $n(c/n + \mathbb{Z}) = 0$, so $\mathbb{Q}/\mathbb{Z}$ is a torsion group, and @prop:tnsm-q-torsion gives $\mathbb{Q} \otimes \mathbb{Q}/\mathbb{Z} = 0$.
2. $\mathbb{Q} \otimes (\mathbb{Z}^2 \oplus \mathbb{Z}/7) \cong \mathbb{Q}^2$. Each element of $\mathbb{Q}/\mathbb{Z}$ is $7$ times an element, so the proof of @prop:tnsm-q-torsion gives $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{Z}/7 = 0$.
:::

::: solution exr:tnsm-reals
1. By Zorn's lemma, $\mathbb{R}$ has a basis $(b_\lambda)$ over $\mathbb{Q}$. It is infinite: with $n$ elements, $\mathbb{R}$ would be $\mathbb{Q}^n$ as a $\mathbb{Q}$-space, which is countable. As a $\mathbb{Q}$-space, $\mathbb{R} = \bigoplus_\lambda \mathbb{Q} b_\lambda$, so @prop:tnsm-direct-sums and @prop:tnsm-unit give $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R} \cong \bigoplus_\lambda \mathbb{R}$ over $\mathbb{R}$, of infinite dimension.
2. The numbers $1$ and $\sqrt 2$ are independent over $\mathbb{Q}$, since $\sqrt 2$ is irrational, so we can choose the basis with $b_1 = 1$ and $b_2 = \sqrt 2$. The tensors $b_\lambda \otimes b_\mu$ are a basis of $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R}$ over $\mathbb{Q}$ (@thm:tnsm-free), and $\sqrt 2 \otimes 1 = b_2 \otimes b_1$ and $1 \otimes \sqrt 2 = b_1 \otimes b_2$ are two different elements of it. The scalar $2$ lies in $\mathbb{Q}$, so it moves across: $2 \otimes 1 = 1 \otimes 2$.
:::

::: solution exr:tnsm-pure-tensor
1. The coefficient matrix is $\begin{pmatrix} 2 & 3 \\ 4 & 6 \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \end{pmatrix} \begin{pmatrix} 2 & 3 \end{pmatrix}$, so the tensor is $(1, 2) \otimes (2, 3)$.
2. The coefficient matrix of $x \otimes y$ is $xy^{\mathsf T}$, of determinant $0$. The matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ has determinant $-1$.
3. The matrix $2I_2$ has determinant $4 \neq 0$, so the tensor is not pure. Its image in $(\mathbb{Z}/2)^2 \otimes (\mathbb{Z}/2)^2$ is $0 = 0 \otimes 0$.
:::

::: solution exr:tnsm-base-change-group
Over $\mathbb{Q}$ the torsion goes, so the dimension is $2$. Over $\mathbb{F}_p$, $\mathbb{Z}/a$ gives $\mathbb{Z}/\gcd(p, a)$ and $\mathbb{Z}$ gives $\mathbb{F}_p$. So the dimensions are $1 + 1 + 2 = 4$ for $p = 2$, $0 + 1 + 2 = 3$ for $p = 3$ and $2$ for $p = 5$.
:::

::: solution exr:tnsm-poly-mod-n
1. By @thm:tnsm-quotient with $R = \mathbb{Z}$ and $I = n\mathbb{Z}$, $\mathbb{Z}/n \otimes \mathbb{Z}[x] \cong \mathbb{Z}[x]/n\mathbb{Z}[x]$, and reducing the coefficients gives $\mathbb{Z}[x]/n\mathbb{Z}[x] \cong (\mathbb{Z}/n)[x]$. The composite sends $\bar r \otimes p$ to $r\bar p$, which is multiplicative on pure tensors, so it is a ring isomorphism. The order of the factors does not matter, by $a \otimes b \mapsto b \otimes a$.
2. As in @ex:tnsm-gaussian-mod-p, $A \otimes \mathbb{F}_p \cong \mathbb{F}_p[x]/(x^2 + x + 1)$. For $p = 2$ the polynomial has no root, so the ring is a field with $4$ elements. For $p = 3$, $x^2 + x + 1 = (x - 1)^2$, and the class of $x - 1$ is a nonzero nilpotent. For $p = 7$, $x^2 + x + 1 = (x - 2)(x - 4)$, and the ring is $\mathbb{F}_7 \times \mathbb{F}_7$ by $a + b\bar x \mapsto (a + 2b, a + 4b)$. The idempotents are $e = 2 + 3\bar x \mapsto (1, 0)$ and $1 - e = 6 + 4\bar x \mapsto (0, 1)$.
:::

::: solution exr:tnsm-groups-two
1. The gcds are $\gcd(6, 4) = 2$, $\gcd(6, 24) = 6$, $\gcd(36, 4) = 4$ and $\gcd(36, 24) = 12$. The exponents of $2$ are $2, 2, 1, 1$ and those of $3$ are $1, 1$, so the invariant factors are $2, 2, 12, 12$, and the order is $2 \cdot 6 \cdot 4 \cdot 12 = 576$. The test `TestExercises` of `examples/A6/tensor` checks these numbers.
2. If a prime $p$ divides $|A|$ and $|B|$, it divides the largest invariant factors $a_s$ and $b_t$, and $\mathbb{Z}/\gcd(a_s, b_t) \neq 0$ is a summand. If the orders are coprime, each $\gcd(a_i, b_j)$ is $1$.
3. $\mathbb{Z}/n \otimes \mathbb{Z}/n \cong \mathbb{Z}/n$. For $A = \mathbb{Z}/2 \oplus \mathbb{Z}/2$, $A \otimes A \cong (\mathbb{Z}/2)^4$.
:::

::: solution exr:tnsm-qi-qi
1. Over $L = \mathbb{Q}(i)$, $x^2 + 1 = (x - i)(x + i)$, so @thm:tnsm-fields gives $\mathbb{Q}(i) \otimes \mathbb{Q}(i) \cong \mathbb{Q}(i) \times \mathbb{Q}(i)$ by $a \otimes b \mapsto (ab, \bar a b)$, as in @ex:tnsm-sqrt2. Then $1 \otimes 1 \mapsto (1, 1)$ and $i \otimes i \mapsto (-1, 1)$, so the idempotents are $\frac12(1 \otimes 1 - i \otimes i) \mapsto (1, 0)$ and $\frac12(1 \otimes 1 + i \otimes i) \mapsto (0, 1)$.
2. $\mathbb{Q}(\sqrt 2)$ lies in $\mathbb{R}$, so $x^2 + 1$ has no root there and is irreducible. The tensor product is the field $\mathbb{Q}(\sqrt 2)[x]/(x^2 + 1)$, of degree $2 \cdot 2 = 4$ over $\mathbb{Q}$. @alg:tnsm-fields finds $h = t^4 - 2t^2 + 9$ with $s = 1$, irreducible.
3. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$, and $\mathbb{C}[x]/((x - i)(x + i)) \cong \mathbb{C} \times \mathbb{C}$.
:::

::: solution exr:tnsm-presentation
1. Modulo $2$, $A$ is $\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$, of rank $1$, so $M \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$. Modulo $3$, $A$ is $0$, so $M \otimes \mathbb{Z}/3 \cong (\mathbb{Z}/3)^2$. Modulo $4$, $A$ is $\begin{pmatrix} 3 & 2 \\ 1 & 0 \end{pmatrix}$. The first column gives $3e_1 + e_2 = 0$, so $e_2 = e_1$, and the second gives $2e_1 = 0$. So $M \otimes \mathbb{Z}/4 \cong \mathbb{Z}/2$.
2. The gcd of the entries is $3$ and $\det A = 36 - 54 = -18$, so the Smith normal form is $\operatorname{diag}(3, 6)$ and $M \cong \mathbb{Z}/3 \oplus \mathbb{Z}/6$. Then @eq:tnsm-groups gives $0 \oplus \mathbb{Z}/2$, $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ and $0 \oplus \mathbb{Z}/2$.
:::

::: solution exr:tnsm-ranks
1. $A \cong \mathbb{Z}^r \oplus \bigoplus_i \mathbb{Z}/a_i$, and $\mathbb{Q} \otimes A \cong \mathbb{Q}^r$ by @prop:tnsm-direct-sums and @prop:tnsm-q-torsion.
2. $\mathbb{F}_p \otimes A \cong \mathbb{F}_p^r \oplus \bigoplus_i \mathbb{Z}/\gcd(p, a_i)$, and $\gcd(p, a_i)$ is $p$ when $p \mid a_i$ and $1$ otherwise.
3. $A = \mathbb{Z}/2$ and $B = \mathbb{Z}/4$: both give $0$ over $\mathbb{Q}$ and over $\mathbb{F}_p$ for $p$ odd, and $\mathbb{F}_2$ over $\mathbb{F}_2$.
:::

::: solution exr:tnsm-compute
`FieldFactors` gives the following, and the test `TestExercises` checks the degrees.

1. With $s = 2$, $h = (t^4 - 2)(t^4 - 162)(t^8 + 28t^4 + 2500)$, so $K \otimes K \cong K \times K \times F$ with $[F : \mathbb{Q}] = 8$. The roots $\alpha_i + 2\alpha_j$ explain the factors: $j = i$ gives $3\alpha_i$, the roots of $t^4 - 162$; $\alpha_j = -\alpha_i$ gives $-\alpha_i$, the roots of $t^4 - 2$; and $\alpha_j = \pm i\alpha_i$ gives $(1 \pm 2i)\alpha_i$. The field $F$ contains $\sqrt[4]{2}$ and $i$, and it is the splitting field of $x^4 - 2$.
2. With $s = 2$, $h = (t^4 + 1)(t^4 + 81)(t^4 - 8t^2 + 25)(t^4 + 8t^2 + 25)$, so $K \otimes K \cong K^4$.
3. With $s = 1$, $h = t^6 + 9t^4 - 4t^3 + 27t^2 + 36t + 31$ is irreducible, so $\mathbb{Q}(\sqrt[3]{2}) \otimes \mathbb{Q}(\sqrt{-3})$ is a field of degree $6$. With $s = 1$, $h = t^8 + 4t^6 + 2t^4 + 28t^2 + 1$ is irreducible, so $\mathbb{Q}(i) \otimes \mathbb{Q}(\sqrt[4]{2})$ is a field of degree $8$.
4. Both products in part 3 are fields. In part 2 the product is $K^4$, four copies of $K$. In part 1 there are two copies of $K$ and a larger field, as for $x^3 - 2$ in @ex:tnsm-cube-root.
:::

::: solution exr:tnsm-lean
The first map is `TensorProduct.lid` with $R = \mathbb{Z}$, and the second statement is `TensorProduct.lid_tmul` with $m$ and $r = 3$.

```lean
open scoped TensorProduct

example (M : Type*) [AddCommGroup M] : ℤ ⊗[ℤ] M ≃ₗ[ℤ] M :=
  TensorProduct.lid ℤ M

example (M : Type*) [AddCommGroup M] (m : M) :
    TensorProduct.lid ℤ M ((3 : ℤ) ⊗ₜ m) = (3 : ℤ) • m :=
  TensorProduct.lid_tmul m 3
```
:::

::: solution exr:tnsm-quaternions
1. $\rho$ is $\mathbb{R}$-linear and $\rho(1) = I_2$. We compute $\rho(i)^2 = \rho(j)^2 = -I_2$, $\rho(k) = \rho(i)\rho(j) = \begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}$ and $\rho(j)\rho(i) = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix} = -\rho(k)$. All products of $1, i, j, k$ in $\mathbb{H}$ follow from $i^2 = j^2 = -1$, $k = ij = -ji$ and the associative law, and so do the products of their images. So $\rho(qq') = \rho(q)\rho(q')$ for basis elements, and by bilinearity for all $q, q'$.
2. The map $(z, q) \mapsto z\rho(q)$ is $\mathbb{R}$-bilinear, so @thm:tnsm-universal gives an $\mathbb{R}$-linear $h$. A scalar matrix $z'I_2$ commutes with every matrix, so
$$ h\bigl((z \otimes q)(z' \otimes q')\bigr) = zz'\rho(q)\rho(q') = z\rho(q)\, z'\rho(q') = h(z \otimes q)\, h(z' \otimes q') . $$
Both sides of $h(ww') = h(w)h(w')$ are bilinear, so the rule holds for all $w, w'$, and $h(1 \otimes 1) = I_2$.
3. For $a, b \in \mathbb{C}$, $a\rho(1) + b\rho(i) = \operatorname{diag}(a + bi, a - bi)$, which is any diagonal matrix, and $c\rho(j) + d\rho(k) = \begin{pmatrix} 0 & -c - di \\ c - di & 0 \end{pmatrix}$, which is any matrix with zero diagonal. So the image of $h$, which contains these, is $M_2(\mathbb{C})$. Both sides have dimension $2 \cdot 4 = 8$ over $\mathbb{R}$ (@thm:tp-basis), so $h$ is an isomorphism.
:::

::: solution exr:tnsm-associative
1. For fixed $p$, $(m, n) \mapsto m \otimes (n \otimes p)$ is bilinear, so it gives a linear $\lambda_p : M \otimes N \to M \otimes (N \otimes P)$. The map $(x, p) \mapsto \lambda_p(x)$ is bilinear, since both sides of each rule agree on pure tensors $x$, so it gives $\alpha$. The elements $(m \otimes n) \otimes p$ generate the source, so $\alpha$ is unique.
2. In the same way there is a linear $\beta$ with $\beta(m \otimes (n \otimes p)) = (m \otimes n) \otimes p$. Then $\beta\alpha$ and $\alpha\beta$ are the identity on generators, hence everywhere.
3. $(m, n) \mapsto n \otimes m$ is bilinear and gives $\sigma : M \otimes N \to N \otimes M$. The same map in the other direction is inverse to $\sigma$ on pure tensors.
:::

::: solution exr:tnsm-hom
1. By @thm:tnsm-universal and part 2 of @prop:tnsm-commutative, $R$-linear maps $f : M \otimes N \to P$ match the bilinear maps $\beta : M \times N \to P$, by $\beta(m, n) = f(m \otimes n)$. A bilinear $\beta$ matches the linear map $m \mapsto \beta(m, -)$ from $M$ to $\operatorname{Hom}_R(N, P)$: linearity in $n$ says that $\beta(m, -)$ lies in $\operatorname{Hom}_R(N, P)$, and linearity in $m$ says that $m \mapsto \beta(m, -)$ is linear. Both matches are bijective and additive.
2. A homomorphism $\mathbb{Z}/6 \to \mathbb{Q}/\mathbb{Z}$ sends $1$ to an element killed by $6$, one of $k/6 + \mathbb{Z}$, so $\operatorname{Hom}(\mathbb{Z}/6, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/6$. A homomorphism $\mathbb{Z}/4 \to \mathbb{Z}/6$ sends $1$ to an element killed by $4$, which is $0$ or $3$. So the group is $\mathbb{Z}/2$. Directly, $\mathbb{Z}/4 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/2$, and $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2$, with images $0$ and $\frac12 + \mathbb{Z}$.
:::

::: solution exr:tnsm-number-fields-reals
1. By @thm:tnsm-fields, $K \otimes \mathbb{R} \cong \mathbb{R}[x]/(f)$. Over $\mathbb{R}$, $f$ is a product of $r$ linear factors and $c$ irreducible quadratics, one for each pair of conjugate roots. The factors are distinct, since an irreducible $f$ over $\mathbb{Q}$ is coprime to $f'$ and has no repeated root. Part 3 of @thm:tnsm-fields gives $\mathbb{R}^r \times \mathbb{C}^c$, since $\mathbb{R}[x]/(q) \cong \mathbb{C}$ for an irreducible quadratic $q$.
2. $x^3 - 2$: $r = 1$, $c = 1$. $x^4 - 2$: $r = 2$, $c = 1$. $x^4 + 1$: $r = 0$, $c = 2$.
3. $(\sqrt 2 \otimes 1 - 1 \otimes \sqrt 2)(\sqrt 2 \otimes 1 + 1 \otimes \sqrt 2) = 2 \otimes 1 - 1 \otimes 2 = 0$. Neither factor is $0$, since $\sqrt 2 \otimes 1$ and $1 \otimes \sqrt 2$ are different elements of a basis (@exr:tnsm-reals).
:::

::: solution exr:tnsm-whitney1938
1. By @cor:snf-abelian-groups, $A \cong \mathbb{Z}^r \oplus A_t$ and $B \cong \mathbb{Z}^s \oplus B_t$. Expand with @prop:tnsm-direct-sums, and use $\mathbb{Z}^r \otimes \mathbb{Z}^s \cong \mathbb{Z}^{rs}$, $\mathbb{Z}^r \otimes B_t \cong B_t^r$ and $A_t \otimes \mathbb{Z}^s \cong A_t^s$ (@thm:tnsm-free).
2. Write $x = \sum_i a_i \otimes b_i$, and let $A'$ and $B'$ be generated by the $a_i$ and the $b_i$. For the second claim, let $y'$ in the free group $F'$ on $A' \times B'$ represent $x'$. In the free group $F$ on $A \times B$, which contains $F'$, $y'$ lies in $K$, so it is a finite integer combination of generators @eq:tnsm-relations. These involve finitely many elements of $A$ and of $B$. Let $A''$ and $B''$ be generated by $A'$, $B'$ and these elements. Each of the generators is then a generator of the subgroup $K''$ for $A'' \otimes B''$, so $y' \in K''$, and $x'$ goes to $0$ in $A'' \otimes B''$.
3. Let $nx = 0$ with $n \geq 1$. Choose $x' \in A' \otimes B'$ as in part 2. Then $nx'$ goes to $0$ in $A \otimes B$, so it goes to $0$ in some $A'' \otimes B''$. The groups $A''$ and $B''$ are finitely generated and torsion-free, so they are free, and $A'' \otimes B'' \cong \mathbb{Z}^{r''s''}$ has no torsion. So the image $x''$ of $x'$ in $A'' \otimes B''$, with $nx'' = 0$, is $0$, and $x$, the image of $x''$, is $0$.
:::

::: solution exr:tnsm-lam1999
1. Write $\sum_i q_i \otimes y_i$ with $q_i = c_i/n$ over a common denominator. Then $q_i \otimes y_i = \frac1n \otimes c_iy_i$, and the sum is $\frac1n \otimes \sum_i c_i y_i$.
2. If $ky = 0$, then $\frac1n \otimes y = \frac{k}{kn} \otimes y = \frac{1}{kn} \otimes ky = 0$, as in @prop:tnsm-q-torsion. Conversely, let $N_{\mathbb{Q}}$ be the set of pairs $(y, n)$ with $n \geq 1$, written $y/n$, where $y/n = y'/n'$ when $k(n'y - ny') = 0$ for some $k \geq 1$, with $y/n + y'/n' = (n'y + ny')/(nn')$. The checks are those for the fractions of a domain, with the extra factor $k$. The map $(c/e, y) \mapsto cy/e$ from $\mathbb{Q} \times N$ to $N_{\mathbb{Q}}$ is well defined and additive in each variable, and it sends $(\frac1n, y)$ to $y/n$. If $\frac1n \otimes y = 0$, then $y/n = 0/1$, that is, $ky = 0$ for some $k \geq 1$.
3. By part 1 an element of $\mathbb{Q} \otimes M$ is $\frac1n \otimes m$. If $(1 \otimes f)(\frac1n \otimes m) = \frac1n \otimes f(m) = 0$, then $k f(m) = f(km) = 0$ for some $k \geq 1$ by part 2. Since $f$ is one to one, $km = 0$, and part 2 gives $\frac1n \otimes m = 0$.
:::
