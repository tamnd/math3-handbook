---
title: Colimits without an axiom
---

The axioms of a topos speak of limits only. This section proves Paré's theorem: the power object functor $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$ is monadic. A category of algebras has the limits of its base, so $\mathcal{E}^{\mathrm{op}}$ has finite limits, and these are the finite colimits of $\mathcal{E}$.

## The power object functor

Let $\mathcal{E}$ be a topos, and let $f \colon X \to Y$ be a map. Let $Pf \colon PY \to PX$ be the name of the subobject $(1_{PY} \times f)^{-1}(\in_Y)$ of $PY \times X$. In sets, $Pf(S) = f^{-1}(S)$. More generally, let $R \rightarrowtail T \times Y$ have the name $\rho$. Then
$$ Pf \, \rho \text{ is the name of } (1_T \times f)^{-1}(R) . \tag{P1} $$
Indeed, $(Pf \rho \times 1_X)^{-1}(\in_X) = (\rho \times 1_X)^{-1} (1_{PY} \times f)^{-1}(\in_Y)$, and $(1_{PY} \times f)(\rho \times 1_X) = (\rho \times 1_Y)(1_T \times f)$, so this is $(1_T \times f)^{-1}(\rho \times 1_Y)^{-1}(\in_Y) = (1_T \times f)^{-1}(R)$. Take $\rho = Pg$ for a map $g \colon Y \to Z$. Then (P1) shows that $Pf \, Pg$ names $(1 \times gf)^{-1}(\in_Z)$, so $Pf \, Pg = P(gf)$. Also $P(1_X) = 1_{PX}$. So $P$ is a functor $\mathcal{E}^{\mathrm{op}} \to \mathcal{E}$.

Let $m \colon A \rightarrowtail X$ be a mono. The composite of $\in_A$ with the mono $1_{PA} \times m$ is a subobject $(1 \times m)(\in_A)$ of $PA \times X$. Let $\exists_m \colon PA \to PX$ be its name. In sets, $\exists_m(S) = m(S)$, the image of $S$. We use $\exists_m$ only for monos, so no image factorization is needed. Let $R \rightarrowtail T \times A$ have the name $\rho$. Then
$$ \exists_m \rho \text{ is the name of } (1_T \times m)(R) . \tag{E1} $$
The proof of (E1) needs one fact about pullbacks.

*Fact.* Let the square on the left be a pullback, with $m$ a mono, and let $U \rightarrowtail A$ be a subobject:
$$ \begin{array}{ccc} A' & \xrightarrow{\ k\ } & A \\ {\scriptstyle m'} \downarrow & & \downarrow {\scriptstyle m} \\ X' & \xrightarrow{\ h\ } & X \end{array} \qquad h^{-1}\bigl(m(U)\bigr) = m'\bigl(k^{-1}(U)\bigr) . $$
To see this, put the pullback square of $U$ along $k$ on top of the given square. By @prop:lim-pasting the outer rectangle is a pullback, so $m'(k^{-1}(U))$ is the pullback of $m(U)$ along $h$.

For (E1), the square with the maps $\rho \times 1_A$, $1_T \times m$, $1_{PA} \times m$ and $\rho \times 1_X$ is a pullback. Indeed, a pair of maps $(t, x) \colon Z \to T \times X$ and $(p, a) \colon Z \to PA \times A$ with $(\rho t, x) = (p, m a)$ is the same as the pair $(t, a)$, since $m$ is a mono. The fact with $U = \in_A$ gives $(\rho \times 1_X)^{-1}((1 \times m)(\in_A)) = (1_T \times m)(R)$, and this is (E1).

## The Beck-Chevalley condition

Pulling back and taking images along a mono commute when the square is a pullback. This is the **Beck-Chevalley condition**, and @fig:etop-beck-chevalley shows it in sets.

