---
title: Beck's monadicity theorem
---

The comparison functor $K \colon \mathcal{D} \to \mathcal{C}^T$ is an isomorphism for monoids and pointed sets, and it is not an equivalence for spaces. This section asks when $K$ is an equivalence. **Beck's theorem** answers with a condition on coequalizers of a special form.

## Split coequalizers

::: definition def:mnd-split-coequalizer (Split coequalizer)
A **split coequalizer** in a category is a diagram of morphisms $f, g \colon A \to B$, $e \colon B \to C$, $s \colon C \to B$ and $t \colon B \to A$ with
$$ e \circ f = e \circ g , \qquad e \circ s = 1_C , \qquad f \circ t = 1_B , \qquad g \circ t = s \circ e . $$
:::

::: lean def:mnd-split-coequalizer
:::

The name is justified: $e$ is a [[coequalizer]] of $f$ and $g$. Let $h \colon B \to Z$ satisfy $h \circ f = h \circ g$. Then
$$ h = h \circ f \circ t = h \circ g \circ t = h \circ s \circ e , $$
so $h$ factors through $e$ by $h \circ s$. The factorization is unique, since $e$ is a [[split-epimorphism|split epimorphism]] and so an epimorphism (@def:cat-split). The four equations are equations between composites, so every functor sends a split coequalizer to a split coequalizer. This is the reason for the definition: split coequalizers are coequalizers that every functor preserves. @fig:mnd-split draws the diagram and the main instance.

::: figure fig:mnd-split {fig=f6-mnd-split width=0.9}
A split coequalizer and its two sections, and the split coequalizer that every algebra of a monad gives. Left: two maps $f, g \colon A \to B$, a map $e \colon B \to C$, and the sections $s \colon C \to B$ and $t \colon B \to A$. The equations are $e \circ f = e \circ g$, $e \circ s = 1$, $f \circ t = 1$ and $g \circ t = s \circ e$, and they make $e$ a coequalizer of $f$ and $g$. Right: for an algebra $(X, a)$ of a monad $T$, the pair $\mu_X$, $T(a)$ with the coequalizer $a$ and the sections $\eta_X$ and $\eta_{T(X)}$. The program checks the four equations for each of the $6$ algebras of the maybe monad and each of the $9$ algebras of the power set monad on sets with $1$, $2$ or $3$ points.
:::

Three instances follow.

1. *Algebras.* Let $(X, a)$ be an algebra for $T$. Take $f = \mu_X$, $g = T(a)$, $e = a$, $s = \eta_X$ and $t = \eta_{T(X)}$. The four equations are the associative law of the algebra, its unit law, the left unit law of the monad, and the naturality $T(a) \circ \eta_{T(X)} = \eta_X \circ a$.
2. *Surjections.* In $\mathsf{Set}$, let $e \colon B \to C$ be a surjection with a section $s$. Let $A = \{(b, b') : e(b) = e(b')\}$ with the two projections $f$ and $g$, and let $t(b) = (b, s(e(b)))$. Then $f \circ t = 1$ and $g \circ t = s \circ e$.
3. *Split idempotents.* Let $e \circ s = 1_C$, and put $p = s \circ e$. Then $1_B, p \colon B \to B$, $e$, $s$ and $t = 1_B$ form a split coequalizer, since $e \circ p = e \circ s \circ e = e$.

Let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor. A pair $f, g \colon A \to B$ in $\mathcal{D}$ is $G$-split when $G(f)$ and $G(g)$ are part of a split coequalizer in $\mathcal{C}$. Creating the coequalizer of such a pair is the dual of creating a limit (@def:lim-preserves).

## Monadic functors

::: definition def:mnd-monadic (Monadic functor)
A functor $G \colon \mathcal{D} \to \mathcal{C}$ is **monadic** when it has a left adjoint $F$ and the comparison functor $K \colon \mathcal{D} \to \mathcal{C}^T$ of the monad $T = G F$ is an [[equivalence-of-categories|equivalence of categories]].
:::

::: lean def:mnd-monadic
:::

So the objects of $\mathcal{D}$ are the algebras for $T$, up to equivalence. Three instances follow.

