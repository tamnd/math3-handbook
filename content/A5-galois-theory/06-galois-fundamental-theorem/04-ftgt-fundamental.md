---
title: The fundamental theorem
---

All the parts are now in place. For a Galois extension $L/K$ with group $G$, the two maps of @sec:ftgt-fixed between subgroups of $G$ and intermediate fields of $L/K$ are inverse to each other. This pair of maps is the **Galois correspondence**.

## The statement

We first record how conjugation in $G$ moves fields, a lemma that is useful in its own right.

::: proposition prop:ftgt-conjugate-fields (Conjugate fields and conjugate subgroups)
Let $L/K$ be Galois with group $G$, let $E$ be an intermediate field, $H$ a subgroup of $G$, and $\sigma \in G$. Then
$$ \operatorname{Gal}(L/\sigma(E)) = \sigma\operatorname{Gal}(L/E)\sigma^{-1}, \qquad L^{\sigma H\sigma^{-1}} = \sigma(L^H) . $$
:::

::: proof
Let $\tau \in G$. Then $\tau$ fixes every $\sigma(a)$ with $a \in E$ exactly when $\sigma^{-1}\tau\sigma$ fixes every $a \in E$, that is when $\sigma^{-1}\tau\sigma \in \operatorname{Gal}(L/E)$, that is when $\tau \in \sigma\operatorname{Gal}(L/E)\sigma^{-1}$. For the second equation, $\sigma h\sigma^{-1}$ fixes $b \in L$ exactly when $h$ fixes $\sigma^{-1}(b)$. So $b$ is fixed by all of $\sigma H\sigma^{-1}$ exactly when $\sigma^{-1}(b) \in L^H$, that is when $b \in \sigma(L^H)$.
:::

::: lean prop:ftgt-conjugate-fields
:::

So the subgroups conjugate to $\operatorname{Gal}(L/E)$ (A3, @def:hom-conjugation) belong to the fields $\sigma(E)$, the conjugate fields of $E$. Here is the theorem.

::: theorem thm:ftgt-fundamental (Fundamental theorem of Galois theory)
Let $L/K$ be a finite Galois extension with group $G = \operatorname{Gal}(L/K)$.

1. The maps $H \mapsto L^H$ and $E \mapsto \operatorname{Gal}(L/E)$ are inverse bijections between the subgroups $H$ of $G$ and the intermediate fields $E$ of $L/K$. They reverse inclusion.
2. For each intermediate field $E$, $[L : E] = \lvert\operatorname{Gal}(L/E)\rvert$ and $[E : K] = [G : \operatorname{Gal}(L/E)]$.
3. $E/K$ is Galois exactly when $\operatorname{Gal}(L/E)$ is a normal subgroup of $G$. Then restriction $\sigma \mapsto \sigma|_E$ is a surjective homomorphism $G \to \operatorname{Gal}(E/K)$ with kernel $\operatorname{Gal}(L/E)$, so
$$ \operatorname{Gal}(E/K) \cong G/\operatorname{Gal}(L/E) . $$
:::

::: proof
1. Let $E$ be an intermediate field. By @prop:ftgt-galois-over-intermediate, $L/E$ is Galois, so condition (d) of @thm:ftgt-galois-equiv for $L/E$ gives $L^{\operatorname{Gal}(L/E)} = E$. Let $H$ be a subgroup of $G$. It is finite, and part 2 of @thm:ftgt-artin gives $\operatorname{Gal}(L/L^H) = H$. So the two maps are inverse to each other. We saw in @sec:ftgt-fixed that both reverse inclusion.

2. Since $L/E$ is Galois, condition (c) gives $\lvert\operatorname{Gal}(L/E)\rvert = [L : E]$. By the tower law and Lagrange's theorem (A3, @thm:cos-lagrange),
$$ [E : K] = \frac{[L : K]}{[L : E]} = \frac{\lvert G\rvert}{\lvert\operatorname{Gal}(L/E)\rvert} = [G : \operatorname{Gal}(L/E)] . $$

