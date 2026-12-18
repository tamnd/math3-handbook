---
title: Tensor products of fields
---

## Adjoining a root over a bigger field

@ex:tnsm-gaussian-mod-p and @prop:tnsm-cc follow one pattern, which the next theorem states.

::: theorem thm:tnsm-fields (Tensor products with an adjoined root)
Let $k \subseteq L$ be fields, let $f \in k[x]$ be monic of degree $n \geq 1$, and let $K = k[x]/(f)$. Let $f = g_1^{e_1} \cdots g_r^{e_r}$ in $L[x]$, with $g_1, \dots, g_r$ distinct, monic and irreducible.

1. There is an isomorphism of $k$-algebras $K \otimes_k L \cong L[x]/(f)$ with $\bar x^j \otimes c \mapsto c\bar x^j$.
2. $L[x]/(f) \cong L[x]/(g_1^{e_1}) \times \dots \times L[x]/(g_r^{e_r})$.
3. $K \otimes_k L$ has a nonzero nilpotent element exactly when some $e_i \geq 2$. If all $e_i = 1$, it is a product of $r$ fields $L[x]/(g_i)$, of degrees $\deg g_i$ over $L$.
:::

::: proof
1. By part 3 of @thm:tnsm-algebra, the $k$-algebra maps $K \to L[x]/(f)$, $\bar x \mapsto \bar x$, and $L \to L[x]/(f)$ give $h$ with $h(\bar x^j \otimes c) = c\bar x^j$. It is $L$-linear, with $L$ acting on the right factor. By @prop:quo-polys-mod-p and @thm:tnsm-free, the $\bar x^j \otimes 1$ with $j < n$ form a basis of $K \otimes_k L$ over $L$, and $h$ sends them to the basis $\bar x^j$ of $L[x]/(f)$.

2. Distinct monic irreducibles are coprime, so the ideals $(g_i^{e_i})$ of $L[x]$ are pairwise coprime (@def:rcrt-coprime), with product $(f)$. Apply @thm:rcrt-crt.

3. If $e_i \geq 2$, the class of $g_i$ is a nonzero nilpotent in the factor $L[x]/(g_i^{e_i})$. If all $e_i = 1$, each $L[x]/(g_i)$ is a field (@prop:rquo-irreducible-maximal), and a product of fields has no nonzero nilpotent.
:::

## Three examples

::: example ex:tnsm-sqrt2 (Two copies of $\mathbb{Q}(\sqrt 2)$)
Let $K = L = \mathbb{Q}(\sqrt 2)$, with $f = x^2 - 2 = (x - \sqrt 2)(x + \sqrt 2)$ over $L$. The theorem gives
$$ \mathbb{Q}(\sqrt 2) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 2) \cong \mathbb{Q}(\sqrt 2) \times \mathbb{Q}(\sqrt 2), \qquad a \otimes b \mapsto (ab, \ \sigma(a)b) , $$
where $\sigma(p + q\sqrt 2) = p - q\sqrt 2$. Since $\sqrt 2 \otimes \sqrt 2$ maps to $(2, -2)$, the idempotents $\frac12(1 \otimes 1) \pm \frac14(\sqrt 2 \otimes \sqrt 2)$ map to $(1, 0)$ and $(0, 1)$.
:::

::: example ex:tnsm-cube-root (Two copies of $\mathbb{Q}(\sqrt[3]{2})$)
Let $\alpha = \sqrt[3]{2}$ and $K = L = \mathbb{Q}(\alpha)$. Over $L$,
$$ x^3 - 2 = (x - \alpha)(x^2 + \alpha x + \alpha^2) . $$
The quadratic factor is irreducible over $L \subseteq \mathbb{R}$, since its roots $\alpha\omega$ and $\alpha\omega^2$, with $\omega = e^{2\pi i/3}$, are not real. So
$$ \mathbb{Q}(\alpha) \otimes_{\mathbb{Q}} \mathbb{Q}(\alpha) \cong \mathbb{Q}(\alpha) \times \mathbb{Q}(\alpha)[x]/(x^2 + \alpha x + \alpha^2) . $$
The second factor is a field of degree $6$ over $\mathbb{Q}$ with the roots $\alpha$ and $\bar x$ of $x^3 - 2$, so it is a splitting field $\mathbb{Q}(\alpha, \alpha\omega)$. The dimensions agree: $3 + 6 = 9 = 3 \cdot 3$.
:::

::: example ex:tnsm-inseparable (A tensor product with a nilpotent)
Let $k = \mathbb{F}_p(t)$, and let $K = k(u)$ with $u^p = t$. Over $K$ the Frobenius map (@prop:idom-frobenius-hom) gives
$$ x^p - t = x^p - u^p = (x - u)^p . $$
So a monic factor of $x^p - t$ in $k[x]$ of degree $j$, with $0 < j < p$, is $(x - u)^j$, and its coefficient $-ju$ of $x^{j-1}$ lies in $k$. As $j \neq 0$ in $\mathbb{F}_p$, $u \in k$, so $t = (a/b)^p$ for polynomials $a$ and $b$. But $\deg(t\,b^p) = 1 + p\deg b$ and $\deg a^p = p \deg a$ differ. So $x^p - t$ is irreducible over $k$, and $K = k[x]/(x^p - t)$ has degree $p$.

