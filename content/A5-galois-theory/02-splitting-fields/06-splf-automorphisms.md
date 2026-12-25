---
title: Automorphisms of an extension
---

Complex conjugation $a + bi \mapsto a - bi$ is a bijection $\mathbb{C} \to \mathbb{C}$ that respects sums and products, and it fixes every real number. It swaps the two roots $\pm i$ of $x^2 + 1$. This section studies such maps for any extension.

::: definition def:splf-automorphism (Automorphism of an extension)
Let $L/K$ be an extension. An **automorphism of an extension** $L/K$, or a **K-automorphism** of $L$, is an isomorphism of fields $\sigma \colon L \to L$ with $\sigma(c) = c$ for every $c \in K$. The K-automorphisms of $L$ form a group under composition, written $\operatorname{Aut}(L/K)$.
:::

::: lean def:splf-automorphism
:::

The identity is a K-automorphism, the composite of two of them fixes $K$, and so does the inverse of one. So $\operatorname{Aut}(L/K)$ is a subgroup of the group of all [[automorphism|automorphisms]] of $L$. A K-automorphism is also a linear map of $L$ as a vector space over $K$, since $\sigma(c\beta) = \sigma(c)\sigma(\beta) = c\,\sigma(\beta)$.

::: proposition prop:splf-roots-permuted (Automorphisms permute the roots)
Let $\sigma \in \operatorname{Aut}(L/K)$ and $f \in K[x]$.

1. If $\alpha \in L$ is a root of $f$, then so is $\sigma(\alpha)$. So $\sigma$ permutes the set $R$ of roots of $f$ in $L$.
2. If $L = K(\alpha_1, \dots, \alpha_n)$, then $\sigma$ is determined by the values $\sigma(\alpha_1), \dots, \sigma(\alpha_n)$.
3. If $L$ is generated over $K$ by the set $R$, then sending $\sigma$ to its restriction to $R$ is an injective group homomorphism from $\operatorname{Aut}(L/K)$ to the group of permutations of $R$.
:::

::: proof
1. Let $f = \sum a_i x^i$. Since $\sigma$ fixes each $a_i$, $f(\sigma(\alpha)) = \sum a_i\sigma(\alpha)^i = \sigma\bigl(\sum a_i\alpha^i\bigr) = \sigma(0) = 0$. So $\sigma$ maps $R$ to $R$. It is injective, and $R$ is finite, so it permutes $R$.
2. Every element of $L$ is a quotient of polynomials in the $\alpha_i$ with coefficients in $K$ (@prop:fext-adjoin-quotients). The map $\sigma$ fixes the coefficients and respects sums, products and quotients, so the values $\sigma(\alpha_i)$ determine its image.
3. Restriction respects composition, so it is a homomorphism. It is injective by part 2.
:::

::: lean prop:splf-roots-permuted
:::

So for a splitting field of a polynomial of degree $n$, $\operatorname{Aut}(L/K)$ is isomorphic to a subgroup of $S_n$ (A3, @def:grp-symmetric-group). By Lagrange's theorem (A3, @thm:cos-lagrange) its order divides $n!$. The next theorem gives a sharper bound.

::: theorem thm:splf-aut-bound (The order of the automorphism group)
Let $L$ be a splitting field of $f \in K[x]$ over $K$. Then $\lvert\operatorname{Aut}(L/K)\rvert \le [L : K]$, with equality when the roots of $f$ in $L$ are distinct.
:::

::: proof
Apply @thm:splf-uniqueness with $K' = K$, $L' = L$ and $\sigma$ the identity. The isomorphisms $L \to L$ that extend the identity of $K$ are the elements of $\operatorname{Aut}(L/K)$.
:::

::: lean thm:splf-aut-bound
:::

## Three groups

::: example ex:splf-v4 (The four automorphisms of Q(√2, √3))
Let $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, the splitting field of $(x^2 - 2)(x^2 - 3)$. The four roots $\pm\sqrt 2, \pm\sqrt 3$ are distinct and $[L : \mathbb{Q}] = 4$, so $\lvert\operatorname{Aut}(L/\mathbb{Q})\rvert = 4$. A $\mathbb{Q}$-automorphism sends $\sqrt 2$ to a root of $x^2 - 2$ and $\sqrt 3$ to a root of $x^2 - 3$. So the four automorphisms are the four sign changes
$$ \sigma_{\epsilon, \eta} \colon \sqrt 2 \mapsto \epsilon\sqrt 2, \quad \sqrt 3 \mapsto \eta\sqrt 3, \qquad \epsilon, \eta \in \{1, -1\} , $$
drawn in @fig:splf-v4. On the basis $1, \sqrt 2, \sqrt 3, \sqrt 6$, the map $\sigma_{\epsilon, \eta}$ multiplies the coordinates by $1, \epsilon, \eta, \epsilon\eta$. Each one composed with itself is the identity. So $\operatorname{Aut}(L/\mathbb{Q})$ is the [[klein-four-group|Klein four-group]] $V_4$ (A3, @def:grp-klein-four).
:::

