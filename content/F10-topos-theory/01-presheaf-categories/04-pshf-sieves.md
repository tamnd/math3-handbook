---
title: Sieves and truth
---

In the category of sets, a subset $A \subseteq X$ is the same as a map $X \to \{0, 1\}$. The map sends $x$ to $1$ when $x \in A$. So the set $\{0, 1\}$ of truth values classifies the subsets of all sets at once. This section finds the presheaf that does the same for subpresheaves. Its elements are the truth values of the varying world.

## The truth value of a membership

Let $A$ be a subpresheaf of $P$, and let $x \in P(c)$. In Section 1.1 we asked for each later stage whether the restriction of $x$ is in $A$. So the answer to "is $x$ in $A$?" is the set of arrows
$$ \chi_A(x) = \{ f \colon d \to c : x \cdot f \in A(d) \} . $$
For Ann this set holds both arrows into the stage of today, for Cy only the arrow from tomorrow, and for Dee none. The set $\chi_A(x)$ has one property that does not depend on $A$. If $x \cdot f \in A$ and $g$ is any arrow into the domain of $f$, then $x \cdot (fg) = (x \cdot f) \cdot g$ is in $A$ too. So $\chi_A(x)$ is closed under composition on the right.

::: definition def:pshf-sieve (Sieve) {lean="none: Mathlib has sieves as CategoryTheory.Sieve, and this chapter has no Lean ties"}
Let $c$ be an object of a small category $\mathcal{C}$. A **sieve** on $c$ is a set $S$ of arrows with the codomain $c$ such that $f \in S$ gives $fg \in S$ for each $g$ with $fg$ defined. For an arrow $f \colon d \to c$ and a sieve $S$ on $c$, the *pullback* of $S$ along $f$ is the sieve on $d$
$$ f^* S = \{ g : fg \in S \} . $$
:::

The set of all arrows into $c$ is the *maximal sieve* $\top_c$, and the empty set is the empty sieve. A sieve $S$ on $c$ contains $1_c$ if and only if it is maximal, since $1_c \in S$ gives $f = 1_c f \in S$ for each $f$. In the same way, $f \in S$ if and only if $f^* S$ is maximal. The pullback of $\top_c$ is $\top_d$.

::: example ex:pshf-sieves (Sieves in the running examples)
1. In a preorder there is at most one arrow $d \to c$, so a sieve on $c$ is a set of elements $d \le c$. The rule says that with $d$ it holds each $e \le d$. For the chain $[n]$, the sieves on $c$ are $\{0, \dots, k - 1\}$ for $k = 0, 1, \dots, c + 1$. So there are $c + 2$ of them.
2. For a monoid $M$, a sieve is a subset $S \subseteq M$ with $sm \in S$ for all $s \in S$ and $m \in M$. These are the right ideals of $M$, with the empty set included. A group has only two: the empty set and $G$, since $s \in S$ gives $g = s (s^{-1} g) \in S$.
3. For graphs, the only arrow into $V$ is $1_V$, so $V$ has the two sieves $\varnothing$ and $\{1_V\}$. The arrows into $E$ are $1_E$, $s$ and $t$. The only composites into $E$ are $f 1_V = f$ and $1_E f = f$. So each set of arrows from $V$ is a sieve, and a sieve with $1_E$ holds all three arrows. This gives five sieves on $E$, which @fig:pshf-sieves-edge draws.
:::

::: figure fig:pshf-sieves-edge {fig=f10-pshf-sieves-edge width=0.95}
The five sieves on $E$ in the category of graphs: the empty sieve, $\{s\}$, $\{t\}$, $\{s, t\}$ and all three arrows. In each panel the arrows of the sieve are in color, and the other arrows are gray and dashed. The program lists the subsets of $\{1_E, s, t\}$ that are closed under composition on the right.
:::

The package `examples/F10/sieves` stores a finite category by the table of its composites. A set of arrows is a number whose bits mark the arrows. The function `IsSieve` tests the rule of @def:pshf-sieve, and `Pull` computes $f^* S$. The function `Sieves` lists the sieves on $c$ by testing each set of arrows into $c$.

```go file=examples/F10/sieves/sieves.go region=sieves
// IsSieve reports whether the set S of arrows into c, as a bit mask, is
// closed under composition on the right.
func (C *Cat) IsSieve(c int, S uint64) bool {
    for f := 0; f < C.Arrows(); f++ {
        if S&(1<<f) == 0 {
            continue
        }
        if C.Cod[f] != c {
            return false
        }
        for g := 0; g < C.Arrows(); g++ {
            if fg := C.Comp[f][g]; fg != None && S&(1<<fg) == 0 {
                return false
            }
        }
    }
    return true
}

// Pull returns f*S = {g : fg ∈ S}, a sieve on the domain of f.
func (C *Cat) Pull(f int, S uint64) uint64 {
    var out uint64
    for g := 0; g < C.Arrows(); g++ {
        if fg := C.Comp[f][g]; fg != None && S&(1<<fg) != 0 {
            out |= 1 << g
        }
    }
    return out
}
```

