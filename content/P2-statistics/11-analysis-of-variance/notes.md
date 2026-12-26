---
title: Notes
---

## History

Ronald Fisher introduced the word variance in 1918, in a paper on the inheritance of traits that split a variance into parts due to different causes [@fisher1918; @miller2026v]. The first table of an analysis of variance appeared in a note by Fisher in Student's paper of 1923 on trials of cereal varieties [@miller2026v]. Fisher's book of 1925 made the method widely known. Its Chapter VII is on intraclass correlations, as in @ex:anova-seed-lots, and the analysis of variance. It describes "the separation of the variance ascribable to one group of causes, from the variance ascribable to other groups", and gives a table of $z = \frac12\ln F$ [@fisher1925].

George Snedecor tabled the ratio of the mean squares itself in 1934 and named it $F$ after Fisher [@snedecor1934; @miller2026f]. The short name ANOVA is found in a paper of John Tukey from 1949 [@miller2026v]. In the same paper Tukey proposed to compare individual means after the $F$ test by the gaps between the ordered means [@tukey1949]. Henry Scheffé gave his method for all contrasts in 1953 and compared it with Tukey's [@scheffe1953]. Fisher's principles of replication, randomization and local control come from his work on field trials at Rothamsted and his book of 1935 on the design of experiments [@fisher1935; @krishnan1997].

## Where it goes

Chapter 12 develops the normal linear model in general: the noncentral laws, Cochran's theorem and the $F$ test of any linear hypothesis, with the one-way $F$ test as a corollary. P7 extends the analysis of variance to random effects and variance components, for a balanced one-way layout. Mixed models in general and repeated measures are further extensions, which P7 does not treat. In machine learning, the same comparison of nested models chooses between models, and the split of a variance into parts measures how much each input explains.

## Further reading

Fisher's book of 1925 shows the method as he first taught it, with the worked examples of the time [@fisher1925]. Scheffé's paper of 1953 is a short and clear account of the three methods of multiple comparison [@scheffe1953]. Fisher's book of 1935 on the design of experiments explains randomized blocks and the Latin square from the start, with the reasons for randomization and the analysis of each design [@fisher1935]. Krishnan's short survey of Fisher's work lists these designs, with their analysis of variance, among his contributions [@krishnan1997].

## Lean

@thm:anova-decomposition is a finite sum identity: after the substitution $Y_{ij} - \overline{Y} = (\overline{Y}_{i\cdot} - \overline{Y}) + (Y_{ij} - \overline{Y}_{i\cdot})$, the cross term vanishes by `Finset.sum_sub_distrib` and `Finset.mul_sum`. The projection proofs of @thm:anova-f-null and @thm:anova-two-way-decomposition use orthogonal projections onto subspaces, `Submodule.orthogonalProjection` in Mathlib, and the law of a projected normal vector, which Mathlib does not have. @thm:anova-scheffe rests on the Cauchy-Schwarz inequality, `inner_mul_le_norm_mul_norm`. A Lean module `Math3/P2/Ch11Anova.lean` would prove these four results.
