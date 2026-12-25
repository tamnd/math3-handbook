---
title: The Galois group
---

Chapter 2 attached to every extension $L/K$ its group $\operatorname{Aut}(L/K)$ of automorphisms that fix $K$. When $L$ is a splitting field, the group permutes the roots, and a permutation of the roots determines the automorphism (@prop:splf-roots-permuted). This chapter studies the group for the extensions where it is as large as it can be. We start with a name and four examples that the chapter returns to.

## The group of an extension

::: definition def:ftgt-galois-group (Galois group)
Let $L/K$ be a finite extension. The **Galois group** of $L/K$ is the group
$$ \operatorname{Gal}(L/K) = \operatorname{Aut}(L/K) $$
of the field automorphisms of $L$ that fix every element of $K$, under composition.
:::

::: lean def:ftgt-galois-group
:::

The name is used mostly when $L/K$ is a Galois extension, defined in @sec:ftgt-galois, and some books use it for nothing else. For other extensions the group is too small to say much. For $L = \mathbb{Q}(\sqrt[3]{2})$ the group is trivial (@ex:splf-cbrt2-trivial), though $[L : \mathbb{Q}] = 3$. By @prop:sepn-aut-equality, $\lvert\operatorname{Gal}(L/K)\rvert \le [L : K]$ always, with equality exactly when $L/K$ is normal and separable.

An element of $\operatorname{Gal}(L/K)$ is a linear map of $L$ as a vector space over $K$, since it fixes the scalars. It also respects products. So it is a ring automorphism and a $K$-linear map at once, and both views are useful. The linear view gives the bound $\lvert\operatorname{Gal}(L/K)\rvert \le [L : K]$ a second proof, by Dedekind's theorem on independence (@exr:ftgt-dedekind-embeddings).

## The group of a polynomial

Most Galois groups in practice come from a polynomial. The splitting field is unique up to isomorphism, so the group is too.

::: definition def:ftgt-poly-group (Galois group of a polynomial)
Let $f \in K[x]$ be a separable polynomial and $L$ a splitting field of $f$ over $K$. The **Galois group of a polynomial** $f$ over $K$ is $\operatorname{Gal}(f) = \operatorname{Gal}(L/K)$. When the field matters we write $\operatorname{Gal}_K(f)$.
:::

::: lean def:ftgt-poly-group
:::