3. Let $H = \operatorname{Gal}(L/E)$. Suppose first that $E/K$ is Galois, and let $\sigma \in G$. For $a \in E$, $\sigma(a)$ is a root of $m_a$, and all its roots lie in $E$ since $E/K$ is normal. So $\sigma(E) \subseteq E$, and since both have the same degree over $K$, $\sigma(E) = E$. By @prop:ftgt-conjugate-fields, $\sigma H\sigma^{-1} = \operatorname{Gal}(L/\sigma(E)) = H$. So $H$ is normal.

Conversely, suppose $H$ is normal, and let $\sigma \in G$. By @prop:ftgt-conjugate-fields, $\sigma(E) = \sigma(L^H) = L^{\sigma H\sigma^{-1}} = L^H = E$. Let $a \in E$. By @prop:ftgt-orbit-minpoly, $m_a$ is the product of $x - \sigma(a)$ over the distinct $\sigma(a)$, and these all lie in $E$. So $m_a$ splits over $E$ with distinct roots. Hence $E/K$ is normal and separable.

In either case $\sigma(E) = E$ for every $\sigma \in G$, so the restriction $\sigma|_E$ lies in $\operatorname{Gal}(E/K)$. Restriction respects composition, so it is a homomorphism $G \to \operatorname{Gal}(E/K)$. Its kernel is the set of $\sigma$ that fix $E$, which is $H$. By the first isomorphism theorem (A3, @thm:hom-first-isomorphism), the image has order $\lvert G\rvert/\lvert H\rvert = [E : K]$. Since $E/K$ is Galois, $\lvert\operatorname{Gal}(E/K)\rvert = [E : K]$ too, so restriction is onto, and $\operatorname{Gal}(E/K) \cong G/H$.
:::

::: lean thm:ftgt-fundamental
:::

The theorem turns the lattice of intermediate fields into the [[subgroup-lattice|lattice of subgroups]] of $G$ (A3, @def:cos-subgroup-lattice), turned upside down. The trivial group goes to $L$ and $G$ goes to $K$. A field of degree $d$ over $K$ goes to a subgroup of index $d$. A step of degree $d$ in a chain of fields becomes a step of index $d$ in the chain of subgroups.

## The quotient

Part 3 is clearest in an example. Take $L = \mathbb{Q}(\theta, \omega)$ with $\theta = \sqrt[3]{2}$, $G = S_3$, and $E = \mathbb{Q}(\omega)$. The automorphism $\rho$ fixes $\omega$, so $\operatorname{Gal}(L/E) = \langle\rho\rangle = A_3$, the alternating group of the even permutations. It has index 2, so it is normal, and $E/\mathbb{Q}$ is Galois, as the splitting field of $x^2 + x + 1$. Restricting to $E$ sends the three elements of $A_3$ to the identity and the three reflections $\kappa, \rho\kappa, \rho^2\kappa$ to complex conjugation on $\mathbb{Q}(\omega)$ (@fig:ftgt-quotient).

::: figure fig:ftgt-quotient {fig=a5-ftgt-quotient width=0.8}
Restriction from $S_3 = \operatorname{Gal}(\mathbb{Q}(\theta, \omega)/\mathbb{Q})$ to $\mathbb{Q}(\omega)$. The coset $A_3 = \{1, \rho, \rho^2\}$ fixes $\omega$ and goes to the identity; the coset $\kappa A_3$ sends $\omega$ to $\omega^2$ and goes to complex conjugation. The kernel is $A_3 = \operatorname{Gal}(L/\mathbb{Q}(\omega))$.
:::

