---
title: Notes
---

## History

Frigyes Riesz introduced the spaces $L^p[a, b]$ in 1910, and he found their duals for $1 < p < \infty$ [@riesz1910]. He worked with the Lebesgue integral on $[a, b]$, before abstract measures and the Radon-Nikodym theorem. He wrote a functional through the function $F(x) = \varphi(\mathbf{1}_{[a, x]})$ and bounded its differences, as in @exr:refl-riesz1910. The proof of Section 6.2 with the Radon-Nikodym theorem came later. For $1 < p < \infty$ it works for each measure, $\sigma$-finite or not.

Eduard Helly solved in 1912 a moment problem on $C[a, b]$: find a functional with given values at given functions and a bound on its norm [@helly1912]. His condition has the form of condition 2 in @lem:refl-helly, with the roles of the space and its dual exchanged. Hans Hahn took up the same question in normed spaces in 1927 [@hahn1927]. In the same paper he called a space regular when the canonical embedding is onto, and this is the reflexive space of today. Banach's book of 1932 gives the duals of the classical spaces [@banach1932].

James A. Clarkson introduced uniformly convex spaces in 1936, and he proved that $L^p$ is uniformly convex for $1 < p < \infty$ [@clarkson1936]. David Milman proved in 1938 that each uniformly convex Banach space is regular [@milman1938]. B. J. Pettis gave another proof in 1939, independently [@pettis1939]. The proof in Section 6.5 compares a vector of the bidual with vectors of $X$ on finitely many functionals, by Helly's lemma.

Robert C. James built his space in 1951 [@james1951]. It answered the question whether a space isometric to its bidual is reflexive. In 1964 James proved that a Banach space is reflexive when each bounded functional attains its norm [@james1964]. Theophil H. Hildebrandt [@hildebrandt1934] and Grigorii Fichtenholz and Leonid Kantorovich [@fichtenholzkantorovich1934] described the dual of a space of bounded functions by finitely additive set functions in 1934. Kôsaku Yosida and Edwin Hewitt studied these set functions for a general measure in 1952 [@yosidahewitt1952]. The formula for the modulus of convexity with unit vectors is in [@goebelkirk1990].

## Where it goes

Chapter 7 studies the weak topologies. @eq:refl-helly-bidual says that the unit ball of $X$ is dense in the unit ball of $X^{**}$ for a weaker topology, and this is Goldstine's theorem. A Banach space is reflexive exactly when its closed unit ball is compact in the weak topology. So in a reflexive space each bounded sequence has a subsequence that converges weakly. This gives minimizers of convex functionals, and it gives a second proof of @prop:refl-attain. For example, an integral such as $\int_0^1 \big( |f'|^p + |f|^p \big)$ with a boundary condition has a minimizer in the space $W^{1,p}$ of @ex:refl-sobolev when $1 < p < \infty$. For $p = 1$ the same problem can fail to have a solution among absolutely continuous functions.

## Other books

[@folland1999, Section 6.2] finds the duals of $L^p$ by the Radon-Nikodym theorem, as in Section 6.2. [@brezis2011, Chapter 3] studies reflexive spaces and proves the Milman-Pettis theorem with the weak topologies. [@brezis2011, Chapter 4] proves that $L^p$ is reflexive by uniform convexity and then finds its dual, in the opposite order to this chapter. [@albiackalton2016] treats James's space and its bidual in detail.

In Mathlib [@mathlib2026], the canonical embedding is `NormedSpace.inclusionInDoubleDual`, and `NormedSpace.inclusionInDoubleDualLi` is the same map as a linear isometry, as in @exr:refl-lean. The bounded bilinear pairing of $L^p$ and $L^q$ is `ContinuousLinearMap.lpPairing`, and it gives the bound $\lVert \varphi_g \rVert \le \lVert g \rVert_q$. Uniformly convex spaces are the class `UniformConvexSpace`, and each inner product space is one. Mathlib has no statement that this pairing is onto the dual, no reflexive normed spaces and no Milman-Pettis theorem.
