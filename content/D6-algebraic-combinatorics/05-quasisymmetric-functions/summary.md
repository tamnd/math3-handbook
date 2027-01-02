---
title: Summary
---

- A quasisymmetric function has the same coefficient for all monomials with the same composition (@def:qsym-ring). The $M_\alpha$ and the $F_\alpha$ with $\alpha \vDash n$ are $\mathbb{Z}$-bases of $\operatorname{QSym}^n$ (@prop:qsym-bases), and the $M_\alpha$ multiply by overlapping shuffles (@prop:qsym-product).
- The P-partitions of a labeled poset have the generating function $\sum_w F_{n, \operatorname{Des}(w)}$ over the linear extensions (@thm:qsym-fundamental-lemma).
- The $F_\alpha$ multiply by shuffles of words (@thm:qsym-shuffle).
- $s_{\lambda/\mu} = \sum_T F_{n, \operatorname{Des}(T)}$ over the standard tableaux, by standardization (@thm:qsym-schur). So $K_{\lambda/\mu, \alpha}$ counts standard tableaux with $\operatorname{Des}(T) \subseteq D(\alpha)$ (@cor:qsym-kostka-descent).
- With $x_i = q^{i-1}$ (@prop:qsym-principal), the hook formula gives the generating function of the major index of standard tableaux (@thm:qsym-major-hook).
- Ribbon Schur functions are alternating sums of the $h_\beta$, and they count tableaux and permutations with a given descent set (@prop:qsym-ribbon).
- The chromatic symmetric function has an expansion in power sums and one with coefficients $\ge 0$ in the $F_\alpha$ (@thm:qsym-chromatic). For the incomparability graphs of $(\mathbf{3} + \mathbf{1})$-free posets its coefficients in the $e_\lambda$ are $\ge 0$ (@thm:qsym-stanley-stembridge).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\alpha \vDash n$ | $\alpha$ is a composition of $n$ | @sec:qsym-ring |
| $D(\alpha)$ | the set of the partial sums of $\alpha$ below $n$ | @sec:qsym-ring |
| $\operatorname{QSym}$, $\operatorname{QSym}^n$ | the quasisymmetric functions, those of degree $n$ | @sec:qsym-ring |
| $M_\alpha$ | the monomial quasisymmetric function | @sec:qsym-ring |
| $F_{n, D}$, $F_\alpha$ | the fundamental quasisymmetric function | @sec:qsym-ring |
| $\theta$ | a labeling of a poset | @sec:qsym-p-partitions |
| $K_{P, \theta}$ | the generating function of the $(P, \theta)$-partitions | @sec:qsym-p-partitions |
| $\mathcal{L}(P, \theta)$ | the words of the linear extensions of $P$ | @sec:qsym-p-partitions |
| $\operatorname{Sh}(u, v)$ | the shuffles of the words $u$ and $v$ | @sec:qsym-shuffle |
| $\operatorname{SYT}(\lambda/\mu)$ | the standard tableaux of shape $\lambda/\mu$ | @sec:qsym-schur |
| $\operatorname{Des}(T)$ | the descent set of a standard tableau | @sec:qsym-schur |
| $\operatorname{std}(U)$ | the standardization of a tableau $U$ | @sec:qsym-schur |
| $\operatorname{maj}(T)$ | the major index of a standard tableau $T$, the sum of its descents | @sec:qsym-major-index |
| $\operatorname{comaj}(T)$ | the sum of $n - j$ over the descents $j$ of $T$ | @sec:qsym-major-index |
| $R_\alpha$, $r_\alpha$ | the ribbon of $\alpha$ and its Schur function | @sec:qsym-ribbons |
| $\alpha \cdot \beta$, $\alpha \odot \beta$ | the concatenation and the near concatenation of two compositions | @sec:qsym-ribbons |
| $X_G$ | the chromatic symmetric function of $G$ | @sec:qsym-chromatic |
| $\lambda(S)$ | the partition of the component sizes of $(V, S)$ | @sec:qsym-chromatic |
| $P_o$ | the poset of an acyclic orientation $o$ | @sec:qsym-chromatic |
| $\operatorname{inc}(P)$ | the incomparability graph of $P$ | @sec:qsym-chromatic |
