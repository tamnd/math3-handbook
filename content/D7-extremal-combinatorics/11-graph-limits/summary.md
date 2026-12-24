---
title: Summary
---

- A graphon is a symmetric Borel function $W \colon [0, 1]^2 \to [0, 1]$ (@def:glim-graphon). Each graph $G$ is a graphon $W_G$ with the same homomorphism densities (@def:glim-hom-density, @prop:glim-step-density).
- The cut norm is the largest integral over a product of two sets, in absolute value (@def:glim-cut-norm). For step functions it is a finite maximum (@lem:glim-cut-functions). The cut distance takes the best rearrangement of the points (@def:glim-cut-distance).
- Counting lemma: $\lvert t(H, U) - t(H, W) \rvert \le e(H) \, \delta_\square(U, W)$ (@thm:glim-counting).
- Every sequence of graphons has a subsequence that converges in the cut distance (@thm:glim-compactness). The proof uses the weak regularity lemma (@lem:glim-weak) and a martingale of step functions.
- The W-random graphs $\mathbb{G}(n, W)$ converge to $W$ almost surely (@thm:glim-sampling). So every graphon is a limit of graphs.
- All densities converge if and only if the sequence converges in the cut distance. Two graphons with the same densities have cut distance 0 (@thm:glim-equivalence).
- A theorem on graphs with an $\varepsilon$ and a $\delta$ can be proved on a limit of counterexamples. Examples are the removal lemma (@thm:glim-removal) and stability for triangle-free graphs (@prop:glim-stability). Quasirandom graphs are the graphs with a constant limit (@prop:glim-quasirandom).
- A graph $H$ has the Sidorenko property if $t(H, W) \ge t(K_2, W)^{e(H)}$ for all graphons $W$ (@def:glim-sidorenko). Forests, even cycles and complete bipartite graphs have it (@prop:glim-sidorenko-basic), and so has every bipartite graph with a vertex that is adjacent to the whole other side (@thm:glim-cfs).
- Sidorenko's conjecture says that every bipartite graph has the property. The forcing conjecture says that for a bipartite graph with a cycle equality holds only for constants (@def:glim-forcing, @prop:glim-forcing). A preprint of September 2026, not refereed, claims that both conjectures are false (@sec:glim-status). For the 4-cycle equality holds only for constants (@exr:glim-c4-equality).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W_G$ | the graphon of the graph $G$ | @sec:glim-graphons |
| $t(H, W)$, $t(H, G)$ | the homomorphism density of $H$ in $W$ or in $G$ | @sec:glim-graphons |
| $d_W(x)$ | the degree of the point $x$ in $W$ | @sec:glim-graphons |
| $\lVert U \rVert_\square$ | the cut norm of $U$ | @sec:glim-cut-distance |
| $W^\varphi$ | the graphon $W$ after the rearrangement $\varphi$ | @sec:glim-cut-distance |
| $\delta_\square(U, W)$ | the cut distance of $U$ and $W$ | @sec:glim-cut-distance |
| $W_{\mathcal{P}}$ | the averages of $W$ over the blocks of the partition $\mathcal{P}$ | @sec:glim-compactness |
| $\mathbb{G}(n, W)$ | the W-random graph with $n$ vertices | @sec:glim-sampling |
| $m(x)$, $\kappa(y \mid x)$ | the density of an end of a random edge, and of the other end for given $x$ | @sec:glim-sidorenko |
