---
title: The classical bases and the Hall inner product
---

Chapter 2 gave four bases of the ring $\Lambda$ of symmetric functions. This chapter puts a bilinear form on $\Lambda$, the Hall inner product, and with it the four bases fall into pairs. The bases $h_\lambda$ and $m_\lambda$ are dual to each other, and the power sums $p_\lambda$ are orthogonal. One series in two sets of variables, the Cauchy kernel, holds all of this. The form gives the adjoint of each multiplication, and it turns a count of graphs into a computation with power sums.

::: figure fig:hinn-tables {fig=d6-hinn-tables width=0.85}
Top: the four tables of integers $\ge 0$ with the row sums $2, 2$ and the column sums $2, 1, 1$. Bottom: their transposes, the four tables with the row sums $2, 1, 1$ and the column sums $2, 2$. Shaded cells hold an entry that is not $0$.
:::

## Goals

After this chapter you can:

- write $h_\lambda$ and $p_\lambda$ in the basis $m_\mu$, and count the coefficients as tables and as maps;
- compute the Hall inner product of two symmetric functions in the bases $h_\lambda$, $m_\lambda$ and $p_\lambda$;
- test with the Cauchy kernel whether two families of symmetric functions are dual bases;
- explain why $\Lambda^n$ has at most one orthonormal $\mathbb{Z}$-basis, up to order and signs;
- compute with the skewing operators $f^\perp$ and with a function of two sets of variables;
- count the regular graphs on $n$ labelled vertices by an inner product of symmetric functions.

## Prerequisites

From Chapter 2 you need the ring $\Lambda$ (@def:symf-ring), the bases $m_\lambda$, $e_\lambda$, $h_\lambda$ and $p_\lambda$ (@def:symf-monomial, @def:symf-complete, @def:symf-power-sum), the involution $\omega$ (@thm:symf-omega) and the numbers $z_\lambda$ (@prop:symf-power-expansions). From D1 you need [[formal-power-series|formal power series]] (@def:formal-power-series), their derivative (@prop:gf-derivative) and [[regular-graph|regular graphs]]. From D2 you need the rules for $\exp$ (@lem:smb-exp-log). From A2 you need [[bilinear-form|bilinear forms]], [[dual-basis|dual bases]] and the [[tensor-product|tensor product]] (@def:tp-tensor-product), and from A1 the meaning of [[positive-definite|positive definite]].
