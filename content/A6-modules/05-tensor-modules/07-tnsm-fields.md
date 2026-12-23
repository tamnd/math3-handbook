---
title: Tensor products of fields
---

## Adjoining a root over a bigger field

@ex:tnsm-gaussian-mod-p and @prop:tnsm-cc share the pattern below.

::: theorem thm:tnsm-fields (Tensor products with an adjoined root) {lean="none: the proof needs an isomorphism from the tensor product with a field made by adjoining a root to a quotient of a polynomial ring, a long construction that is not in Lean yet"}
Let $k \subseteq L$ be fields, $f \in k[x]$ monic of degree $n \geq 1$, and $K = k[x]/(f)$. Let $f = g_1^{e_1} \cdots g_r^{e_r}$ in $L[x]$, with the $g_i$ distinct, monic and irreducible.

1. There is an isomorphism of $k$-algebras $K \otimes_k L \cong L[x]/(f)$ with $\bar x^j \otimes c \mapsto c\bar x^j$.
2. $L[x]/(f) \cong L[x]/(g_1^{e_1}) \times \dots \times L[x]/(g_r^{e_r})$.
3. $K \otimes_k L$ has a nonzero nilpotent exactly when some $e_i \geq 2$. If all $e_i = 1$, it is a product of $r$ fields $L[x]/(g_i)$, of degrees $\deg g_i$ over $L$.
:::

::: proof
1. Part 3 of @thm:tnsm-algebra, applied to $\bar x \mapsto \bar x$ and to the inclusion of $L$, gives the map $h$ of part 1. It is $L$-linear, and it sends the $L$-basis $\bar x^j \otimes 1$, $j < n$, of $K \otimes_k L$ (@prop:quo-polys-mod-p, @thm:tnsm-free) to the basis $\bar x^j$ of $L[x]/(f)$.

2. Distinct monic irreducibles are coprime, so the ideals $(g_i^{e_i})$ are pairwise coprime (@def:rcrt-coprime), with product $(f)$. Apply @thm:rcrt-crt.

3. If $e_i \geq 2$, the class of $g_i$ is a nonzero nilpotent in $L[x]/(g_i^{e_i})$. If all $e_i = 1$, the $L[x]/(g_i)$ are fields (@prop:rquo-irreducible-maximal), and a product of fields has no nonzero nilpotent.
:::

## Three examples

::: example ex:tnsm-sqrt2 (Two copies of $\mathbb{Q}(\sqrt 2)$)
Let $K = L = \mathbb{Q}(\sqrt 2)$, with $f = x^2 - 2 = (x - \sqrt 2)(x + \sqrt 2)$ over $L$. The theorem gives
$$ \mathbb{Q}(\sqrt 2) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 2) \cong \mathbb{Q}(\sqrt 2) \times \mathbb{Q}(\sqrt 2), \qquad a \otimes b \mapsto (ab, \ \sigma(a)b) , $$
where $\sigma(p + q\sqrt 2) = p - q\sqrt 2$.
:::

::: example ex:tnsm-cube-root (Two copies of $\mathbb{Q}(\sqrt[3]{2})$)
Let $\alpha = \sqrt[3]{2}$ and $K = L = \mathbb{Q}(\alpha)$. Over $L$,
$$ x^3 - 2 = (x - \alpha)(x^2 + \alpha x + \alpha^2) . $$
The quadratic factor is irreducible over $L \subseteq \mathbb{R}$, as its roots $\alpha\omega$ and $\alpha\omega^2$ are not real ($\omega = e^{2\pi i/3}$). So
$$ \mathbb{Q}(\alpha) \otimes_{\mathbb{Q}} \mathbb{Q}(\alpha) \cong \mathbb{Q}(\alpha) \times \mathbb{Q}(\alpha)[x]/(x^2 + \alpha x + \alpha^2) . $$
The second factor has degree $6$ over $\mathbb{Q}$ and contains the roots $\alpha$ and $\bar x$ of $x^3 - 2$, so it is a splitting field $\mathbb{Q}(\alpha, \alpha\omega)$.
:::