::: figure fig:splf-v4 {fig=a5-splf-v4 width=0.9}
The four automorphisms of $\mathbb{Q}(\sqrt 2, \sqrt 3)$ over $\mathbb{Q}$ in a 2 by 2 grid, by the sign of $\sqrt 2$ (columns) and of $\sqrt 3$ (rows). Each cell lists the images of $\sqrt 2$, $\sqrt 3$ and $\sqrt 6$. The element $\sqrt 6$ changes sign when exactly one of $\sqrt 2$ and $\sqrt 3$ does.
:::

::: example ex:splf-cbrt2-trivial (A field with no automorphisms but the identity)
Let $L = \mathbb{Q}(\theta)$ with $\theta = \sqrt[3]{2}$. A $\mathbb{Q}$-automorphism sends $\theta$ to a cube root of 2 in $L$. The field $L$ lies in $\mathbb{R}$, and $\theta$ is the only real cube root of 2. So $\sigma(\theta) = \theta$, and $\operatorname{Aut}(L/\mathbb{Q})$ is trivial, though $[L : \mathbb{Q}] = 3$. The equality of @thm:splf-aut-bound fails here, because $L$ is not a splitting field.
:::

::: proposition prop:splf-cbrt2-s3 (The automorphisms of Q(∛2, ω)) {lean="none: the statement is a computation in the splitting field of x^3 - 2 over Q, which Mathlib does not carry out"}
Let $L = \mathbb{Q}(\theta, \omega)$, the splitting field of $x^3 - 2$. Restriction to the three roots $\theta, \omega\theta, \omega^2\theta$ is an isomorphism from $\operatorname{Aut}(L/\mathbb{Q})$ to the group $S_3$ of all permutations of the roots. The group is generated by
$$ \rho \colon \theta \mapsto \omega\theta, \ \omega \mapsto \omega \qquad\text{and}\qquad \kappa \colon \theta \mapsto \theta, \ \omega \mapsto \omega^2 , $$
where $\rho$ has order 3 and $\kappa$ is complex conjugation.
:::

::: proof
The roots are distinct and $[L : \mathbb{Q}] = 6$, so $\operatorname{Aut}(L/\mathbb{Q})$ has order 6 by @thm:splf-aut-bound. By @prop:splf-roots-permuted it embeds into $S_3$, which also has order 6. So the embedding is onto. An automorphism sends $\theta$ to one of 3 roots of $x^3 - 2$ and $\omega$ to one of 2 roots of $x^2 + x + 1$, and these two values determine it. That makes at most $3 \cdot 2 = 6$ choices, and there are 6 automorphisms, so every choice occurs. In particular $\rho$ exists, and it sends $\theta \mapsto \omega\theta \mapsto \omega^2\theta \mapsto \theta$, a 3-cycle. Complex conjugation maps $L$ to itself, since it permutes the roots of $x^3 - 2$, which generate $L$. It fixes $\theta$ and swaps $\omega\theta$ and $\omega^2\theta$, a transposition. A 3-cycle and a transposition generate $S_3$.
:::

The roots of $x^3 - 2$ are the corners of an equilateral triangle, and the six automorphisms act on them as the six symmetries of the triangle (@fig:splf-s3-triangle). The automorphism $\rho$ is the rotation by a third of a turn, and $\kappa$ is the reflection in the real axis. This matches the isomorphism $D_3 \cong S_3$ of A3, @ex:grp-d3-s3.

::: figure fig:splf-s3-triangle {fig=a5-splf-s3-triangle width=0.95}
The six automorphisms of $\mathbb{Q}(\sqrt[3]{2}, \omega)$ as the symmetries of the triangle of roots of $x^3 - 2$. Top row: the identity, $\rho$ and $\rho^2$, rotations by 0, 120 and 240 degrees. Bottom row: $\kappa$, $\rho\kappa$ and $\rho^2\kappa$, the reflections. In each panel an arrow runs from each root to its image.
:::

The automorphism group of $\mathbb{Q}(\zeta_8) = \mathbb{Q}(i, \sqrt 2)$ of @ex:splf-x4-plus-1 also has order 4. Its elements send $\zeta_8$ to $\zeta_8^k$ for $k = 1, 3, 5, 7$. Since $k^2 \equiv 1 \pmod 8$ for odd $k$, each element has order at most 2, and the group is $V_4$ again. It permutes the four roots, but it is far from all of $S_4$: by part 2 of @prop:splf-roots-permuted, the image of $\zeta_8$ determines the automorphism.

::: pitfall pit:splf-aut-not-all-perms (Not every permutation of the roots is an automorphism)
In $\mathbb{Q}(\sqrt 2, \sqrt 3)$, the swap $\sqrt 2 \leftrightarrow \sqrt 3$ that fixes $-\sqrt 2$ and $-\sqrt 3$ is a permutation of the four roots, but no automorphism does it. An automorphism sends a root of $x^2 - 2$ to a root of $x^2 - 2$. The group $V_4$ has 4 elements, and the four roots have $4! = 24$ permutations.
:::

::: check chk:splf-automorphisms
1. List the elements of $\operatorname{Aut}(\mathbb{Q}(i)/\mathbb{Q})$.
2. In $\mathbb{Q}(\sqrt[3]{2}, \omega)$, compute $\rho^2(\sqrt[3]{4})$ and $\kappa\rho(\omega\sqrt[3]{2})$.
3. Is the map $a + b\sqrt 2 \mapsto a + 2b\sqrt 2$ an automorphism of $\mathbb{Q}(\sqrt 2)$?
:::