## The presheaf of truth values

The sieves on the stages form a presheaf $\Omega$, with $\Omega(c)$ the set of the sieves on $c$ and $S \cdot f = f^* S$. The two rules of restriction hold: $1_c^* S = S$, and for $g \colon e \to d$,
$$ h \in (fg)^* S \iff fgh \in S \iff gh \in f^* S \iff h \in g^* (f^* S) . $$
The maximal sieves form a global element $\top \colon 1 \to \Omega$, since $f^* \top_c = \top_d$.

For a subpresheaf $A \subseteq P$, the sieves $\chi_A(x)$ form a map of presheaves $\chi_A \colon P \to \Omega$. Indeed, for $f \colon d \to c$,
$$ \chi_A(x \cdot f) = \{ g : x \cdot fg \in A \} = \{ g : fg \in \chi_A(x) \} = f^* \chi_A(x) . $$
Also $\chi_A(x)$ is maximal if and only if $1_c \in \chi_A(x)$, that is, if and only if $x \in A(c)$. We call $\chi_A$ the classifying map of $A$.

::: definition def:pshf-classifier (Subobject classifier) {lean="none: Mathlib has this notion as CategoryTheory.Subobject.Classifier, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category with finite limits. A **subobject classifier** of $\mathcal{E}$ is a mono $\top \colon 1 \to \Omega$ with this property. For each mono $m \colon A \to X$ there is exactly one arrow $\chi \colon X \to \Omega$ such that $A$, with $m$ and $A \to 1$, is a pullback of $\top$ along $\chi$. The object $\Omega$ is then the **object of truth values** of $\mathcal{E}$.
:::

In $\mathsf{Set}$ the map $\top \colon 1 \to \{0, 1\}$ that picks $1$ is a subobject classifier. For presheaves, a pullback of $\top$ along $\chi$ is computed at each stage (@ex:pshf-limits). So it is the subpresheaf $\chi^{-1}(\top)$ with the elements $x$ such that $\chi(x)$ is maximal, and the next theorem has to show only one thing.

::: theorem thm:pshf-classifier (The presheaf of sieves classifies subpresheaves) {lean="none: Mathlib has this as CategoryTheory.Presheaf.classifier, and this chapter has no Lean ties"}
Let $P$ be a presheaf on a small category $\mathcal{C}$, and let $A \subseteq P$. Then $\chi_A$ is the only map $\chi \colon P \to \Omega$ with $\chi^{-1}(\top) = A$. So $\top \colon 1 \to \Omega$ is a subobject classifier of $\mathsf{PSh}(\mathcal{C})$. For each map $\alpha \colon Q \to P$ we have $\chi_A \alpha = \chi_{\alpha^{-1}(A)}$, so the bijection $\operatorname{Sub}(P) \to \operatorname{Hom}(P, \Omega)$ is natural in $P$.
:::

::: proof
We saw above that $\chi_A$ is a map with $\chi_A^{-1}(\top) = A$. Let $\chi \colon P \to \Omega$ be a second such map, and let $x \in P(c)$ and $f \colon d \to c$. A sieve contains an arrow $f$ exactly when its pullback along $f$ is maximal. So
$$ f \in \chi_c(x) \iff f^* \chi_c(x) = \top_d \iff \chi_d(x \cdot f) = \top_d \iff x \cdot f \in A(d) . $$
The middle step is the naturality of $\chi$. So $\chi_c(x) = \chi_A(x)$ at each stage, and $\chi = \chi_A$.

By @prop:pshf-mono-epi, each mono into $P$ is, up to isomorphism, the inclusion of exactly one subpresheaf. A pullback of $\top$ along $\chi$ is the inclusion of $\chi^{-1}(\top)$. So the first part says that $\top$ is a subobject classifier. For $\alpha \colon Q \to P$ and $y \in Q(c)$,
$$ \chi_A(\alpha_c(y)) = \{ f : \alpha_c(y) \cdot f \in A \} = \{ f : \alpha_d(y \cdot f) \in A \} = \chi_{\alpha^{-1}(A)}(y) . $$
:::

In the book of names, today is the stage $1$ of $[2]$, and $f \colon 0 \to 1$ is the arrow from tomorrow. There are three sieves on $1$: $\{1_1, f\}$, $\{f\}$ and $\varnothing$. The classifying map of the members sends Ann and Bo to $\{1_1, f\}$, Cy to $\{f\}$ and Dee to $\varnothing$. These are "now", "tomorrow" and "never". Tomorrow there are only the two sieves $\{1_0\}$ and $\varnothing$, and restriction along $f$ sends "tomorrow" to the sieve $\{1_0\}$, which means "now".

::: example ex:pshf-classify (The truth values of a subgraph)
Let $X$ be the triangle with the vertices $0, 1, 2$ and the edges $a \colon 0 \to 1$, $b \colon 1 \to 2$ and $c \colon 2 \to 0$. Let $A$ be the subgraph with the vertices $0$ and $1$ and no edge. A vertex in $A$ gets the value $\{1_V\}$, and the vertex $2$ gets $\varnothing$. The edge $a$ is not in $A$, but its source $a \cdot s$ and its target $a \cdot t$ are. So $\chi_A(a) = \{s, t\}$. In the same way $\chi_A(b) = \{s\}$ and $\chi_A(c) = \{t\}$. An edge of $A$ would get all three arrows. The left part of @fig:pshf-classify shows these values.
:::

::: figure fig:pshf-classify {fig=f10-pshf-classify width=0.85}
(a) The subgraph $A$ of the triangle, in color, with the truth value of each vertex and each edge. (b) The same values as a map of graphs $\chi_A$ to $\Omega$, which Section 1.5 draws in full. The program computes $\chi_A$ from the rule $\chi_A(x) = \{ f : x \cdot f \in A \}$, checks that it is a map of graphs, and checks that $\chi_A^{-1}(\top) = A$.
:::

The function `Classify` of the package computes $\chi_A$ from the same rule.

```go file=examples/F10/sieves/sieves.go region=classify
// Classify returns χ_A, with χ_A(x) = {f : x·f ∈ A} for x in P(c), as a
// sieve on c for each element of each P(c).
func (P *Presheaf) Classify(A Sub) [][]uint64 {
    C := P.C
    chi := make([][]uint64, len(P.Size))
    for c, n := range P.Size {
        chi[c] = make([]uint64, n)
        for x := 0; x < n; x++ {
            for f := 0; f < C.Arrows(); f++ {
                if C.Cod[f] == c && A[C.Dom[f]][P.Act[f][x]] {
                    chi[c][x] |= 1 << f
                }
            }
        }
    }
    return chi
}
```

## Why sieves

The sieves were a guess, based on the examples. In fact there is no other choice. The Yoneda lemma decides what the values of a subobject classifier at each stage have to be.

::: proposition prop:pshf-omega-forced (The truth values are forced) {lean="none: the proposition compares all subobject classifiers of presheaves with one fixed one, and this chapter has no Lean ties"}
Let $\mathcal{C}$ be small and let $c$ be an object.

1. The sieves on $c$ are exactly the subpresheaves of $\mathsf{y}(c)$. For $f \colon d \to c$, the pullback of $S$ along $\mathsf{y}(f)$ is $f^* S$.
2. Let $\Omega'$ be a presheaf and $T \subseteq \Omega'$ such that for each $P$ and each $A \subseteq P$ there is exactly one $\chi \colon P \to \Omega'$ with $\chi^{-1}(T) = A$. Then there is an isomorphism $\Omega' \to \Omega$ that carries $T$ onto the image of $\top$.
:::

::: proof
Part 1. A subpresheaf of $\mathsf{y}(c)$ is a set of arrows $d \to c$ for each $d$, closed under restriction. Restriction in $\mathsf{y}(c)$ is composition on the right, so this is a sieve on $c$. For $g \colon e \to d$ we have $\mathsf{y}(f)(g) = fg$, so $g$ is in the pullback of $S$ along $\mathsf{y}(f)$ if and only if $fg \in S$.

Part 2. For each $P$, the map $\Phi_P \colon \chi \mapsto \chi^{-1}(T)$ is a bijection from $\operatorname{Hom}(P, \Omega')$ to $\operatorname{Sub}(P)$. For $\alpha \colon Q \to P$ we have $(\chi \alpha)^{-1}(T) = \alpha^{-1}(\chi^{-1}(T))$ at each stage. Take $P = \mathsf{y}(c)$ and use the Yoneda lemma. An element $\omega \in \Omega'(c)$ gives the map $\hat{\omega} \colon \mathsf{y}(c) \to \Omega'$, and $\hat{\omega}^{-1}(T)$ is a sieve on $c$ by part 1. Call it $\theta_c(\omega)$. Then $\theta_c$ is a bijection $\Omega'(c) \to \Omega(c)$. For $f \colon d \to c$ we have $\widehat{\omega \cdot f} = \hat{\omega}\, \mathsf{y}(f)$, so
$$ \theta_d(\omega \cdot f) = \mathsf{y}(f)^{-1}\bigl(\hat{\omega}^{-1}(T)\bigr) = f^* \theta_c(\omega) $$
by part 1. So $\theta$ commutes with restriction, and it is an isomorphism (@thm:fnt-componentwise-iso). Last, $\omega \in T(c)$ if and only if $1_c \in \hat{\omega}^{-1}(T)$, that is, if and only if $\theta_c(\omega) = \top_c$.
:::

So a world of varying sets has exactly one presheaf of truth values, up to isomorphism. At the stage $c$, it holds the subpresheaves of the stage $c$ itself.

::: check chk:pshf-sieves
1. List the sieves on each object of the chain $[3]$.
2. Let $M = \{1, e\}$ with $ee = e$. List the sieves on $\ast$, and compute $e^* S$ for each of them.
3. In @ex:pshf-classify, add the edge $a$ to $A$. Which truth values change?
4. Why is the pullback of the empty sieve along any arrow the empty sieve?
:::
