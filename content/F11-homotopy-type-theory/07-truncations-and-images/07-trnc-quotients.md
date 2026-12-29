---
title: Set quotients
---

In Lean the [[quotient-type|quotient types]] of @def:sfq-quotient-type are primitive. The kernel adds the constant `Quot` with the axiom `Quot.sound`, and Lean proves `Quotient.exact` with the axiom `propext`. In this volume we build the quotient from two tools that we have: a coequalizer of Chapter 6 and the $0$-truncation. Then we prove that the paths between two classes are the relation, if the relation is an equivalence relation.

## The quotient and its maps

::: definition def:trnc-quotient (Set quotient) {lean="none: Lean's Quot is a kernel constant and its types are sets by the proof irrelevant equality of Prop, so the construction by a coequalizer and a truncation has no counterpart there"}
Let $A : \mathcal{U}_i$ and let $R : A \to A \to \mathcal{U}_i$ be a family of propositions. Put $E := \sum_{a, b : A} R(a, b)$, with the maps $\pi_1(a, b, r) := a$ and $\pi_2(a, b, r) := b$ from $E$ to $A$. The **set quotient of a type** $A$ by $R$ is
$$ A / R := \bigl\lVert \mathrm{coeq}(\pi_1, \pi_2) \bigr\rVert_0, $$
a type of $\mathcal{U}_i$. For $a : A$ put $[a] := \lvert \iota(a) \rvert_0$. For $e \equiv (a, b, r) : E$ put $q(e) := \mathrm{ap}_{\lvert \cdot \rvert_0}(\kappa(e))$, a path $[a] = [b]$.
:::

Here $\iota$ and $\kappa$ are the point map and the paths of @def:hits-coequalizer. The coequalizer is a pushout of types of $\mathcal{U}_i$, so it lies in $\mathcal{U}_i$ by @def:hits-pushout, and so does its truncation. The type $A / R$ is a set by the constructor $\tau^0$ of @def:trnc-n. So each path type $[a] = [b]$ is a proposition.

The truncation is necessary. Take $A := \mathbf{1}$ and $R(\star, \star) := \mathbf{1}$. The coequalizer has one point $\iota(\star)$ and one loop $\kappa(\star, \star, \star)$, the same constructors as the circle of @def:hits-circle. The quotient $A / R$ is contractible: by part 1 of the next proposition, each $x : A / R$ has a path $[\star] = x$. The loop is gone.

::: proposition prop:trnc-quotient-induction (Maps out of a set quotient) {lean="none: Lean's Quot.ind and Quot.lift do this for its kernel quotient, whose types are sets by the proof irrelevant equality of Prop; the construction here has no counterpart there"}
Let $A$ and $R$ be as in @def:trnc-quotient.

1. Let $P : A / R \to \mathcal{U}_j$ be a family of propositions and $d : \prod_{a : A} P([a])$. Then there is $s : \prod_{x : A / R} P(x)$ with $s([a]) \equiv d(a)$. This part uses no axiom.
2. Let $Y : \mathcal{U}_j$ be a set. Then the map $t \mapsto (t \circ [\cdot], \lambda a.\, \lambda b.\, \lambda r.\, \mathrm{ap}_t(q(a, b, r)))$ is an equivalence
$$ (A / R \to Y) \ \simeq \ \sum_{h : A \to Y} \ \prod_{a, b : A} \bigl( R(a, b) \to h(a) = h(b) \bigr). $$
This part uses function extensionality for $\mathcal{U}_{\max(i, j)}$.
:::

::: proof
Part 1. Each $P(x)$ is a proposition, so it is a set by @prop:ntyp-cumulative. Induction into the set family $P$ (@def:trnc-n) reduces the claim to a section of $P'(z) := P(\lvert z \rvert_0)$ over the coequalizer, with the value $d(a)$ at $\iota(a)$. Apply @cor:hits-coequalizer-induction to $P'$, with $b := d$. For each $e : E$ it needs a path over $\kappa(e)$, that is, a path between two elements of a type $P'(\iota(\pi_2(e)))$. One exists, since this type is a proposition. The section $s$ that we get has $s([a]) \equiv d(a)$, since both computation rules are judgements.

