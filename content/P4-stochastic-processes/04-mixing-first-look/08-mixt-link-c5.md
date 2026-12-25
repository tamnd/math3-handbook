---
title: "Link: spectral clustering in C5"
---

This section compares the conductance of a chain with the conductance of vertex sets in C5. Nothing later depends on it.

## Cutting a graph in two {#sec:mixt-clustering-link link=C5}

C5 Chapter 9 looks for groups in data. It joins similar points by edges with weights $w_{ij} \ge 0$ and cuts the graph where few edges cross. For a set $S$ of vertices it defines the [[conductance]] (@def:spc-conductance)
$$ \varphi(S) = \frac{w(S, \bar S)}{\min(\operatorname{vol} S, \operatorname{vol} \bar S)} , \qquad \varphi(G) = \min_S \varphi(S) , $$
where $\operatorname{vol} S$ is the sum of the degrees $d_i = \sum_j w_{ij}$ in $S$. Let the graph be connected, with at least two vertices. The random walk on the graph steps from $i$ to $j$ with probability $w_{ij}/d_i$. It is reversible, with $\pi(i) = d_i/\operatorname{vol} V$. So $\pi(i) P(i, j) = w_{ij}/\operatorname{vol} V$, and for each set
$$ Q(S, \bar S) = \frac{w(S, \bar S)}{\operatorname{vol} V} , \qquad \frac{Q(S, \bar S)}{\min(\pi(S), \pi(\bar S))} = \varphi(S) . $$
Of the two sets $S$ and $\bar S$ one has at most half of the mass, and the flow is the same in both directions. So the minimum over the sets of mass at most $\frac12$ is the minimum over all sets, and $\Phi_* = \varphi(G)$ for this walk.

The gaps agree too. C5 uses the second eigenvalue $\lambda_2(L_{\mathrm{sym}})$ of the normalized Laplacian, whose entries are those of $I - A$ for the matrix $A$ of @eq:mixt-symmetrized. So $\lambda_2(L_{\mathrm{sym}}) = 1 - \lambda_2(P) = \gamma$. The inequality of C5,
$$ \tfrac12 \lambda_2(L_{\mathrm{sym}}) \le \varphi(G) \le \sqrt{2 \lambda_2(L_{\mathrm{sym}})} , $$
is @thm:spc-cheeger, and with these names it is @thm:mixt-cheeger, solved for the conductance.

The factors of 2 need care, since this chapter often takes the lazy walk. Its flow and its gap are both half as large: $\Phi_* = \frac12 \varphi(G)$ and $\gamma = \frac12 \lambda_2(L_{\mathrm{sym}})$. For the cube $\{0, 1\}^3$ C5 has $\varphi = \frac13$ and $\lambda_2 = \frac23$, and the lazy walk here has $\frac16$ and $\frac13$. For both walks the gap is twice the conductance.

The two chapters use one inequality in opposite directions.

| | C5 | this chapter |
| --- | --- | --- |
| given | a graph of data | a chain that somebody runs |
| wanted | a set with a small conductance | a proof that there is none, or a warning |
| small gap | good news: the graph has two groups | bad news: the chain is slow |
| proof of the hard half | gives the cut by a sweep (@alg:spc-sweep) | gives a bound on the gap |

The proof here is the same as there. The sets $A_u$ are the sets of the sweep, read off the second eigenvector by a threshold. So the eigenvector $f_2$ also finds the bottleneck of a chain when no picture shows it. For the two cliques $f_2$ is positive on one clique and negative on the other, and the cut at $0$ is the best set. For the target with two modes it is $0$ at the state $15$ and has different signs on the two sides.
