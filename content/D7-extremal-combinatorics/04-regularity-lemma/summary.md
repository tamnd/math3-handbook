---
title: Summary
---

- A pair $(A, B)$ is $\varepsilon$-regular if $\lvert d(X, Y) - d(A, B) \rvert \le \varepsilon$ for all $X \subseteq A$ and $Y \subseteq B$ that contain at least the share $\varepsilon$ of the vertices (@def:szrl-regular-pair).
- Parts of an $\varepsilon$-regular pair with at least the share $\alpha \ge \varepsilon$ of the vertices form a pair that is $\max \left( \frac{\varepsilon}{\alpha}, 2 \varepsilon \right)$-regular, and the density changes by at most $\varepsilon$ (@lem:szrl-slicing). Fewer than $\varepsilon \lvert A \rvert$ vertices of $A$ have too few neighbors in a large set $Y \subseteq B$, and fewer than $\varepsilon \lvert A \rvert$ have too many (@lem:szrl-degrees).
- The energy of a partition lies in $[0, 1]$ and does not fall under refinement (@lem:szrl-energy-pair). A partition into $k$ parts that is not $\varepsilon$-regular has a refinement into at most $k \, 2^{k+1}$ parts with an energy larger by more than $\varepsilon^5$ (@lem:szrl-energy-boost).
- Szemerédi's regularity lemma: each partition into at most $m_0$ parts has an $\varepsilon$-regular refinement with at most $M(\varepsilon, m_0)$ parts (@thm:szrl-regularity). There is a form with equal parts (@thm:szrl-equitable).
- The reduced graph keeps the regular pairs with a density of at least $\delta$. At most $\frac{\beta + \varepsilon + \delta}{2} n^2$ edges are lost, where each part has at most $\beta n$ vertices (@prop:szrl-cleaning).
- The proof gives a tower of twos with a height of about $\varepsilon^{-5}$ (@prop:szrl-tower). A tower is necessary, by theorems of Gowers and of Fox and Lovász that we only stated. For the half graph no partition into few parts has only regular pairs (@prop:szrl-half-graph).
- The weak regularity lemma needs at most $4^{1/\varepsilon^2}$ parts and gives all numbers $e(X, Y)$ with an error of at most $\varepsilon n^2$ (@thm:szrl-weak). A sum of at most $\frac{1}{\varepsilon^2}$ rectangles does the same (@prop:szrl-rectangles).
- For graphs with $2e(G_n) = pn^2 + o(n^2)$ five properties are equivalent: small discrepancy, the right numbers of all subgraphs, the right number of 4-cycles, the right numbers of common neighbors, and one large eigenvalue with all others $o(n)$ (@thm:szrl-quasirandom). Paley graphs have them (@prop:szrl-paley).
- The numbers of common neighbors show that a pair is regular, or give a witness with a weaker parameter (@prop:szrl-codegree-test). This makes the lemma an algorithm (@alg:szrl-partition).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e(A, B)$ | the number of pairs $(a, b)$ with $a \in A$, $b \in B$ that are edges | @sec:szrl-regular-pairs |
| $d(A, B)$ | the density of the pair $(A, B)$ | @sec:szrl-regular-pairs |
| $N(v)$ | the set of the neighbors of the vertex v | @sec:szrl-regular-pairs |
| $q(\mathcal{P})$ | the energy of a partition | @sec:szrl-energy |
| $t(j)$ | the tower function, $t(0) = 1$ and $t(j + 1) = 2^{t(j)}$ | @sec:szrl-regularity |
| $e_{\mathcal{P}}(X, Y)$ | the number $e(X, Y)$ that a partition predicts | @sec:szrl-weak |
| $\hom(H, G)$ | the number of maps from H to G that take edges to edges | @sec:szrl-quasirandom |
| $\sigma(A, B)$ | the sum of the deviations of the numbers of common neighbors | @sec:szrl-computing |
