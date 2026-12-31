---
title: Notes
---

## History

Gause writes that Volterra gave in 1926 the equations of two species that compete for a common food [@gause1934, page 49]. He credits the equations of a predator and its prey to Lotka and, independently, to Volterra [@gause1934, page 51]. His own tests of these equations with *Paramecium* fill Chapter V of his book, and @sec:lvco-opening uses its pages 97 to 103.

Holling's abstract describes the functional response as the response of the consumption of prey by individual predators to changes of the prey density [@holling1959]. The title of Rosenzweig's paper of 1971 names the paradox of enrichment, and its abstract speaks of six models of trophic exploitation in a two-species ecosystem [@rosenzweig1971]. Hsu, Hubbell and Waltman studied two predators with saturating responses on one prey [@hsuhubbellwaltman1978]. Cheng proved the uniqueness of a limit cycle for a logistic prey and a predator with a response of Michaelis-Menten type [@cheng1981].

May and Leonard studied three competitors in the Lotka-Volterra equations, and their abstract reports "nonperiodic population oscillations of bounded amplitude but ever increasing cycle time" [@mayleonard1975], which is the effect of @fig:lvco-times. Hirsch proved that limit sets of competitive and cooperative systems in $n$ dimensions are no more complex than invariant sets in one dimension less [@hirsch1982].

The titles of four more papers belong here. They are the graphical study of predator and prey by Rosenzweig and MacArthur [@rosenzweigmacarthur1963] and Smale's note on the equations of species in competition [@smale1976]. The other two are Goh's paper on global stability in many-species systems [@goh1977], and Armstrong and McGehee on competitive exclusion [@armstrongmcgehee1980]. We did not open these four papers, and we make no claim about their contents beyond their titles.

## Where it goes

Chapter 3 gives one population an age structure, and the growth rate becomes the largest eigenvalue of a matrix. Chapter 9 lets populations move in space by diffusion. The systems of @sec:lvco-averages return in the replicator equations of evolutionary games in C21, where rock, paper and scissors give a heteroclinic cycle as in @sec:lvco-may-leonard.

## Further reading

By the descriptions of their publisher, Hofbauer and Sigmund [@hofbauersigmund1998] treat replicator equations and the interactions between species in ecological communities, and Smith and Waltman [@smithwaltman1995] treat the chemostat as a model of competition. Murray's first volume [@murray2002] is an introduction to mathematical biology.

## Lean

@exr:lvco-lean-identity checks the polynomial identity behind @lem:lvco-cyclic-identity with the tactic `ring` of Mathlib [@mathlib2026]. The bound $V \ge 0$ of @eq:lvco-volterra-function comes from $\ln u \le u - 1$, which is `Real.log_le_sub_one_of_pos`, and Mathlib has the $\omega$-limit set of a flow as `omegaLimit`. We know of no Lotka-Volterra system, Dulac function or LaSalle principle in Mathlib.
