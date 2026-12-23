---
title: Summary
---

- The quotient $\operatorname{ex}(n, \mathcal{H})/\binom{n}{k}$ does not increase with $n$, so the Turán density $\pi(\mathcal{H})$ exists, and each value $\operatorname{ex}(m, \mathcal{H})$ gives an upper bound for it (@prop:esst-density-exists).
- Supersaturation: a hypergraph with density at least $\pi(\mathcal{H}) + \varepsilon$ and $n$ large has at least $\delta n^{v(\mathcal{H})}$ copies of $\mathcal{H}$, with $\delta > 0$ that depends on $\mathcal{H}$ and $\varepsilon$ (@thm:esst-supersaturation).
- For large $n$ more than $n^{k - 1/t^{k-1}}$ edges force a complete $k$-partite hypergraph with $t$ vertices in each class (@thm:esst-erdos-partite). So $k$-partite hypergraphs have density 0.
- A blow-up has the same density as the hypergraph (@thm:esst-blowup). With Turán's theorem this gives the Erdős-Stone theorem (@thm:esst-erdos-stone), and $\pi(H) = 1 - 1/(\chi(H) - 1)$ for each graph $H$ with an edge.
- With $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ edges the parts can have size $c \log n$ (@thm:esst-log), and a random graph shows that the order $\log n$ is the best one (@prop:esst-log-sharp).
- The join of a $C_4$-free graph and a matching contains no octahedron, so $\operatorname{ex}(n, K_{2,2,2})$ is at least $\frac{n^2}{4}$ plus a constant times $n^{3/2}$ (@thm:esst-octahedron).
- For $K_4^{(3)}$ Turán's construction and de Caen's double count give $\frac{5}{9} \le \pi(K_4^{(3)}) \le \frac{2}{3}$ (@prop:esst-turan-construction and @thm:esst-decaen). The exact value is open.
- No $k$-uniform hypergraph has a Turán density strictly between 0 and $k!/k^k$ (@cor:esst-jump). For graphs every number in $[0, 1)$ is a jump. For $k \ge 3$ this is false, and it is open whether $\frac{2}{9}$ is a jump for $k = 3$.
- A search for one small $m$ and the average with rounding (@alg:esst-average) give $\pi(K_4^{(3)}) < 0.6260$ from $\operatorname{ex}(7, K_4^{(3)}) = 23$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{ex}(n, \mathcal{H})$ | the largest number of edges of an $\mathcal{H}$-free $k$-uniform hypergraph on $n$ vertices | @sec:esst-density |
| $\pi(\mathcal{H})$ | the Turán density of a hypergraph | @sec:esst-density |
| $K^{(k)}(t)$ | the complete $k$-partite hypergraph with $t$ vertices in each class | @sec:esst-partite |
| $\mathcal{H}(t)$ | the blow-up of $\mathcal{H}$ with $t$ copies of each vertex | @sec:esst-blowup |
| $K_{r+1}(t)$ | the complete multipartite graph with $r + 1$ parts of size $t$ | @sec:esst-opening |
| $K_s^{(k)}$ | the $k$-uniform hypergraph on $s$ vertices with all $k$-sets as edges | @sec:esst-tetrahedron |
