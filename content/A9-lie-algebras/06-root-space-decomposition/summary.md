---
title: Summary
---

- A toral subalgebra of a semisimple $L$ over $\mathbb{C}$ consists of semisimple elements. It is abelian (@prop:rtsp-toral-abelian), and maximal ones are not $0$ (@lem:rtsp-toral-exists).
- Every $L$-module is the direct sum of its weight spaces for a toral subalgebra (@prop:rtsp-weight-decomposition), and $L_\alpha V_\mu \subseteq V_{\mu + \alpha}$ (@prop:rtsp-additive).
- A maximal toral subalgebra $H$ is its own centralizer (@thm:rtsp-centralizer). So it is a Cartan subalgebra, and $\kappa$ is nondegenerate on $H$ (@cor:rtsp-form-on-h).
- $L = H \oplus \bigoplus_{\alpha \in \Phi} L_\alpha$, and $\kappa$ pairs $L_\alpha$ only with $L_{-\alpha}$ (@prop:rtsp-decomposition).
- Each root $\alpha$ has a triple $e_\alpha, h_\alpha, f_\alpha$ and a copy of $\mathfrak{sl}_2$ (@thm:rtsp-sl2-of-root). Root spaces have dimension $1$, and the only multiples of $\alpha$ in $\Phi$ are $\pm\alpha$ (@thm:rtsp-dim-one).
- The string of $\beta$ along $\alpha$ has no gaps, $\beta(h_\alpha) = r - q$, and $[L_\alpha, L_\beta] = L_{\alpha + \beta}$ when $\alpha + \beta$ is a root (@prop:rtsp-string).
- The real span $E$ of the roots is a Euclidean space of real dimension $\dim_{\mathbb{C}} H$, and the reflections in the roots map $\Phi$ to $\Phi$ (@thm:rtsp-euclidean).
- The roots of $\mathfrak{sl}_{n+1}$, $\mathfrak{so}_{2n+1}$, $\mathfrak{sp}_{2n}$ and $\mathfrak{so}_{2n}$ are in the table of @prop:rtsp-classical-roots.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varepsilon_i$ | the function that gives the $i$-th entry of a diagonal matrix, a weight of the diagonal matrices | @sec:rtsp-weights |
| $V_\mu$ | the weight space of $\mu$ in a module $V$, for a toral subalgebra $H$ | @sec:rtsp-weights |
| $L_\alpha$ | the weight space of $\alpha$ in the adjoint module, the root space when $\alpha$ is a root | @sec:rtsp-weights |
| $C_L(K)$ | the centralizer of a subset $K$ of a Lie algebra $L$ | @sec:rtsp-cartan |
| $N_L(K)$ | the normalizer of a subalgebra $K$ of a Lie algebra $L$ | @sec:rtsp-cartan |
| $t_\lambda$ | the element of $H$ that represents a linear function $\lambda$ on $H$ under the Killing form | @sec:rtsp-cartan |
| $\Phi$ | the set of the roots of a semisimple Lie algebra with respect to $H$ | @sec:rtsp-decomposition |
| $h_\alpha$ | the coroot of a root $\alpha$, the multiple of $t_{\alpha}$ with $\alpha(h_{\alpha}) = 2$ | @sec:rtsp-sl2 |
| $S_\alpha$ | the copy of $\mathfrak{sl}_2$ that belongs to a root $\alpha$ | @sec:rtsp-sl2 |
| $\langle \beta, \alpha \rangle$ | the integer $\beta(h_{\alpha}) = 2(\beta, \alpha)/(\alpha, \alpha)$ for two roots | @sec:rtsp-euclidean |
| $E$ | the real span of the roots, with the inner product from the Killing form | @sec:rtsp-euclidean |
