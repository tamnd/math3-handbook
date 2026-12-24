---
title: Summary
---

- For a subgroup $H$ of $G$, the restriction of $G$-sets to $H$-sets has the left adjoint $X \mapsto G \times_H X$ and the right adjoint $X \mapsto \operatorname{Hom}_H(G, X)$ (@thm:kan-induced). They have $[G : H] \, |X|$ and $|X|^{[G : H]}$ elements (@prop:kan-counts).
- A left Kan extension of $F$ along $K$ is a functor $\operatorname{Lan}_K F$ with a universal transformation $\eta \colon F \Rightarrow (\operatorname{Lan}_K F) K$ (@def:kan-left), and a right Kan extension is dual (@def:kan-right). When they exist for all $F$, they are the left and the right adjoint of the restriction $K^\ast$ (@thm:kan-adjoint).
- Colimits and limits are the Kan extensions along the functor to $\mathsf{1}$ (@prop:kan-limits), and induced $G$-sets are the Kan extensions along $\mathsf{B}H \to \mathsf{B}G$.
- The pointwise formula computes $(\operatorname{Lan}_K F)(d)$ as a colimit over the comma category $(K \downarrow d)$, and $(\operatorname{Ran}_K F)(d)$ as a limit over $(d \downarrow K)$ (@thm:kan-pointwise). So Kan extensions into a cocomplete category exist along functors from a small category to a locally small one, and $\eta$ is an isomorphism along a fully faithful $K$.
- If $F \dashv G$, then $G \cong \operatorname{Lan}_F 1$ and $F \cong \operatorname{Ran}_G 1$ (@thm:kan-adjoints), and left adjoints preserve left Kan extensions (@prop:kan-preserve).
- Each presheaf is the colimit of the representables $\mathsf{y}(c)$ over its category of elements (@thm:kan-density). A functor $F$ from a small category to a cocomplete category extends along $\mathsf{y}$ to a left adjoint, the only extension that preserves colimits (@thm:kan-yoneda-extension).
- A coend $\int^{c} H(c, c)$ is a universal cowedge (@def:kan-coend). The conjugacy classes of a group and the balanced products $A \times_H X$ are coends, $\operatorname{Nat}(F, G)$ is an end (@prop:kan-end-nat), and the pointwise formula is a coend (@prop:kan-coend-formula).
- The package `kan` computes Lan, Ran and induced $G$-sets for finite categories and groups (@alg:kan-lan, @alg:kan-ran).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G \times_H X$ | the induced $G$-set of an $H$-set $X$, the pairs $(g, x)$ up to $(g h, x) \sim (g, h x)$ | @sec:kan-induced |
| $\operatorname{Hom}_H(G, X)$ | the coinduced $G$-set of an $H$-set $X$, the maps $\varphi$ from $G$ to $X$ with $\varphi(h g) = h \varphi(g)$ | @sec:kan-induced |
| $\operatorname{Lan}_{K} F$ | the left Kan extension of a functor $F$ along a functor $K$ | @sec:kan-definition |
| $\operatorname{Ran}_{K} F$ | the right Kan extension of a functor $F$ along a functor $K$ | @sec:kan-definition |
| $K^\ast$ | the restriction along a functor $K$, the functor $S \mapsto S K$ between functor categories | @sec:kan-definition |
| $(K \downarrow d)$ | the comma category of the pairs $(c, a)$ with $a$ a morphism from $K(c)$ to $d$ | @sec:kan-pointwise |
| $(d \downarrow K)$ | the comma category of the pairs $(c, a)$ with $a$ a morphism from $d$ to $K(c)$ | @sec:kan-pointwise |
| $\int^{c} H(c, c)$ | the coend of a functor $H$ on the product of the opposite of $\mathcal{C}$ and $\mathcal{C}$ | @sec:kan-coends |
| $\int_{c} H(c, c)$ | the end of a functor $H$ on the product of the opposite of $\mathcal{C}$ and $\mathcal{C}$ | @sec:kan-coends |
