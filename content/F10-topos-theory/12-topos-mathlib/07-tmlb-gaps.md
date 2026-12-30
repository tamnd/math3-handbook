---
title: What is not there
---

This section compares a choice of 26 main theorems of Chapters 1 to 11 with Mathlib at commit `fc4f59e5`, dated 16 November 2026. A library changes each week, so the table is a record of one date. Read "not found" as a statement about our search, not about the library. A result can be present under a name that we did not try.

## The search

We searched the names and the text of all files under `Mathlib/` for three kinds of words.

- Names of people: Giraud, Lawvere, Kripke and Diaconescu.
- Names in the style of Lean: GeometricMorphism, LawvereTierney, PowerObject, NNO, ClassifyingTopos, GrothendieckTopos, ElementaryTopos, IsTopos, RepresentablyFlat and LocalOperator.
- Phrases: realizab, internal logic, internal language, elementary topos, forcing, flat functor, Condensed and effective topos.

Nine of the words gave hits. Outside the files on flat functors and on condensed sets, none of the hits was a statement of a theorem of this volume. For example, the twelve files with "forcing" are in other subjects, such as model theory, or use the common English word. The word Lawvere-Tierney stands in the header of `Sites/Grothendieck.lean` as an aim. The header of `Topos/Sheaf.lean` says that categories of sheaves are elementary toposes, but no class states it. Then we read the files under `CategoryTheory/Sites`, `CategoryTheory/Topos` and `CategoryTheory/Subobject` for each theorem. "In part" means that a special case or a main step is in the library. The last column names it.

## The table

| Theorem | Status | What the library has |
|---|---|---|
| @thm:pshf-classifier | in Mathlib | `Presheaf.classifier` |
| @thm:pshf-slice | in Mathlib | `overEquivPresheafCostructuredArrow` |
| @thm:gtop-canonical | in Mathlib | `Sheaf.canonicalTopology` |
| @thm:gtop-zariski-subcanonical | in part | the big Zariski site of schemes, `subcanonical_zariskiTopology` |
| @thm:shfs-sheafification | in Mathlib | `presheafToSheaf`, with the instances of Section 12.3 |
| @thm:shfs-classifier | in Mathlib | `Sheaf.classifier` |
| @thm:shfs-comparison | in Mathlib | `IsDenseSubsite.sheafEquiv` |
| @thm:shfs-epi | in Mathlib | `Sheaf.Hom.mono_iff_presheaf_mono` and `Sheaf.isLocallySurjective_iff_epi` |
| @thm:gira-slice | in part | presheaves, and the topology `J.over X` on a slice of a site |
| @thm:gira-giraud | not found | the five conditions as separate notions |
| @thm:etop-grothendieck | in part | a classifier and function objects, with no class of toposes |
| @thm:etop-ccc | in part | the cases of presheaves and sheaves (Section 12.6), but not the proof from power objects |
| @thm:intl-kripke-joyal | not found | no statement found |
| @thm:intl-diaconescu | not found | no statement found |
| @thm:gmor-lex-extension | in part | `preservesFiniteLimits_iff_flat` |
| @thm:gmor-filtering | in part | `RepresentablyFlat`, and `lan_preservesFiniteLimits_of_flat` for small categories |
| @thm:gmor-continuous | in part | `GrothendieckTopology.Point`, the case of the topos of sets |
| @thm:gmor-diaconescu | not found | no statement found |
| @thm:gmor-deligne | not found | no statement found |
| @thm:lawt-grothendieck | in part | the bijection with natural closure operators on sieves, `topologyOfClosureOperator`, with no notion of an operator on $\Omega$ |
| @thm:lawt-associated-sheaf | in part | the case of a Grothendieck topology on presheaves, `presheafToSheaf` |
| @thm:cotp-ch-fails | not found | no statement found |
| @cor:cotp-independence | not found | no statement found |
| @thm:clto-classifying-topos | not found | no statement found |
| @thm:clto-barr | not found | no statement found |
| @thm:eftp-effective-topos | not found | no statement found |

The map of @fig:tmlb-map draws the same table by chapter.

::: figure fig:tmlb-map {fig=f10-tmlb-map width=0.95}
The theorems of the table, one row for each chapter. The accent color marks "in Mathlib", black marks "in part", and gray italics mark "not found". The counts are 7, 9 and 10.
:::

The library has the theory of sites and sheaves of Chapters 1 to 3, mostly in more generality than this volume. Our search found no theory that starts from an elementary topos. Of Chapters 5 and 8 it found only the cases of presheaves and sheaves. It found nothing on the internal language, forcing in a topos, classifying toposes and realizability toposes. Geometric morphisms are the line between the two parts. Section 12.6 showed that their definition is short. The work that is missing is the theory built on them.

## Giraud's theorem

The conditions of Giraud's theorem are all in the library as separate notions. Finite limits are `HasFiniteLimits`. Disjoint coproducts are in `Limits/Shapes/DisjointCoproduct.lean`, whose list of tasks names disjointness as one of the conditions of Giraud's theorem. Stable coproducts are universal colimits, `IsUniversalColimit`. Effective equivalence relations came in 2026, in `EquivalenceRelation.lean`. Effective epis are `EffectiveEpi`, and stability under pullback is `IsStableUnderBaseChange`. A generating set is a small separating family: `ObjectProperty.Small` and `IsSeparating`. So the statement of @thm:gira-giraud can be written in Lean today, and @exr:tmlb-giraud asks you to write it. The "if" part of the proof builds the site of a generating set, with the jointly epic sieves as covers (@lem:gira-topology). Mathlib has tools for this step, such as `Functor.inducedTopology`, but our search found no proof.

This volume has no Lean files of its own. So the table measures Mathlib, and the Lean code of this chapter is test code that our machine compiled at the commit above.

::: check chk:tmlb-gaps
Why does the table mark @thm:etop-grothendieck "in part" and not "in Mathlib", although Mathlib has the classifier of each topos of sheaves?
:::
