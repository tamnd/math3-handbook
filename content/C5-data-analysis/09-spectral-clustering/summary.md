---
title: Summary
---

- A similarity graph is a symmetric matrix $W \ge 0$ with zero diagonal. The $\varepsilon$-neighbourhood, $k$-nearest-neighbour and Gaussian graphs build it from data (@def:spc-similarity-graph, @alg:spc-graph). The graph decides what the later steps can see.
- The Laplacian $L = D - W$, the normalized Laplacian $L_{\mathrm{sym}}$ and the random walk Laplacian $L_{\mathrm{rw}}$ have the same quadratic form up to the change of variable $g = D^{-1/2} f$ (@def:spc-normalized-laplacian, @prop:spc-quadratic-forms). The last two have the same eigenvalues (@thm:spc-laplacians). The multiplicity of 0 is the number of components.
- The eigenvalues of $L_{\mathrm{sym}}$ lie in $[0, 2]$, and those of $L$ in $[0, 2 d_{\max}]$ (@prop:spc-spectrum-range).
- The ratio cut and the normalized cut penalize unbalanced splits (@def:spc-ratio-cut, @def:spc-normalized-cut). Their relaxations are solved by the second eigenvector of $L$ and of $L_{\mathrm{rw}}$ (@thm:spc-ratio-cut-relaxation, @thm:spc-ncut-relaxation).
- Spectral clustering maps each vertex to a row of $k$ eigenvectors of $L_{\mathrm{sym}}$, scaled to length 1, and runs k-means there (@def:spc-embedding, @alg:spc-njw). It finds the components of a graph exactly (@thm:spc-ideal).
- Near the ideal case the eigenvectors move by at most $\lVert E \rVert / \delta$ in the sine of the canonical angles, by Davis and Kahan (@thm:spc-perturbation).
- The conductance satisfies $\lambda_2 / 2 \le \varphi(G) \le \sqrt{2 \lambda_2}$, and the sweep cut of the second eigenvector finds a set with conductance at most $\sqrt{2 \lambda_2}$ (@def:spc-conductance, @thm:spc-cheeger, @alg:spc-sweep).
- The Lanczos method gives the few eigenvectors of a large sparse graph at the cost of a few hundred products with $L_{\mathrm{sym}}$.

## Symbols

| Symbol | Meaning | Section |
| ------ | ------ | --- |
| $W$ | the matrix of the weights $w_{ij}$ of a similarity graph | @sec:spc-graphs |
| $d_i$ | the degree of vertex $i$, the sum of the weights at $i$ | @sec:spc-graphs |
| $D$ | the diagonal matrix of the degrees | @sec:spc-graphs |
| $\operatorname{vol} A$ | the volume of a vertex set $A$, the sum of the degrees of its vertices | @sec:spc-graphs |
| $w(A, B)$ | the sum of the weights $w_{ij}$ with $i$ in $A$ and $j$ in $B$ | @sec:spc-graphs |
| $L_{\mathrm{sym}}$ | the normalized Laplacian $D^{-1/2} L D^{-1/2}$ | @sec:spc-laplacians |
| $L_{\mathrm{rw}}$ | the random walk Laplacian $D^{-1} L$ | @sec:spc-laplacians |
| $\lambda_j$ | the eigenvalues of a Laplacian, numbered from the least | @sec:spc-laplacians |
| $R(g)$ | the Rayleigh quotient $g^{\mathsf T} L g / g^{\mathsf T} D g$ | @sec:spc-laplacians |
| $\operatorname{RatioCut}(A_1, \dots, A_k)$ | the ratio cut, the sum of $w(A_j, \bar A_j) / \lvert A_j \rvert$ | @sec:spc-cuts |
| $\operatorname{Ncut}(A_1, \dots, A_k)$ | the normalized cut, the sum of $w(A_j, \bar A_j) / \operatorname{vol} A_j$ | @sec:spc-cuts |
| $t_i$ | the point of vertex $i$ in the spectral embedding | @sec:spc-algorithm |
| $E$ | the Laplacian of the weights between the groups | @sec:spc-perturbation |
| $\delta$ | the gap $\lambda_{k + 1}(L_0) - \lambda_k(L)$ | @sec:spc-perturbation |
| $\varphi(S)$ | the conductance of a vertex set $S$ | @sec:spc-cheeger |
| $\varphi(G)$ | the conductance of a graph, the least conductance of a set | @sec:spc-cheeger |
