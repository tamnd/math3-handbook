---
title: Summary
---

- A $\Sigma_1$ formula is a block of $\exists$ in front of a bounded formula. $\mathsf{Q}$ proves every true $\Sigma_1$ sentence, by a witness and @prop:pa-delta-zero-absolute (@def:ginc-sigma-one, @thm:ginc-sigma-one-complete, @fig:ginc-sigma-one).
- The run of a register program is one sequence, coded by the $\beta$ function, so the graph of a program is $\Sigma_1$, and a program writes the formula. The c.e. sets are exactly the $\Sigma_1$ sets (@alg:ginc-sigma-one, @prop:ginc-graph, @thm:ginc-ce-sigma-one, @fig:ginc-beta, @fig:ginc-formula).
- With the least witness and the comparison $\preceq$, every total computable function is representable in $\mathsf{Q}$, which proves the result that F2 stated (@lem:ginc-order, @thm:ginc-representability).
- Rosser's comparison separates two disjoint c.e. sets in $\mathsf{Q}$. With recursively inseparable sets it shows that no consistent $T \supseteq \mathsf{Q}$ is decidable, so a consistent $T$ with c.e. axioms is incomplete. $\operatorname{Th}(\mathfrak{N})$ is not c.e. (@prop:ginc-rosser, @thm:ginc-undecidable, @alg:ginc-rosser, @prop:ginc-th-n-not-ce, @fig:ginc-rosser).
- $\mathsf{Q}$ is essentially undecidable, and interpretations carry undecidability to $\mathbb{Z}$, rings and, by Robinson's theorem, $\mathbb{Q}$. Presburger arithmetic and the real field are decidable (@prop:ginc-q-essentially, @prop:ginc-interpretation, @prop:ginc-robinson-q, @fig:ginc-interpretations).
- The derivability conditions give Löb's theorem: $T \vdash \Box \varphi \to \varphi$ implies $T \vdash \varphi$. The second theorem is the case $\varphi = \bot$. Condition D1 is proved here, and D2 and D3 are taken from the literature (@prop:ginc-derivability, @thm:ginc-lob, @fig:ginc-lob).
- No nonstandard model of $\mathsf{PA}$ has a computable addition: one element codes a set that separates $A$ from $B$ (@thm:ginc-tennenbaum, @fig:ginc-tennenbaum).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Sigma_1$, $\Pi_1$ | $\exists$ or $\forall$ in front of a bounded formula | @sec:ginc-sigma-one |
| $\mathrm{Graph}_P$ | the $\Sigma_1$ formula of the graph of $P$ | @sec:ginc-definable |
| $\kappa(x)$ | the $\Sigma_1$ formula that defines $K$ | @sec:ginc-definable |
| $x \preceq y$ | the formula $\exists v \, (v + x = y)$ | @sec:ginc-representability |
| $\Box \varphi$ | $\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ | @sec:ginc-second |
| $p_x$ | the $x$-th prime, with $p_0 = 2$ | @sec:ginc-tennenbaum |
