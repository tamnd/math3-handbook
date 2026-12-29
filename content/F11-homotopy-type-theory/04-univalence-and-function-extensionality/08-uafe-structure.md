---
title: Structures move along equivalences
---

A structure on types is a family $S : \mathcal{U}_i \to \mathcal{U}_j$. For example, $S(X) := X \to X \to X$ gives the binary operations on $X$, and $S(X) := (X \to X \to X) \times X$ gives an operation with a chosen element. Transport along $\mathrm{ua}(e)$ moves a structure on $A$ to a structure on $B$. This section shows how to compute the result, and it carries "and" to "or" as @sec:uafe-opening promised.

## Transport of structure

For a variable family $S$ there is no formula for $\mathrm{transport}^S(\mathrm{ua}(e), s)$: transport along $\mathrm{ua}(e)$ does not compute, and $S$ may be any family. The next result replaces a formula by a test. We guess a map $T_e : S(A) \to S(B)$ for each equivalence $e$, and we check it only at the identity.

::: proposition prop:uafe-transport-structure (Transport of structure) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Let $S : \mathcal{U}_i \to \mathcal{U}_j$, $A, B : \mathcal{U}_i$ and $e : A \simeq B$.

1. The map $\mathrm{transport}^S(\mathrm{ua}(e), -) : S(A) \to S(B)$ is an equivalence, with the inverse $\mathrm{transport}^S(\mathrm{ua}(e)^{-1}, -)$.
2. Let $T_{B, e} : S(A) \to S(B)$ be given for all $B : \mathcal{U}_i$ and $e : A \simeq B$, with a path $t(s) : T_{A, \mathrm{id}_A}(s) = s$ for each $s : S(A)$. Then for each $s : S(A)$ there is a path $\mathrm{transport}^S(\mathrm{ua}(e), s) = T_{B, e}(s)$.
:::

::: proof
Part 1. Part 2 of @prop:pths-transport-laws gives the two homotopies, and part 2 of @lem:eqvt-biinv-inverse gives an element of $\mathrm{biinv}$.

Part 2. We use @thm:uafe-equivalence-induction on $(B, e)$ with the family
$$ P(B, e) := \prod_{s : S(A)} \bigl(\mathrm{transport}^S(\mathrm{ua}(e), s) = T_{B, e}(s)\bigr), $$
which lies in $\mathcal{U}_j$. At $(A, \mathrm{id}_A)$, take $s : S(A)$. Part 1 of @prop:uafe-ua-laws gives $\theta_{\mathrm{refl}_A} : \mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$. Apply the function $q \mapsto \mathrm{transport}^S(q, s)$ to it. This gives a path from $\mathrm{transport}^S(\mathrm{ua}(\mathrm{id}_A), s)$ to $\mathrm{transport}^S(\mathrm{refl}_A, s) \equiv s$. Then $t(s)^{-1}$ goes on to $T_{A, \mathrm{id}_A}(s)$. This defines an element of $P(A, \mathrm{id}_A)$, and the theorem gives $P(B, e)$ for all $B$ and $e$.
:::

We call this **transport of structure**. Part 1 says that a structure moves along each equivalence, in both directions. Part 2 says how to compute the result: find a map that is right for the identity, and it is right for all equivalences. The family $T$ must be defined for all pairs $(B, e)$, as in @pit:uafe-free-end. A map that works for one equivalence only is not enough.

## Binary operations

For $e = (f, ((g, \eta), (h, \varepsilon))) : A \simeq B$ write $e^{-1}(b) := g(b)$ for the left inverse map. Let $S(X) := X \to X \to X$, and write $m(x, x')$ for $m(x)(x')$. Put

$$ T_{B, e}(m) := \lambda b.\, \lambda b'.\, e\bigl(m(e^{-1}(b), e^{-1}(b'))\bigr). $$

For $e \equiv \mathrm{id}_A$ both $e$ and $e^{-1}$ are $\lambda x.\, x$. So $T_{A, \mathrm{id}_A}(m) \equiv \lambda b.\, \lambda b'.\, m(b, b') \equiv m$ by β and η, and $t(m) := \mathrm{refl}_m$. Part 2 of @prop:uafe-transport-structure gives

$$ \mathrm{transport}^{X \mapsto (X \to X \to X)}(\mathrm{ua}(e), m) = \lambda b.\, \lambda b'.\, e\bigl(m(e^{-1}(b), e^{-1}(b'))\bigr). $$

