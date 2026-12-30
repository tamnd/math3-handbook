---
title: Families are maps
---

A family $P : A \to \mathcal{U}$ gives a map into $A$: the projection from its total space. A map $f : X \to A$ gives a family over $A$: its fibers. Chapter 3 proved half of the round trip with no axiom. The fibers of the projection are the types $P(a)$, and the total space of the fibers of $f$ is $X$, up to equivalence (@prop:eqvt-fibre-projection, @prop:eqvt-total-fibres). With univalence these equivalences become paths, and the two constructions become inverse to each other.

## Fibers and total spaces

Fix $A : \mathcal{U}_i$. The two types of this section are

$$ A \to \mathcal{U}_i \qquad \text{and} \qquad \sum_{X : \mathcal{U}_i} (X \to A). $$

Both lie in $\mathcal{U}_{i+1}$, one universe higher than $A$, since $\mathcal{U}_i : \mathcal{U}_{i+1}$. The fibers $\mathrm{fib}_f(a)$ and the total spaces $\sum_{a : A} P(a)$ stay in $\mathcal{U}_i$. Define

$$ \chi(X, f) := \lambda a.\, \mathrm{fib}_f(a), \qquad \psi(P) := \Bigl(\sum_{a : A} P(a), \ \mathrm{pr}_1\Bigr). $$

::: theorem thm:uafe-families-maps (Families are maps) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
For $A : \mathcal{U}_i$ the maps $\chi$ and $\psi$ are inverse equivalences
$$ \Bigl(\sum_{X : \mathcal{U}_i} (X \to A)\Bigr) \simeq (A \to \mathcal{U}_i). $$
The proof uses the axiom for $\mathcal{U}_i$ and for $\mathcal{U}_{i+1}$.
:::

The plan has two parts, one for each composite. For $\chi \circ \psi$ we compare two families over $A$ pointwise, with univalence for each fiber and then extensionality for the families. For $\psi \circ \chi$ we compare two pairs $(Y, k)$ and $(X, f)$. A path between them is a path $Y = X$, here $\mathrm{ua}$ of an equivalence, with a path over it. The computation of transport along $\mathrm{ua}$ gives the second part.

::: proof
Part 1. Let $P : A \to \mathcal{U}_i$. Then $\chi(\psi(P)) \equiv \lambda a.\, \mathrm{fib}_{\mathrm{pr}_1}(a)$. @prop:eqvt-fibre-projection gives an equivalence $\mathrm{fib}_{\mathrm{pr}_1}(a) \simeq P(a)$ for each $a$. The axiom for $\mathcal{U}_i$ turns it into a path $\mathrm{fib}_{\mathrm{pr}_1}(a) = P(a)$ in $\mathcal{U}_i$. These paths form a homotopy between two functions $A \to \mathcal{U}_i$. The types $A$ and $\mathcal{U}_i$ lie in $\mathcal{U}_{i+1}$, so @thm:uafe-funext, with the axiom for $\mathcal{U}_{i+1}$, gives a path $\chi(\psi(P)) = P$.

Part 2. Let $f : X \to A$, and put $Y := \sum_{a : A} \mathrm{fib}_f(a)$. Then $\psi(\chi(X, f)) \equiv (Y, \mathrm{pr}_1)$. Let $e : Y \simeq X$ be the equivalence of @prop:eqvt-total-fibres, with $e((a, (x, q))) := x$, and put $p := \mathrm{ua}(e) : Y = X$. By @thm:pths-sigma-paths it is enough to give a path
$$ \mathrm{transport}^{Z \mapsto (Z \to A)}(p, \mathrm{pr}_1) = f. $$
We compute the left side at $v : X$ in four steps.

Step 1. Use @prop:pths-transport-functions, with the family $Z \mapsto Z$ in the domain and the constant family $A$ in the codomain. It gives a path from the left side to $\lambda v.\, \mathrm{transport}^{Z \mapsto A}(p, \mathrm{pr}_1(w_v))$, where $w_v := \mathrm{transport}^{Z \mapsto Z}(p^{-1}, v)$. Transport in a constant family does nothing up to a path (@exr:pths-transport-const), so at $v$ we reach $\mathrm{pr}_1(w_v)$.

Step 2. For each $w : Y$ there is a path $\mathrm{pr}_1(w) = f(e(w))$. By Σ-induction take $w \equiv (a, (x, q))$ with $q : f(x) = a$. Then $\mathrm{pr}_1(w) \equiv a$ and $f(e(w)) \equiv f(x)$, and $q^{-1}$ is the path.

