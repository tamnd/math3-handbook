---
title: Rectifiable sets
---

A bent wire, the skin of a soap bubble and a cloud of dust all have a size. For the first two we also know a direction at almost every point: the tangent line or the tangent plane. The dust has none. @fig:rcfb-opening shows a curve of infinite length and three steps of the construction of such a dust. This chapter asks for the sets that have both, a finite measure and a tangent plane at almost every point.

::: figure fig:rcfb-opening {fig=n20-rcfb-opening width=0.95}
(a) The fifth stage of the Koch curve. (b) to (d) The stages $F_1$, $F_2$ and $F_3$ of the four-corner set. The set $F$ has a length between $1.34$ and $1.42$, but it contains no arc.
:::

These are the rectifiable sets. They need not be smooth, closed or connected, and yet the area and coarea formulas hold on them.

## Goals

After this chapter you can:

- cover a rectifiable set by surfaces of class $C^1$, up to a null set;
- find approximate tangent planes, and prove that they exist almost everywhere;
- use the area formula and the coarea formula on a rectifiable set;
- show that a set or a measure is rectifiable from its tangent planes;
- split a set of finite measure into a rectifiable and a purely unrectifiable part;
- prove that almost all projections of the four-corner set are null sets;
- describe a compact connected set of finite length by one curve, and prove that length is lower semicontinuous on such sets;
- compute beta numbers, and state what they say about curves.

## Prerequisites

From N6: Hausdorff measure under Lipschitz maps and similarities (@prop:haus-lipschitz, @prop:haus-scaling), the dimension (@thm:haus-jump) and self-similar sets (@thm:haus-self-similar). Also from N6: inner regularity (@prop:rmk-inner-finite), points of density (@thm:ldiff-density), dominated convergence (@thm:mct-dominated) and the theorem of Radon and Nikodym (@thm:radn-radon-nikodym). One example uses independent digits (@prop:fub-independent-sequences), Markov's inequality (@prop:lint-markov) and the lemma of Borel and Cantelli (@prop:mct-borel-cantelli). From N3: intervals as images of connected sets (@cor:mcon-ivt), the Hausdorff distance (@def:cmap-hausdorff-distance, @thm:cmap-hausdorff-complete), compactness (@thm:cpt-sequential-equivalence), and the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli). Also from N3: the inverse and the implicit function theorem (@thm:bder-inverse-function, @thm:bder-implicit-function), and for an exercise the total variation (@def:bv-bounded-variation, @prop:bv-additive).

From Chapter 1: Hausdorff measure with its constant (@eq:hcov-hausdorff), weak-star limits (@def:hcov-weak-star, @prop:hcov-weak-limits, @thm:hcov-weak-compactness), the differentiation of measures (@thm:hcov-differentiation) and densities (@sec:hcov-densities, @thm:hcov-density-comparison, @cor:hcov-density-bounds). From Chapter 2: the extension of Lipschitz maps (@thm:lipf-kirszbraun), Rademacher's theorem (@thm:lipf-rademacher), the approximation by maps of class $C^1$ (@thm:lipf-lusin) and the derivative on a level set (@exr:lipf-level). From Chapter 3: Jacobians (@def:arco-jacobian), the area formula with its change of variables (@thm:arco-area, @cor:arco-change), the length of a Lipschitz curve (@prop:arco-surfaces), Eilenberg's inequality (@thm:arco-eilenberg) and the coarea formula (@thm:arco-coarea).

The measure $\mathcal{H}^s$ has the normalization of @def:hcov-hausdorff. We write $\mathbf{G}(n, m)$ for the set of the linear subspaces of $\mathbb{R}^n$ of dimension $m$, $P_T$ for the orthogonal projection onto $T$, and $T^\perp$ for the orthogonal complement. The measure $\mu \llcorner E$ is the restriction $A \mapsto \mu(A \cap E)$, and $\omega_m$ is the volume of the unit ball of $\mathbb{R}^m$. The Lebesgue measure of a set $A$ is $|A|$. The graph of $\varphi \colon U \to T^\perp$ with $U \subset T$ is the set of the points $u + \varphi(u)$.