1. The forgetful functor $\mathsf{Mon} \to \mathsf{Set}$ is monadic, and $K$ is an isomorphism (@thm:mnd-list-monoids).
2. The forgetful functor from pointed sets to $\mathsf{Set}$ is monadic, with the maybe monad.
3. For each monad $T$, the functor $U^T \colon \mathcal{C}^T \to \mathcal{C}$ is monadic, since its comparison functor is the identity of $\mathcal{C}^T$ by the uniqueness in @thm:mnd-initial-terminal.

::: theorem thm:mnd-beck (Beck's monadicity theorem)
Let $G \colon \mathcal{D} \to \mathcal{C}$ have a left adjoint $F$. Then $G$ is monadic exactly when $G$ creates the coequalizers of $G$-split pairs.
:::

::: proof
We prove that the condition makes $G$ monadic, and @exr:mnd-beck proves the converse. Let $\eta$ and $\varepsilon$ be the unit and the counit, let $T = G F$, and let $K$ be the comparison functor.

1. *Free presentations are $G$-split.* Let $(X, a)$ be an algebra. The pair $F(a), \varepsilon_{F(X)} \colon F T(X) \to F(X)$ in $\mathcal{D}$ goes under $G$ to $T(a)$ and $\mu_X$. By the first instance above, $a$ with $s = \eta_X$ and $t = \eta_{T(X)}$ is a split coequalizer of this pair.
2. *$K$ is [[essentially-surjective-functor|essentially surjective]].* By the hypothesis, step 1 gives a coequalizer $q \colon F(X) \to Y$ of the pair, and an isomorphism $\varphi \colon G(Y) \to X$ with $\varphi \circ G(q) = a$. We show that $\varphi$ is a morphism of algebras $K(Y) \to (X, a)$, that is, $\varphi \circ G(\varepsilon_Y) = a \circ T(\varphi)$. The map $G(q) = \varphi^{-1} \circ a$ is a split epimorphism, and so is $T(G(q))$. So it suffices to compare both sides after $T(G(q))$. Naturality of $\varepsilon$ at $q$ gives $\varphi \circ G(\varepsilon_Y) \circ T(G(q)) = \varphi \circ G(q) \circ \mu_X = a \circ \mu_X$. The other side is $a \circ T(\varphi \circ G(q)) = a \circ T(a)$. These agree by the associative law of $(X, a)$. If a morphism of algebras is an isomorphism in $\mathcal{C}$, then its inverse is a morphism of algebras too. So $K(Y) \cong (X, a)$.
3. *Each $\varepsilon_Y$ is a coequalizer.* The pair $F G(\varepsilon_Y), \varepsilon_{F G(Y)} \colon F G F G(Y) \to F G(Y)$ goes under $G$ to $T(G(\varepsilon_Y))$ and $\mu_{G(Y)}$. These have the split coequalizer $G(\varepsilon_Y)$, from the algebra $K(Y)$. Naturality of $\varepsilon$ at $\varepsilon_Y$ shows that $\varepsilon_Y$ coequalizes the pair. Since $G$ reflects the coequalizer, $\varepsilon_Y$ is a coequalizer, and so an epimorphism. So $G$ is faithful: from $G(h) = G(h')$ we get $h \circ \varepsilon_Y = \varepsilon_{Y'} \circ F G(h) = h' \circ \varepsilon_Y$. Then $K$ is faithful, since $K(h) = G(h)$.
4. *$K$ is full.* Let $u \colon K(Y) \to K(Y')$ be a morphism of algebras, so $u \circ G(\varepsilon_Y) = G(\varepsilon_{Y'}) \circ T(u)$. Put $k = \varepsilon_{Y'} \circ F(u) \colon F G(Y) \to Y'$. Naturality of $\varepsilon$ at $F(u)$ and at $\varepsilon_{Y'}$ gives
$$ k \circ \varepsilon_{F G(Y)} = \varepsilon_{Y'} \circ F G(\varepsilon_{Y'}) \circ F T(u) = \varepsilon_{Y'} \circ F(u \circ G(\varepsilon_Y)) = k \circ F G(\varepsilon_Y) . $$
By step 3, $k = h \circ \varepsilon_Y$ for some $h \colon Y \to Y'$. Then $G(h) = G(h) \circ G(\varepsilon_Y) \circ \eta_{G(Y)} = G(k) \circ \eta_{G(Y)} = G(\varepsilon_{Y'}) \circ \eta_{G(Y')} \circ u = u$, by the triangle identity and naturality of $\eta$.
5. *Conclusion.* $K$ is fully faithful and [[essentially-surjective-functor|essentially surjective]], so it is an equivalence (@thm:eqv-criterion).
:::

::: lean thm:mnd-beck
:::

## Algebraic categories are monadic

::: proposition prop:mnd-grp-monadic (Groups, rings and modules are monadic) {lean="none: Mathlib has the theorem of Beck but not its hypotheses for groups, rings and modules, and each case needs the creation of split coequalizers, which is long"}
The forgetful functors from $\mathsf{Grp}$, $\mathsf{CRing}$ and $\mathsf{Mod}_R$ to $\mathsf{Set}$ are monadic.
:::

::: proof
We give the proof for $\mathsf{Grp}$. The free group is a left adjoint (@prop:adj-free-group). Let $f, g \colon A \to B$ be homomorphisms, and let $e \colon B \to C$, $s$ and $t$ be a split coequalizer of the underlying maps. On $C$ put $c \cdot c' = e(s(c) s(c'))$. For $b, b' \in B$ we have $s(e(b)) = g(t(b))$ and $b = f(t(b))$, so
$$ e(b) \cdot e(b') = e(g(t(b) \, t(b'))) = e(f(t(b) \, t(b'))) = e(b b') . $$
So $e$ preserves products, and in the same way it preserves the identity and inverses. Since $e$ is surjective, the group laws of $B$ pass to $C$, and this is the only group structure on $C$ for which $e$ is a homomorphism. If $h \colon B \to H$ is a homomorphism with $h \circ f = h \circ g$, then $h = (h \circ s) \circ e$, and $h \circ s$ is a homomorphism since $h(s(e(b)) s(e(b'))) = h(b b')$ by the same computation. So $e$ is a coequalizer in $\mathsf{Grp}$. If a homomorphism $q \colon B \to Y$ has $U(q)$ a coequalizer, then the bijection $\varphi$ with $\varphi \circ q = e$ is a homomorphism, so $q$ is a coequalizer too. So $U$ creates these coequalizers, and @thm:mnd-beck applies.

The same computation works for each operation: addition and multiplication for rings, and addition and each scalar multiplication for modules. The left adjoints are the polynomial rings and the free modules (@ex:adj-free-three).
:::

The same argument applies to $\mathsf{Ring}$, whose left adjoint (by @thm:aft-general, or explicitly) is the ring of polynomials in variables that do not commute. In each case $\mathsf{Set}^T$ is the category of the structures with the given operations and laws, up to equivalence.

## Spaces are not monadic

::: proposition prop:mnd-top-not-monadic (Spaces are not monadic) {lean="none: this library has only the left adjoint, not the claim that the functor is not monadic"}
The forgetful functor $U \colon \mathsf{Top} \to \mathsf{Set}$ has a left adjoint, and it is not monadic.
:::

::: proof
The left adjoint is the discrete space functor $D$ (@prop:adj-discrete-indiscrete). The bijection of the adjunction sends a map to itself, so the unit and the counit are identity maps. So the monad $U D$ is the identity monad. By the third instance after @thm:mnd-initial-terminal, $K = U$, which is not full. So $K$ is not an equivalence.

In terms of @thm:mnd-beck, $U$ does not reflect coequalizers of $U$-split pairs. Let $Y$ be the discrete space on $\{0, 1\}$ and $Y'$ the indiscrete space. The identity map $q \colon Y \to Y'$ coequalizes the pair $1_Y, 1_Y$, and $U(q)$ is a split coequalizer of $1, 1$ in $\mathsf{Set}$. But $1_Y$ does not factor through $q$, since the identity map $Y' \to Y$ is not continuous.
:::

So the algebras for the monad of a forgetful functor see only the operations and the equations. A topology is not of this form. @sec:mnd-ultrafilter shows that compact Hausdorff spaces are of this form, with ultrafilters in place of lists.

::: check chk:mnd-beck
1. In the split coequalizer of an algebra for the maybe monad on a pointed set $(X, x_0)$, what is $T(a)$ on the two new points of $T(T(X))$?
2. Why does every functor preserve split coequalizers, while not every functor preserves coequalizers?
3. Is the forgetful functor $\mathsf{Haus} \to \mathsf{Set}$ monadic? Use the fact that the discrete spaces are Hausdorff.
:::