Step 3. There is a path $e(w_v) = v$. By part 1 of @lem:uafe-transport-ua, $e(w_v)$ is equal to $\mathrm{transport}^{Z \mapsto Z}(p, w_v)$, and part 2 of @prop:pths-transport-laws gives a path from this to $v$.

Step 4. Steps 1 to 3 and $\mathrm{ap}_f$ of step 3 give a path from the left side at $v$ to $f(v)$, for each $v : X$. These are functions $X \to A$ between types of $\mathcal{U}_i$. @thm:uafe-funext, with the axiom for $\mathcal{U}_i$, gives the path of functions that we need.

So $\psi$ is an inverse of $\chi$ with two homotopies, and part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(\chi)$.
:::

@fig:uafe-families shows the two directions for a map between finite types.

::: figure fig:uafe-families {fig=f11-uafe-families width=0.85}
A map $f : \mathrm{Fin}(5) \to \mathrm{Fin}(3)$ on the left, and its family of fibers on the right. The fiber over $a$ is the column of the points $x$ with $f(x) = a$. Going back, the total space of the columns, with the projection to $\mathrm{Fin}(3)$, gives the map again, up to the equivalence of @prop:eqvt-total-fibres.
:::

::: example ex:uafe-family-fin (A family over Fin 3)
Let $f : \mathrm{Fin}(5) \to \mathrm{Fin}(3)$ have the values $0, 0, 1, 2, 2$ at $0, 1, 2, 3, 4$. The family $\chi(\mathrm{Fin}(5), f)$ has the fiber $\mathrm{fib}_f(0)$ with the two elements $(0, \mathrm{refl})$ and $(1, \mathrm{refl})$. The fiber $\mathrm{fib}_f(1)$ has the one element $(2, \mathrm{refl})$, and $\mathrm{fib}_f(2)$ has the two elements $(3, \mathrm{refl})$ and $(4, \mathrm{refl})$. Up to paths there are no other elements. By @thm:pths-coproduct, applied to $\mathrm{Fin}(3) = ((\mathbf{0} + \mathbf{1}) + \mathbf{1}) + \mathbf{1}$, each path type between two elements of $\mathrm{Fin}(3)$ is empty or contractible. The total space has $2 + 1 + 2 = 5$ elements, and $e$ of the proof sends them back to $0, \dots, 4$. The program of `examples/F11/univalence` computes the fiber sizes of all $3^5 = 243$ maps and checks that they always add up to $5$.
:::

## The universal family

The type $\mathcal{U}_\bullet := \sum_{X : \mathcal{U}_i} X$ of pointed types (@def:pths-pointed) has the projection $\mathrm{pr}_1 : \mathcal{U}_\bullet \to \mathcal{U}_i$. Its fiber over $X$ is $X$ itself, up to equivalence, by @prop:eqvt-fibre-projection for the family $X \mapsto X$. Apply @thm:uafe-families-maps one universe up, with $A := \mathcal{U}_i : \mathcal{U}_{i+1}$. Then $\mathrm{pr}_1$ corresponds to the family $X \mapsto X$ over $\mathcal{U}_i$.

::: remark rem:uafe-object-classifier (The classifier of families)
For each family $P : A \to \mathcal{U}$, the projection $\sum_{a : A} P(a) \to A$ is a pullback of $\mathrm{pr}_1 : \mathcal{U}_\bullet \to \mathcal{U}$ along $P$ in the sense of @def:eqvt-pullback [@hottbook2013, Section 4.8]. We state this and do not prove it. So each map into $A$ with fibers in $\mathcal{U}$ is a pullback of the one map $\mathrm{pr}_1$, along a map $A \to \mathcal{U}$. By @thm:uafe-families-maps this map is unique up to a path. The map $P : A \to \mathcal{U}$ is the **classifying map of a type family**. For a map $f$ into $A$ it is $a \mapsto \mathrm{fib}_f(a)$. F10 has the same picture for a topos: there the classifier of subobjects plays the role of $\mathcal{U}_\bullet \to \mathcal{U}$ for maps that are one to one.
:::

Families and maps are two views of one thing. Chapter 3 often went from one view to the other by hand, and from now on we may move between them freely.

::: check chk:uafe-families

1. Why does $A \to \mathcal{U}_i$ lie in $\mathcal{U}_{i+1}$ and not in $\mathcal{U}_i$?
2. In part 1 of the proof, where is the axiom for $\mathcal{U}_{i+1}$ used, and where the axiom for $\mathcal{U}_i$?
3. Give the family $\chi(\mathrm{Fin}(2), f)$ for the constant map $f : \mathrm{Fin}(2) \to \mathrm{Fin}(3)$ with value $1$. What are the sizes of its fibers?
:::
