---
title: "Serre duality"
---

Let $k$ be a field, and let $C$ be a plane curve of degree $4$ over $k$. For each integer $m$ we count the sections of $\mathcal{O}_C(m)$ and the dimension of $H^1(C, \mathcal{O}_C(m))$. We write these numbers in two rows (@fig:sdua-quartic). The second row is the first row, read from the right. Why?

::: figure fig:sdua-quartic {fig=g14-sdua-quartic width=0.95}
The numbers $h^0(\mathcal{O}_C(m))$ and $h^1(\mathcal{O}_C(m))$ of a plane curve of degree $4$. A half turn about the centre, which lies between $m = 0$ and $m = 1$, exchanges the rows.
:::

If $C$ is smooth, its canonical sheaf is $\mathcal{O}_C(1)$. So the picture says that $H^1(\mathcal{O}_C(m))$ has the dimension of $H^0(\omega_C \otimes \mathcal{O}_C(-m))$. This is no accident of dimensions. The two spaces are dual to each other, by a pairing that ends in one map $H^1(C, \omega_C) \to k$, the trace. And the curve $C$ need not be smooth. For four lines, or for one line that counts four times, the numbers are the same, although no canonical sheaf of differentials is there.

In this chapter we find what replaces the canonical sheaf. For a projective scheme $X$ of dimension $n$ we ask for a coherent sheaf $\omega^\circ_X$ such that $H^n(X, \mathcal{F})$ is dual to $\operatorname{Hom}(\mathcal{F}, \omega^\circ_X)$ for each coherent sheaf $\mathcal{F}$. Such a sheaf always exists. It rules the top degree. In the lower degrees the duality can fail, and it holds exactly when the local rings of $X$ satisfy an algebraic condition, the condition of Cohen and Macaulay.

First we build the tool that the lower degrees need, the groups $\operatorname{Ext}^i(\mathcal{F}, \mathcal{G})$ and the sheaves $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$. Then we prove duality for $\mathbb{P}^n$, and carry it to a closed subscheme $X \subseteq \mathbb{P}^N$. After that we compute $\omega^\circ_X$: for smooth schemes it is the canonical sheaf, and for complete intersections it is a twist of $\mathcal{O}_X$. For curves we find the trace map again, as a sum of residues.

## Goals

After this chapter you can:

- compute $\operatorname{Ext}$ groups of coherent sheaves from local $\operatorname{Ext}$ modules and from resolutions;
- state and prove duality on $\mathbb{P}^n_k$ for all coherent sheaves;
- construct the dualizing sheaf of a projective scheme from an embedding, and prove that it does not depend on the embedding;
- decide with regular sequences or with $\operatorname{Ext}$ if a ring is Cohen-Macaulay;
- prove that duality in all degrees is the same as the Cohen-Macaulay condition, and deduce that ample divisors are connected;
- find the dualizing sheaf of a complete intersection, of a smooth scheme and of a singular curve;
- prove the residue theorem for curves in every characteristic, and use it to describe $H^1$ by principal parts.