In the theorem $r = 1$ and $e_1 = p$, so $K \otimes_k K \cong K[x]/((x - u)^p)$. Then $\varepsilon = u \otimes 1 - 1 \otimes u$ goes to the nonzero class of $x - u$, and
$$ \varepsilon^p = u^p \otimes 1 - 1 \otimes u^p = t \otimes 1 - 1 \otimes t = 0 , $$
since $t \in k$ moves across the tensor sign. So $K \otimes_k K$ is not a product of fields. Its only idempotents are $0$ and $1$, since every element outside the ideal $(\varepsilon)$ is a unit.
:::

::: figure fig:tnsm-inseparable {fig=a6-tnsm-inseparable width=0.9}
The powers of $\varepsilon = u \otimes 1 - 1 \otimes u$ in $K \otimes_k K$ for $K = \mathbb{F}_p(t)(u)$, $u^p = t$, and $p = 2, 3, 5$. Each arrow is multiplication by $\varepsilon$. The powers $1, \varepsilon, \dots, \varepsilon^{p-1}$ are a basis of $K \otimes_k K \cong K[x]/((x - u)^p)$ over $K$, and the next step reaches $0$.
:::

## Computing the factors

For number fields we can factor one polynomial over $\mathbb{Q}$ instead of $f$ over $L$. Let $C(f)$ and $C(g)$ be the companion matrices of $f$ and $g$ (@def:rcf-companion), with characteristic polynomials $f$ and $g$ (@thm:rcf-cyclic-companion).