This agrees with @prop:pths-transport-functions, used twice. That formula moves $b$ and $b'$ back along $\mathrm{ua}(e)$, applies $m$, and moves the result forward. By @lem:uafe-transport-ua, moving forward along $\mathrm{ua}(e)$ is $e$ up to a path. Moving back is then $e^{-1}$ up to a path, by part 2 of @prop:pths-transport-laws and the homotopy $\eta$.

For an operation with a chosen element, $S(X) := (X \to X \to X) \times X$, put $T_{B, e}(m, u) := (T_{B, e}(m), e(u))$, defined by Σ-induction. At the identity, $T_{A, \mathrm{id}_A}(m, u) \equiv (m, u)$, so for a general element $w$ the path $t(w)$ comes from @prop:mltt-sigma-eta.

::: example ex:uafe-and-or (From "and" to "or")
On $\mathbf{2}$ define $\mathrm{and}$ and $\mathrm{or}$ by cases on the first argument:
$$ \begin{aligned} \mathrm{and}(0_{\mathbf{2}}, y) &:= 0_{\mathbf{2}}, & \mathrm{and}(1_{\mathbf{2}}, y) &:= y, \\ \mathrm{or}(0_{\mathbf{2}}, y) &:= y, & \mathrm{or}(1_{\mathbf{2}}, y) &:= 1_{\mathbf{2}}. \end{aligned} $$
Take $e := \mathrm{exch}$ of @ex:uafe-exchange. Its left inverse map is $\mathrm{exch}$. We compare $T(\mathrm{and})(b, b') \equiv \mathrm{exch}(\mathrm{and}(\mathrm{exch}(b), \mathrm{exch}(b')))$ with $\mathrm{or}(b, b')$.

- At $b \equiv 1_{\mathbf{2}}$: $\mathrm{exch}(\mathrm{and}(0_{\mathbf{2}}, \mathrm{exch}(b'))) \equiv \mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}} \equiv \mathrm{or}(1_{\mathbf{2}}, b')$ for each $b'$.
- At $b \equiv 0_{\mathbf{2}}$: the left side is $\mathrm{exch}(\mathrm{exch}(b'))$ and the right side is $b'$. Both compute to $0_{\mathbf{2}}$ at $b' \equiv 0_{\mathbf{2}}$, and to $1_{\mathbf{2}}$ at $b' \equiv 1_{\mathbf{2}}$.

So $\mathbf{2}$-induction, twice, gives paths $T(\mathrm{and})(b, b') = \mathrm{or}(b, b')$, and @thm:uafe-funext, twice, gives a path $T(\mathrm{and}) = \mathrm{or}$. Also $\mathrm{exch}(1_{\mathbf{2}}) \equiv 0_{\mathbf{2}}$. With the structure of an operation and a chosen element, transport along $\mathrm{ua}(\mathrm{exch})$ gives
$$ \mathrm{transport}^{S}(\mathrm{ua}(\mathrm{exch}), (\mathrm{and}, 1_{\mathbf{2}})) = (\mathrm{or}, 0_{\mathbf{2}}). $$
@thm:pths-sigma-paths then gives a path $(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}}) = (\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}})$ in $\sum_{X : \mathcal{U}_0} S(X)$. The program of `examples/F11/univalence` carries the table of $\mathrm{and}$ along the exchange and gets the table of $\mathrm{or}$. A finite model shows this example. It proves no theorem of type theory.
:::

Now let $Q$ be any property of operations with a chosen element, a family over $\sum_{X : \mathcal{U}_0} S(X)$. Transport along the path of @ex:uafe-and-or turns each element of $Q(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}})$ into an element of $Q(\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}})$. In set theory one checks for each property separately that an isomorphism preserves it. Here one path does it for all properties at once. @exr:uafe-monoids adds the monoid laws to the structure.

::: check chk:uafe-structure

1. Why can we not compute $\mathrm{transport}^S(\mathrm{ua}(e), s)$ by path induction on $\mathrm{ua}(e)$?
2. For $S(X) := X \to X$, give $T_{B, e}$ and check it at the identity.
3. Carry the constant operation $m(b, b') := 0_{\mathbf{2}}$ along $\mathrm{ua}(\mathrm{exch})$. Which operation do you get?
:::
