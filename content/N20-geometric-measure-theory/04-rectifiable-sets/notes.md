---
title: Notes
---

## History

Besicovitch studied the plane sets of finite length in three papers of 1928, 1938 and 1939 [@besicovitch1928a; @besicovitch1938; @besicovitch1939]. They have the split into two parts with different behavior, tangents and projections. Federer carried the theory to all dimensions in 1947 [@federer1947], and the projection theorem has both names.

Gołąb published his theorem on the length of limits in 1929 [@golab1929]. Eilenberg and Harrold studied continua of finite length in 1943 [@eilenbergharrold1943]. The proof in @sec:rcfb-continua uses the tangent lines and densities of this chapter.

Peter Jones related flatness at all scales to the length of a shortest curve in 1990 [@jones1990], and Okikiolu treated $\mathbb{R}^n$ in 1992 [@okikiolu1992]. David and Semmes built the quantitative theory [@davidsemmes1993]. The criterion of @thm:rcfb-azzam-tolsa appeared in 2015 [@tolsa2015; @azzamtolsa2015].

The short proof that almost all projections of a four-corner set are null sets is in the spirit of Peres, Simon and Solomyak [@peressimonsolomyak2003]. How fast the mean of $|p_\theta(F_k)|$ tends to $0$ is a harder question than the one we answered.

## Where it goes

Chapter 5 asks what the density says about a set. Later chapters use rectifiable sets as the carriers of currents, varifolds and the boundaries of sets of finite perimeter. The coarea formula of @sec:rcfb-area gives the slices there.

## Other books

[@mattila1995, Chapters 15 to 18] treats rectifiable sets, approximate tangent planes, densities and projections. The lectures [@simon1983a] use approximate tangent planes for varifolds. [@delellis2008] is a course on densities and rectifiable measures. [@ambrosiofuscopallara2000] uses rectifiable sets for functions of bounded variation. [@federer1969] is the most complete reference.

The library Mathlib [@mathlib2026] has the Hausdorff measure and the dimension of a Lipschitz image as `LipschitzWith.dimH_image_le`. We did not find rectifiable sets or approximate tangent planes there.
