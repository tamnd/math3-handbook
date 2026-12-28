---
title: Summary
---

- $\operatorname{Ext}^i(\mathcal{F}, \mathcal{G})$ is a group and $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ is a sheaf. For coherent sheaves the stalks of the sheaf are $\operatorname{Ext}$ modules over the local rings (@cor:sdua-ext-coherent). The local-to-global spectral sequence joins the two (@thm:sdua-local-global), and after a large twist only the global sections count (@prop:sdua-ext-twist).
- On $P = \mathbb{P}^n_k$ the space $\operatorname{Ext}^i(\mathcal{F}, \omega_P)$ is dual to $H^{n-i}(P, \mathcal{F})$ for each coherent $\mathcal{F}$ (@thm:sdua-projective-space).
- Every projective scheme $X \subseteq \mathbb{P}^N_k$ of dimension $n$ has a dualizing sheaf, $\omega^\circ_X = \mathcal{E}xt^{N-n}(\mathcal{O}_X, \omega_P)$. It does not depend on the embedding (@thm:sdua-dualizing).
- A Noetherian local ring is Cohen-Macaulay if it has a regular sequence as long as its dimension. For a quotient $B$ of a regular local ring $A$ of dimension $N$ this means $\operatorname{Ext}^i_A(B, A) = 0$ for $i > N - \dim B$ (@thm:sdua-cm-ext).
- Regular rings, hypersurfaces in them and complete intersections are Cohen-Macaulay. Two planes that meet in one point are not (@prop:sdua-cm-rules, @ex:sdua-two-planes-depth).
- Duality holds in all degrees exactly if $X$ is Cohen-Macaulay and all components have the same dimension. Another form of the condition is $H^i(X, \mathcal{O}_X(-q)) = 0$ for $i < n$ and large $q$ (@thm:sdua-duality).
- On a normal projective scheme whose components have dimension at least $2$ the group $H^1(X, \mathcal{O}_X(-q))$ is $0$ for large $q$ (@cor:sdua-enriques-severi). So ample effective divisors are connected (@cor:sdua-connected).
- For a local complete intersection $\omega^\circ_X = \omega_P|_X \otimes \Lambda^r(\mathcal{I}/\mathcal{I}^2)^\vee$ (@thm:sdua-local-complete-intersection). For a smooth scheme it is the canonical sheaf (@cor:sdua-smooth), and for a complete intersection of type $(d_1, \dots, d_r)$ it is $\mathcal{O}_X(\sum d_i - N - 1)$.
- For a finite morphism $f : X \to Y$ of projective schemes of the same dimension $f_\ast\omega^\circ_X = \mathcal{H}om(f_\ast\mathcal{O}_X, \omega^\circ_Y)$ (@prop:sdua-finite).
- On a smooth projective curve $H^1$ is the space of principal parts modulo the rational sections. The trace $H^1(C, \Omega_C) \to k$ is the sum of the residues, and this sum is $0$ for each rational form (@prop:sdua-repartitions, @thm:sdua-residues).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G})$ | the derived functors of $\operatorname{Hom}(\mathcal{F}, -)$ on sheaves of modules | @sec:sdua-ext |
| $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ | the $\operatorname{Ext}$ sheaves, the derived functors of $\mathcal{H}om(\mathcal{F}, -)$ | @sec:sdua-ext |
| $V^\vee$ | the dual $\operatorname{Hom}_k(V, k)$ of a vector space | @sec:sdua-projective-space |
| $\omega^\circ_X$ | the dualizing sheaf of a projective scheme $X$ | @sec:sdua-dualizing |
| $\operatorname{tr}(\alpha)$ | the trace of a class $\alpha \in H^n(X, \omega^\circ_X)$, an element of $k$ | @sec:sdua-dualizing |
| $k(P)$ | the residue field at $P$, as a sheaf with the one stalk at $P$ | @sec:sdua-ext |
| $\Omega_K$ | the rational differential forms of a curve with the function field $K$ | @sec:sdua-residues |
| $\operatorname{Res}_P\omega$ | the residue of a rational form at a point | @sec:sdua-residues |
| $\operatorname{Tr}(\omega)$ | the trace of a form under a finite morphism of curves | @sec:sdua-residues |
| $f^!$ | the right adjoint of $Rf_\ast$ for a proper morphism $f$ | @sec:sdua-grothendieck |
