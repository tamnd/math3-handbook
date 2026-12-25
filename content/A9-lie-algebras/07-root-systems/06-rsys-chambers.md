---
title: Weyl chambers
---

Different regular vectors can give the same base. We now see exactly when this happens.

## Regions between the mirrors

For $\alpha \in \Phi$ let $P_\alpha = \{v \in E : (v, \alpha) = 0\}$ be the mirror of $s_\alpha$. It is a hyperplane of $E$, and $P_{-\alpha} = P_\alpha$. A vector is regular exactly when it lies on none of the $P_\alpha$.

::: definition def:rsys-chamber (Weyl chamber) {lean="none: Mathlib has no Weyl chambers for root systems"}
Two regular vectors $\gamma, \gamma' \in E$ are on the same side of all mirrors if $(\gamma, \alpha)$ and $(\gamma', \alpha)$ have the same sign for every $\alpha \in \Phi$. This is an equivalence relation on the regular vectors, and its classes are the **Weyl chambers** of $\Phi$.
:::

The chambers are the connected parts of $E$ with the hyperplanes $P_\alpha$ removed. Indeed, if $\gamma$ and $\gamma'$ are in the same chamber, then for $0 \leq t \leq 1$ the number $((1 - t)\gamma + t\gamma', \alpha)$ has the same sign as $(\gamma, \alpha)$. So the segment from $\gamma$ to $\gamma'$ stays in the chamber. If they are in different chambers, then for some $\alpha$ the numbers $(\gamma, \alpha)$ and $(\gamma', \alpha)$ have different signs. On a continuous path from $\gamma$ to $\gamma'$ the inner product with $\alpha$ is continuous, so it is $0$ somewhere. The path meets $P_\alpha$.

## Chambers and bases

For a base $\Delta$ put
$$ C(\Delta) = \{v \in E : (v, \alpha) > 0 \text{ for all } \alpha \in \Delta\} . $$ {#eq:rsys-fundamental}

::: proposition prop:rsys-chambers-bases (Chambers and bases) {lean="none: needs Weyl chambers, which Mathlib does not have"}
Let $\Phi$ be a root system in $E$.

1. If $\gamma$ and $\gamma'$ lie in the same Weyl chamber, then $\Delta(\gamma) = \Delta(\gamma')$.
2. For every base $\Delta$, the set $C(\Delta)$ is a Weyl chamber.
3. The maps $C \mapsto \Delta(\gamma)$ with $\gamma \in C$, and $\Delta \mapsto C(\Delta)$, are inverse to each other. So they give a one-to-one correspondence between the Weyl chambers and the bases of $\Phi$.
:::

::: proof
1. By definition the numbers $(\gamma, \alpha)$ and $(\gamma', \alpha)$ have the same signs. So $\Phi^+(\gamma) = \Phi^+(\gamma')$, and the indecomposable elements are the same.

2. By @thm:rsys-base-exists there is a regular $\gamma$ with $\Delta = \Delta(\gamma)$ and $\Phi^+ = \Phi^+(\gamma)$. We show that $C(\Delta)$ is the chamber of $\gamma$. Let $v \in C(\Delta)$. Every positive root is a combination of $\Delta$ with coefficients $\geq 0$ that are not all $0$, so $(v, \beta) > 0$ for all $\beta \in \Phi^+$, and $(v, \beta) < 0$ for all $\beta \in \Phi^-$. So $v$ is regular and in the chamber of $\gamma$. Conversely, let $v$ be in the chamber of $\gamma$. For $\alpha \in \Delta$ we have $(\gamma, \alpha) > 0$, so $(v, \alpha) > 0$. So $v \in C(\Delta)$.

3. The first map does not depend on the choice of $\gamma \in C$, by part 1. Let $C$ be a chamber, $\gamma \in C$ and $\Delta = \Delta(\gamma)$. By the proof of part 2, $C(\Delta)$ is the chamber of $\gamma$, which is $C$. Now let $\Delta$ be a base. In the proof of part 2 we found $\gamma \in C(\Delta)$ with $\Delta(\gamma) = \Delta$. So the first map sends $C(\Delta)$ back to $\Delta$.
:::

If we fix a base $\Delta$, then $C(\Delta)$ is the fundamental chamber of $\Delta$ (@fig:rsys-chambers-a2). It is the set of solutions of $\ell$ strict inequalities, one for each simple root. The other positive roots give no new condition. Each of them is a sum of simple roots with coefficients $\geq 0$, so its inner product with $v$ is positive when those of the simple roots are.