::: lemma lem:etop-beck-chevalley (Beck-Chevalley condition) {lean="none: this chapter has no Lean ties"}
In a topos, let this square be a pullback, with $m$ a mono:
$$ \begin{array}{ccc} A' & \xrightarrow{\ f'\ } & A \\ {\scriptstyle m'} \downarrow & & \downarrow {\scriptstyle m} \\ X' & \xrightarrow{\ f\ } & X \end{array} $$
Then $m'$ is a mono, and
$$ Pf \, \exists_m = \exists_{m'} \, Pf' \colon PA \to PX' . $$
In particular $Pm \, \exists_m = 1_{PA}$.
:::

::: proof
The map $m'$ is a mono by @prop:lim-mono-pullback. Both sides are names of subobjects of $PA \times X'$. By (E1) with $\rho = 1_{PA}$, the map $\exists_m$ names $(1 \times m)(\in_A)$. By (P1), $Pf \, \exists_m$ names $(1_{PA} \times f)^{-1}((1 \times m)(\in_A))$. The square times $PA$, with the maps $1 \times f'$, $1 \times m'$, $1 \times m$ and $1 \times f$, is again a pullback. So the fact gives
$$ (1 \times f)^{-1}\bigl((1 \times m)(\in_A)\bigr) = (1 \times m')\bigl((1 \times f')^{-1}(\in_A)\bigr) . $$
The map $Pf'$ names $(1 \times f')^{-1}(\in_A)$ by definition, so by (E1) the map $\exists_{m'} Pf'$ names the right side. Names are unique, so the two maps are equal.

For the last claim, take $f = m$. As $m$ is a mono, the square with $A' = A$ and $f' = m' = 1_A$ is a pullback. The map $\exists_{1_A}$ names $\in_A$, so it is $1_{PA}$, and $P(1_A) = 1_{PA}$.
:::

::: figure fig:etop-beck-chevalley {fig=f10-etop-beck-chevalley width=0.9}
The Beck-Chevalley condition in sets. Here $f \colon X' \to X$ maps four points onto three, $A$ is a subset of $X$, and $A' = f^{-1}(A)$. For a subset $U$ of $A$, the two ways around the square give the same subset $f^{-1}(U) = f'^{-1}(U)$ of $X'$. The program checks the equation for each of the subsets $U$ of $A$.
:::

## Limits of algebras

Let $T = (T, \eta, \mu)$ be a monad on a category $\mathcal{C}$ (@def:mnd-monad), with the category $\mathcal{C}^T$ of algebras and the forgetful functor $U^T$ (@def:mnd-eilenberg-moore).

::: lemma lem:etop-algebra-limits (Algebras have the limits of the base) {lean="none: Mathlib has this as CategoryTheory.Monad.forgetCreatesLimits, and this chapter has no Lean ties"}
Let $D \colon \mathcal{J} \to \mathcal{C}^T$ be a diagram with $D_j = (X_j, a_j)$, and let $(L, p_j)$ be a limit of $U^T D$ in $\mathcal{C}$. Then $L$ has exactly one algebra structure $a$ for which each $p_j$ is a map of algebras. With it, $((L, a), p_j)$ is a limit of $D$ in $\mathcal{C}^T$. So $U^T$ creates limits (@def:lim-preserves).
:::

::: proof
For $u \colon j \to k$ in $\mathcal{J}$, write $x_u = U^T D(u)$. It is a map of algebras, so $x_u a_j T(p_j) = a_k T(x_u) T(p_j) = a_k T(p_k)$. Thus the maps $a_j T(p_j) \colon TL \to X_j$ form a cone. As $L$ is a limit, there is exactly one $a \colon TL \to L$ with $p_j a = a_j T(p_j)$ for each $j$. This equation says that $p_j$ is a map of algebras (@def:mnd-algebra), so $a$ is unique.

The algebra laws hold. By naturality of $\eta$ and the unit law for $a_j$,
$$ p_j \, a \, \eta_L = a_j T(p_j) \eta_L = a_j \eta_{X_j} p_j = p_j . $$
By naturality of $\mu$ and the second law for $a_j$,
$$ p_j \, a \, \mu_L = a_j \mu_{X_j} T^2(p_j) = a_j T(a_j) T^2(p_j) = a_j T(p_j a) = p_j \, a \, T(a) . $$
Maps into a limit are equal when they agree after each $p_j$, so $a \eta_L = 1_L$ and $a \mu_L = a T(a)$.

Let $(q_j \colon (M, b) \to (X_j, a_j))$ be a cone of algebra maps. There is exactly one map $h \colon M \to L$ in $\mathcal{C}$ with $p_j h = q_j$. It is a map of algebras, since $p_j h b = q_j b = a_j T(q_j) = a_j T(p_j) T(h) = p_j a T(h)$ for each $j$. So $((L, a), p_j)$ is a limit. Finally, let a cone of algebra maps $((M, b), q_j)$ go to a limit cone in $\mathcal{C}$. Then $b$ is the unique structure of the first part, so the cone is a limit. This is the reflection part of creation.
:::

## Monadicity with reflexive pairs

A **reflexive pair** is a pair of maps $f, g \colon B \to C$ with a common section $s \colon C \to B$, so that $f s = g s = 1_C$. A coequalizer of a reflexive pair is a *reflexive coequalizer*. F6 proved Beck's theorem with split pairs (@thm:mnd-beck). Here we need a form with reflexive pairs.

::: lemma lem:etop-reflexive-monadicity (Monadicity with reflexive pairs) {lean="none: Mathlib has a form of this as CategoryTheory.Monad.monadicOfHasPreservesReflexiveCoequalizersOfReflectsIsomorphisms, and this chapter has no Lean ties"}
Let $G \colon \mathcal{D} \to \mathcal{C}$ have a left adjoint $F$, with unit $\eta$ and counit $\varepsilon$, and let $T = GF$ be the monad of @thm:mnd-from-adjunction. Assume these three conditions.

1. $\mathcal{D}$ has a coequalizer of each reflexive pair.
2. $G$ preserves these coequalizers.
3. $G$ reflects isomorphisms.

Then $G$ is monadic (@def:mnd-monadic).
:::

::: proof
*Plan.* The comparison functor $K \colon \mathcal{D} \to \mathcal{C}^T$ sends $Y$ to $(GY, G\varepsilon_Y)$ (@thm:mnd-initial-terminal). We build a left adjoint $L$ of $K$ and prove that its unit and counit are isomorphisms. Write $\varphi \colon \mathcal{D}(FB, Y) \cong \mathcal{C}(B, GY)$ for the bijection of the adjunction, $\varphi(k) = G(k) \eta_B$. Recall $\mu_B = G \varepsilon_{FB}$.

*Step 1: the object $L(B, b)$.* Let $(B, b)$ be an algebra. The maps $F b$ and $\varepsilon_{FB}$ go from $FGFB$ to $FB$. They have the common section $F\eta_B$, since $F(b) F(\eta_B) = F(b \eta_B) = 1$, and $\varepsilon_{FB} F(\eta_B) = 1$ by a triangle identity. By condition 1, they have a coequalizer $q \colon FB \to L(B, b)$.

*Step 2: maps out of $L(B, b)$.* Let $Y$ be an object of $\mathcal{D}$ and $k \colon FB \to Y$. By naturality of $\eta$, $\varphi(k \, Fb) = G(k) \, GF(b) \, \eta_{TB} = G(k) \eta_B b = \varphi(k) b$. By the triangle identity $G(\varepsilon_{FB}) \eta_{GFB} = 1$, $\varphi(k \varepsilon_{FB}) = G(k)$. By naturality of $\varepsilon$, $\varepsilon_Y \, FG(k) = k \, \varepsilon_{FB}$, so
$$ G(\varepsilon_Y) \, T(\varphi(k)) = G\bigl(\varepsilon_Y \, FG(k) \, F(\eta_B)\bigr) = G\bigl(k \, \varepsilon_{FB} \, F(\eta_B)\bigr) = G(k) . $$
As $\varphi$ is a bijection, $k \, Fb = k \, \varepsilon_{FB}$ holds if and only if $\varphi(k) b = G(\varepsilon_Y) T(\varphi(k))$, that is, if and only if $\varphi(k)$ is a map of algebras $(B, b) \to KY$.

*Step 3: the adjunction.* Put $\theta = \varphi(q) = G(q) \eta_B$. It is a map of algebras $(B, b) \to K L(B, b)$ by step 2. Let $\alpha \colon (B, b) \to KY$ be a map of algebras. By step 2, $\alpha = \varphi(k)$ for a $k$ with $k Fb = k \varepsilon_{FB}$, so $k = k' q$ for exactly one $k' \colon L(B, b) \to Y$. And $\varphi(k' q) = G(k') G(q) \eta_B = K(k') \theta$. So each $\alpha$ is $K(k') \theta$ for exactly one $k'$. By @thm:adj-universal-arrows, $L$ is a functor and $L \dashv K$, with unit $\theta$.

*Step 4: the unit is an isomorphism.* By condition 2, $G(q)$ is a coequalizer of $GF(b) = T(b)$ and $G(\varepsilon_{FB}) = \mu_B$. By the first instance after @def:mnd-split-coequalizer, the map $b \colon TB \to B$ is a split coequalizer of the same pair, with the sections $\eta_B$ and $\eta_{TB}$. So there is an isomorphism $j \colon B \to GL(B, b)$ with $j b = G(q)$. Then $j = j b \eta_B = G(q) \eta_B = \theta$, and $\theta$ is an isomorphism of $\mathcal{C}$. The inverse of such a map of algebras is a map of algebras, so $\theta$ is an isomorphism of algebras.

*Step 5: the counit is an isomorphism.* Let $Y$ be an object of $\mathcal{D}$, and let $q \colon FGY \to LKY$ be the coequalizer of $FG\varepsilon_Y$ and $\varepsilon_{FGY}$. The counit $\varepsilon'_Y \colon LKY \to Y$ corresponds to $1_{KY}$. By step 3 it is the map with $\varphi(\varepsilon'_Y q) = 1_{GY}$, so $\varepsilon'_Y q = \varepsilon_Y$, and $G(\varepsilon'_Y) G(q) = G(\varepsilon_Y)$. By condition 2, $G(q)$ is a coequalizer of $T G \varepsilon_Y$ and $G \varepsilon_{FGY}$. The map $G\varepsilon_Y$ is a split coequalizer of the same pair, with $s = \eta_{GY}$ and $t = \eta_{TGY}$. Indeed $G\varepsilon_Y \, G\varepsilon_{FGY} = G\varepsilon_Y \, TG\varepsilon_Y$ by naturality of $\varepsilon$, $G(\varepsilon_Y) \eta_{GY} = 1$ and $G(\varepsilon_{FGY}) \eta_{TGY} = 1$ by the triangle identity, and $TG(\varepsilon_Y) \eta_{TGY} = \eta_{GY} G(\varepsilon_Y)$ by naturality of $\eta$. So $G(\varepsilon'_Y)$ is the comparison map between two coequalizers of one pair, and it is an isomorphism. By condition 3, $\varepsilon'_Y$ is an isomorphism.

*Step 6.* So $L \dashv K$ is an adjoint equivalence, and $K$ is an equivalence of categories (@def:eqv-equivalence). As $G$ has the left adjoint $F$, it is monadic.
:::

## Paré's theorem

Let $\mathcal{E}$ be a topos. Composition with $Pf$ is the inverse image $(1 \times f)^{-1}$ on relations, by (P1). So the bijections
$$ \mathcal{E}(Y, PX) \cong \operatorname{Sub}(Y \times X) \cong \operatorname{Sub}(X \times Y) \cong \mathcal{E}(X, PY) $$
are natural in $X$ and in $Y$. The left side is $\mathcal{E}^{\mathrm{op}}(PX, Y)$. So the functor $P^{\mathrm{op}} \colon \mathcal{E} \to \mathcal{E}^{\mathrm{op}}$, which sends $X$ to $PX$, is a left adjoint of $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$.

::: theorem thm:etop-pare (Paré) {lean="none: Mathlib has no elementary toposes, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos. The functor $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$ is monadic.
:::

::: proof
*Plan.* We check the three conditions of @lem:etop-reflexive-monadicity for $G = P$ and $\mathcal{D} = \mathcal{E}^{\mathrm{op}}$. The variance needs care. A reflexive pair in $\mathcal{E}^{\mathrm{op}}$ is a pair $f, g \colon X \to Y$ in $\mathcal{E}$ with a common retraction $r \colon Y \to X$, so $r f = r g = 1_X$. Its coequalizer in $\mathcal{E}^{\mathrm{op}}$ is its equalizer in $\mathcal{E}$.

*Condition 1.* The topos $\mathcal{E}$ has equalizers.

*Condition 2.* Let $f, g, r$ be as above, and let $e \colon Z \to X$ be an equalizer of $f$ and $g$. We must show that $Pe \colon PX \to PZ$ is a coequalizer of $Pf, Pg \colon PY \to PX$ in $\mathcal{E}$. The maps $f$ and $g$ are monos, since $r$ is a retraction of both. The square with the sides $e$, $e$, $f$, $g$ is a pullback. Indeed, let $a, b \colon W \to X$ satisfy $f a = g b$. Then $a = r f a = r g b = b$, and $f a = g a$, so $a$ factors through $e$ in exactly one way. Now @lem:etop-beck-chevalley, for the mono $f$ pulled back along $g$, gives
$$ Pg \, \exists_f = \exists_e \, Pe . $$
The same lemma gives $Pf \, \exists_f = 1_{PX}$ and $Pe \, \exists_e = 1_{PZ}$. Also $Pe \, Pf = P(fe) = P(ge) = Pe \, Pg$. These are the four equations of @def:mnd-split-coequalizer, with the coequalizer $Pe$ and the sections $\exists_e$ and $\exists_f$. So $Pe$ is a split coequalizer, and so a coequalizer.

*Condition 3.* Let $f \colon X \to Y$ be a map such that $Pf$ is an isomorphism. By (P1), for each $T$ the inverse image $(1_T \times f)^{-1} \colon \operatorname{Sub}(T \times Y) \to \operatorname{Sub}(T \times X)$ is a bijection.

First, $f$ is an epi. Let $u, v \colon Y \to W$ satisfy $u f = v f$, and let $E \rightarrowtail Y$ be their equalizer. The map $f$ factors through $E$, so $f^{-1}(E) = X = f^{-1}(Y)$. Take $T = 1$: the inverse image $f^{-1}$ is injective, so $E = Y$, and $u = v$.

Second, $f$ is a mono. Take $T = X$. As the inverse image is onto, $\Delta_X = (1 \times f)^{-1}(S)$ for some $S \rightarrowtail X \times Y$. Let $a, b \colon W \to X$ satisfy $f a = f b$. The map $(a, a)$ factors through $\Delta_X$, so $(a, f a)$ factors through $S$. This map equals $(a, f b) = (1 \times f)(a, b)$, so $(a, b)$ factors through $(1 \times f)^{-1}(S) = \Delta_X$, and $a = b$.

A topos is balanced (@prop:etop-balanced), so $f$ is an isomorphism. As $P$ has the left adjoint $P^{\mathrm{op}}$, @lem:etop-reflexive-monadicity applies.
:::

::: corollary cor:etop-finite-colimits (A topos has finite colimits) {lean="none: Mathlib has no elementary toposes, and this chapter has no Lean ties"}
Each topos $\mathcal{E}$ has all finite colimits. A coequalizer $q \colon Y \to Q$ of $f, g \colon X \to Y$ has the property that $Pq \colon PQ \to PY$ is an equalizer of $Pf, Pg \colon PY \to PX$.
:::

::: proof
By @thm:etop-pare, $\mathcal{E}^{\mathrm{op}}$ is equivalent to $\mathcal{E}^T$ for the monad $T = P P^{\mathrm{op}}$ on $\mathcal{E}$. The topos $\mathcal{E}$ has finite limits, and by @lem:etop-algebra-limits so has $\mathcal{E}^T$. An equivalence preserves limits (@thm:adj-adjoint-equivalence and @thm:adj-preserves-limits), so $\mathcal{E}^{\mathrm{op}}$ has finite limits. These are the finite colimits of $\mathcal{E}$. The coequalizer $q$ is an equalizer in $\mathcal{E}^{\mathrm{op}}$. The functor $P$ is a right adjoint, so it preserves this equalizer.
:::

We get finite colimits, and no more, since we used only finite limits of $\mathcal{E}$. This is right: $\mathsf{FinSet}$ is a topos, and it has no infinite sums.

::: example ex:etop-coequalizer (A coequalizer from inverse images)
In $\mathsf{FinSet}$, let $Y = \{0, 1, 2, 3, 4\}$, $X = \{0, 1\}$, $f(0) = 0$, $f(1) = 1$, and $g(0) = 1$, $g(1) = 2$. A set $S \subseteq Y$ has $f^{-1}(S) = g^{-1}(S)$ when $0 \in S \Leftrightarrow 1 \in S$ and $1 \in S \Leftrightarrow 2 \in S$. So $S \cap \{0, 1, 2\}$ is empty or all of $\{0, 1, 2\}$, and there are $2 \cdot 2^2 = 8$ such sets. By the corollary they form $PQ$. Its minimal nonempty members are $\{0, 1, 2\}$, $\{3\}$ and $\{4\}$, and these are the classes of the coequalizer $Q$, which has $3$ elements. The function below finds the $8$ sets and the $3$ minimal ones, and @fig:etop-colimit-dual shows them.

```go file=examples/F10/finitetopos/sets.go region=coequalizer
// InverseImage returns f^{-1}(S) as a bit mask, for a function f given by
// its list of values and a set S given as a bit mask.
func InverseImage(f []int, S int) int {
    out := 0
    for x, y := range f {
        if S>>y&1 == 1 {
            out |= 1 << x
        }
    }
    return out
}

// EqualizerOfInverseImages returns the sets S ⊆ Y, with |Y| = ny, such that
// f^{-1}(S) = g^{-1}(S), and the nonempty ones that are minimal among them.
func EqualizerOfInverseImages(ny int, f, g []int) (eq, atoms []int) {
    for S := 0; S < 1<<ny; S++ {
        if InverseImage(f, S) == InverseImage(g, S) {
            eq = append(eq, S)
        }
    }
    for _, S := range eq {
        if S == 0 {
            continue
        }
        minimal := true
        for _, T := range eq {
            if T != 0 && T != S && T&^S == 0 {
                minimal = false
            }
        }
        if minimal {
            atoms = append(atoms, S)
        }
    }
    return eq, atoms
}
```
:::

::: figure fig:etop-colimit-dual {fig=f10-etop-colimit-dual width=0.9}
The coequalizer of @ex:etop-coequalizer seen from both sides. Left: the maps $f$ and $g$ from two points into five points, and the three classes of the coequalizer $Q$. Right: the eight subsets $S$ of $Y$ with $f^{-1}(S) = g^{-1}(S)$, ordered by inclusion, which form $PQ$. The program checks that these sets are exactly the unions of classes.
:::

::: example ex:etop-permutations (A topos without infinite sums)
Let $\mathcal{P}$ be the topos of finite sets with a permutation (@prop:etop-examples, part 3). Let $C_n$ be the cycle with $n$ points. The power object $P C_3$ is the set of the $8$ subsets of $C_3$, moved by the permutation. The empty set and the whole set are fixed. The three one-point sets form a cycle, and so do the three two-point sets. So $P C_3$ has the cycle type $1, 1, 3, 3$.

The family $(C_n)_{n \geq 1}$ has no sum in $\mathcal{P}$. Let $2$ be the set $\{0, 1\}$ with the identity permutation. A map $C_n \to 2$ is constant on the cycle, so there are two of them. Suppose that $S$ were a sum of all the $C_n$. Then maps $S \to 2$ would be families of maps $C_n \to 2$, and there are infinitely many such families. But $S$ is finite, so it has at most $2^{|S|}$ maps to $2$. The function `PowerPerm` in `examples/F10/finitetopos` computes $P C_n$.
:::

::: check chk:etop-colimits
1. In sets, compute $\exists_m$ and $Pm$ for the inclusion $m \colon \{1\} \to \{1, 2\}$, and check $Pm \, \exists_m = 1$. Is $\exists_m Pm = 1$?
2. Give a reflexive pair in $\mathsf{Set}$ and its coequalizer.
3. In the proof of @thm:etop-pare, why are $f$ and $g$ monos, and where is this used?
:::
