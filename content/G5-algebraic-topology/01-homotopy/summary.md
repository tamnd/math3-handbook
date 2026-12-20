---
title: Summary
---

- Homotopies of maps out of a quotient come from homotopies upstairs that respect the gluing (@lem:htpy-quotient-product, @cor:htpy-quotient-homotopy).
- Homotopy is an equivalence relation (@thm:htpy-equivalence-relation) that respects composition (@prop:htpy-composition), also relative to a subspace (@def:htpy-rel). Any two maps into a convex set are homotopic (@prop:htpy-convex). A map from $S^n$ is nullhomotopic (@def:htpy-nullhomotopic) exactly when it extends to $D^{n+1}$ (@prop:htpy-nullhomotopic-extends).
- A homotopy equivalence (@def:htpy-equivalence) has an inverse up to homotopy; a contractible space (@def:htpy-contractible) has the homotopy type of a point. $\mathbb{R}^n \setminus \{ 0 \} \simeq S^{n-1}$ (@prop:htpy-punctured-space), the Möbius band is $\simeq S^1$ (@ex:htpy-mobius), and the capital letters fall into three classes (@ex:htpy-letters).
- A retract of a Hausdorff space is closed (@def:htpy-retraction, @prop:htpy-retract-closed). A deformation retraction (@def:htpy-deformation-retraction) gives a homotopy equivalence (@lem:htpy-deformation-equivalence). The torus and the Klein bottle minus a point are $\simeq S^1 \vee S^1$ (@ex:htpy-punctured-torus); the comb space does not deformation retract onto $(0, 1)$ (@prop:htpy-comb-no-retraction); the theta graph is $\simeq S^1 \vee S^1$ (@prop:htpy-theta).
- The mapping cylinder (@def:htpy-mapping-cylinder) deformation retracts onto the target (@thm:htpy-mapping-cylinder). Cones are contractible (@prop:htpy-cone-contractible), and $S(S^n) \cong S^{n+1}$ (@prop:htpy-suspension-sphere). Two deformation retracts of one space have the same homotopy type (@prop:htpy-common-retract), and conversely (@prop:htpy-retract-converse).
- The homotopy extension property (@def:htpy-hep) is a retraction of $X \times I$ (@lem:htpy-hep-retraction); $(D^n, S^{n-1})$ has it (@thm:htpy-disc-hep). Collapsing a contractible subspace with the property is a homotopy equivalence (@thm:htpy-collapse). Trees are contractible (@lem:htpy-tree), and a connected graph is a wedge of $E - V + 1$ circles up to homotopy (@lem:htpy-graph-hep, @prop:htpy-graph-wedge). With the property, an inclusion that is a homotopy equivalence is a deformation retraction (@prop:htpy-hep-retract).
- A finite space is a preorder whose open sets are the down sets (@def:htpy-finite-space), and continuous maps keep the order (@prop:htpy-finite-continuous). Comparable maps are homotopic (@lem:htpy-finite-order-homotopy), and homotopies are fences (@lem:htpy-finite-fence).
- Removing a beat point (@def:htpy-beat-point) is a deformation retraction (@prop:htpy-beat-point-removal). Minimal finite spaces (@def:htpy-minimal-space) of the same homotopy type are homeomorphic (@lem:htpy-minimal-identity, @thm:htpy-stong), so the core is unique (@cor:htpy-core-unique). The four point circle is not contractible. @alg:htpy-core and @alg:htpy-face-poset compute cores of face spaces (@ex:htpy-triangle-core).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I$ | the unit interval $[0, 1]$ | @sec:htpy-examples |
| $H_t$ | the map $x \mapsto H(x, t)$ of a homotopy $H$ | @sec:htpy-examples |
| $f \simeq g$ | the maps f and g are homotopic | @sec:htpy-classes |
| $[X, Y]$ | the set of homotopy classes of maps from X to Y | @sec:htpy-classes |
| $X \simeq Y$ | the spaces X and Y have the same homotopy type | @sec:htpy-equivalence |
| $\Theta$ | the theta graph | @sec:htpy-retraction |
| $M_f$ | the mapping cylinder of a map f | @sec:htpy-cylinder |
| $[x, s]$ | the point of $M_f$ that comes from $(x, s)$ | @sec:htpy-cylinder |
| $C X$ | the cone on X | @sec:htpy-cylinder |
| $S X$ | the suspension of X | @sec:htpy-cylinder |
| $U_x$ | the smallest open set that contains a point x of a finite space | @sec:htpy-finite |
| $x \le y$ | the order of a finite space: $x \in U_y$ | @sec:htpy-finite |
| $\hat{U}_x$ | the points below x in a finite space | @sec:htpy-finite |
| $\hat{F}_x$ | the points above x in a finite space | @sec:htpy-finite |
| $\mathcal{X}(K)$ | the face space of a simplicial complex K | @sec:htpy-finite |
