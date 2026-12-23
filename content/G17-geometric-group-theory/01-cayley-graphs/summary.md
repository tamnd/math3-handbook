---
title: Summary
---

- Two finite sets of generators of one group give word metrics whose ratio is bounded (@prop:wmet-change-generators). $\mathbb{Z}^2$ has $2n^2 + 2n + 1$ elements of length at most $n$, and $F_2$ has $2 \cdot 3^n - 1$ (@ex:wmet-first-balls).
- The Cayley graph with edges of length $1$ is a geodesic space, and $G$ acts on it by isometries (@prop:wmet-cayley-geodesic). A free and transitive action on the vertices recognizes it (@thm:wmet-sabidussi).
- One disc for each pair $(g, r)$ turns the Cayley graph into the Cayley complex, the universal cover of the presentation complex (@thm:wmet-cayley-complex).
- If a group is finitely presented, each finite set of generators has finitely many relators that are enough (@prop:wmet-fp-generators).
- The area of a word counts the relators that prove it to be $1$. In $\mathbb{Z}^2$ the word $x^ny^nx^{-n}y^{-n}$ has the area $n^2$ (@prop:wmet-area-square). The growth of the Dehn function belongs to the group (@prop:wmet-dehn-invariant).
- The word problem is solvable exactly if a computable function bounds the Dehn function (@thm:wmet-word-problem).
- Subgroups of finite index in finitely generated or finitely presented groups are again such groups (@thm:wmet-finite-index).
- In $H(\mathbb{Z})$ the length of $z^k$ grows like $\sqrt{k}$ (@prop:wmet-heisenberg-centre), and in $BS(1, 2)$ the element $a^{2^n}$ has length at most $2n + 1$. So both groups have distorted cyclic subgroups.
- The length in the lamplighter group is the number of lit lamps plus the shortest walk (@prop:wmet-lamplighter-length).
- Free groups and groups of integer matrices are residually finite (@prop:wmet-free-residual, @prop:wmet-integer-matrices). Finitely generated residually finite groups are Hopfian (@thm:wmet-malcev), and finitely presented ones have a solvable word problem (@thm:wmet-mckinsey).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lvert g \rvert$, $\lvert g \rvert_S$ | the word length of $g$ for the generators $S$ | @sec:wmet-length |
| $d(g, h)$ | the word metric, $\lvert g^{-1}h \rvert$ | @sec:wmet-length |
| $B(n)$ | the ball of radius $n$ about $1$ in a group | @sec:wmet-length |
| $b(n)$ | the number of elements of $B(n)$ | @sec:wmet-length |
| $\mathrm{Cay}(G, S)$ | the Cayley graph of $G$ and $S$, with edges of length $1$ | @sec:wmet-graph |
| $\operatorname{Area}(w)$ | the area of a word $w$ that names $1$ | @sec:wmet-dehn |
| $\delta(n)$ | the Dehn function of a finite presentation | @sec:wmet-dehn |
| $f \preceq g$ | $f(n) \le C g(Cn + C) + Cn + C$ for a constant $C$ and all $n$ | @sec:wmet-dehn |
| $H(\mathbb{Z})$ | the integer Heisenberg group, with $z = [x, y]$ | @sec:wmet-gallery |
| $\Delta(n)$ | the distortion of a subgroup | @sec:wmet-gallery |
| $L_2$ | the lamplighter group $\mathbb{Z}/2 \wr \mathbb{Z}$ | @sec:wmet-gallery |
| $BS(m, n)$ | the Baumslag-Solitar group $\langle a, t \mid ta^mt^{-1} = a^n \rangle$ | @sec:wmet-gallery |
