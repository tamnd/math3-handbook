---
title: The other road
---

How many axioms of replacement does Cohen's theorem use? In Section 5.8 we said "a finite list" and did not count. Somebody who works with a proof assistant must write the list down. The answer of Gunther, Pagano, Sánchez Terraf and Steinberg [@gunther2024] is: 21 for a model without CH, and 22 if we also want the model with CH. This section shows how they came to the number.

## Isabelle/ZF

Their program is Isabelle/ZF. Its logic is first-order logic with the axioms of ZF. So its objects are sets from the start, and there is no type of trees to build. A countable transitive model $M$ is a set like any other.

Much was there before them. Paulson [@paulson2003] built the class $\mathbf{L}$ in Isabelle/ZF. He proved that $\mathbf{L}$ satisfies $\mathbf{V} = \mathbf{L}$, and that $\mathbf{V} = \mathbf{L}$ implies the axiom of choice. For the first part he needed absoluteness for a long list of notions, as in Chapters 1 and 2. He says that the program cannot join the two parts: in the first one all quantifiers run over $\mathbf{L}$, and in the second one they run over $\mathbf{V}$. On paper we go from one to the other by a remark about proofs, and for this the program needs formulas and proofs as objects, as in Section 12.3.

The four authors follow the road of Chapters 4 to 6. They define names, their values and the relation $\Vdash^*$, and they prove the forcing theorem. The result is this. Let $M$ be a countable transitive model of ZFC. Then there is a countable transitive model $N \supseteq M$ of ZFC and $\neg$CH with the same ordinals, and there is one of ZFC and CH. The proof uses no axiom of choice outside of $M$.

::: figure fig:fpax-two-roads {fig=f9-fpax-two-roads width=0.95}
Two roads from one poset to one theorem. The upper road is that of Section 12.6. The last arrow of the lower road is dashed: it needs an argument about proofs in ZFC, and the project in Isabelle does not contain it.
:::

The dashed arrow is Section 5.8: a proof of CH uses finitely many axioms, and for these there is a countable transitive model. It speaks about derivations, and the authors say that they did not formalize it. The upper road ends with a sentence about derivations in ZFC. In return, the lower road stays in a theory like ZF, and the upper road uses the universes of Lean.

## The list

The authors start from Zermelo's axioms with choice, so with separation and without replacement. Then they add each instance of replacement when the program asks for it.

| for what | instances |
|---|---|
| transitive closure, rank, the levels $V_\alpha$ | 4 |
| order types and the function $\alpha \mapsto \aleph_\alpha$ | 4 |
| the same eight, for the extension $M[G]$ | 8 |
| check names, forcing for atomic formulas, the name of $G$ | 3 |
| a recursion with a choice function, for the Δ-system lemma | 2 |
| together, for $\neg$CH | 21 |
| dependent choice, for CH | 1 |

The third row is the theorem of Section 5.6 seen from close by. For an instance $\varphi$ in $M[G]$ one uses an instance $\psi$ in $M$, and $\psi$ speaks about the forcing of $\varphi$. The forcing theorem itself needs only 7 instances, those of the first and of the fourth row. The number is not a law of nature. Another order of the lemmas can give another list, and the authors say that some instances come from the older library.

In the paper they also say where the time went. The mathematics of $\neg$CH was complete at the end of November 2020, and the last line nine months later. The time between went into facts such as "this construction belongs to $M$" and "this formula has three free variables".

::: example ex:fpax-three-languages (One lemma in three languages)
Here is @lem:cnch-delta-system in words. Each uncountable family $F$ of finite sets has an uncountable subfamily $D$ and a set $R$ such that $A \cap B = R$ for all different $A, B \in D$. In Isabelle/ZF the lemma is this text, from the archive entry [@gunther2022].

```text
lemma delta_system_uncountable:
  assumes "∀A∈F. Finite(A)" "uncountable(F)"
  shows "∃D. D ⊆ F ∧ delta_system(D) ∧ D ≈ ℵ⇘1⇙"
```

In Lean 4 it is the first line of a theorem that Section 12.8 proves.

```lean
theorem delta_system {α : Type*} [DecidableEq α] (F : Set (Finset α)) (hF : ¬ F.Countable) :
    ∃ R, ∃ D ⊆ F, ¬ D.Countable ∧ ∀ A ∈ D, ∀ B ∈ D, A ≠ B → A ∩ B = R
```

The three say almost the same. In Isabelle $F$ is a set of sets, and "finite" is a hypothesis. In Lean the members are finite because of their type, and all elements come from one type `α`. Isabelle's $D$ has exactly $\aleph_1$ elements, and in Lean it is uncountable. Each uncountable set has a subset with $\aleph_1$ elements, so the statements are equivalent.
:::

::: check chk:fpax-ctm
1. The forcing theorem does not need the instances for order types and for $\alpha \mapsto \aleph_\alpha$. Where does the proof for $\neg$CH need them?
2. Why is there no table like this for the project of Section 12.6?
3. In which of the two roads does the sentence "$\omega_2$ of $M$" occur, and what is there in its place in the other one?
:::
