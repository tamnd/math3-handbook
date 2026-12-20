---
title: The continuum hypothesis
---

F1 stated the continuum hypothesis in words (@rem:card-continuum-hypothesis). With the alephs, we write it and its general form as equations.

::: definition def:cof-ch (Continuum hypothesis)
The **continuum hypothesis**, $\mathsf{CH}$, is the statement $2^{\aleph_0} = \aleph_1$.
:::

::: lean def:cof-ch
:::

::: definition def:cof-gch (Generalized continuum hypothesis)
The **generalized continuum hypothesis**, $\mathsf{GCH}$, is the statement that $2^\kappa = \kappa^+$ for each infinite cardinal $\kappa$. Equivalently, $2^{\aleph_\alpha} = \aleph_{\alpha + 1}$ for each ordinal $\alpha$.
:::

::: lean def:cof-gch
:::

By @prop:crd-continuum, $2^{\aleph_0}$ is the cardinal of $\mathbb{R}$. A set of reals has size at most $2^{\aleph_0}$. So under $\mathsf{CH}$, each set of reals is countable or has size $\aleph_1 = |\mathbb{R}|$.

## What ZFC proves

For infinite cardinals $\kappa$ and $\lambda$, ZFC proves three facts about the function $\kappa \mapsto 2^\kappa$:

1. $\kappa < 2^\kappa$, by Cantor's theorem (@prop:cof-cantor-special);
2. if $\kappa \le \lambda$, then $2^\kappa \le 2^\lambda$;
3. $\operatorname{cf} 2^\kappa > \kappa$, by @cor:cof-cof-power.

For a singular $\kappa$, ZFC proves more about $2^\kappa$, and we do not treat that case. Gödel showed that ZFC does not refute $\mathsf{CH}$, if ZFC is consistent [@godel1938]. Cohen showed with forcing that ZFC does not prove $\mathsf{CH}$ [@cohen1963]. F9 builds such models with forcing. For the regular cardinals, Easton showed that facts 2 and 3 are all that ZFC proves.

::: remark rem:cof-easton (Easton's theorem)
Let $F$ be a function, given by a formula, from the regular cardinals to the cardinals, with two properties: if $\kappa \le \lambda$, then $F(\kappa) \le F(\lambda)$, and $\operatorname{cf} F(\kappa) > \kappa$. If ZFC is consistent, then ZFC has a model in which $2^\kappa = F(\kappa)$ for each regular $\kappa$. Easton proved this with forcing [@easton1970]. We state the theorem only, and do not prove it.
:::

For $\kappa = \aleph_0$, Easton's theorem says that $2^{\aleph_0}$ can be any cardinal of uncountable cofinality. So it can be $\aleph_1$, $\aleph_2$, $\aleph_{\omega + 1}$ or $\aleph_{\omega_1}$, but not $\aleph_\omega$. @fig:cof-continuum-options shows the alephs that ZFC allows, and @fig:cof-easton shows a function that meets Easton's conditions.

::: figure fig:cof-continuum-options {fig=f3-cof-continuum-options width=0.9}
The values that ZFC allows for $2^{\aleph_0}$. The alephs of cofinality $\omega$, such as $\aleph_\omega$ and $\aleph_{\omega \cdot 2}$, are struck out by @cor:cof-cof-power. Each other aleph from $\aleph_1$ on is the value of $2^{\aleph_0}$ in some model of ZFC.
:::

::: figure fig:cof-easton {fig=f3-cof-easton width=0.55}
A function on the regular cardinals $\aleph_0, \dots, \aleph_4$ that meets Easton's conditions: $2^{\aleph_0} = 2^{\aleph_1} = \aleph_2$, $2^{\aleph_2} = 2^{\aleph_3} = \aleph_5$ and $2^{\aleph_4} = \aleph_7$. The values never decrease, and each is a successor aleph above $\kappa$, so its cofinality is above $\kappa$. The dashed line is $\kappa^+$, the least value.
:::

::: check chk:cof-continuum
1. Does $\mathsf{GCH}$ imply $\mathsf{CH}$?
2. Which of these meet Easton's conditions: $F(\aleph_n) = \aleph_{n + 2}$ for each $n$; $F(\aleph_0) = \aleph_5$ and $F(\aleph_1) = \aleph_3$?
3. What is $2^{\aleph_\omega}$ under $\mathsf{GCH}$?
:::