Another splitting field $L'$ gives an isomorphic group: an isomorphism $\varphi \colon L \to L'$ over $K$ exists by @thm:splf-uniqueness, and $\sigma \mapsto \varphi\sigma\varphi^{-1}$ is an isomorphism from $\operatorname{Gal}(L/K)$ to $\operatorname{Gal}(L'/K)$.

Number the roots of $f$ in $L$ as $\alpha_1, \dots, \alpha_n$. Each $\sigma \in \operatorname{Gal}(f)$ sends a root to a root, so there is a permutation $\pi_\sigma$ of $\{1, \dots, n\}$ with
$$ \sigma(\alpha_i) = \alpha_{\pi_\sigma(i)}, \qquad i = 1, \dots, n . $$
By part 3 of @prop:splf-roots-permuted, $\sigma \mapsto \pi_\sigma$ is an injective homomorphism $\operatorname{Gal}(f) \to S_n$. So $\operatorname{Gal}(f)$ is a group of permutations of the roots, and its order divides $n!$. Another numbering of the roots changes the image by a conjugation in $S_n$, so the image is defined up to conjugacy.

The group acts on the set of roots, and the action has orbits (A3, @def:act-orbit). The orbits are the roots of the irreducible factors.

::: proposition prop:ftgt-transitive (Irreducible means transitive)
Let $f \in K[x]$ be separable of degree $n$, with roots $\alpha_1, \dots, \alpha_n$ in a splitting field $L$, and $G = \operatorname{Gal}(f)$.

1. If $g$ is an irreducible factor of $f$ in $K[x]$, then the roots of $g$ form one orbit of $G$.
2. $f$ is irreducible over $K$ exactly when $G$ acts transitively on the roots of $f$.
3. If $f$ is irreducible, then $n$ divides $\lvert G\rvert$.
:::

::: proof
1. Let $\alpha, \beta$ be roots of $g$. By @thm:splf-extension there is an isomorphism $K(\alpha) \to K(\beta)$ over $K$ with $\alpha \mapsto \beta$. The field $L$ is a splitting field of $f$ over both $K(\alpha)$ and $K(\beta)$, so by @thm:splf-uniqueness the isomorphism extends to an automorphism $\sigma$ of $L$. It fixes $K$, so $\sigma \in G$, and $\sigma(\alpha) = \beta$. So the roots of $g$ lie in one orbit. Conversely, every $\sigma \in G$ sends a root of $g$ to a root of $g$ (@prop:splf-roots-permuted). So the orbit is exactly the set of roots of $g$.
2. If $f$ is irreducible, part 1 with $g = f$ says that the action is transitive. Suppose $f = gh$ with $g, h$ of positive degree, and let $g_1$ be an irreducible factor of $g$. By part 1 the roots of $g_1$ form an orbit. Since $f$ is separable, the roots of $h$ are not roots of $g_1$. So the orbit is not the whole set of roots, and the action is not transitive.
3. By the orbit-stabilizer theorem (A3, @thm:act-orbit-stabilizer), $\lvert G\rvert$ is $n$ times the order of the stabilizer of $\alpha_1$.
:::

::: lean prop:ftgt-transitive
:::

So a [[transitive-action|transitive]] group of permutations is the mark of an irreducible polynomial. For $f = x^4 - x - 1$ of @ex:rcc-quartic, the group is a transitive subgroup of $S_4$, and its order is a multiple of 4. Chapter 10 finds that it is all of $S_4$.

::: pitfall pit:ftgt-transitive-not-all (Transitive is not the same as all permutations)
A transitive group of permutations of the roots can be much smaller than $S_n$. For $x^4 + 1$ over $\mathbb{Q}$, an irreducible quartic, the group has order 4, not 24 (@ex:splf-x4-plus-1). Its elements send $\zeta_8$ to $\zeta_8^k$ for $k = 1, 3, 5, 7$, and $k^2 \equiv 1 \pmod 8$, so each has order at most 2 and the group is $V_4$. Each nonidentity element moves all four roots.
:::

## Four examples

The four groups below come back in every section of the chapter.

::: example ex:ftgt-four-groups (Four Galois groups)
1. $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, the splitting field of $(x^2 - 2)(x^2 - 3)$. Its group is the Klein four-group $V_4$ (@ex:splf-v4). We write $\sigma$ for the automorphism with $\sqrt 2 \mapsto -\sqrt 2$, $\sqrt 3 \mapsto \sqrt 3$, and $\tau$ for the one with $\sqrt 2 \mapsto \sqrt 2$, $\sqrt 3 \mapsto -\sqrt 3$. Then $V_4 = \{1, \sigma, \tau, \sigma\tau\}$. The polynomial is reducible, and the group has two orbits $\{\pm\sqrt 2\}$ and $\{\pm\sqrt 3\}$ on the four roots.
2. $L = \mathbb{Q}(\theta, \omega)$ with $\theta = \sqrt[3]{2}$ and $\omega = e^{2\pi i/3}$, the splitting field of $x^3 - 2$. Its group is all of $S_3$, generated by $\rho \colon \theta \mapsto \omega\theta$, $\omega \mapsto \omega$ and complex conjugation $\kappa$ (@prop:splf-cbrt2-s3). It acts on the roots $\theta, \omega\theta, \omega^2\theta$ as the symmetries of a triangle (@fig:splf-s3-triangle).
3. $L = \mathbb{F}_{p^n}$, the finite field with $p^n$ elements, over $\mathbb{F}_p$. Chapter 5 shows that $L$ is the splitting field of $x^{p^n} - x$, whose roots are distinct, and that its group is cyclic of order $n$. It is generated by the Frobenius map $a \mapsto a^p$.
4. $L = \mathbb{Q}(\zeta)$ with $\zeta = e^{2\pi i/7}$, the splitting field of $x^7 - 1$. Its group is the unit group $(\mathbb{Z}/7)^\times$, cyclic of order 6. The proof follows.
:::

::: example ex:ftgt-zeta7 (The group of the seventh roots of unity)
Let $\zeta = e^{2\pi i/7}$ and $L = \mathbb{Q}(\zeta)$. The roots of $x^7 - 1$ are the powers $\zeta^k$, so $L$ is its splitting field. Then $\zeta$ is a root of $1 + x + \dots + x^6$, which has degree 6 over $\mathbb{Q}$ by @lem:rcc-prime-power, so this is its minimal polynomial, and $[L : \mathbb{Q}] = 6$. An automorphism $\sigma$ sends $\zeta$ to a root of this polynomial, so $\sigma(\zeta) = \zeta^a$ for some $a \in \{1, \dots, 6\}$, and $a$ determines $\sigma$. Write $\sigma_a$ for it.

Since the roots of $x^7 - 1$ are distinct, @thm:splf-aut-bound gives $\lvert\operatorname{Gal}(L/\mathbb{Q})\rvert = 6$. So all six $\sigma_a$ exist. They compose as $\sigma_a\sigma_b(\zeta) = \sigma_a(\zeta^b) = \zeta^{ab}$, so $\sigma_a \mapsto a \bmod 7$ is an isomorphism onto $(\mathbb{Z}/7)^\times$. The powers of 3 modulo 7 are $3, 2, 6, 4, 5, 1$, so the group is cyclic, generated by $\sigma_3$.
:::

The four groups have orders 4, 6, $n$ and 6, and in each case the order equals the degree $[L : K]$. That equality is what makes these extensions Galois, and @sec:ftgt-galois takes it as one of four equivalent definitions. In the first two examples the group is generated by the automorphisms that move one generator of $L$ at a time. In the last two it is generated by one element, so every subgroup is cyclic and there is one subgroup for each divisor of the order.

::: pitfall pit:ftgt-depends-on-base (The group depends on the base field)
$\operatorname{Gal}(f)$ depends on the field $K$ that $f$ is taken over. Over $\mathbb{Q}$, $x^2 - 3$ has the group $\mathbb{Z}/2$. Over $\mathbb{Q}(\sqrt 3)$ the same polynomial splits, and its group is trivial. Over $\mathbb{Q}(\omega)$ the group of $x^3 - 2$ is $\langle\rho\rangle \cong \mathbb{Z}/3$, not $S_3$, since $\kappa$ moves $\omega$.
:::

::: check chk:ftgt-group
1. What is $\operatorname{Gal}_{\mathbb{Q}}(x^2 + 1)$, and how does it act on the roots? What is $\operatorname{Gal}_{\mathbb{R}}(x^2 + 1)$?
2. In $\operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ with $\zeta = e^{2\pi i/7}$, which $\sigma_a$ is complex conjugation? What is its order?
3. The polynomial $(x^2 - 2)(x^2 - 3)$ is reducible. How does @prop:ftgt-transitive see this?
:::