::: example ex:tnsm-inseparable (A tensor product with a nilpotent)
Let $k = \mathbb{F}_p(t)$ and $K = k(u)$ with $u^p = t$. Over $K$ the Frobenius map (@prop:idom-frobenius-hom) gives
$$ x^p - t = x^p - u^p = (x - u)^p . $$
So a monic factor of $x^p - t$ in $k[x]$ of degree $0 < j < p$ is $(x - u)^j$, and its coefficient $-ju$ of $x^{j-1}$ lies in $k$. As $j \neq 0$ in $\mathbb{F}_p$, $u \in k$, so $t = (a/b)^p$ for polynomials $a$ and $b$. But $\deg(t\,b^p) = 1 + p\deg b$ and $\deg a^p = p \deg a$ differ. So $x^p - t$ is irreducible over $k$, and $K = k[x]/(x^p - t)$ has degree $p$.

Here $r = 1$ and $e_1 = p$, so $K \otimes_k K \cong K[x]/((x - u)^p)$. Then $\varepsilon = u \otimes 1 - 1 \otimes u$ goes to the nonzero class of $x - u$, and
$$ \varepsilon^p = u^p \otimes 1 - 1 \otimes u^p = t \otimes 1 - 1 \otimes t = 0 , $$
since $t \in k$ moves across the tensor sign. So $K \otimes_k K$ is not a product of fields. @fig:tnsm-inseparable shows the powers of $\varepsilon$.
:::

::: figure fig:tnsm-inseparable {fig=a6-tnsm-inseparable width=0.9}
The powers of $\varepsilon = u \otimes 1 - 1 \otimes u$ in $K \otimes_k K$ for $K = \mathbb{F}_p(t)(u)$, $u^p = t$, and $p = 2, 3, 5$. Each arrow is multiplication by $\varepsilon$. The powers $1, \varepsilon, \dots, \varepsilon^{p-1}$ are a basis of $K \otimes_k K \cong K[x]/((x - u)^p)$ over $K$, and the next step reaches $0$.
:::

## Computing the factors

For number fields, one factorization over $\mathbb{Q}$ is enough. Let $C(f)$ and $C(g)$ be the companion matrices of $f$ and $g$ (@def:rcf-companion), with characteristic polynomials $f$ and $g$ (@thm:rcf-cyclic-companion).

