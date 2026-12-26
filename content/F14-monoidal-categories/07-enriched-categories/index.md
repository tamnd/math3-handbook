---
title: Enriched categories
---

You can compose a morphism $x \to y$ with a morphism $y \to z$. You can also add a distance from $x$ to $y$ and a distance from $y$ to $z$, and the sum is at least the distance from $x$ to $z$. The two pictures of @fig:enrc-two-readings have the same shape. Is this an accident?

::: figure fig:enrc-two-readings {fig=f14-enrc-two-readings width=0.95}
Two readings of one triangle. Left: composition of morphisms. With $2$ morphisms $x \to y$ and $3$ morphisms $y \to z$ there are $6$ pairs. Right: the triangle inequality for the distances $2$ and $3$. Their sum $5$ is at least the distance from $x$ to $z$.
:::

It is not. The rules of a category make sense if the sets $\operatorname{Hom}(x, y)$ are replaced by the objects of any monoidal category $\mathcal{V}$. For vector spaces we get the linear categories, for truth values the preorders, and for numbers with the sum the metric spaces without the rule of symmetry. We define functors and transformations for them, change the base $\mathcal{V}$, and prove the Yoneda lemma. The last section finds the Cauchy sequences of a metric space in a definition that speaks of adjoint pairs.

## Goals

After this chapter you can:

- define enriched categories, functors and transformations over sets, vector spaces, truth values and distances;
- say which statements need a braiding, a symmetry, an internal hom or limits, and change the base;
- compute with the internal hom $(v - u)^+$ of $[0, \infty]$, with cotensors and with weighted limits;
- prove the weak and the strong Yoneda lemma, and describe the completion of a metric space by adjoint pairs.

## Prerequisites

From F6 you need the [[yoneda-lemma|Yoneda lemma]] with @cor:yon-iso, limits, and from its Chapter 10 braidings (@def:mcc-braided), closed monoidal categories (@def:mcc-closed) and coherence (@thm:mcc-coherence). From Chapter 1 you need lax monoidal functors (@sec:mnct-functors) and graded spaces (@def:mnct-graded). Chapters 2 to 6 are not needed. For @sec:enrc-lawvere and @sec:enrc-cauchy you need metric spaces and the [[completion]] from N3 (@def:ms-metric-space, @def:cmpl-cauchy, @thm:cmpl-completion-exists).
