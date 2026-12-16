---
title: Summary
---

- A permutation group on a finite set $X$ is a set of permutations of $X$ that is closed under composition and inverses. The cyclic group $C_n$, the dihedral group $D_n$, the symmetric group $S_n$ and the 24 rotations of a cube are the main examples.
- A group $G$ acts on the colourings of $X$ by $g \cdot f = f \circ g^{-1}$. The orbits are the classes of colourings up to $G$. By the orbit-stabilizer theorem, $\lvert G \cdot y \rvert \cdot \lvert G_y \rvert = \lvert G \rvert$.
- Burnside's lemma: the number of orbits is the mean number of fixed points, $\frac{1}{\lvert G \rvert} \sum_g \operatorname{fix}(g)$. A colouring is fixed by $g$ exactly when it is constant on the cycles of $g$, so $g$ fixes $k^{c(g)}$ colourings with $k$ colours.
- There are $\frac{1}{n} \sum_{d \mid n} \varphi(d) \, k^{n/d}$ necklaces with $n$ beads in $k$ colours. The case of a prime $n$ gives Fermat's little theorem. Bracelets, the necklaces up to reflection as well, are counted with the cycles of the reflections.
- The cycle index $Z(G)$ is the mean of $p_1^{m_1(g)} \cdots p_n^{m_n(g)}$ over $g \in G$, where $m_j(g)$ is the number of cycles of length $j$. For $S_n$ it is $\sum_m p^m / z_m$, with $z_m = \prod_j j^{m_j} m_j!$.
- Pólya's theorem: the pattern inventory, which counts the classes of colourings by the number of points of each colour, is $Z(G)$ with $p_j = y_1^j + \dots + y_k^j$.
- The graphs on $n$ vertices up to isomorphism are the colourings of the pairs with two colours up to the pair group of $S_n$. The cycle type of a permutation on the pairs follows from its cycle type on the vertices, and the count is $\sum_m 2^{c(m)}/z_m$: $1, 2, 4, 11, 34, 156, \dots$.
- $\sum_n Z(S_n) t^n = \exp \bigl( \sum_k p_k t^k / k \bigr)$. With $p_k = B(x^k)$, $Z(S_j)$ counts the multisets of $j$ objects of a class, and the sum over $j$ is the multiset construction of Chapter 7. Multisets of exactly 3 and 4 radicals count the alcohols and the alkanes.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{fix}(g)$ | the number of points fixed by $g$ | @sec:pol-burnside |
| $Z(G)$ | the cycle index of a permutation group $G$ | @sec:pol-cycle-index |
| $p_k$ | the variable of the cycle index for the cycles of length $k$; in Pólya's theorem, the power sum $y_1^k + \dots + y_m^k$ | @sec:pol-cycle-index |
