---
title: Summary
---

- The stages are $V_0 = \emptyset$, $V_{\alpha + 1} = \mathcal{P}(V_\alpha)$ and $V_\lambda = \bigcup_{\alpha < \lambda} V_\alpha$ (@def:cum-stage). Each stage is transitive, and the stages grow (@prop:cum-stage-transitive). The finite stages have $0, 1, 2, 4, 16, 65536$ members, and $V_\omega$ is the countable set of the hereditarily finite sets (@prop:cum-stage-sizes).
- The transitive closure $\operatorname{TC}(x)$ is the least transitive set that includes $x$ (@def:cum-transitive-closure). With it, foundation puts each set in some stage (@thm:cum-foundation-hierarchy).
- The rank of $x$ is the least $\alpha$ with $x \subseteq V_\alpha$ (@def:cum-rank). Members have smaller ranks, $\operatorname{rank}(x) = \sup\{\operatorname{rank}(y) + 1 : y \in x\}$, and $\operatorname{rank}(\alpha) = \alpha$ (@prop:cum-rank-properties).
- Foundation gives $\in$-induction (@thm:cum-epsilon-induction) and $\in$-recursion; the rank and the transitive closure are $\in$-recursions.
- The objects of daily mathematics live low: $\omega \in V_{\omega + 1}$ and $\mathbb{R} \in V_{\omega + 6}$. For a limit $\lambda > \omega$, $V_\lambda$ is a model of ZFC without replacement, and $V_{\omega + \omega}$ fails replacement (@prop:cum-zermelo-model).
- An inaccessible cardinal is an uncountable regular strong limit (@def:cum-inaccessible). If $\kappa$ is inaccessible, $V_\kappa$ is a model of ZFC (@thm:cum-inaccessible-model), so ZFC does not prove that $\kappa$ exists, if ZFC is consistent.
- Each finite list of formulas is reflected by stages $V_\alpha$ with arbitrarily large $\alpha$ (@def:cum-reflects, @thm:cum-reflection). So ZFC has no finite set of axioms, if it is consistent (@cor:cum-not-finite).
- The programs of `examples/F3/hfset` compute the stages, the ranks and the transitive closures of coded sets (@alg:cum-stage, @alg:cum-rank, @alg:cum-transitive-closure).
