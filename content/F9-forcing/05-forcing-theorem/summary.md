---
title: Summary
---

- A $\mathbb{P}$-name is a set of pairs $(\sigma, p)$ of a name and a condition (@def:fnam-name). Its value $\tau_G$ is the set of the $\sigma_G$ with an entry $(\sigma, p)$ and $p \in G$ (@def:fnam-value).
- $M[G]$ is the set of the values of the names in $M$. It is countable and transitive, it has the ordinals of $M$, and it is the least transitive model of ZF that contains $M$ and $G$ (@thm:fnam-extension).
- $p \Vdash \varphi$ means that $\varphi$ is true in $M[G]$ for each generic $G$ with $p \in G$ (@def:fnam-forces). The relation $\Vdash^*$ speaks only about names and conditions (@def:fnam-star).
- What holds for a dense set of conditions below $p$ holds for $p$, and each condition has an extension that decides $\varphi$ (@lem:fnam-star-rules, @cor:fnam-rules).
- The forcing theorem: what is true in $M[G]$ is forced by some $p \in G$ (@thm:fnam-truth), and for each formula the relation $\Vdash$ is definable in $M$ (@thm:fnam-definability).
- $M[G]$ is a model of ZFC. For each finite list of axioms in $M[G]$, a finite list in $M$ is enough (@thm:fnam-zfc). A dense embedding does not change the extensions (@prop:fnam-dense-embedding).
- Names can be glued over an antichain (@lem:fnam-mixing). So a forced existence statement has one name as a witness (@lem:fnam-maximum), and each subset of $A \in M$ in $M[G]$ has a nice name (@prop:fnam-nice-names).
- A forcing argument proves: if ZFC is consistent, then ZFC with $\psi$ is consistent. It needs no model of ZFC (@thm:fnam-consistency).
- The conditions that force $\varphi$ form an element $\lVert \varphi \rVert$ of the completion, and the logical signs become the operations of the algebra (@def:fnam-boolean-value, @prop:fnam-boolean-rules).
- For finite posets, finite names and bounded formulas a program computes values and the forcing relation (@alg:fnam-evaluate, @alg:fnam-force).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M^{\mathbb{P}}$ | the class of the $\mathbb{P}$-names in $M$ | @sec:fnam-names |
| $\operatorname{level}(\tau)$ | the number of steps of the recursion for the name $\tau$, an ordinal | @sec:fnam-names |
| $\tau_G$ | the value of the name $\tau$ for the filter $G$ | @sec:fnam-names |
| $M[G]$ | the generic extension of $M$ by $G$ | @sec:fnam-names |
| $\check{x}$ | the canonical name of $x$ | @sec:fnam-names |
| $\dot{G}$ | the name of the generic filter | @sec:fnam-names |
| $\operatorname{up}(\sigma, \tau)$, $\operatorname{op}(\sigma, \tau)$ | names for the pair and the ordered pair of the values | @sec:fnam-names |
| $p \Vdash \varphi$ | the condition $p$ forces $\varphi$ | @sec:fnam-forcing |
| $p \Vdash^* \varphi$ | the relation defined in $M$ with names and conditions only | @sec:fnam-star |
| $\lVert \varphi \rVert$ | the Boolean value of $\varphi$ | @sec:fnam-metatheory |
