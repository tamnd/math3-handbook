---
title: "A table of theories, and what it means"
---

We put the theories of this volume, and some above them, in one table. Then we ask where the known part ends, and what such a table tells us.

## The table

| Ordinal | Theories | Source |
| --- | --- | --- |
| $\omega^\omega$ | $\mathsf{RCA}_0$, $\mathsf{WKL}_0$ | survey, Theorem 5.10 |
| $\varepsilon_0$ | $\mathsf{PA}$, $\mathsf{ACA}_0$ | @cor:gent-ordinal-of-pa, @cor:soar-aca-ordinal |
| $\Gamma_0$ | $\mathsf{ATR}_0$; type theory with universes and without W-types | survey, Theorem 5.10; Rathjen, Theorem 7.1 |
| $\psi(\varepsilon_{\Omega + 1})$ | $\mathsf{ID}_1$; $\Pi^1_1\text{-}\mathsf{CA}_0$ without parameters | @thm:impd-upper; Freund, Section 7 |
| $\psi_0(\Omega_\omega)$ | $\Pi^1_1\text{-}\mathsf{CA}_0$, $\mathsf{ID}_{< \omega}$ | survey, Theorem 5.13 |
| $\psi_0(\varepsilon_{\Omega_\omega + 1})$ | $\Pi^1_1\text{-}\mathsf{CA} + \mathsf{BI}$ | survey, Theorem 5.13 |
| $\psi_0(\varepsilon_{\mathrm{I} + 1})$ | $\Delta^1_2\text{-}\mathsf{CA} + \mathsf{BI}$; type theory with one universe and W-types | survey, Theorem 5.14; Rathjen, Theorem 5.2 |

The survey is [@rathjensieg2024], Rathjen's text is [@rathjen2017], and Freund's is [@freund2022]. This book proves both bounds for $\varepsilon_0$, and the lower bound for $\mathsf{ID}_1$ (@thm:impd-lower). All other bounds come from the sources and are not proved here. @fig:impd-table shows the order.

::: figure fig:impd-table {fig=f13-impd-table width=0.95}
The ordinals of the table, from below. Each bar has its theories. The scale is not true: finitely many sums and powers of $\omega$ never lead from one ordinal of the table to the next.
:::

$\mathsf{PRA}$ has no set variable $X$ (@def:gent-pax), so it is not in the table. By @cor:soar-friedman $\mathsf{WKL}_0$ proves no more $\Pi_2$ sentences than $\mathsf{PRA}$. A theory without the index $0$ has induction for all formulas of its language. $\mathsf{BI}$ is transfinite induction along each well-order for all formulas. And $\Delta^1_2\text{-}\mathsf{CA}$ is comprehension for the formulas that can be written both with $\forall Z_1 \exists Z_2$ and with $\exists Z_1 \forall Z_2$ in front. The letter $\mathrm{I}$ stands for a still larger sign that is closed under $\xi \mapsto \Omega_\xi$.

The type theories are those of Martin-Löf, and Rathjen compares them with set theories and with second-order arithmetic. Without W-types, even infinitely many universes lead only to $\Gamma_0$. The axiom of univalence does not change this [@rathjen2017, Corollary 7.2]. A W-type (@def:indt-w-type) is an inductive definition of well-founded trees. One universe with W-types has the same strength as $\Delta^1_2\text{-}\mathsf{CA} + \mathsf{BI}$, and both prove the same $\Pi_2$ sentences. So inductive definitions, and not universes, make the large difference.

## Where the known part ends

For comprehension with all $\Pi^1_2$ formulas there are ordinal analyses by Rathjen, and Arai found other ways to theories above $\Delta^1_2\text{-}\mathsf{CA}$ [@rathjensieg2024, Appendix D.2]. The names of the ordinals there need many new rules. For full second-order arithmetic, with comprehension for all formulas, the survey says: "The goal of giving an ordinal analysis of full second order arithmetic has not been attained yet" [@rathjensieg2024, Section 5.3.2]. This is the text of the revision of February 2024.

There are newer claims. T. Arai gives an ordinal analysis of a set theory with collection for $\Pi_N$ formulas, for each fixed $N$ [@arai2023]. In his Theorem 1.4 he takes the limit over all $N$ and states an ordinal of full second-order arithmetic. H. Towsner announces an analysis of all of second-order arithmetic [@towsner2024]. The text is marked as work in progress, and it does not yet compute the bounds. A second text treats a part near comprehension for $\Pi^1_2$ formulas without parameters [@towsner2025]. On 28 December 2026 these three are preprints, and we found no refereed version of them. No result of this book rests on them.

## What an ordinal tells

An ordinal analysis of a theory $T$ usually gives more than one number. We saw all parts of it for $\mathsf{PA}$.

- *Consistency.* One principle that goes beyond finite methods is enough: a certain falling sequence of names must end (@thm:gent-consistency).
- *Functions.* One can say which programs $T$ proves to be total. For $\mathsf{PA}$ they are the functions below some $F_\alpha$ with $\alpha < \varepsilon_0$ (@thm:ptot-classification).
- *Limits.* The ordinal gives two ways to a true statement that $T$ does not prove. Such a statement can imply, provably in $T$, that the ordinal of $T$ is well-ordered, as the theorem of Kruskal and the theorem with gaps do. Or it can give a program that $T$ cannot prove to be total, as the game of Hercules does.

What does it *not* tell? It does not make a theory certain. That $\varepsilon_0$ is well-ordered is a claim too, and who doubts $\mathsf{PA}$ can also doubt this claim. The gain is that a question about all proofs becomes a question about one concrete order. For the names with $\Omega$ this is harder to see: our proof that they are well-ordered uses an uncountable set (@thm:impd-notation).

And the ordinal does not fix the theory. $\mathsf{PA}$ with all true sentences of arithmetic as new axioms still has the ordinal $\varepsilon_0$ (@sec:gent-boundedness). It proves many more programs to be total. $\mathsf{RCA}_0$ and $\mathsf{WKL}_0$ have the same ordinal, but only one of them proves the theorem of Heine and Borel. So the table orders theories by one measure, not by their size. And it stops far below the usual axioms of set theory.

::: check chk:impd-table

1. Which rows lie between the type theory with universes and without W-types and the one with one universe and W-types?
2. Which rows of the table does this book prove in full, with both bounds?
3. Why does the ordinal of $\mathsf{PA}$ stay the same if one adds the sentence $\mathrm{Con}_{\mathsf{PA}}$, although the new theory proves more?
:::
