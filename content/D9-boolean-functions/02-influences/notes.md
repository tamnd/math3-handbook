---
title: Notes
---

## History

The notes to Chapter 2 of [@odonnell2014] tell the story. The geneticist L. S. Penrose introduced the influence of a voter in 1946, and he saw that each influence of $\mathrm{Maj}_n$ is about $\sqrt{2/\pi} / \sqrt{n}$ [@penrose1946]. The lawyer J. Banzhaf found the idea again in 1965. He proved that the voting system of the Board of Nassau County in New York gave some towns zero influence, and he took the Board to court. So the influence is also called the Banzhaf index, the Penrose-Banzhaf index or the Banzhaf-Coleman index, after J. Coleman, who found it a third time.

In computer science, M. Ben-Or and N. Linial first studied influences in 1985. They also introduced the tribes function as a function with a large variance and small influences. The Fourier formulas for the influence may first be in the work of B. Chor and M. Geréb-Graus in 1987.

The total influence of a set is the size of its edge boundary, and combinatorics studied it long before. L. Harper gave the first proof of the edge isoperimetric inequality in 1964 [@harper1964]. M. Karpovsky in 1976 proposed $\mathbf{I}[f]$ as a measure of the complexity of $f$, and S. Hurst, D. Miller and J. Muzio gave the formula $\sum_S |S| \hat{f}(S)^2$ in 1982. The name of Poincaré comes from the theory of Markov chains: the inequality says that the graph $Q_n$ has the spectral gap $2$ (see the notes to Chapter 2 of [@odonnell2014]).

The notes to Chapter 8 of [@odonnell2014] give the history of @sec:infl-product. B. Efron and C. Stein proved $\operatorname{Var}(f) \le \mathbf{I}[f]$ for symmetric functions of independent variables [@efronstein1981]. J. M. Steele extended it to functions that are not symmetric [@steele1986].

## Where it goes

Chapter 4 adds noise to the inputs. There the total influence is the derivative of the noise stability at the correlation $1$. Chapter 7 proves the theorem of Kahn, Kalai and Linial: every Boolean function has some influence of at least a constant times $\operatorname{Var}(f) \ln n / n$. The variance of the tribes functions tends to $1$. So the tribes functions of @sec:infl-tribes are best possible up to the constant. Chapter 7 also proves the theorem of Friedgut: a function with a small total influence is close to a function of few coordinates. Chapter 8 uses the influences on product spaces of @sec:infl-product for biased bits in the formula of Margulis and Russo, and Chapter 9 uses them in the invariance principle.

## Other books

[@odonnell2014, Chapter 2] covers the influences, the inequality of Poincaré, the majority and the tribes. Its Sections 8.1 to 8.3 treat product spaces. [@garbansteif2014, Chapter I] introduces influences and noise sensitivity, and later chapters apply them to percolation. The first book and the lecture notes behind the second one are free on arXiv.

Mathlib has `DependsOn` for the statement that a function depends only on some coordinates. It has the box product `SimpleGraph.boxProd` of graphs, from which one can build $Q_n$. It also has `Real.negMulLog` for the function $-t \log t$ of @sec:infl-edges [@mathlib2026]. Influences, the inequality of Poincaré on the cube and the edge isoperimetric inequality are not in Mathlib.