Part 2. The map $s \mapsto s \circ \lvert \cdot \rvert_0$ is an equivalence $(A / R \to Y) \simeq (\mathrm{coeq}(\pi_1, \pi_2) \to Y)$ by part 2 of @prop:trnc-universal, since $Y$ is a set. Follow it by the equivalence of @prop:hits-coequalizer-universal. The composite sends $t$ to $(t \circ [\cdot], \lambda e.\, \mathrm{ap}_{t \circ \lvert \cdot \rvert_0}(\kappa(e)))$. Part 3 of @prop:pths-ap-laws gives $\mathrm{ap}_{t \circ \lvert \cdot \rvert_0}(\kappa(e)) = \mathrm{ap}_t(q(e))$. Function extensionality turns these paths into a homotopy between the composite and the map $t \mapsto (t \circ [\cdot], \lambda e.\, \mathrm{ap}_t(q(e)))$. So this map is an equivalence, by @lem:eqvt-homotopic-equivalence. Last, part 4 of @cor:uafe-universal-dependent, used twice, the second time under $\prod_a$ with @cor:uafe-pi-fibrewise, curries $\prod_{e : E}$ into $\prod_{a, b : A} \prod_{r : R(a, b)}$.
:::

In words: a map from $A / R$ into a set is a map $h$ on $A$ that respects $R$. This is the universal property of @thm:sfq-lift, with "a set $Y$" in place of "a type $\beta$". In Lean every type is a set in this sense, since its equality is proof irrelevant. In the univalent setting the restriction to sets is needed: a map into a type with nontrivial loops can see more than the classes.

## Effectiveness

Part 2 gives a map $A / R \to Y$ from $h$ and a proof that $h$ respects $R$. We write $\bar h$ for it. By the equivalence, $\bar h \circ [\cdot] = h$, so there is a path $\bar h([a]) = h(a)$ for each $a$. It is a path and not a judgement, and the next proof uses only this path.

::: theorem thm:trnc-quotient-effective (Quotients are effective) {lean="none: Lean's Quotient.exact proves this for its kernel quotient with propext, and univalence, which the proof here needs, is false in Lean"}
Let $A : \mathcal{U}_i$ and let $R : A \to A \to \mathcal{U}_i$ be a family of propositions with data
$$ \begin{aligned} \rho &: \textstyle\prod_{a} R(a, a), \qquad \sigma : \textstyle\prod_{a, b} R(a, b) \to R(b, a), \\ \theta &: \textstyle\prod_{a, b, c} R(a, b) \to R(b, c) \to R(a, c). \end{aligned} $$
Then for $a, b : A$ there is an equivalence $([a] = [b]) \simeq R(a, b)$, whose inverse sends $r$ to $q(a, b, r)$. The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$.
:::

The idea is to turn $R$ into a family $D$ over $A / R \times A / R$ with values in propositions, and then to compare $D(x, y)$ with $x = y$ by encode and decode, as in @thm:trnc-paths. The family $D$ lands in $\mathrm{hProp}_{\mathcal{U}_i}$, and two propositions with maps both ways are equal there.

::: proof
Write $\mathrm{hProp} := \mathrm{hProp}_{\mathcal{U}_i}$, a type of $\mathcal{U}_{i+1}$, as in @prop:ntyp-prop-extensionality. For $a, b : A$ let $u_{a, b} : \mathrm{isProp}(R(a, b))$ be the given proof.

Step 1: $\mathrm{hProp}$ is a set. By @prop:ntyp-prop-extensionality, a path type $(X, u) = (X', u')$ is equivalent to $(X \to X') \times (X' \to X)$. This type is a proposition by parts 3 and 4 of @thm:ntyp-closure, with function extensionality for $\mathcal{U}_i$. So the path types of $\mathrm{hProp}$ are propositions. Put $\mathrm{Rel} := (A / R \to \mathrm{hProp})$. It is a set by part 4 of @thm:ntyp-closure, with function extensionality for $\mathcal{U}_{i+1}$.

