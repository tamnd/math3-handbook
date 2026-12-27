---
title: Notes
---

## History

Gentzen published the sequent calculus and the *Hauptsatz*, the theorem that cuts can go, in 1935 [@gentzen1935; @gentzen1935b]. The second part of the paper contains the sharpened form for prenex formulas, which is @thm:focl-midsequent. His sequents are lists with two sides. Tait worked with sets on one side, and with negation as an operation, in a paper of 1968 on infinite derivations [@tait1968]. Our calculus and the bound $a + b$ of @lem:focl-reduction follow this form.

The theorem of Herbrand is older than the Hauptsatz. It is in his thesis of 1930 [@herbrand1930], which treats formulas of each form, also those that are not prenex. One lemma in the proof is false. Dreben, Andrews and Aanderaa published a counterexample in 1963 [@drebenandrewsaanderaa1963]. The proof could be repaired, and the theorem is true. Many books state only the case of @thm:focl-herbrand under the name of Herbrand. Buss compared the versions in 1995 and gave a proof of the general one [@buss1995].

The use of function symbols for quantifiers goes back to Löwenheim and Skolem, who used them in models. Hilbert had another way to take the quantifiers out of proofs. In his epsilon calculus the term $\varepsilon x \, A$ names an object with the property $A$, if there is one, and $\exists x \, A$ is written $A[\varepsilon x \, A/x]$. The second volume of Hilbert and Bernays has the theory of 1939, with a proof of the theorem of Herbrand by this method [@hilbertbernays1939].

Craig proved the interpolation theorem in 1957 [@craig1957], from a form of the theorem of Herbrand. Beth had proved his theorem on definitions in 1953 [@beth1953], and @exr:focl-beth obtains it from interpolation. Lyndon found the version with signs in 1959 [@lyndon1959]. The method of @sec:focl-interpolation, to split each sequent of a derivation, is from a paper of Maehara of 1961 [@maehara1961]. F8 proves the theorems of Craig and Beth from compactness (@thm:cpct-craig and @thm:cpct-beth). That proof gives no method to find the interpolant.

That the towers cannot be avoided was proved independently by Statman [@statman1979b] and Orevkov in papers of 1979. The paper of Orevkov came out in English in 1982 [@orevkov1982]. The sequents in @sec:focl-lower-bound are in the style of Orevkov, and the proof of the lower bound through a structure is short because the sequents have only the quantifier $\exists$.

## Where it goes

Chapter 4 uses this calculus with one new rule for numbers, which has infinitely many premises. The heights are then ordinals, and the same reduction lemma bounds them by ordinal sums. Induction is no axiom there, and so the cuts can go again. In arithmetic with finite derivations they cannot all go: Chapter 8 keeps the cuts on a small class of formulas and reads bounds from what is left.

The planned volume F22 takes terms and bounds out of proofs in analysis. Its first tool is the method of @sec:focl-herbrand. The search of @sec:focl-computing is the start of automated proof. Programs for this use resolution, which finds the terms by solving equations between terms. The planned volume D24 Circuit and Proof Complexity asks how long proofs in propositional logic must be.

## Other books

- Troelstra and Schwichtenberg [@troelstra2000], Chapters 3 to 5, treat many sequent calculi side by side. They compare the rules with lists, with multisets and with sets, and they have the bounds with full proofs.
- Schwichtenberg [@schwichtenberg1977] gives in one article the one-sided calculus, the elimination of cuts with height and rank, and the step to infinite derivations. It prepares for Chapter 4.
- Takeuti [@takeuti1987], Chapter 1, stays with the calculus of Gentzen and with his proof. It also has the midsequent theorem and interpolation.
- Buss [@buss1998], Chapter 1, is a survey with proofs. It measures the size of derivations, and it treats Herbrand, interpolation and resolution.
- Avigad [@avigad2022], Chapters 6 and 7, is a recent text at the level of this chapter. Section 7.5 is on Skolemization in classical theories.
