---
title: Summary
---

- The localization $S^{-1}A$ of any ring has the fractions $a/s$, with $a/s = b/t$ when $u(at - bs) = 0$ for some $u \in S$ (@def:lclz-localization). The kernel of the map $A \to S^{-1}A$ is the set of the elements killed by some $s \in S$, and $S^{-1}A$ is the universal ring in which the elements of $S$ become units (@thm:lclz-universal).
- The main cases are $A_f$, with $A_f \cong A[x]/(fx - 1)$ (@prop:lclz-away-quotient), and $A_{\mathfrak{p}}$ for a prime $\mathfrak{p}$. For example $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$ (@prop:lclz-z12).
- Every ideal of $S^{-1}A$ is extended, and the primes of $S^{-1}A$ match the primes of $A$ that miss $S$ (@thm:lclz-prime-correspondence). So $\operatorname{Spec} A_f$ is $D(f)$, and $\operatorname{Spec} A_{\mathfrak{p}}$ is the set of the primes inside $\mathfrak{p}$.
- The ring $A_{\mathfrak{p}}$ is local with maximal ideal $\mathfrak{p}A_{\mathfrak{p}}$ (@prop:lclz-local), and $\operatorname{ht}\mathfrak{p} = \dim A_{\mathfrak{p}}$ (@prop:lclz-height).
- Localization of modules is exact and commutes with finite sums, finite intersections, quotients and radicals (@prop:lclz-operations). Localizations of Noetherian rings are Noetherian (@prop:lclz-noetherian).
- Vanishing, injectivity, surjectivity, exactness and being reduced are local properties (@prop:lclz-exact-local, @prop:lclz-reduced-local). Being a domain, being Noetherian and being free are not.
- For a finitely generated module, $\operatorname{Supp} M = V(\operatorname{Ann}(M))$, a closed set (@thm:lclz-support). Supports add up along exact sequences (@prop:lclz-support-exact).
- Each prime has the residue field $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$, the field of fractions of $A/\mathfrak{p}$. The fibre of $\operatorname{Spec} B \to \operatorname{Spec} A$ over $\mathfrak{p}$ is the spectrum of $B \otimes_A k(\mathfrak{p})$ (@thm:lclz-fibre).
- By Nakayama's lemma, $M_{\mathfrak{p}}$ needs $\dim_{k(\mathfrak{p})} M_{\mathfrak{p}}/\mathfrak{p}M_{\mathfrak{p}}$ generators (@prop:lclz-generators). It needs at most $j$ exactly when $\operatorname{Fitt}_j(M) \not\subseteq \mathfrak{p}$ (@prop:lclz-fitting-generators).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S^{-1}A$ | the localization of a ring $A$ at a multiplicative set $S$ | @sec:lclz-opening |
| $A_f$ | the localization of $A$ at the powers of $f$ | @sec:lclz-examples |
| $A_{\mathfrak{p}}$ | the localization of $A$ at the complement of a prime $\mathfrak{p}$ | @sec:lclz-examples |
| $\operatorname{Supp} M$ | the support of a module $M$, the primes $\mathfrak{p}$ with $M_{\mathfrak{p}} \ne 0$ | @sec:lclz-support |
| $k(\mathfrak{p})$ | the residue field of a prime $\mathfrak{p}$, $A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$ | @sec:lclz-fibres |
