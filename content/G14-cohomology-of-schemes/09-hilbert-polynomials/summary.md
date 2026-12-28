---
title: Summary
---

- For a coherent sheaf $\mathcal{F}$ on $\mathbb{P}^n_k$ the function $\chi(\mathcal{F}(m))$ is a polynomial $P_\mathcal{F}$ of degree $\dim\operatorname{Supp}\mathcal{F}$ (@thm:hpol-polynomial). For a closed subscheme $X$ it is equal to the Hilbert function for large $m$, and the difference is an alternating sum of dimensions of cohomology groups (@prop:hpol-agreement).
- A curve of degree $d$ has the polynomial $dm + 1 - p_a$.
- For line bundles $\mathcal{L}_1, \dots, \mathcal{L}_r$ on a proper scheme $\chi(\mathcal{F} \otimes \mathcal{L}_1^{z_1} \otimes \dots \otimes \mathcal{L}_r^{z_r})$ is a polynomial in $z_1, \dots, z_r$ (@thm:hpol-snapper). Its coefficients give the intersection numbers (@prop:hpol-intersection).
- Over an integral Noetherian base a family in $\mathbb{P}^n$ is flat if and only if all fibres have the same Hilbert polynomial (@thm:hpol-flat). So a limit is correct as soon as its polynomial is right (@cor:hpol-limit).
- Each closed subscheme has a flat degeneration to the subscheme of its initial ideal, and the Hilbert polynomial counts standard monomials (@thm:hpol-initial).
- An integral curve of degree $d$ over an algebraically closed field has $p_a \leq \frac{(d-1)(d-2)}{2}$ (@thm:hpol-genus-bound).
- Macaulay's theorem lists all Hilbert polynomials (@thm:hpol-macaulay). The number of terms in his formula bounds the regularity (@thm:hpol-gotzmann). We state both without proof.
- For fixed $n$ and $P$ one number $m_0$ bounds the regularity of all $X \subseteq \mathbb{P}^n$ with $P_X = P$ (@thm:hpol-mumford). So all these $X$ are points of one Grassmannian (@cor:hpol-grassmannian).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P_\mathcal{F}$, $P_X$ | the Hilbert polynomial of $\mathcal{F}$ and of $\mathcal{O}_X$ | @sec:hpol-polynomial |
| $H_X$ | the Hilbert function of $X \subseteq \mathbb{P}^n_k$ | @sec:hpol-polynomial |
| $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F})$ | the intersection number of line bundles on $\mathcal{F}$ | @sec:hpol-snapper |
| $\operatorname{in}(I)$ | the initial ideal of $I$ for a monomial order | @sec:hpol-initial |
| $m_0(n, P)$ | a number for which the ideal sheaf of every closed subscheme of $\mathbb{P}^n$ with the Hilbert polynomial $P$ is $m_0(n, P)$-regular | @sec:hpol-bounded |
