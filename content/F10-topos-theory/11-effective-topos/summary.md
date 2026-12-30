---
title: Summary
---

- A partial combinatory algebra is a set with a partial application and elements $\mathsf{k}, \mathsf{s}$ (@def:eftp-pca). Each expression in variables is an element, by abstraction (@prop:eftp-combinatory-completeness). So pairs, cases, numerals, fixed points and recursion exist (@prop:eftp-programs).
- Kleene's first algebra $\mathcal{K}_1$ applies codes of programs to numbers (@ex:eftp-kleene-first). The graph model $\mathcal{P}(\mathbb{N})$ is total, and each function on numbers is an element of it (@thm:eftp-graph-model).
- An assembly is a set with nonempty sets of realizers, and its maps are the functions with a tracker (@def:eftp-assembly). Assemblies have finite limits (@prop:eftp-assemblies) but not all quotients (@ex:eftp-no-quotient), so they do not form a topos. Modest sets are the partial equivalence relations (@def:eftp-modest).
- Predicates $X \to \mathcal{P}(\mathbb{A})$ with the uniform order form a tripos (@prop:eftp-tripos), and its logic is sound for intuitionistic deduction (@lem:eftp-deduction).
- Sets with an equality predicate and functional relations form $\mathsf{RT}(\mathbb{A})$ (@def:eftp-topos). It is a topos with $\Omega \cong (\mathcal{P}(\mathbb{A}), \Leftrightarrow)$ (@thm:eftp-effective-topos), and its logic is the tripos logic (@lem:eftp-logic). The effective topos is $\mathsf{Eff} = \mathsf{RT}(\mathcal{K}_1)$.
- The assemblies are the $\neg\neg$-separated objects (@prop:eftp-assemblies-embed). The $\neg\neg$-sheaves are the objects $\nabla Y$, so they form a copy of $\mathsf{Set}$ (@thm:eftp-double-negation). The topos is not a Grothendieck topos (@prop:eftp-not-grothendieck).
- The assembly $N$ is a natural numbers object (@prop:eftp-numbers). The maps $N \to N$ are the tracked functions: the total computable functions in $\mathsf{Eff}$, all functions over the graph model (@thm:eftp-functions). Arithmetic in $\mathsf{RT}(\mathbb{A})$ is Kleene's realizability (@prop:eftp-arithmetic), and excluded middle fails (@prop:eftp-no-decider).
- The package `examples/F10/realizers` reduces terms of $\mathsf{k}$ and $\mathsf{s}$, runs the programs of the chapter, and computes in the graph model.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{A}$ | a partial combinatory algebra | @sec:eftp-pca |
| $e \simeq e'$ | Kleene equality: one side has a value exactly when the other has, and then they are equal | @sec:eftp-pca |
| $\mathsf{k}, \mathsf{s}, \mathsf{i}$ | the basic combinators, with $\mathsf{i} = \mathsf{s} \, \mathsf{k} \, \mathsf{k}$ | @sec:eftp-pca |
| $\mathsf{tt}, \mathsf{ff}$ | the truth values $\mathsf{k}$ and $\mathsf{k} \, \mathsf{i}$ of an algebra | @sec:eftp-pca |
| $\lambda^*$ | abstraction, as in $\lambda^* x . \, e$ | @sec:eftp-pca |
| $\mathsf{p}$ | pairing in a partial combinatory algebra | @sec:eftp-pca |
| $\mathsf{p}_0$ | the first projection of a pair in a partial combinatory algebra | @sec:eftp-pca |
| $\mathsf{p}_1$ | the second projection of a pair in a partial combinatory algebra | @sec:eftp-pca |
| $\overline{n}$ | the numeral of $n$ | @sec:eftp-pca |
| $\operatorname{succ}$ | the successor on numerals | @sec:eftp-pca |
| $\mathsf{z}, \mathsf{r}$ | the fixed point and the recursion elements | @sec:eftp-pca |
| $\mathcal{K}_1$ | Kleene's first algebra | @sec:eftp-algebras |
| $\operatorname{cp}(m, n)$ | the Cantor code of a pair of numbers | @sec:eftp-algebras |
| $\Gamma_f$ | the element of the graph model that computes the function $f$ | @sec:eftp-algebras |
| $\mathsf{Asm}(\mathbb{A})$ | the category of assemblies | @sec:eftp-assemblies |
| $\nabla Y$ | the assembly on $Y$ in which each element of $\mathbb{A}$ realizes each point | @sec:eftp-assemblies |
| $\phi \vdash \psi$ | one element realizes $\phi(x) \Rightarrow \psi(x)$ for all $x$ | @sec:eftp-tripos |
| $\mathsf{RT}(\mathbb{A})$ | the realizability topos | @sec:eftp-objects |
| $\mathsf{Eff}$ | the effective topos $\mathsf{RT}(\mathcal{K}_1)$ | @sec:eftp-objects |

