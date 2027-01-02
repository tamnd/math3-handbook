---
title: Notes
---

## History

Tychonoff showed in 1930 that the completely regular spaces are exactly the subspaces of cubes $[0, 1]^J$ [@tychonoff1930]. In 1937 Čech built the largest compactification as a closure in a cube, with the notation $\beta$ [@cech1937]. In the same year Stone built it with algebraic methods [@stone1937], and Pospíšil proved that $\beta \mathbb{N}$ has $2^{\mathfrak{c}}$ points [@pospisil1937]. Wallman built his compactification from closed ultrafilters in 1938 [@wallman1938]. Hewitt studied the ring $C(X)$ of continuous real functions and its link with $\beta X$ in 1948 [@hewitt1948]. Gillman and Jerison made zero sets and z-ultrafilters the main tool of their book of 1960 [@gillmanjerison1960], and Section 3.3 follows them.

Rudin proved in 1956 that under the continuum hypothesis $\mathbb{N}^*$ is not homogeneous [@rudin1956]. Gleason characterized the projective compact Hausdorff spaces in 1958 [@gleason1958]. Parovičenko's theorem appeared in 1963 [@parovicenko1963], and van Douwen and van Mill proved its converse in 1978 [@vandouwenvanmill1978]. Bellamy proved in 1971 that $H^*$ is indecomposable [@bellamy1971]. Shelah's model, in which each homeomorphism of $\mathbb{N}^*$ onto itself is trivial, is in his book of 1982 [@shelah1982].

## Where it goes

The next chapter uses Section 3.4 to prove that $\dim \beta X = \dim X$ for normal $X$. The chapter on indecomposable continua later in this volume builds metric examples to set beside Bellamy's $H^*$. The planned volume G43 Set-Theoretic Topology studies $\mathbb{N}^*$ under other axioms.

In Mathlib [@mathlib2026], `Mathlib/Topology/Compactification/StoneCech.lean` builds `StoneCech` from ultrafilters, with `stoneCechUnit`, `denseRange_stoneCechUnit`, `stoneCechExtend`, `stoneCechExtend_stoneCechUnit` and `continuous_stoneCechExtend`. `Mathlib/Topology/ExtremallyDisconnected.lean` has `ExtremallyDisconnected`, `CompactT2.Projective`, `StoneCech.projective` and Gleason's theorem `CompactT2.projective_iff_extremallyDisconnected`. Mathlib has no z-ultrafilters and no Wallman compactification. The Lean file of this chapter is to be Math3/G27/Ch03StoneCech.lean.

## Other books

Gillman and Jerison [@gillmanjerison1960] build $\beta X$ from z-ultrafilters and study it with the ring $C(X)$. Walker [@walker1974] gives a full account of $\beta X$ and of $\mathbb{N}^*$. Engelking [@engelking1989, Section 3.6] proves the main properties of $\beta X$.
