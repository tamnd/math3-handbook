---
title: The Karoubi envelope
---

A projection $e$ of the plane onto a line satisfies $e^2 = e$, and the line is its image. In some categories a morphism with $e^2 = e$ has no image. Can we add the missing objects?

## Idempotents and splittings

An *idempotent* on an object $A$ is a morphism $e \colon A \to A$ with $e \circ e = e$. A *splitting* of $e$ consists of an object $B$ and morphisms $r \colon A \to B$ and $s \colon B \to A$ with $s \circ r = e$ and $r \circ s = 1_B$. If there is one, $e$ *splits*. For sets and for vector spaces we can take for $B$ the image of $e$. Each functor keeps splittings. A splitting is unique up to isomorphism: for a second one $(B', r', s')$ we have $(r s')(r' s) = r e s = (r s)(r s) = 1_B$, and in the same way $(r' s)(r s') = 1_{B'}$.

::: definition def:cody-karoubi (Karoubi envelope)
The **Karoubi envelope** $\operatorname{Kar}(\mathcal{C})$ of a category $\mathcal{C}$ has as objects the pairs $(A, d)$ of an object $A$ and an idempotent $d$ on $A$. A morphism $(A, d) \to (B, e)$ is a morphism $f \colon A \to B$ with
$$ e \circ f \circ d = f . $$ {#eq:cody-karoubi}
Composition is that of $\mathcal{C}$, and the identity of $(A, d)$ is $d$. The functor $J \colon \mathcal{C} \to \operatorname{Kar}(\mathcal{C})$ sends $A$ to $(A, 1_A)$ and $f$ to $f$.
:::

By @eq:cody-karoubi, $e \circ f = f = f \circ d$. So $d$ is an identity and composites are again morphisms. Think of $(A, d)$ as the image of $d$.

::: example ex:cody-walking (The monoid with one more idempotent)
Let $\mathcal{C}$ have one object $\ast$ and the morphisms $1$ and $e$ with $e^2 = e$. Here $e$ does not split: $r s = 1$ gives $r = s = 1$, and then $s r = 1 \ne e$.

The envelope has the two objects $(\ast, 1)$ and $(\ast, e)$. The endomorphisms of $(\ast, 1)$ are $1$ and $e$. Between any other two objects, in order, the only morphism is $e$ (@fig:cody-karoubi). Write $r \colon (\ast, 1) \to (\ast, e)$ and $s \colon (\ast, e) \to (\ast, 1)$ for the two morphisms given by $e$. Now $e = s \circ r$, and $r \circ s$ is the identity of $(\ast, e)$.
:::

::: figure fig:cody-karoubi {fig=f14-cody-karoubi width=0.85}
Left: the category with one object and one idempotent $e$. Right: its Karoubi envelope. Now $e$ factors through the new object $(\ast, e)$.
:::

## The universal property

::: theorem thm:cody-karoubi (Universal property of the Karoubi envelope)
Let $\mathcal{C}$ be a category.

1. The functor $J \colon \mathcal{C} \to \operatorname{Kar}(\mathcal{C})$ is fully faithful, and each idempotent of $\operatorname{Kar}(\mathcal{C})$ splits.
2. Let $\mathcal{D}$ be a category in which each idempotent splits. Restriction along $J$ is an equivalence of categories $[\operatorname{Kar}(\mathcal{C}), \mathcal{D}] \to [\mathcal{C}, \mathcal{D}]$.
:::

::: proof
*Part 1.* The morphisms from $(A, 1)$ to $(B, 1)$ are all morphisms $A \to B$ of $\mathcal{C}$. Let $g$ be an idempotent on $(A, d)$. Then $g$ is an idempotent of $\mathcal{C}$ with $d g = g = g d$, so $(A, g)$ is an object. The morphism $g$ of $\mathcal{C}$ gives $r \colon (A, d) \to (A, g)$ and $s \colon (A, g) \to (A, d)$. We have $s r = g$, and $r s = g$ is the identity of $(A, g)$.

*Two special morphisms.* For an object $(A, d)$ the morphism $d$ gives $r_d \colon J(A) \to (A, d)$ and $s_d \colon (A, d) \to J(A)$ with $r_d s_d = 1$ and $s_d r_d = J(d)$. For a morphism $f \colon (A, d) \to (B, e)$ we have
$$ f = r_e \circ J(f) \circ s_d . $$ {#eq:cody-karoubi-factor}

*Part 2, fully faithful.* Let $F, G \colon \operatorname{Kar}(\mathcal{C}) \to \mathcal{D}$ be functors and $\tau \colon F J \to G J$ a natural transformation. If $\bar\tau \colon F \to G$ restricts to $\tau$, then naturality for $r_d$ gives $\bar\tau_{(A, d)} = \bar\tau_{(A, d)} F(r_d) F(s_d) = G(r_d) \, \tau_A \, F(s_d)$, so $\bar\tau$ is unique. Take this as the definition. For $d = 1$ it gives $\tau_A$. It is natural: for $f \colon (A, d) \to (B, e)$, by @eq:cody-karoubi-factor and naturality of $\tau$,
$$ \begin{aligned} \bar\tau_{(B, e)} F(f) &= G(r_e) \, \tau_B \, F(s_e r_e) \, F J(f) \, F(s_d) = G(r_e) \, \tau_B \, F J(e f) \, F(s_d) = G(r_e) \, G J(f) \, \tau_A \, F(s_d) , \\ G(f) \bar\tau_{(A, d)} &= G(r_e) \, G J(f) \, G(s_d r_d) \, \tau_A \, F(s_d) = G(r_e) \, G J(f d) \, \tau_A \, F(s_d) = G(r_e) \, G J(f) \, \tau_A \, F(s_d) . \end{aligned} $$

*Part 2, essentially surjective.* Let $F \colon \mathcal{C} \to \mathcal{D}$ be a functor. For each object $(A, d)$ choose a splitting $\rho_d \colon F(A) \to \bar F(A, d)$, $\sigma_d \colon \bar F(A, d) \to F(A)$ of the idempotent $F(d)$. For $d = 1_A$ choose $\bar F(A, 1) = F(A)$ with identities. For $f \colon (A, d) \to (B, e)$ put $\bar F(f) = \rho_e \circ F(f) \circ \sigma_d$. This is a functor. The identity $d$ goes to $\rho_d \sigma_d \rho_d \sigma_d = 1$. For $g \colon (B, e) \to (C, c)$ we get $\bar F(g) \bar F(f) = \rho_c F(g) \sigma_e \rho_e F(f) \sigma_d = \rho_c F(g e f) \sigma_d = \bar F(g f)$. By the choice for identities, $\bar F \circ J = F$. So restriction is an equivalence (@thm:eqv-criterion).
:::

In $\mathsf{Set}$ each idempotent splits, and $\operatorname{Kar}(\mathcal{C}^{\mathrm{op}}) = \operatorname{Kar}(\mathcal{C})^{\mathrm{op}}$. So a category and its envelope have the same presheaves: $[\operatorname{Kar}(\mathcal{C})^{\mathrm{op}}, \mathsf{Set}] \simeq [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$. For rings compare @thm:mrt-morita.

## The linear version

For modules we also want direct sums. Let $\mathcal{C}$ be a $K$-linear category: its hom sets are vector spaces and composition is bilinear. Let $\mathcal{C}^{\oplus}$ have as objects the finite sequences $(A_1, \ldots, A_n)$ with $n \ge 0$, and as morphisms the matrices of morphisms, with matrix multiplication. In $\mathcal{C}^{\oplus}$ a sequence is the direct sum of its terms.

::: proposition prop:cody-linear (The linear envelope)
Let $\mathcal{C}$ be a $K$-linear category, and let $\mathcal{D}$ be a $K$-linear category with finite direct sums in which each idempotent splits. Restriction along $\mathcal{C} \to \operatorname{Kar}(\mathcal{C}^{\oplus})$ is an equivalence between the categories of $K$-linear functors to $\mathcal{D}$.
:::

::: proof
A linear functor keeps finite direct sums, which are given by the equations $\pi_i \iota_j = \delta_{ij}$ and $\sum_i \iota_i \pi_i = 1$. So a linear functor $F$ on $\mathcal{C}$ extends to sequences by $\bigoplus_i F(A_i)$ and to matrices by $(F(f_{ij}))$, and this is the only way up to isomorphism. A transformation extends by diagonal matrices. So restriction along $\mathcal{C} \to \mathcal{C}^{\oplus}$ is an equivalence. For the second step use @thm:cody-karoubi: the functor $\bar F(f) = \rho_e F(f) \sigma_d$ is linear if $F$ is.
:::

For a $K$-algebra $R$, seen as a category with one object, $\mathcal{C}^{\oplus}$ is the category of the free right modules $R^n$. Its envelope is the category of finitely generated projective modules (@exr:cody-projective). For $R = K \times K$ and the idempotent $(1, 0)$ of $R$ the new object is $K \times 0$. It is not free, since $R^n$ has the dimension $2n$ over $K$.

## Profunctors with a right adjoint

A presheaf on $\mathcal{C}$ is a profunctor from the category $\mathsf{1}$ with one morphism to $\mathcal{C}$. By @prop:cody-representable, $\mathcal{C}(-, a)$ has a right adjoint. Are there others?

::: proposition prop:cody-cauchy (Split idempotents and adjoints)
Let $\mathcal{C}$ be a small category. Each idempotent of $\mathcal{C}$ splits if and only if each profunctor from $\mathsf{1}$ to $\mathcal{C}$ with a right adjoint is isomorphic to $\mathcal{C}(-, a)$ for some object $a$.
:::

::: proof
Let $P \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ have the right adjoint $Q \colon \mathcal{C} \to \mathsf{Set}$. The unit $\eta$ picks an element of $\int^c Q(c) \times P(c)$. It is the class $q_0 \otimes p_0$ of a pair with $q_0 \in Q(b)$ and $p_0 \in P(b)$ for one object $b$. The counit is a natural family $\varepsilon \colon P(c) \times Q(c') \to \mathcal{C}(c, c')$. The two composites in @eq:cody-profunctor-triangles give
$$ p_0 \, \varepsilon(p, q_0) = p , \qquad \varepsilon(p_0, q) \, q_0 = q \qquad \text{for all } p \in P(c), \; q \in Q(c') . $$ {#eq:cody-cauchy}
Put $e = \varepsilon(p_0, q_0) \colon b \to b$. By naturality of $\varepsilon$ and @eq:cody-cauchy, $e \circ \varepsilon(p, q_0) = \varepsilon(p_0 \, \varepsilon(p, q_0), q_0) = \varepsilon(p, q_0)$. For $p = p_0$ this says $e^2 = e$. So $p \mapsto \varepsilon(p, q_0)$ is a map from $P(c)$ to the set $P_e(c)$ of all $h \colon c \to b$ with $e h = h$. Its inverse is $h \mapsto p_0 h$, because $\varepsilon(p_0 h, q_0) = e h = h$. Hence $P \cong P_e$.

*Split idempotents give representability.* Let $e = s r$ with $r s = 1_a$. Then $h \mapsto r h$ is a bijection $P_e(c) \to \mathcal{C}(c, a)$ with the inverse $k \mapsto s k$. So $P \cong \mathcal{C}(-, a)$.

*Representability gives splittings.* Let $e$ be an idempotent on $b$. The presheaf $P_e$ has the right adjoint $Q_e(c) = \{ k \colon b \to c \mid k e = k \}$, with the unit $e \otimes e$ and the counit $\varepsilon(h, k) = k h$. The equations @eq:cody-cauchy are $e \circ e h = h$ and $k e \circ e = k$. By assumption there is an isomorphism $\mathcal{C}(-, a) \cong P_e$. Let $s \in P_e(a)$ be the image of $1_a$. Then each $h \in P_e(c)$ is $s k$ for exactly one $k \colon c \to a$. For $h = e$ this gives $r \colon b \to a$ with $s r = e$. Now $s (r s) = e s = s = s \, 1_a$, so $r s = 1_a$.
:::

::: check chk:cody-karoubi
1. In $\operatorname{Kar}(\mathcal{C})$, why is $1_A$ in general not a morphism from $(A, d)$ to $(A, d)$?
2. Let $e$ split through $B$. Show that $(A, e) \cong (B, 1_B)$ in $\operatorname{Kar}(\mathcal{C})$.
3. Let $G$ be a group. What is $\operatorname{Kar}(\mathsf{B}G)$?
:::
