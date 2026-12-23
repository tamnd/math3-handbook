---
title: Summary
---

- The relativization $\varphi^M$ bounds each quantifier of $\varphi$ by $M$ (@def:absm-relativization). For a set $M$ and one formula it agrees with satisfaction in $(M, \in)$ (@lem:absm-two-readings). For a proper class, "$M$ is a model of ZFC" is a schema.
- If a theory $T$ proves that a class $N$ is not empty and satisfies each axiom of $S$, then a contradiction in $S$ gives one in $T$ (@thm:absm-relative-consistency).
- In a transitive class extensionality and foundation are true. Each other axiom asks if certain sets are in the class (@prop:absm-axiom-tests).
- For regular uncountable $\kappa$, $H(\kappa)$ is a model of ZFC without the power set axiom (@thm:absm-h-kappa). It is a model of ZFC exactly if $\kappa$ is inaccessible (@prop:absm-h-kappa-power).
- $\Delta_0$ formulas are absolute for transitive classes (@thm:absm-delta-zero). $\Sigma_1$ formulas go up and $\Pi_1$ formulas go down (@cor:absm-sigma-one). "Is a cardinal", "is uncountable" and "is the power set of" are not absolute.
- A recursion with an absolute step is absolute for transitive models of ZF without the power set axiom (@thm:absm-recursion). Rank, ordinal arithmetic, $V_\omega$, satisfaction (@prop:absm-recursive-notions) and well-foundedness (@prop:absm-well-founded) are absolute.
- Without foundation, the class $\mathrm{WF}$ of the well-founded sets satisfies all axioms of ZF (@thm:absm-wf). So foundation is consistent relative to the other axioms.
- For each finite list of theorems of ZFC there is a countable transitive model: reflection, a countable submodel, the collapse (@thm:absm-ctm). It misses a real, and its $\omega_1$ is countable (@ex:absm-two-views, @prop:absm-height).
- For a countable $X \preccurlyeq H(\theta)$ the set $X \cap \omega_1$ is an ordinal, and these ordinals contain a club (@prop:absm-submodels).
- A program evaluates each formula in a finite transitive set (@alg:absm-evaluate). $V_4$ has 4131 transitive subsets.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi^M$ | the formula with all quantifiers bounded by $M$ | @sec:absm-relativization |
| $\mathbf{V}$ | the class of all sets | @sec:absm-relativization |
| $\mathbf{Ord}$ | the class of all ordinals | @sec:absm-relativization |
| $\ulcorner \varphi \urcorner$ | the code of the formula $\varphi$ | @sec:absm-relativization |
| $\operatorname{TC}(x)$ | the transitive closure of $x$ | @sec:absm-axioms |
| $H(\kappa)$ | the set of the sets with hereditary cardinality less than $\kappa$ | @sec:absm-axioms |
| $\mathrm{WF}$ | the class of the well-founded sets | @sec:absm-well-founded-sets |
| $\omega_1^M$ | the least ordinal that $M$ calls uncountable | @sec:absm-ctm |
| $X \preccurlyeq Y$ | $X$ is an elementary submodel of $Y$ | @sec:absm-elementary-submodels |
| $\delta_X$ | the ordinal $X \cap \omega_1$ | @sec:absm-elementary-submodels |