::: lemma lem:tnsm-kronecker-sum (One generator for $K \otimes L$)
Let $f, g \in \mathbb{Q}[x]$ be monic and irreducible, of degrees $m$ and $n$, with complex roots $\alpha_1, \dots, \alpha_m$ and $\beta_1, \dots, \beta_n$. Let $K = \mathbb{Q}[x]/(f)$, $L = \mathbb{Q}[y]/(g)$ and $s \in \mathbb{Q}$. Let $h$ be the characteristic polynomial of $C(f) \otimes I_n + s\, I_m \otimes C(g)$:
$$ h(t) = \det\bigl(tI_{mn} - C(f) \otimes I_n - s\, I_m \otimes C(g)\bigr) = \prod_{i=1}^m \prod_{j=1}^n (t - \alpha_i - s\beta_j) . $$ {#eq:tnsm-kronecker-sum}
If $h$ has no repeated root, then $\mathbb{Q}[t]/(h) \cong K \otimes_{\mathbb{Q}} L$ by $t \mapsto \tau = \bar x \otimes 1 + s(1 \otimes \bar y)$. This holds for all but finitely many $s$.
:::

::: proof
The matrix has rational entries, so $h \in \mathbb{Q}[t]$ is monic of degree $mn$. By @prop:tp-kronecker-eigen, applied to $C(f)$ and $s\,C(g)$, its eigenvalues with multiplicities are the sums $\gamma_{ij} = \alpha_i + s\beta_j$, as in @eq:tnsm-kronecker-sum.

Let $A = K \otimes_{\mathbb{Q}} L$, of dimension $mn$, and let $\theta : \mathbb{Q}[t] \to A$ send $t$ to $\tau$. Since $A$ has finite dimension, $\ker \theta = (p_0)$ for a monic $p_0$. Part 3 of @thm:tnsm-algebra joins evaluation at $\alpha_i$ on $K$ and at $\beta_j$ on $L$ into $\chi_{ij} : A \to \mathbb{C}$, with $\chi_{ij}(\tau) = \gamma_{ij}$. So $p_0(\gamma_{ij}) = \chi_{ij}(p_0(\tau)) = 0$ for all $mn$ distinct roots $\gamma_{ij}$ of $h$, and $h$ divides $p_0$. But $\mathbb{Q}[t]/(p_0)$ embeds in $A$, so $\deg p_0 \leq mn$. Hence $p_0 = h$, and $\theta$ maps onto $A$.

An irreducible polynomial over $\mathbb{Q}$ is coprime to its derivative, so its roots are distinct. So $\gamma_{ij} = \gamma_{kl}$ with $(i, j) \neq (k, l)$ forces $j \neq l$ and $s = (\alpha_k - \alpha_i)/(\beta_j - \beta_l)$. This excludes finitely many $s$.
:::

Factor $h = h_1 \cdots h_r$ into distinct monic irreducibles over $\mathbb{Q}$. By @thm:rcrt-crt, $K \otimes_{\mathbb{Q}} L \cong \prod_i \mathbb{Q}[t]/(h_i)$, a product of fields. When $f, g \in \mathbb{Z}[x]$ and $s \in \mathbb{Z}$, we get $h \in \mathbb{Z}[t]$. By Gauss's lemma (@thm:pring-gauss-lemma), its monic factors in $\mathbb{Q}[t]$ have integer coefficients. So we can find each $h_i$ from approximate roots and check it exactly.

::: algorithm alg:tnsm-fields (The factors of a tensor product of number fields)
Input: monic irreducible $f, g \in \mathbb{Z}[x]$ of degrees $m$ and $n$. Output: the monic irreducible factors $h_1, \dots, h_r$ of $h$, with $\mathbb{Q}[x]/(f) \otimes_{\mathbb{Q}} \mathbb{Q}[y]/(g) \cong \prod_i \mathbb{Q}[t]/(h_i)$.

1. for $s = 1, 2, 3, \dots$
2. | compute $h$, the characteristic polynomial of $C(f) \otimes I_n + s\, I_m \otimes C(g)$, exactly
3. | stop when $\gcd(h, h') = 1$
4. compute approximations of the $mn$ complex roots of $h$
5. for $d = 1, 2, \dots, mn$, and for each set $S$ of $d$ roots that are not used yet
6. | round the coefficients of $\prod_{\gamma \in S}(t - \gamma)$ to integers, which gives $q$
7. | if $q$ divides $h$ exactly in $\mathbb{Z}[t]$, output $q$, mark the roots in $S$ as used, and replace $h$ by $h/q$
8. stop when $h = 1$
:::

Each $q$ found is irreducible, since a proper factor would be a smaller set of roots, found before. Coarse roots make the exact division in step 7 fail, so a wrong factor is never output. It is enough to try the sets that contain the first unused root, since it lies in exactly one factor. The function `FieldFactors(f, g []int64)` in `examples/A6/tensor` follows these steps. It builds the matrix of step 2 with the Kronecker product of `examples/A2/tensor` and finds its characteristic polynomial over $\mathbb{Q}$ with exact fractions:

```go file=examples/A6/tensor/tensor.go region=norm
X, Y := companion(f), companion(g)
A := a2.Kron(X, identity(len(g)-1))
B := a2.Kron(identity(len(f)-1), Y)
n := len(A)
m := make([][]*big.Rat, n)
for i := range m {
    m[i] = make([]*big.Rat, n)
    for j := range m[i] {
        m[i][j] = new(big.Rat).SetInt64(int64(A[i][j]) + s*int64(B[i][j]))
    }
}
return charPoly(m)
```

Its tests check these examples and the Compute exercise.

::: example ex:tnsm-field-factors (The algorithm on two examples)
For $f = g = x^2 - 2$, $s = 1$ gives $h = t^2(t^2 - 8)$, with the double root $0 = \sqrt 2 - \sqrt 2 = -\sqrt 2 + \sqrt 2$. The shift $s = 2$ gives
$$ h = t^4 - 20t^2 + 36 = (t^2 - 2)(t^2 - 18) , $$
two fields of degree $2$, as in @ex:tnsm-sqrt2.

For $f = g = x^3 - 2$, $s = 1$ fails again, since $\alpha_i + \alpha_j = \alpha_j + \alpha_i$. With $s = 2$,
$$ h = t^9 - 54t^6 + 108t^3 - 5832 = (t^3 - 54)(t^6 + 108) . $$
The roots of $t^3 - 54$ are the numbers $3\alpha_i$, so $\mathbb{Q}[t]/(t^3 - 54) \cong \mathbb{Q}(\alpha)$. The six sums $\alpha_i + 2\alpha_j$ with $i \neq j$ are the roots of $t^6 + 108$, the field of degree $6$ in @ex:tnsm-cube-root.
:::

::: figure fig:tnsm-fields {fig=a6-tnsm-fields width=0.9}
(a) The roots $\alpha_1 = \sqrt[3]{2}$, $\alpha_2$ and $\alpha_3$ of $x^3 - 2$. (b) The nine roots $\alpha_i + 2\alpha_j$ of $h$ for $s = 2$. The three numbers $3\alpha_i$ on the outer circle are the roots of $t^3 - 54$, the factor $\mathbb{Q}(\sqrt[3]{2})$. The six with $i \neq j$ on the inner circle are the roots of $t^6 + 108$, the factor of degree $6$.
:::

::: check chk:tnsm-fields
1. Describe $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{R}$ with @thm:tnsm-fields.
2. Why does $\mathbb{Q}(\sqrt 2) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 3)$ have no idempotent other than $0$ and $1$?
3. Let $f = g$ have degree $m \geq 2$. Why does the shift $s = -1$ never give a polynomial $h$ with distinct roots?
:::
