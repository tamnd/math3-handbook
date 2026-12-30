---
title: The classical theorems
---

There is another way to homotopy theory in Lean, the way of the textbooks. A space is a set with a topology. A path is a continuous map from the interval $[0, 1]$, and it is a piece of data. A loop of the circle can be different from the constant loop there, since the two are different functions. The equality `Eq` of Lean only compares such functions, and no rule makes two paths equal.

This is called the analytic view. The view of this book is called synthetic. **Synthetic homotopy theory** is the study of paths, homotopy groups, fibrations and spheres in a type theory where types are the spaces. In it, identity types and higher inductive types are the basic notions. No topology and no real numbers occur in it. The two views prove similar theorems about different objects, so a proof in one is not a proof in the other.

## What Mathlib has

We looked at Mathlib at the commit `fc4f59e577fe` of 16 November 2026 [@mathlib2026], with Lean 4.36.0. Each name in the table was compiled there on 30 December 2026.

| Notion of this book | For topological spaces | Name in Mathlib |
| --- | --- | --- |
| loops up to homotopy | the fundamental group and groupoid | `FundamentalGroup`, `FundamentalGroupoid` |
| $\pi_1(S^1) \cong \mathbb{Z}$ | the winding number as an isomorphism | `AddCircle.windingNumberIso` |
| $\pi_n(X, x)$ | the homotopy groups | `HomotopyGroup.Pi` |
| Eckmann-Hilton | $\pi_n$ is commutative for $n \ge 2$ | `HomotopyGroup.commGroup` |
| coverings | covering maps, with lifts of paths | `IsCoveringMap`, `IsCoveringMap.liftPath` |
| action of $\pi_1$ on a fiber | the monodromy | `IsCoveringMap.monodromy` |
| H-spaces | H-spaces | `HSpace` |
| groupoids, nerves | the same, as sets | `CategoryTheory.nerve`, `SSet.KanComplex` |

A bijection between the group with $n = 1$ and the fundamental group is `HomotopyGroup.pi1EquivFundamentalGroup`. The file on H-spaces proves that topological groups and spaces of loops are H-spaces. Its list of open tasks has the theorem that $S^0$, $S^1$, $S^3$ and $S^7$ are the only spheres with this structure.

## What we did not find

We searched Mathlib at the same commit by names and by words, and we did not find these theorems:

- a homotopy group of a sphere of dimension at least 2;
- the long exact sequence of homotopy groups of a fibration;
- the Hopf fibration;
- the theorem of Freudenthal, and the theorem of Blakers and Massey;
- the theorem of Seifert and van Kampen for topological spaces;
- the classification of the coverings of a space;
- the statement of @thm:hlea-nerve-kan, that the nerve of a groupoid is a Kan complex.

A search can miss a theorem that has an unusual name, and Mathlib grows each day. So take this list as a picture of December 2026. It shows what the synthetic view buys. Chapters 8 to 10 prove $\pi_3(S^2) \cong \mathbb{Z}$ and $\pi_n(S^n) \cong \mathbb{Z}$ from the rules, with no point-set topology.

It also shows what the synthetic view does not give for free. Our theorems speak about types. To get a statement on Kan complexes, one interprets the proof in the simplicial model, which must also have the higher inductive types that the proof uses [@lumsdaineshulman2020]. To get a statement on the sphere in $\mathbb{R}^3$, one must then compare this sphere with the type $S^2$ in the model. This volume does neither.

::: check chk:hlea-classical

1. What is a path in the analytic view, and what is it in the synthetic view?
2. In Mathlib the loops of the circle up to homotopy form a group isomorphic to $\mathbb{Z}$. Why does this not contradict @prop:hlea-circle-collapse?
3. Which theorem of Chapter 2 is the synthetic form of `HomotopyGroup.commGroup`?
:::