::: figure fig:rsys-chambers-a2 {fig=a9-rsys-chambers-a2 width=0.58}
The six Weyl chambers of $A_2$. The fundamental chamber of the base $\alpha_1, \alpha_2$ is shaded. Its boundary lies on the mirrors of $\alpha_1$ and $\alpha_2$, and the root $\alpha_1 + \alpha_2$ points along its middle line.
:::

::: example ex:rsys-a2-sectors (Six sectors and six bases)
In @fig:rsys-chambers-a2 the root $\alpha_1$ has the direction $0^\circ$ and $\alpha_2$ has $120^\circ$. The mirrors have the directions $30^\circ$, $90^\circ$ and $150^\circ$. So the middle line of each sector points along a root, and we take this root as $\gamma$. The positive roots are $\gamma$ and its two neighbors, and $\gamma$ is their sum. So the neighbors are the base.

| Middle line | $\gamma$ | Base $\Delta(\gamma)$ |
| --- | --- | --- |
| $60^\circ$ | $\alpha_1 + \alpha_2$ | $\alpha_1$, $\alpha_2$ |
| $120^\circ$ | $\alpha_2$ | $\alpha_1 + \alpha_2$, $-\alpha_1$ |
| $180^\circ$ | $-\alpha_1$ | $\alpha_2$, $-\alpha_1 - \alpha_2$ |
| $240^\circ$ | $-\alpha_1 - \alpha_2$ | $-\alpha_1$, $-\alpha_2$ |
| $300^\circ$ | $-\alpha_2$ | $-\alpha_1 - \alpha_2$, $\alpha_1$ |
| $0^\circ$ | $\alpha_1$ | $-\alpha_2$, $\alpha_1 + \alpha_2$ |

From one row to the next we cross one mirror. The simple root of this mirror changes its sign.
:::

::: example ex:rsys-chambers-rank-two (Chambers in the plane)
The $2m$ roots of $R_m$ have $m$ mirrors, and $m$ lines through $0$ cut the plane into $2m$ sectors. So $A_1 \times A_1$ has $4$ chambers, $A_2$ has $6$, $B_2$ has $8$ and $G_2$ has $12$ (@fig:rsys-chambers-g2). The mirrors have directions that are multiples of $180^\circ/m$, up to one common turn, so each sector has the angle $180^\circ/m$. By @prop:rsys-chambers-bases these are also the numbers of bases.
:::

::: figure fig:rsys-chambers-g2 {fig=a9-rsys-chambers-g2 width=0.62}
The twelve Weyl chambers of $G_2$ between its six mirrors, each with the angle $30^\circ$. The fundamental chamber of $\alpha_1, \alpha_2$ is shaded.
:::

In rank $2$ there are as many chambers as roots. This is an accident of the plane. Take $A_3$, the root system of $\mathfrak{sl}_4$. Its $12$ roots are $\varepsilon_i - \varepsilon_j$ in the space of vectors of $\mathbb{R}^4$ with coordinate sum $0$ (Section 7.9). It has $24$ chambers. The mirror of $\varepsilon_i - \varepsilon_j$ is given by $v_i = v_j$. So a chamber is a set of vectors whose coordinates have a fixed order such as $v_2 > v_4 > v_1 > v_3$, and there are $4! = 24$ orders. Each order of the coordinates occurs in this space, since we can subtract the mean.

## Mirrors move chambers

A reflection $s_\alpha$ with $\alpha \in \Phi$ keeps the inner product and maps $\Phi$ to $\Phi$. So it maps regular vectors to regular vectors. It also keeps chambers together: if $\gamma$ and $\gamma'$ have the same signs against all roots, then $(s_\alpha\gamma, \beta) = (\gamma, s_\alpha\beta)$ and $(s_\alpha\gamma', \beta) = (\gamma', s_\alpha\beta)$ have the same sign for every root $\beta$. So $s_\alpha$ maps each chamber into a chamber. Since $s_\alpha^2 = 1$, it maps it onto that chamber. In the same way $s_\alpha(\Delta)$ is a base when $\Delta$ is a base.

In @fig:rsys-chambers-a2 the mirrors move the fundamental chamber to all six chambers, one after the other. Is this true in every root system, and can we count the chambers in this way? Chapter 8 answers both questions with the group that the reflections generate, and it explains the numbers $6$, $8$, $12$ and $24$.

::: check chk:rsys-chambers
1. For $B_2$ with the base $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2$, describe the fundamental chamber by inequalities and draw it.
2. Which base of $A_2$ belongs to the chamber opposite to the fundamental chamber?
3. How many chambers does a root system of rank $1$ have?
:::
