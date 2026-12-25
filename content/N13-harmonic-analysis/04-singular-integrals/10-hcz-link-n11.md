---
title: "Link: elliptic equations in N11"
---

This section shows how N11 uses the theorem of this chapter. Nothing later depends on it.

## Coefficients, domains and boundary values {#sec:hcz-n11-link link=N11}

The bound @eq:hcz-second-derivatives is for the equation $\Delta u = f$ on all of $\mathbb{R}^n$. N11 needs it for $L u = \sum_{i,j} a_{ij} \, \partial_i \partial_j u = f$, where the coefficients depend on $x$. Let $1 < p < \infty$, let $C = \lVert H \rVert_p^2$, and suppose that $|a_{ij}(x) - \delta_{ij}| \le \eta$ for all $x$, where $\delta_{ij}$ are the entries of the unit matrix. For $u \in \mathcal{S}(\mathbb{R}^n)$ let $D$ be the largest of the norms $\lVert \partial_i \partial_j u \rVert_p$. Since $\Delta u = Lu - \sum (a_{ij} - \delta_{ij}) \, \partial_i \partial_j u$,
$$ D \le C \lVert \Delta u \rVert_p \le C \lVert Lu \rVert_p + n^2 \eta \, C D . $$
If $n^2 \eta C \le \frac12$, then $D \le 2C \lVert Lu \rVert_p$. This is the first step of N11. If the $a_{ij}$ are continuous, they are almost constant on small balls, and a linear change of variables turns a constant positive matrix into the unit matrix. N11 joins such balls, and treats domains and boundary values. It takes the singular integrals from here.