Step 2: one variable. Fix $a : A$ and put $h_a(b) := (R(a, b), u_{a, b})$. If $s : R(b, b')$, then $R(a, b)$ and $R(a, b')$ have maps both ways, $r \mapsto \theta(r, s)$ and $r' \mapsto \theta(r', \sigma(s))$. Part 3 of @prop:ntyp-prop-extensionality gives a path $h_a(b) = h_a(b')$, with the axiom for $\mathcal{U}_i$. Part 2 of @prop:trnc-quotient-induction gives $k(a) := \bar h_a : \mathrm{Rel}$, with paths $k(a)([b]) = h_a(b)$.

Step 3: two variables. Let $s : R(a, a')$. We need $k(a) = k(a')$ in $\mathrm{Rel}$. By function extensionality it is enough to give $k(a)(y) = k(a')(y)$ for each $y$. This is a family of propositions, since $\mathrm{hProp}$ is a set, so part 1 of @prop:trnc-quotient-induction reduces it to $y \equiv [b]$. There we use the paths of step 2 and a path $h_a(b) = h_{a'}(b)$. The latter comes from part 3 of @prop:ntyp-prop-extensionality, with $r \mapsto \theta(\sigma(s), r)$ from $R(a, b)$ to $R(a', b)$ and $r' \mapsto \theta(s, r')$ back. So $k$ respects $R$. Part 2 of @prop:trnc-quotient-induction, now with the set $\mathrm{Rel}$, gives $\bar k : A / R \to \mathrm{Rel}$ with paths $\bar k([a]) = k(a)$.

Put $D(x, y) := \mathrm{pr}_1(\bar k(x)(y))$, a proposition of $\mathcal{U}_i$. For $a, b : A$ the paths of steps 2 and 3 give a path $\bar k([a])([b]) = h_a(b)$ in $\mathrm{hProp}$. Its image under $\mathrm{ap}_{\mathrm{pr}_1}$ is a path $D([a], [b]) = R(a, b)$, and transport along it is an equivalence $c_{a, b} : D([a], [b]) \simeq R(a, b)$.

Step 4: encode. The family $x \mapsto D(x, x)$ is a family of propositions. Part 1 of @prop:trnc-quotient-induction gives $\delta : \prod_{x} D(x, x)$ with $\delta([a]) \equiv c_{a, a}^{-1}(\rho(a))$. For $x, y : A / R$ define
$$ \mathrm{encode}_{x, y}(p) := \mathrm{transport}^{D(x, -)}(p, \delta(x)) : D(x, y), \qquad p : x = y. $$

Step 5: the equivalence. The map $r \mapsto q(a, b, r)$ goes from $R(a, b)$ to $[a] = [b]$, and $p \mapsto c_{a, b}(\mathrm{encode}_{[a], [b]}(p))$ goes back. Both types are propositions: $[a] = [b]$ is a path type of the set $A / R$, and $R(a, b)$ is a proposition by hypothesis. @lem:ntyp-logical-equivalence turns the two maps into an equivalence. Its inverse is the map $r \mapsto q(a, b, r)$, since any two maps $R(a, b) \to ([a] = [b])$ are equal, by function extensionality.
:::

The relation enters in three places. Reflexivity gives $\delta$, the start of the encoding. Symmetry and transitivity make $h_a$ and $k$ respect $R$, so that $D$ exists at all. The proof needs no choice and no excluded middle. Without the data the conclusion can fail. Take $A := \mathbf{2}$ and $R(a, b) := \mathbf{0}$. Then $[0] = [0]$ has the element $\mathrm{refl}$, but $R(0, 0)$ is empty. @exr:trnc-generated-relation shows that $A / R$ depends only on the equivalence relation that $R$ generates.

## Six points mod 3

::: example ex:trnc-quotient-fin (Fin 6 modulo 3)
Let $m : \mathrm{Fin}(6) \to \mathrm{Fin}(3)$ send $k$ to the remainder of $k$ mod $3$, by a case split on the six elements. Put $R(a, b) := (m(a) = m(b))$. It is a path type of the set $\mathrm{Fin}(3)$, so a proposition. The data $\rho$, $\sigma$ and $\theta$ are $\mathrm{refl}$, inversion and concatenation. @fig:trnc-quotient shows the three classes $\{0, 3\}$, $\{1, 4\}$ and $\{2, 5\}$.

1. The quotient is $\mathrm{Fin}(3)$. The map $m$ respects $R$, by the identity of $R(a, b)$. Part 2 of @prop:trnc-quotient-induction gives $\bar m : \mathrm{Fin}(6) / R \to \mathrm{Fin}(3)$ with $\bar m([a]) = m(a)$. Let $s(j) := [j]$, with $j : \mathrm{Fin}(3)$ read as an element of $\mathrm{Fin}(6)$. Then $\bar m(s(j)) = m(j) = j$, by a case split on $j$. For $s(\bar m(x)) = x$ use part 1 of @prop:trnc-quotient-induction: at $x \equiv [a]$ we need $[m(a)] = [a]$, and $q$ gives it from $m(m(a)) = m(a)$, a case split on $a$.
2. The paths are the relation. @thm:trnc-quotient-effective gives $([a] = [b]) \simeq (m(a) = m(b))$. So $[0] = [3]$ has an element, and $[0] = [1]$ is empty.
:::

::: figure fig:trnc-quotient {fig=f11-trnc-quotient width=0.85}
The six points of $\mathrm{Fin}(6)$, with a line between $a$ and $b$ when $R(a, b)$ has an element and $a \ne b$. The three classes $\{0, 3\}$, $\{1, 4\}$ and $\{2, 5\}$ become the three points $[0]$, $[1]$, $[2]$ of $\mathrm{Fin}(6) / R \simeq \mathrm{Fin}(3)$.
:::

The Go function `Quotient` in `examples/F11/truncation` computes the classes of a relation on a finite set. For this relation it returns the three classes of the figure. Such a computation checks the partition of a finite set. It does not check the type theory: the universal property and the paths of $A / R$ come from the proofs above.

```go file=examples/F11/truncation/truncation.go region=quotient
// Quotient returns the classes of the equivalence relation that r generates
// on the points 0 to n-1. Each class is sorted, and the classes are sorted
// by their least element.
func Quotient(n int, r func(a, b int) bool) [][]int {
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    find := func(a int) int {
        for parent[a] != a {
            a = parent[a]
        }
        return a
    }
    for a := range n {
        for b := range n {
            if !r(a, b) {
                continue
            }
            pa, pb := find(a), find(b)
            if pa < pb {
                parent[pb] = pa
            } else if pb < pa {
                parent[pa] = pb
            }
        }
    }
    index := map[int]int{}
    var classes [][]int
    for a := range n {
        root := find(a)
        k, ok := index[root]
        if !ok {
            k = len(classes)
            index[root] = k
            classes = append(classes, nil)
        }
        classes[k] = append(classes[k], a)
    }
    return classes
}
```

The integers are a second example. They are the quotient of $\mathbb{N} \times \mathbb{N}$ by $R((a, b), (c, d)) := (a + d = c + b)$, and @exr:trnc-integers compares this quotient with the integers of @def:mltt-integers.

::: check chk:trnc-quotients

1. Let $A := \mathbf{2}$ and $R(a, b) := \mathbf{1}$ for all $a$ and $b$. What is $A / R$, up to equivalence?
2. Where does the proof of @thm:trnc-quotient-effective use transitivity?
3. Why is the type $[a] = [b]$ a proposition for every $R$?
:::
