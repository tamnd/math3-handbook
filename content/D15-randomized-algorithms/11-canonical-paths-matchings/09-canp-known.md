---
title: What is known
---

This section states results without proofs. Each sentence about the state of research is dated.

**The matching chain.** @thm:canp-monomer-dimer gives about $n m^2$ steps for a fixed activity. The paths themselves give $1/\gamma \le 2 n m \bar\lambda^2$, of the same order as the analysis of Jerrum and Sinclair. The crude count of at most $2^m$ matchings in $\pi_{\min}$ costs a factor $m/n$. A matching is a set of at most $n/2$ edges, so $|\mathcal{M}(G)| \le (m+1)^{n/2}$, and with this count the bound becomes about $n^2 m$ steps. Chen, Feng, Ju, Miao, Yin and Zhang prove that the Jerrum-Sinclair chain mixes in about $\Delta^2 m$ steps for every constant activity $\lambda > 0$, where $\Delta$ is the largest degree [@chenetal2025]. They combine canonical paths with local-to-global methods from high-dimensional expanders. For graphs of unbounded degree this improves the bound of about $n^2 m$ steps from the analysis of Jerrum and Sinclair and of Sinclair. We read only the abstract of this paper. The volume P14 treats the tools of this kind.

**Perfect matchings.** The method of this chapter counts perfect matchings when $q$ is polynomial, and @sec:canp-fails shows that $q$ can be exponential. Chapter 12 removes this obstacle for bipartite graphs with weights on the holes. For general graphs Jerrum called the question open in 2003 [@jerrum2003, Section 5.4], and Chapter 12 reports the claims of 2026 about it.

**Bases of matroids.** The spanning trees of a graph are the bases of its graphic matroid, and @exr:canp-trees routes them by canonical paths. For the bases of an arbitrary matroid, Mihail and Vazirani conjectured that the graph of the bases has edge expansion at least $1$. Anari, Liu, Oveis Gharan and Vinzant proved this conjecture, and so obtained a fully polynomial randomized approximation scheme for the bases of every matroid [@anarietal2019; @anarietal2024]. Their proof uses log-concave polynomials, not canonical paths. @exr:canp-mihail-vazirani checks the expansion on small examples.

**Common bases of two matroids.** The perfect matchings of a bipartite graph without isolated vertices are the common bases of two partition matroids on its edges. One matroid allows at most one edge at each vertex of $U$, and the other at each vertex of $W$. So counting common bases of two matroids contains the permanent of $0/1$ matrices. Three preprints of 2026 claim schemes for it. We read only their abstracts and first pages.

1. A preprint of OpenAI of 23 September 2026 claims a fully polynomial randomized approximation scheme for the common bases of two arbitrary matroids of the same rank, given by independence oracles [@openai2026matroids]. As of 2026-12-31 it is not refereed.
2. Chen and Liu claim the same result, with an extension to products of two measures on $\{0, 1\}^n$ under a curvature condition [@chenliu2026]. Their abstract says that models of OpenAI were used heavily to develop the ideas. As of 2026-12-31 the preprint is not refereed.
3. A preprint of OpenAI of 5 October 2026 extends the claim to the common integer bases of two polymatroids with capacities written in binary [@openai2026polymatroid]. As of 2026-12-31 it is not refereed.

**The switch chain.** A preprint of OpenAI of 25 September 2026 claims that the switch chain on the simple graphs with a given degree sequence mixes in polynomial time for every graphical degree sequence [@openai2026switch]. The claimed bound on the mixing time at the distance $\frac14$ is $2 n^8$, for a lazy form of the chain on $n$ vertices. As of 2026-12-31 this preprint is not refereed, and we read only its abstract and first page.

**What this chapter leaves out.** This chapter does not decide if the Broder chain is slow on $H_k$; @sec:canp-fails shows only that its stationary law is useless for counting there. Sharper path arguments for the Jerrum-Sinclair chain study the range of the encoding more closely, and Jerrum leaves such an improvement as an exercise [@jerrum2003, Exercise 5.17].