::: lemma lem:tnsm-kronecker-sum (One generator for $K \otimes L$) {lean="none: the proof needs the root formula for a resultant and a choice that makes a polynomial squarefree, a long argument that is not in Lean yet"}
Let $f, g \in \mathbb{Q}[x]$ be monic and irreducible, of degrees $m$ and $n$, with complex roots $\alpha_1, \dots, \alpha_m$ and $\beta_1, \dots, \beta_n$. Let $K = \mathbb{Q}[x]/(f)$, $L = \mathbb{Q}[y]/(g)$ and $s \in \mathbb{Q}$. Let $h$ be the characteristic polynomial of $C(f) \otimes I_n + s\, I_m \otimes C(g)$:
$$ h(t) = \det\bigl(tI_{mn} - C(f) \otimes I_n - s\, I_m \otimes C(g)\bigr) = \prod_{i=1}^m \prod_{j=1}^n (t - \alpha_i - s\beta_j) . $$ {#eq:tnsm-kronecker-sum}
If $h$ has no repeated root, then $\mathbb{Q}[t]/(h) \cong K \otimes_{\mathbb{Q}} L$ by $t \mapsto \tau = \bar x \otimes 1 + s(1 \otimes \bar y)$. This holds for all but finitely many $s$.
:::

::: proof
The matrix is rational, so $h \in \mathbb{Q}[t]$. By @prop:tp-kronecker-eigen, applied to $C(f)$ and $s\,C(g)$, its eigenvalues with multiplicities are the sums $\gamma_{ij} = \alpha_i + s\beta_j$, as in @eq:tnsm-kronecker-sum.

Let $\theta : \mathbb{Q}[t] \to A = K \otimes_{\mathbb{Q}} L$, of dimension $mn$, send $t$ to $\tau$. As $\dim A$ is finite, $\ker \theta = (p_0)$ for a monic $p_0$. Part 3 of @thm:tnsm-algebra joins evaluation at $\alpha_i$ on $K$ and at $\beta_j$ on $L$ into $\chi_{ij} : A \to \mathbb{C}$, with $\chi_{ij}(\tau) = \gamma_{ij}$. So $p_0(\gamma_{ij}) = \chi_{ij}(p_0(\tau)) = 0$ for the $mn$ distinct roots of $h$, and $h$ divides $p_0$. But $\mathbb{Q}[t]/(p_0)$ embeds in $A$, so $\deg p_0 \leq mn$. Hence $p_0 = h$, and $\theta$ maps onto $A$.

Irreducible polynomials over $\mathbb{Q}$ have distinct roots, as they are coprime to their derivatives. So $\gamma_{ij} = \gamma_{kl}$ with $(i, j) \neq (k, l)$ forces $j \neq l$ and $s = (\alpha_k - \alpha_i)/(\beta_j - \beta_l)$. This excludes finitely many $s$.
:::

So $K \otimes_{\mathbb{Q}} L \cong \prod_i \mathbb{Q}[t]/(h_i)$ for the monic irreducible factors $h_i$ of $h$ (@thm:rcrt-crt). When $f, g \in \mathbb{Z}[x]$ and $s \in \mathbb{Z}$, $h \in \mathbb{Z}[t]$. By Gauss's lemma (@thm:pring-gauss-lemma) in the form of @prop:pring-irreducible-over-fraction-field, its monic factors in $\mathbb{Q}[t]$ have integer coefficients. So we can find each $h_i$ from approximate roots and check it exactly.

::: algorithm alg:tnsm-fields (The factors of a tensor product of number fields) {lean="none: the proof that the method is correct rests on the tensor product of fields and the generator lemma of this chapter, which are not in Lean yet"}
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

Each $q$ is irreducible, as a proper factor would come from a smaller set, found before. A wrong $q$ fails the exact division in step 7, so it is never output. The function `FieldFactors(f, g []int64)` in `examples/A6/tensor` follows these steps. It builds the matrix of step 2 with the Kronecker product of `examples/A2/tensor` and computes its characteristic polynomial exactly:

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

::: example ex:tnsm-field-factors (The algorithm on two examples)
For $f = g = x^2 - 2$, $s = 1$ gives $h = t^2(t^2 - 8)$, with the double root $0$. The shift $s = 2$ gives
$$ h = t^4 - 20t^2 + 36 = (t^2 - 2)(t^2 - 18) , $$
two fields of degree $2$, as in @ex:tnsm-sqrt2.

For $f = g = x^3 - 2$, $s = 1$ fails again, since $\alpha_i + \alpha_j = \alpha_j + \alpha_i$. With $s = 2$,
$$ h = t^9 - 54t^6 + 108t^3 - 5832 = (t^3 - 54)(t^6 + 108) . $$
@fig:tnsm-fields shows the roots: $t^3 - 54$ gives $\mathbb{Q}(\alpha)$, and $t^6 + 108$ gives the field of degree $6$ in @ex:tnsm-cube-root.
:::

::: figure fig:tnsm-fields {fig=a6-tnsm-fields width=0.9}
(a) The roots $\alpha_1 = \sqrt[3]{2}$, $\alpha_2$ and $\alpha_3$ of $x^3 - 2$. (b) The nine roots $\alpha_i + 2\alpha_j$ of $h$ for $s = 2$. The three numbers $3\alpha_i$ on the outer circle are the roots of $t^3 - 54$, the factor $\mathbb{Q}(\sqrt[3]{2})$. The six with $i \neq j$ on the inner circle are the roots of $t^6 + 108$, the factor of degree $6$.
:::

::: check chk:tnsm-fields
1. Describe $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{R}$ with @thm:tnsm-fields.
2. Why does $\mathbb{Q}(\sqrt 2) \otimes_{\mathbb{Q}} \mathbb{Q}(\sqrt 3)$ have no idempotent other than $0$ and $1$?
3. Let $f = g$ have degree $m \geq 2$. Why does the shift $s = -1$ never give a polynomial $h$ with distinct roots?
:::
