---
title: Summary
---

- The rule of induction stops cut elimination, because its conclusion speaks about a variable and its premises do not. If the variable is a number, the induction becomes finitely many cuts (@sec:gent-opening).
- The theory $\mathsf{PA}(X)$ has a sign $X$ for an arbitrary set of numbers. It proves no new formula without $X$ (@prop:gent-substitution). The sentence $\mathrm{TI}_\sqsubset(X)$ says that $\sqsubset$ is well-founded (@prop:gent-ti-truth).
- In the infinite calculus the ω-rule takes the place of induction (@def:gent-omega-rule). Heights are ordinals. For sentences without $X$ the height says nothing, since each true one has a finite height (@thm:gent-omega-complete).
- Each theorem of $\mathsf{PA}(X)$ has an infinite derivation of a height $\omega + m$ with a finite cut rank (@thm:gent-embedding).
- One step of cut elimination lowers the cut rank by one and raises the height from $\alpha$ to $2^\alpha$ (@thm:gent-cut-elimination). So each theorem has a derivation without cuts of a height below $\varepsilon_0$ (@cor:gent-below-epsilon).
- A derivation without cuts of the height $\alpha$ reaches only places below $2^\alpha$ in an order (@thm:gent-boundedness). So the well-orders that $\mathsf{PA}(X)$ proves are shorter than $\varepsilon_0$ (@thm:gent-ordinal).
- By the jump, induction up to $\alpha$ for a more complicated formula gives induction up to $\omega^\alpha$ for a simple one (@lem:gent-jump). So $\mathsf{PA}$ proves transfinite induction up to each code (@thm:gent-lower), and its ordinal is $\varepsilon_0$ (@cor:gent-ordinal-of-pa).
- Infinite derivations have finite names. A primitive recursive function computes the last rule and the parts of a name, and the ordinals of the parts are smaller (@thm:gent-names).
- $\mathsf{PRA}$ proves that a proof of $0 = 1$ in $\mathsf{PA}$ would give a sequence of codes that falls for ever. So one descent principle implies $\mathrm{Con}_{\mathsf{PA}}$ (@thm:gent-consistency), and $\mathsf{PA}$ does not prove this principle if it is consistent (@cor:gent-not-provable).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{L}_A(X)$, $\mathsf{PA}(X)$ | arithmetic with the set variable $X$ | @sec:gent-pax |
| $(\mathbb{N}, M)$ | the natural numbers with $X(n)$ for $n \in M$ | @sec:gent-pax |
| $\mathrm{Prog}_\sqsubset(X)$, $\mathrm{TI}_\sqsubset(X)$ | $X$ is progressive for $\sqsubset$, and transfinite induction along $\sqsubset$ | @sec:gent-pax |
| $\prec_\alpha$ | the order of the codes below $\alpha$ | @sec:gent-pax |
| $\vdash^{\alpha}_{\rho} \Gamma$ | $\Gamma$ has a derivation of height at most $\alpha$ and cut rank at most $\rho$ | @sec:gent-omega-rule |
| $2_k$ | the tower of $k$ twos; $2_k(\alpha)$ has $\alpha$ on top | @sec:gent-elimination |
| $\lvert n \rvert$ | the place of $n$ in an order | @sec:gent-boundedness |
| $M_\gamma$ | the set of the numbers with a place below $\gamma$ | @sec:gent-boundedness |
| $A'(\xi)$ | the Gentzen jump of $A$ | @sec:gent-jump |
| $h[n]$ | the part number $n$ of the name $h$ | @sec:gent-names |
| $\operatorname{End}(h)$ | the last sequent of the name $h$ | @sec:gent-names |
| $o(h)$ | the ordinal of the name $h$ | @sec:gent-names |
| $c(h)$ | a bound for the cut rank of the name $h$ | @sec:gent-names |
| $\mathsf{I}_C^k(h)$ | the name after inversion for the part $k$ of $C$ | @sec:gent-names |
| $\mathsf{R}_C(h_0, h_1)$ | the name after the reduction of a cut on $C$ | @sec:gent-names |
| $\mathsf{E} h$ | the name after one elimination of cuts | @sec:gent-names |
