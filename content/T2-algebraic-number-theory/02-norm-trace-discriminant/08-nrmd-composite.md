---
title: Composite fields
---

Let $K$ and $L$ be number fields in $\mathbb{C}$ whose integers we know. This section finds the integers of the [[compositum|compositum]] $KL$ in the case that the two discriminants have no common factor.

## The theorem

If $x_1, \dots, x_k$ and $w_1, \dots, w_l$ are integral bases of $K$ and $L$, then the products $x_iw_j$ span $KL$ over $\mathbb{Q}$. They are a basis exactly when $[KL : \mathbb{Q}] = kl$. They are integers, but they need not span all of $\mathcal{O}_{KL}$.

::: theorem thm:nrmd-composite (Integers of a compositum) {lean="none: this library has the discriminant formula only up to sign, and not the integral basis of products"}
Let $K$ and $L$ be number fields of degrees $k$ and $l$ with $[KL : \mathbb{Q}] = kl$ and $\gcd(d_K, d_L) = 1$. Let $x_1, \dots, x_k$ be an integral basis of $K$ and $w_1, \dots, w_l$ one of $L$. Then the $kl$ products $x_iw_j$ are an integral basis of $KL$, and
$$ d_{KL} = d_K^{\,l}\, d_L^{\,k} . $$ {#eq:nrmd-composite}
:::

::: proof
Let $z \in \mathcal{O}_{KL}$. The products are a basis of $KL$ over $\mathbb{Q}$, so
$$ z = \sum_{i,j} \frac{c_{ij}}{r}\, x_iw_j $$
with integers $c_{ij}$ and $r \ge 1$. We may assume that $r$ and all the $c_{ij}$ have no common factor larger than $1$. We must show that $r = 1$, and for this we show that $r$ divides $d_K$ and $d_L$.

*Embeddings.* An embedding of $KL$ in $\mathbb{C}$ is determined by its restrictions to $K$ and to $L$. There are $kl$ embeddings of $KL$, and there are $kl$ pairs of an embedding of $K$ and one of $L$ (@prop:nfld-embeddings). So each pair comes from exactly one embedding of $KL$. In particular, let $\sigma_1, \dots, \sigma_k$ be the embeddings of $K$, and let $\tau_h$ be the embedding of $KL$ that is $\sigma_h$ on $K$ and fixes every element of $L$.

*A linear system.* Put $y_i = \sum_j \frac{c_{ij}}{r}w_j \in L$, so that $z = \sum_i y_ix_i$. We apply $\tau_1, \dots, \tau_k$ and get $k$ equations
$$ \tau_h(z) = \sum_{i=1}^{k} \tau_h(x_i)\, y_i , \qquad h = 1, \dots, k . $$
Let $D = \det(\tau_h(x_i)) = \det(\sigma_h(x_i))$. By @prop:nrmd-square, $D^2 = \operatorname{disc}(x_1, \dots, x_k) = d_K \ne 0$. By Cramer's rule $D y_i = D_i$, where $D_i$ is the determinant of the matrix in which the numbers $\tau_h(z)$ replace column $i$. All entries $\tau_h(x_i)$ and $\tau_h(z)$ are algebraic integers, so $D$ and $D_i$ are algebraic integers too. Hence
$$ d_K\, y_i = D^2y_i = D\,D_i $$
is an algebraic integer, and it is in $L$. So $d_Ky_i = \sum_j \frac{d_Kc_{ij}}{r}w_j$ is in $\mathcal{O}_L$. Since $w_1, \dots, w_l$ is an integral basis, all the numbers $d_Kc_{ij}/r$ are integers.

*End.* So $r$ divides $d_Kc_{ij}$ for all $i$ and $j$, and $r$ also divides $d_Kr$. The common divisor of $r$ and all $c_{ij}$ is $1$, so $r$ divides $d_K$. The hypotheses are the same with $K$ and $L$ exchanged, so $r$ divides $d_L$ too. Hence $r = 1$, and the products are an integral basis.

*The discriminant.* Let $\rho_1, \dots, \rho_l$ be the embeddings of $L$. For $x, x' \in K$ and $w, w' \in L$ the sum over all pairs gives
$$ \operatorname{Tr}_{KL/\mathbb{Q}}(xw \cdot x'w') = \sum_{h,g} \sigma_h(xx')\,\rho_g(ww') = \operatorname{Tr}_{K/\mathbb{Q}}(xx')\operatorname{Tr}_{L/\mathbb{Q}}(ww') . $$
So the trace matrix of the products is the [[kronecker-product|Kronecker product]] $A \otimes B$ of the two trace matrices $A$ and $B$, of size $k$ and $l$. We have $A \otimes B = (A \otimes I_l)(I_k \otimes B)$. The second factor is block diagonal with $k$ blocks $B$. The first is block diagonal with $l$ blocks $A$ after the same change of order of the rows and of the columns. So the determinant is $\det(A)^l\det(B)^k = d_K^{\,l}d_L^{\,k}$. This is @eq:nrmd-composite.
:::

The last part of the proof did not use $\gcd(d_K, d_L) = 1$. So when $[KL : \mathbb{Q}] = kl$, the products always have the discriminant $d_K^{\,l}d_L^{\,k}$, and $d_{KL}$ is a quotient of it by a square. The middle part gives more too: the number $r$ always divides $\gcd(d_K, d_L)$.

::: example ex:nrmd-i-sqrt5 (The field of i and the square root of 5)
Let $K = \mathbb{Q}(i)$ and $L = \mathbb{Q}(\sqrt5)$, with $d_K = -4$ and $d_L = 5$. The degree of $KL$ is $4$, because $i$ is not in the real field $L$. So $1, i, \omega, i\omega$ with $\omega = \frac{1 + \sqrt5}{2}$ is an integral basis of $\mathbb{Q}(i, \sqrt5)$, and
$$ d_{KL} = (-4)^2 \cdot 5^2 = 400 . $$
The field has a third quadratic subfield, $\mathbb{Q}(\sqrt{-5})$, with the discriminant $-20$. The product of the three quadratic discriminants is $(-4) \cdot 5 \cdot (-20) = 400$ again. The diagram is in @fig:nrmd-composite.
:::

::: figure fig:nrmd-composite {fig=t2-nrmd-composite width=0.62}
The field $\mathbb{Q}(i, \sqrt5)$, its three quadratic subfields and their discriminants. The discriminants $-4$ and $5$ have no common factor, and the theorem uses these two.
:::

## When the discriminants have a common factor

A **biquadratic field** is a number field $\mathbb{Q}(\sqrt d, \sqrt e)$ of degree $4$, with $d, e \in \mathbb{Z}$. It has exactly three quadratic subfields, $\mathbb{Q}(\sqrt d)$, $\mathbb{Q}(\sqrt e)$ and $\mathbb{Q}(\sqrt{de})$. The proof is the one for $\mathbb{Q}(\sqrt2, \sqrt3)$ in A5, @prop:ftgt-v4.

::: example ex:nrmd-sqrt2-sqrt3 (The field of the square roots of 2 and 3)
Let $M = \mathbb{Q}(\sqrt2, \sqrt3)$. The discriminants of $\mathbb{Q}(\sqrt2)$ and $\mathbb{Q}(\sqrt3)$ are $8$ and $12$, with the common factor $4$. The theorem does not apply, and the products $1, \sqrt2, \sqrt3, \sqrt6$ are not an integral basis. The number
$$ \beta = \frac{\sqrt2 + \sqrt6}{2} , \qquad \beta^2 = \frac{8 + 4\sqrt3}{4} = 2 + \sqrt3 , $$
is a root of $(x^2 - 2)^2 - 3 = x^4 - 4x^2 + 1$, so it is an integer. The products have the discriminant $8^2 \cdot 12^2 = 9216$. With $\beta$ in place of $\sqrt6$ it is $9216/4 = 2304$. @exr:nrmd-biquadratic shows that $1, \sqrt2, \sqrt3, \beta$ is an integral basis, so $d_M = 2304$.

The third subfield is $\mathbb{Q}(\sqrt6)$ with the discriminant $24$, and $8 \cdot 12 \cdot 24 = 2304$. So here too $d_M$ is the product of the three quadratic discriminants.
:::

::: pitfall pit:nrmd-linearly-disjoint (The degree must be checked)
The condition $[KL : \mathbb{Q}] = kl$ is a part of the hypothesis. For $K = L = \mathbb{Q}(\sqrt5)$ the four products of $1$ and $\omega$ are linearly dependent, and there is no discriminant. When one of the fields $K$, $L$ is a Galois extension of $\mathbb{Q}$, the condition is the same as $K \cap L = \mathbb{Q}$ (A5, @prop:ftgt-compositum).
:::

For a tower $F \subseteq K$ there is a more general formula, in which $d_K$ is divisible by $d_F^{[K : F]}$. It needs the norm of an ideal, and Chapter 4 proves it. We can see it in the example: $400 = (-4)^2 \cdot 25$, $400 = 5^2 \cdot 16$ and $400 = (-20)^2 \cdot 1$.

::: check chk:nrmd-composite
1. Find an integral basis and the discriminant of $\mathbb{Q}(\sqrt5, \sqrt{13})$.
2. Find the discriminant of $\mathbb{Q}(\sqrt[3]{2}, \sqrt5)$.
3. Why does the theorem not give the integers of $\mathbb{Q}(i, \sqrt3)$ from $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt3)$? Which two subfields do it?
:::
