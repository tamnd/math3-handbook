---
title: Summary
---

- The deletion method chooses a random object with a few bad parts on average, and then changes the object to remove them. The mean of the bad parts bounds the cost of the change.
- Deleting one vertex from each monochromatic $k$-set of a random coloring gives $R(k, k) > n - \binom{n}{k} 2^{1 - \binom{k}{2}}$ for every $n$, and so $R(k, k) > (1 + o(1)) k \, 2^{k/2} / e$. This is a factor $\sqrt{2}$ better than the first moment method.
- A random set with $p = 1/d$, with one end of each inner edge deleted, gives $\alpha(G) \ge n/(2d)$. The bound of Caro and Wei is better, but the proof by deletion extends to hypergraphs.
- The mean number of cycles of length $\ell$ in $G(n, p)$ is $n^{\underline{\ell}} \, p^\ell / (2 \ell)$. Deleting the short cycles gives Erdős's theorem on girth and graphs of girth more than $g$ with about $n^{1 + 1/(g - 1)}/6$ edges.
- A random set with $p = \ln(\delta + 1)/(\delta + 1)$ and a repair step give $\gamma(G) \le n (1 + \ln(\delta + 1))/(\delta + 1)$. The greedy method meets this bound up to one vertex, and the bound is sharp up to a factor $1 + o(1)$.
- Euler's formula gives $\operatorname{cr}(G) \ge m - 3n + 6$. Applied to a random induced subgraph, it gives the crossing lemma $\operatorname{cr}(G) \ge m^3 / (64 n^2)$ for $m \ge 4n$. The crossing lemma gives the bound $4 (\lvert P \rvert \lvert L \rvert)^{2/3} + 4 \lvert P \rvert + \lvert L \rvert$ for the incidences of points and lines, which is sharp up to a constant factor.
- Random words with the deletion of close pairs give a binary code of length $n$ with minimum distance $d$ and at least $2^{n - 1} / V(n, d - 1)$ words.
- Deletion gives $R(3, k) \ge c (k / \ln k)^{3/2}$, while the truth is of the order $k^2 / \ln k$. The method pays for each bad event, and the local lemma of Chapter 5 does better when the bad events are almost independent.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\gamma(G)$ | the domination number of a graph $G$, the least size of a dominating set | @sec:altr-dominating |
| $\operatorname{cr}(G)$ | the crossing number of a graph $G$, the least number of crossings in a good drawing of $G$ | @sec:altr-crossing |
| $H(n)$ | the number of crossings of Hill's drawings of $K_n$, about $n^4/64$ | @sec:altr-crossing |
| $I(P, L)$ | the number of incidences between a set $P$ of points and a set $L$ of lines or curves | @sec:altr-crossing |
| $V(n, r)$ | the number of words in $\{0, 1\}^n$ at Hamming distance at most $r$ from a fixed word | @sec:altr-codes |
