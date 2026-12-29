---
title: Summary
---

- A higher inductive type has point constructors and path constructors. Its induction rule computes on points by a judgement and on paths only by a named path (@def:hits-circle, @pit:hits-loop-rule).
- A map out of the circle is a point with a loop, and a section is a point with a loop over $\mathrm{loop}$ (@thm:hits-circle-universal). The loop is not $\mathrm{refl}$, since the circle acts on $\mathbf{2}$ by the swap (@prop:hits-loop-nontrivial, @ex:hits-circle-swap).
- The homotopy pushout of a span glues two types along a third (@def:hits-pushout). A map out of it is a cocone (@thm:hits-pushout-universal), and paths between cocones are squares (@prop:hits-cocone-paths). Equivalent spans have equivalent pushouts, by univalence (@prop:hits-pushout-equivalence).
- The coequalizer of two maps is a pushout, and a map out of it is a map with a path between the two composites (@def:hits-coequalizer, @prop:hits-coequalizer-universal). A section over $A$ with paths over $\kappa$ gives a section over it (@cor:hits-coequalizer-induction).
- The suspension, the join, the wedge and the cofiber are pushouts (@def:hits-suspension, @def:hits-join-wedge-cofiber). The circle is the suspension of $\mathbf{2}$, and the join with $\mathbf{2}$ is the suspension (@thm:hits-circle-suspension, @prop:hits-join-two).
- The spheres are $S^0 := \mathbf{2}$, the circle $S^1$, and $S^{n+1} := \Sigma S^n$ for $n \ge 1$ (@def:hits-spheres). Pointed maps out of $\Sigma A$ are pointed maps into a loop space, and pointed maps out of $S^n$ are the elements of $\Omega^n$ (@thm:hits-suspension-loops).
- Two types with naturally equivalent maps out are equivalent (@lem:hits-yoneda). A type of data with a function $D(h)$ is enough for the comparison (@cor:hits-yoneda-data).
- The total space of a family over a pushout is the pushout of the total span (@thm:hits-flattening). Over a coequalizer it is again a coequalizer, and over the circle it is a coequalizer (@cor:hits-flattening-coequalizer, @cor:hits-flattening-circle).
- A suspension moves out of a join, and the join of two circles is $S^3$ (@prop:hits-join-suspension, @cor:hits-join-circles). By induction, $S^n * S^m \simeq S^{n+m+1}$ for all $n, m \ge 0$ (@cor:hits-join-of-spheres). The proof compares maps out and leaves the paths between paths to path induction (@lem:hits-glue-square).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S^1$, $\mathrm{base}$, $\mathrm{loop}$ | the circle type, with the point constructor $\mathrm{base}$ and the path constructor $\mathrm{loop}$ | @sec:hits-circle |
| $\mathrm{ind}_{S^1}(b, \ell)$ | the section of a family over the circle with the value $b$ at $\mathrm{base}$ and the path $\ell$ over $\mathrm{loop}$ | @sec:hits-circle |
| $\beta_{S^1}(b, \ell)$ | the path that computes the induction of the circle on $\mathrm{loop}$ | @sec:hits-circle |
| $\mathrm{rec}_{S^1}(a, p)$ | the map out of the circle that sends $\mathrm{base}$ to $a$ and $\mathrm{loop}$ to $p$ | @sec:hits-circle |
| $B \sqcup^A C$ | the homotopy pushout of a span $B \leftarrow A \rightarrow C$ of types | @sec:hits-pushouts |
| $\mathrm{glue}(a)$ | the path constructor of a pushout, from $\mathrm{inl}(f(a))$ to $\mathrm{inr}(g(a))$ | @sec:hits-pushouts |
| $\mathrm{cocone}(Y)$ | the type of cocones under a span with the vertex $Y$ | @sec:hits-pushouts |
| $\mathrm{rec}_{\sqcup}(h, k, G)$ | the map out of a pushout given by the cocone $(h, k, G)$ | @sec:hits-pushouts |
| $\mathrm{coeq}(f, g)$ | the coequalizer of two maps $f, g : E \to A$ | @sec:hits-pushouts |
| $\Sigma A$ | the suspension of the type $A$ | @sec:hits-suspensions |
| $\mathrm{N}$, $\mathrm{S}$ | the north pole and the south pole of a suspension | @sec:hits-suspensions |
| $\mathrm{merid}(a)$ | the meridian of a suspension through $a$, a path from $\mathrm{N}$ to $\mathrm{S}$ | @sec:hits-suspensions |
| $S^n$ | the sphere type of dimension $n$ | @sec:hits-suspensions |
| $\sigma(a)$ | the loop $\mathrm{merid}(a) \bullet \mathrm{merid}(a_0)^{-1}$ at the north pole | @sec:hits-suspensions |
| $X \to_\bullet Y$ | the type of pointed maps from $X$ to $Y$ | @sec:hits-suspensions |
| $A * B$ | the join of the types $A$ and $B$ | @sec:hits-joins |
| $A \vee B$ | the wedge of two pointed types | @sec:hits-joins |
| $C_f$ | the cofiber of the map $f$ between types | @sec:hits-joins |
| $\tau_a(u)$ | the path from the transport of $u$ along $\mathrm{glue}(a)$ to $e_a(u)$ | @sec:hits-flattening |
| $P_{(X, e)}$ | the family over the circle with the fiber $X$ and the transport $e$ along $\mathrm{loop}$ | @sec:hits-flattening |
| $\mathrm{conv}_p$ | the equivalence from paths over $p$ in a family of paths to a path in the base | @sec:hits-join-spheres |
| $\omega(\gamma, p)$ | the path from $\mathrm{ap}_j(p)$ to $\gamma(x) \bullet \gamma(x')^{-1}$ for a family of paths $\gamma$ | @sec:hits-join-spheres |
