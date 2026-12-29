---
title: The construction of Hopf
---

A family over a suspension $\Sigma A$ is a type over each pole and an equivalence along each meridian. If $A$ is an H-space, we can take $A$ itself over both poles and the left translation by $a$ along $\mathrm{merid}(a)$. The flattening lemma then computes the total space. This section carries out that plan.

::: theorem thm:hfib-hopf-construction (The Hopf construction) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so families over a suspension have no such description there"}
Let $(A, e, \mu, l, r)$ be an H-space with $A : \mathcal{U}_i$, and suppose that each left translation and each right translation is an equivalence. For example, $A$ can be $0$-connected (@prop:hfib-translations).

1. There is a family $H : \Sigma A \to \mathcal{U}_i$ with $H(\mathrm{N}) \equiv A$, $H(\mathrm{S}) \equiv A$ and, for each $a, u : A$, a path
$$ \mathrm{transport}^H(\mathrm{merid}(a), u) = \mu(a, u) . $$
2. There is an equivalence $\sum_{x : \Sigma A} H(x) \simeq A * A$.

The proof uses the univalence axiom for $\mathcal{U}_i$, and function extensionality.
:::

The family $H$ is the **Hopf construction** on $A$. The total space $\sum_x H(x)$ comes with the projection $\mathrm{pr}_1$ to $\Sigma A$, and its fiber over each pole is $A$ by @prop:eqvt-fibre-projection. @fig:hfib-construction shows the family and its total space.

::: proof
The plan has two steps. The data for the flattening lemma give $H$ and part 1. Then an equivalence of spans, with a shear map in the middle, turns the pushout of the flattening lemma into the join.

Step 1 (the data for flattening). The suspension is the pushout of $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$ (@def:hits-suspension). Put $P_B(\star) := A$ and $P_C(\star) := A$. For $a : A$ let $e_a : A \simeq A$ be the left translation $\mu(a, -)$ with its proof of equivalence. As in @thm:hits-flattening, put
$$ H := \mathrm{rec}(P_B, P_C, \lambda a.\, \mathrm{ua}(e_a)) : \Sigma A \to \mathcal{U}_i . $$
Recursion out of a pushout gives $H(\mathrm{N}) \equiv P_B(\star) \equiv A$ and $H(\mathrm{S}) \equiv A$. Transport along $\mathrm{glue}(a) \equiv \mathrm{merid}(a)$ is $e_a$ up to the path $\tau_a$ of @sec:hits-flattening. This is part 1.

Step 2 (the shear map). The flattening lemma gives an equivalence from $\sum_x H(x)$ to the pushout of the total span
$$ \textstyle \sum_{t : \mathbf{1}} A \xleftarrow{\ \tilde f\ } \sum_{a : A} A \xrightarrow{\ \tilde g\ } \sum_{t : \mathbf{1}} A, \qquad \tilde f(a, u) := (\star, u), \quad \tilde g(a, u) := (\star, \mu(a, u)) . $$
The join $A * A$ is the pushout of $A \xleftarrow{\mathrm{pr}_1} A \times A \xrightarrow{\mathrm{pr}_2} A$ (@def:hits-join-wedge-cofiber). We give an equivalence of spans for @prop:hits-pushout-equivalence. Let $\beta$ and $\gamma$ both be the projection $(\star, u) \mapsto u$. It is an equivalence, with the inverse $u \mapsto (\star, u)$ and two homotopies that are $\mathrm{refl}$ after induction on $\mathbf{1}$. In the middle put
$$ \alpha(a, u) := (u, \mu(a, u)) . $$
This $\alpha$ is the composite of the exchange $(a, u) \mapsto (u, a)$ and the map $(u, a) \mapsto (u, \mu(a, u))$. The second map is $\mathrm{tot}(\rho)$ with $\rho_u := \mu(-, u)$, the right translation by $u$. Each $\rho_u$ is an equivalence by the hypothesis, so $\mathrm{tot}(\rho)$ is an equivalence by @thm:eqvt-total. So $\alpha$ is an equivalence. Both squares commute by $\mathrm{refl}$:
$$ \beta(\tilde f(a, u)) \equiv u \equiv \mathrm{pr}_1(\alpha(a, u)), \qquad \gamma(\tilde g(a, u)) \equiv \mu(a, u) \equiv \mathrm{pr}_2(\alpha(a, u)) . $$
@prop:hits-pushout-equivalence gives an equivalence of the two pushouts. Its composite with the equivalence of the flattening lemma is part 2.
:::

