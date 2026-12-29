---
title: Summary
---

- A presheaf on a small category is a set that varies over stages. The element $x \cdot f$ is the restriction of an element $x$ to a later stage (@def:pshf-stages). Chains, graphs, and sets with the action of a monoid or a group are the running examples (@ex:pshf-running).
- Limits and colimits are computed at each stage (@ex:pshf-limits), and so are monos, epis and images (@prop:pshf-mono-epi). The subpresheaves of a presheaf form a complete lattice, and finite meets distribute over all joins (@prop:pshf-sub-lattice). An epimorphism of graphs can have no section (@ex:pshf-epi-graph).
- A sieve on $c$ is a set of arrows into $c$ that is closed under composition on the right (@def:pshf-sieve). The sieves form the presheaf $\Omega$, and $\chi_A(x)$ is the sieve of the arrows that bring $x$ into $A$. So $\Omega$ with $\top$ is a subobject classifier (@thm:pshf-classifier). The Yoneda lemma forces this choice (@prop:pshf-omega-forced).
- A stage of the chain $[n]$ has between $2$ and $n + 1$ truth values, and a group has $2$. For graphs $\Omega$ has two vertices and five edges (@ex:pshf-omega-graph).
- The exponential $Q^P$ has at $c$ the maps $\mathsf{y}(c) \times P \to Q$, so an element at a stage is a function with its future (@ex:pshf-exp-graph). The power object $PX = \Omega^X$ classifies the relations into $X$ (@prop:pshf-power).
- The subpresheaves of each presheaf form a Heyting algebra (@def:pshf-heyting-algebra, @prop:pshf-complete-heyting). An element is in $A \Rightarrow B$ when each of its restrictions that is in $A$ is in $B$ (@prop:pshf-implication). All these algebras are Boolean exactly when the stages form a groupoid (@thm:pshf-boolean).
- The presheaves over $P$ are the presheaves on the category of elements of $P$ (@thm:pshf-slice).
- A functor $f$ between small categories gives three adjoint functors $f_! \dashv f^* \dashv f_*$ (@thm:pshf-change-of-base). For the functor to the category $1$ they are the components, the constant presheaves and the global elements, $\pi_0 \dashv \Delta \dashv \Gamma$ (@prop:pshf-global).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{PSh}(\mathcal{C})$ | the category of the presheaves of sets on a small category $\mathcal{C}$ | @sec:pshf-varying-sets |
| $x \cdot f$ | the restriction of an element $x$ of a presheaf along an arrow $f$ | @sec:pshf-varying-sets |
| $[n]$ | the chain $0 < 1 < \dots < n - 1$ as a category, with one arrow from $d$ to $c$ when $d \le c$ | @sec:pshf-varying-sets |
| $\mathbb{G}$ | the category with the objects $V$ and $E$ and two arrows from $V$ to $E$, whose presheaves are the directed graphs | @sec:pshf-varying-sets |
| $f^*$ | the pullback along $f$: of a sieve along an arrow, as $f^* S$, or of a presheaf along a functor, as $f^* P$ | @sec:pshf-sieves |
| $\Omega$ | the object of truth values; for presheaves, the presheaf of sieves | @sec:pshf-sieves |
| $\top$ | the truth value true, the map from $1$ to $\Omega$ that gives the largest sieve at each stage | @sec:pshf-sieves |
| $\chi_A$ | the map to $\Omega$ that classifies a subobject $A$ | @sec:pshf-sieves |
| $PX$ | the power object $\Omega^X$ of a presheaf $X$ | @sec:pshf-exponentials |
| $A \Rightarrow B$ | the Heyting implication of two elements of a Heyting algebra | @sec:pshf-heyting |
| $\neg A$ | the negation $A \Rightarrow 0$ in a Heyting algebra | @sec:pshf-heyting |
| $f_!$ | the left adjoint of $f^*$ for a functor $f$ between small categories | @sec:pshf-change-of-base |
| $f_*$ | the right adjoint of $f^*$ for a functor $f$ between small categories | @sec:pshf-change-of-base |
| $\Delta$ | the functor that sends a set to the constant presheaf | @sec:pshf-change-of-base |
| $\Gamma$ | the functor that sends a presheaf to the set of its global elements | @sec:pshf-change-of-base |
| $\pi_0(P)$ | the set of the connected components of a presheaf $P$ | @sec:pshf-change-of-base |
