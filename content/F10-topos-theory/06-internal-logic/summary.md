---
title: Summary
---

- A formula in context $\vec{x}$ means a subobject of $[\![ \vec{x} ]\!]$. Connectives are the Heyting operations of $\operatorname{Sub}$, and $\exists$ and $\forall$ are the adjoints $\exists_\pi \dashv \pi^{-1} \dashv \forall_\pi$ (@def:intl-interpretation). Substitution is inverse image (@prop:intl-substitution).
- Truth at a stage $a \colon U \to X$ is local: it passes along arrows and glues along epis (@prop:intl-local). The clauses of Kripke and Joyal compute it, with covers for "or" and "there is" (@thm:intl-kripke-joyal). On a site the covers are covering sieves, and for presheaves only maximal sieves (@cor:intl-site-forcing).
- Sequents in context are derived by intuitionistic rules that record the variables, so a type can be empty (@def:intl-deduction). The rules are sound in each topos (@thm:intl-soundness).
- A topos is Boolean exactly when $\forall p \colon \Omega \, (p \vee \neg p)$ is valid (@prop:intl-excluded-middle). Excluded middle for sentences is weaker.
- Comprehension and extensionality hold (@prop:intl-comprehension). A total single-valued relation is the graph of an arrow (@thm:intl-unique-choice), and monos, epis and isomorphisms have their set-theoretic formulas (@prop:intl-mono-epi).
- The object of Dedekind reals uses two-sided cuts (@def:intl-dedekind-reals). It is the constant presheaf $\Delta \mathbb{R}$ for presheaves, and the sheaf of continuous real functions on a space (@thm:intl-dedekind-reals).
- In a Grothendieck topos the laws of the rational numbers that use only $\wedge$, $\vee$, $\exists$ and equations hold for $Q$ (@lem:intl-rationals). The order of $R_D$ is transitive, and a third number can be compared with two others (@lem:intl-real-order, @lem:intl-cotransitive).
- In $\mathsf{Sh}(\mathbb{R}^2)$ a cubic with varying coefficients has no root that varies continuously, so the intermediate value theorem fails (@prop:intl-ivt). The approximate form has an intuitionistic proof and holds in each Grothendieck topos (@prop:intl-approximate-ivt).
- In $\mathsf{Sh}(\mathbb{R})$ the field axiom for $R_D$ holds in the form $\neg \mathrm{inv}(x) \Rightarrow x = 0$ and fails in the forms with "or" and with $\neg (x = 0)$.
- External choice gives internal choice, and internal choice makes a topos Boolean (@thm:intl-diaconescu, @cor:intl-internal-choice). $G$-sets are Boolean without external choice, and countable choice fails in $\mathsf{Sh}(\mathbb{R})$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\vec{x} . \phi$ | a formula $\phi$ in the context $\vec{x}$ | @sec:intl-language |
| $[\![ \vec{x} . \phi ]\!]$ | the subobject of $[\![ \vec{x} ]\!]$ that the formula means | @sec:intl-language |
| $\forall_f$ | the right adjoint of $f^{-1}$ on subobjects | @sec:intl-language |
| $U \Vdash \phi(a)$ | the stage $a \colon U \to X$ forces $\phi$ | @sec:intl-kripke-joyal |
| $\phi \vdash_{\vec{x}} \psi$ | a sequent in the context $\vec{x}$ | @sec:intl-sequents |
| $\exists ! y \, \phi$ | there is exactly one $y$ with $\phi$ | @sec:intl-comprehension |
| $Q$ | the object of rationals of a topos with a natural numbers object | @sec:intl-reals |
| $R_D$ | the object of Dedekind real numbers | @sec:intl-reals |
| $\iota q$ | the real number of the rational $q$ | @sec:intl-analysis |
| $x \approx_\delta x'$ | $x$ and $x'$ lie in one rational interval of a length below $\delta$ | @sec:intl-analysis |
| $[\phi]$ | the largest open set on which $\phi$ holds, in $\mathsf{Sh}(X)$ | @sec:intl-reals |