::: figure fig:hfib-construction {fig=f11-hfib-construction width=0.9}
The Hopf construction. On the left, the suspension $\Sigma A$ with the fiber $A$ over each pole and the meridian $\mathrm{merid}(a)$, along which the fiber moves by $\mu(a, -)$. On the right, the total space as the join $A * A$: the point $(\mathrm{N}, u)$ goes to $\mathrm{inl}(u)$, the point $(\mathrm{S}, v)$ goes to $\mathrm{inr}(v)$, and the segment over $\mathrm{merid}(a)$ that starts at $u$ becomes $\mathrm{glue}(u, \mu(a, u))$.
:::

In the proof the left translations make $H$ a family, and the right translations make the shear $\alpha$ an equivalence. A product with only left translations that are equivalences still gives the family $H$, but the proof says nothing about its total space.

::: example ex:hfib-xor (The construction on two points)
Take the H-space $(\mathbf{2}, \text{xor}, 0_{\mathbf{2}})$ of @sec:hfib-h-spaces. Its translations are equivalences, so @thm:hfib-hopf-construction gives a family $H$ over $\Sigma \mathbf{2}$ with fiber $\mathbf{2}$ over both poles. Transport along $\mathrm{merid}(0_{\mathbf{2}})$ is the identity, and transport along $\mathrm{merid}(1_{\mathbf{2}})$ is the exchange. The total space is $\mathbf{2} * \mathbf{2}$, with four points $\mathrm{inl}(u)$, $\mathrm{inr}(v)$ and four paths $\mathrm{glue}(u, v)$. These paths form one cycle
$$ \mathrm{inl}(0) \to \mathrm{inr}(0) \leftarrow \mathrm{inl}(1) \to \mathrm{inr}(1) \leftarrow \mathrm{inl}(0) . $$
Over $\mathrm{merid}(a)$ lie the paths $\mathrm{glue}(u, \mathrm{xor}(a, u))$, two for each $a$. So the projection winds the cycle of four paths twice around the cycle $\Sigma \mathbf{2}$ of two paths. The program below builds this graph, and the test checks that it is one cycle through all four points and that two edges lie over each meridian. Like each finite model in this chapter, it shows an example and proves no theorem of type theory. @exr:hfib-xor-double identifies $H$ with the double cover of the circle.
:::

```go file=examples/F11/coverings/coverings.go region=xor
// XorJoin returns the join 2 * 2 with the map to the suspension of 2 from the Hopf construction of (2, xor, 0), as
// a graph. The vertices are inl(u) = u and inr(v) = 2 + v, and the edge glue(a, u) joins inl(u) to inr(xor(a, u)),
// after the shear (a, u) -> (u, xor(a, u)). The suspension has the vertices N = 0 and S = 1 and the edges merid(a).
// The map sends inl(u) to N, inr(v) to S, and the edge glue(a, u) to merid(a).
func XorJoin() (edges [][2]int, overEdge []int) {
    for a := range 2 {
        for u := range 2 {
            edges = append(edges, [2]int{u, 2 + (a ^ u)})
            overEdge = append(overEdge, a)
        }
    }
    return edges, overEdge
}
```

::: check chk:hfib-hopf-construction

1. Which translations make $H$ a family, and which make $\alpha$ an equivalence?
2. In @ex:hfib-xor, which two paths of $\mathbf{2} * \mathbf{2}$ lie over $\mathrm{merid}(1_{\mathbf{2}})$?
3. Why do the two squares in Step 2 commute by $\mathrm{refl}$ and not only up to a path?
:::
