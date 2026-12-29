---
title: The universal covering
---

The covering of the circle in Chapter 8 has the fiber $\mathbb{Z}$ and a contractible total space. It is the largest covering of $S^1$ in this sense: every covering with a chosen point over $\mathrm{base}$ receives a map from it. For a pointed type $(A, a_0)$ the same part is played by the family of path classes $a \mapsto \lVert a_0 = a \rVert_0$. Over $a_0$ its fiber is the group $\pi_1(A, a_0)$.

::: proposition prop:hfib-universal (The universal covering) {lean="none: Mathlib has no universal cover, and univalence is false in Lean, so this family has no counterpart there"}
Let $A : \mathcal{U}_i$ and $a_0 : A$, and let $U(a) := \lVert a_0 = a \rVert_0$, a covering of $A$.

1. The total space $\sum_{a : A} U(a)$ is $1$-connected.
2. Let $P$ be a covering of $A$ and $x_0 : P(a_0)$. The type of maps of coverings $h : \prod_{a : A} (U(a) \to P(a))$ with a path $h_{a_0}(\lvert \mathrm{refl} \rvert_0) = x_0$ is contractible. Its center is $h_a(\lvert p \rvert_0) := \mathrm{transport}^P(p, x_0)$.
3. If $A$ is $0$-connected, then $\Phi(U)$ is the group $G := \pi_1(A, a_0)$ with the action $g \cdot k := k g^{-1}$.

Part 1 uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$. Parts 2 and 3 use function extensionality.
:::

::: proof
For $r : a = b$ and $p : a_0 = a$ there is a path $\mathrm{transport}^U(r, \lvert p \rvert_0) = \lvert p \bullet r \rvert_0$, by based path induction on $r$, as in @eq:hfib-transport-quotient. We call it $(\ast)$.

Part 1. Write $T := \sum_a U(a)$ and $t_0 := (a_0, \lvert \mathrm{refl} \rvert_0)$. By @prop:trnc-point-connected with $n = 1$, it is enough that $\hat t_0 : \mathbf{1} \to T$ is $0$-connected. The fiber of $\hat t_0$ over $(a, s)$ is equivalent to the path type $t_0 = (a, s)$, by @lem:hits-contract-base. By @thm:pths-sigma-paths and $(\ast)$,
$$ \bigl(t_0 = (a, s)\bigr) \ \simeq \ \sum_{p : a_0 = a} \bigl(\lvert p \rvert_0 = s\bigr) . $$
We show that this type is $0$-connected. That is a proposition by part 5 of @thm:ntyp-closure, so we may take $s \equiv \lvert q \rvert_0$ by truncation induction. Then @thm:trnc-paths with $n = -1$ turns the type into $D := \sum_{p} \lVert p = q \rVert_{-1}$. It has the point $d_0 := (q, \lvert \mathrm{refl} \rvert_{-1})$. Each $(p, w) : D$ is merely equal to $d_0$: merely $p = q$, and then $(p, w) = d_0$ by @prop:ntyp-subtype-paths. Now $\lVert D \rVert_0$ has the center $\lvert d_0 \rvert_0$. For each $z : \lVert D \rVert_0$ the type $z = \lvert d_0 \rvert_0$ is a proposition, so truncation induction reduces it to $z \equiv \lvert d \rvert_0$, and there @thm:trnc-paths with $n = -1$ gives $\lvert d \rvert_0 = \lvert d_0 \rvert_0$ from $\lVert d = d_0 \rVert_{-1}$.

Part 2. Each $P(a)$ is a set, so part 2 of @prop:trnc-universal and function extensionality give an equivalence from $\prod_a (U(a) \to P(a))$ to $\prod_a ((a_0 = a) \to P(a))$, by precomposition with $\lvert \cdot \rvert_0$. The evaluation $k \mapsto k_{a_0}(\mathrm{refl})$ is an equivalence from $\prod_a ((a_0 = a) \to P(a))$ to $P(a_0)$. Its inverse sends $x$ to $\lambda a.\, \lambda p.\, \mathrm{transport}^P(p, x)$. One composite is the identity by a judgement, and the other is homotopic to the identity by function extensionality and based path induction on $p$. So the composite $\mathrm{ev} : h \mapsto h_{a_0}(\lvert \mathrm{refl} \rvert_0)$ is an equivalence. The type of part 2 is $\mathrm{fib}_{\mathrm{ev}}(x_0)$, which is contractible by @thm:eqvt-contractible-fibres. The inverse of $\mathrm{ev}$ gives the center.

Part 3. For $g \equiv \lvert p \rvert_0$ and $k \equiv \lvert q \rvert_0$, $(\ast)$ gives $g \cdot k \equiv \mathrm{transport}^U(p^{-1}, \lvert q \rvert_0) = \lvert q \bullet p^{-1} \rvert_0 = k g^{-1}$. Truncation induction gives it for all $g$ and $k$.
:::

In topology, @thm:covr-universal of Volume G5 builds a simply connected covering space for each connected, locally path connected and semilocally simply connected space. Here no such condition is needed. By part 1 the total space is simply connected in the sense of types: it is $1$-connected, so it is $0$-connected (@lem:trnc-connected-lower) and its $\pi_1$ is trivial (@prop:scir-vanishing). Part 3 is the action of @pit:act-right-multiplication of Volume A3. It is transitive and free, so the universal covering corresponds to the group acting on itself. By part 2, for each covering with a chosen point $x_0$ over $a_0$, exactly one map from the universal covering sends $\lvert \mathrm{refl} \rvert_0$ to $x_0$.

## Finite coverings