Now take $E = \mathbb{Q}(\theta)$, with $\operatorname{Gal}(L/E) = \langle\kappa\rangle$ by @ex:ftgt-fixed-kappa. This subgroup is not normal: $\rho\kappa\rho^{-1} = \rho^2\kappa$. So $\mathbb{Q}(\theta)/\mathbb{Q}$ is not Galois, as we knew. @prop:ftgt-conjugate-fields says more. The conjugate subgroup $\langle\rho^2\kappa\rangle$ belongs to the field $\rho(\mathbb{Q}(\theta)) = \mathbb{Q}(\omega\theta)$. The three subgroups of order 2 are conjugate, and so are the three cubic fields $\mathbb{Q}(\theta)$, $\mathbb{Q}(\omega\theta)$ and $\mathbb{Q}(\omega^2\theta)$. They are distinct fields that are isomorphic over $\mathbb{Q}$, each generated by one root of $x^3 - 2$.

::: example ex:ftgt-abelian (Abelian groups)
If $G$ is abelian, every subgroup is normal. So every intermediate field of $L/K$ is Galois over $K$, and its group is a quotient of $G$. This applies to $\mathbb{Q}(\sqrt 2, \sqrt 3)$ with $G = V_4$, to finite fields with $G$ cyclic, and to $\mathbb{Q}(\zeta_7)$ with $G \cong (\mathbb{Z}/7)^\times$. For example $\operatorname{Gal}(\mathbb{Q}(\sqrt{-7})/\mathbb{Q}) \cong (\mathbb{Z}/7)^\times/\{1, 2, 4\}$, of order 2.
:::

## Meets and joins

The correspondence reverses inclusion, so it exchanges the two operations of a lattice. For intermediate fields $E_1, E_2$ the largest field inside both is $E_1 \cap E_2$, and the smallest field that contains both is the compositum $E_1E_2$ (@def:fext-compositum). For subgroups the operations are $H_1 \cap H_2$ and $\langle H_1, H_2\rangle$, the subgroup generated by both. With $H_i = \operatorname{Gal}(L/E_i)$,
$$ \operatorname{Gal}(L/E_1E_2) = H_1 \cap H_2, \qquad \operatorname{Gal}(L/E_1 \cap E_2) = \langle H_1, H_2\rangle . $$
For the first, an automorphism fixes $E_1E_2$ exactly when it fixes $E_1$ and $E_2$, since $E_1E_2$ is generated by the two. For the second, $E_1 \cap E_2$ is the largest field contained in both. By part 1 it corresponds to the smallest subgroup that contains both $H_i$.

For example, in $\mathbb{Q}(\theta, \omega)$ the fields $\mathbb{Q}(\theta)$ and $\mathbb{Q}(\omega)$ have the groups $\langle\kappa\rangle$ and $\langle\rho\rangle$. These intersect in $\{1\}$ and generate $S_3$, so $\mathbb{Q}(\theta)\mathbb{Q}(\omega) = L$ and $\mathbb{Q}(\theta) \cap \mathbb{Q}(\omega) = \mathbb{Q}$.

::: pitfall pit:ftgt-needs-galois (The correspondence needs a Galois extension)
For an extension that is not Galois, the two maps are not inverse bijections. $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ has two intermediate fields, $\mathbb{Q}$ and $\mathbb{Q}(\sqrt[3]{2})$, but its group is trivial, with one subgroup. The cure is to pass to the normal closure, here $\mathbb{Q}(\sqrt[3]{2}, \omega)$. The fields of $\mathbb{Q}(\sqrt[3]{2})$ are then the fields that lie in it, and they match the subgroups that contain $\langle\kappa\rangle$.
:::

::: check chk:ftgt-fundamental
1. A Galois extension has group $S_3$. How many intermediate fields does it have, and how many are Galois over the base?
2. Let $L/K$ be Galois of degree 12, and $E$ an intermediate field of degree 3 over $K$. What is $\lvert\operatorname{Gal}(L/E)\rvert$?
3. In $\mathbb{Q}(\sqrt 2, \sqrt 3)$, compute $\mathbb{Q}(\sqrt 2) \cap \mathbb{Q}(\sqrt 6)$ and $\mathbb{Q}(\sqrt 2)\mathbb{Q}(\sqrt 6)$ from the subgroups.
:::
