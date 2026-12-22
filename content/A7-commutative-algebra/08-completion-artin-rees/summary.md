---
title: Summary
---

- The submodules $I^nM$ are neighbourhoods of $0$ in the $I$-adic topology of $M$. It is Hausdorff exactly when $\bigcap I^nM = 0$. All stable $I$-filtrations give this topology, and they differ by a bounded shift (@prop:acmp-same-topology).
- The completion $\hat{M} = \varprojlim M/I^nM$ consists of compatible sequences. The completion of $k[x]$ at $(x)$ is $k[[x]]$ (@prop:acmp-power-series), and that of $\mathbb{Z}$ at $(p)$ is $\mathbb{Z}_p$.
- If $I$ is finitely generated, then $\hat{M}$ is complete and $\hat{M}/I^n\hat{M} \cong M/I^nM$ (@prop:acmp-complete). The completion at a maximal ideal is a local ring with the same residue field (@prop:acmp-local).
- Over a Noetherian ring the Rees algebra is Noetherian (@prop:acmp-rees-noetherian). So for $N \subseteq M$ with $M$ finitely generated, $N \cap I^nM = I^{n-c}(N \cap I^cM)$ for all $n \ge c$ (@thm:acmp-artin-rees).
- Completion is exact on finitely generated modules over a Noetherian ring (@thm:acmp-exact), and there $\hat{A} \otimes_A M \cong \hat{M}$ (@prop:acmp-tensor).
- The completion of a Noetherian ring is Noetherian (@thm:acmp-noetherian), and so are power series rings over it (@cor:acmp-power-series).
- For $M$ finitely generated over a Noetherian ring, $\bigcap I^nM$ is killed by some $1 - r$ with $r \in I$. It is $0$ if $I$ lies in the Jacobson radical, and $\bigcap I^n = 0$ in a domain with $I \neq A$ (@thm:acmp-krull-intersection). So a Noetherian local ring embeds in its completion (@cor:acmp-embeds). Without the Noetherian hypothesis this can fail (@ex:acmp-roots-of-x).
- In a complete local ring a simple root modulo $\mathfrak{m}$ lifts to exactly one root (@prop:acmp-hensel). Newton's method doubles the number of correct digits in each step (@alg:acmp-newton).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{A}$, $\hat{M}$ | the $I$-adic completions of a ring and a module | @sec:acmp-completion |
| $\mathbb{Z}_p$ | the ring of $p$-adic integers | @sec:acmp-completion |
| $k[[x]]$ | the ring of power series over $k$ | @sec:acmp-completion |
| $A[[x_1, \dots, x_n]]$ | the ring of power series over a ring $A$ | @sec:acmp-noetherian |
| $A[It]$ | the Rees algebra of an ideal $I$ | @sec:acmp-artin-rees |
| $\operatorname{gr}_I(A)$ | the associated graded ring $\bigoplus I^n/I^{n+1}$ | @sec:acmp-noetherian |
| $\operatorname{in}(a)$ | the initial form of an element $a$ | @sec:acmp-noetherian |