A covering $P$ of $A$ is $n$-sheeted if merely $P(a_0) \simeq \mathrm{Fin}(n)$. We count these coverings up to mere equality for the circle and for the figure eight, with $n = 3$. For the circle we do not use @thm:hfib-coverings. @exr:hfib-circle-route asks for the second route.

::: example ex:hfib-circle-three (Three-sheeted coverings of the circle)
By part 2 of @thm:hits-circle-universal with the type $\mathcal{U}_0^{\leq 0}$ of $\mathcal{U}_1$, a covering of $S^1$ is the same as a set $X$ with a loop $X = X$ in $\mathcal{U}_0^{\leq 0}$. By @thm:ntyp-type-of-types the loop is an equivalence $e : X \simeq X$. This pair is an element of the type $\mathrm{Act}(\mathbf{1})$ of @lem:hfib-action-paths, with $m(\star) := e$ and the law $L(X, m) := \mathrm{biinv}(m(\star))$. So a path $(X, e) = (Y, e')$ is an equivalence $f : X \simeq Y$ with $f \circ e \sim e' \circ f$.

Each pair $(X, e)$ with $f : X \simeq \mathrm{Fin}(3)$ is equal to $(\mathrm{Fin}(3), f \circ e \circ f^{-1})$, by the lemma. A three-sheeted covering has such an $f$ merely, so it is merely equal to $(\mathrm{Fin}(3), \sigma)$ for a permutation $\sigma$. Two pairs $(\mathrm{Fin}(3), \sigma)$ and $(\mathrm{Fin}(3), \sigma')$ are merely equal exactly when merely $f \sigma = \sigma' f$ for some permutation $f$, that is, when $\sigma$ and $\sigma'$ are conjugate (@def:act-conjugacy-class). So the classes of three-sheeted coverings correspond to the conjugacy classes of $S_3$. There are three: the identity, the class of $(0\ 1)$, and the class of $(0\ 1\ 2)$, with $1$, $3$ and $2$ elements.

@fig:hfib-coverings draws one total space from each class. For the identity it is three circles. For $(0\ 1)$ it is one circle that goes twice around and one that goes once. For $(0\ 1\ 2)$ it is one circle that goes three times around, and only this total space is $0$-connected. The region `classes` of the package below sorts tuples of permutations into classes under conjugation; the test applies it to the six permutations. The program counts a finite model and proves no theorem of type theory.
:::

::: figure fig:hfib-coverings {fig=f11-hfib-coverings width=0.95}
The three classes of three-sheeted coverings of the circle. Each panel draws the total space above the circle, with the three points of the fiber over $\mathrm{base}$ marked. Transport along $\mathrm{loop}$ moves each marked point to the next one along the arrows: by the identity, by the transposition $(0\ 1)$, and by the cycle $(0\ 1\ 2)$.
:::

```go file=examples/F11/coverings/coverings.go region=classes
// Orbits returns the number of orbits of the tuples ts under the conjugation of all entries by one permutation of
// the group conj. With conj the full symmetric group these are the classes of coverings without a chosen sheet;
// with the permutations that fix 0 they are the classes of coverings with the sheet 0 chosen.
func Orbits(ts [][]Perm, conj []Perm) int {
    seen := map[string]bool{}
    orbits := 0
    for _, t := range ts {
        if seen[key(t)] {
            continue
        }
        orbits++
        for _, c := range conj {
            u := make([]Perm, len(t))
            for i, p := range t {
                u[i] = Conj(c, p)
            }
            seen[key(u)] = true
        }
    }
    return orbits
}
```

::: example ex:hfib-figure-eight-three (Three-sheeted coverings of the figure eight)
Let $W_{\mathbf{2}}$ be the figure eight of @thm:scir-bouquet, with the loops $\ell_{0}$ and $\ell_{1}$. By @prop:hits-coequalizer-universal and @thm:ntyp-type-of-types, a covering of $W_{\mathbf{2}}$ is a set $X$ with two equivalences $X \simeq X$, one for each loop. As in @ex:hfib-circle-three, with $G := \mathbf{2}$ in @lem:hfib-action-paths, the classes of three-sheeted coverings correspond to the pairs $(\sigma, \tau)$ of permutations of $\mathrm{Fin}(3)$ up to conjugation of both by one permutation.

There are $36$ pairs. The program finds $11$ classes. A total space is $0$-connected exactly when $\sigma$ and $\tau$ generate a transitive group, by @ex:hfib-transitive below. This holds for $26$ pairs, in $7$ classes. These are the seven connected three-sheeted covering spaces of the figure eight in @ex:covr-figure-eight-covers of Volume G5. @fig:hfib-figure-eight draws the total space for $\sigma = (0\ 1)$ and $\tau = (1\ 2)$. @exr:hfib-count asks you to find the numbers by hand.
:::

::: figure fig:hfib-figure-eight {fig=f11-hfib-figure-eight width=0.85}
A three-sheeted covering of the figure eight. Below is the figure eight with the loops $\ell_0$ and $\ell_1$. Above are the three points of the fiber over $\mathrm{pt}$. Transport along $\ell_0$ acts by $\sigma = (0\ 1)$ and along $\ell_1$ by $\tau = (1\ 2)$. Each edge of the total space lies over the loop of its color, and the total space is $0$-connected.
:::

::: check chk:hfib-universal

1. What is the fiber of the universal covering of $S^1$ over $\mathrm{base}$?
2. Why does part 3 of @prop:hfib-universal use $k g^{-1}$ and not $k g$?
3. How many three-sheeted coverings of $S^1$ have a $0$-connected total space, up to mere equality?
:::
