---
title: Other proofs and the cost in choice
---

Tychonoff's theorem has several proofs, and each one uses the axiom of choice. This section gives a second proof, by subbases, and then shows why no proof can avoid choice.

## The Alexander subbase lemma

To test compactness, we need all open covers. J. W. Alexander showed in 1939 that covers by the sets of a subbasis are sufficient [@alexander1939].

::: theorem thm:tych-alexander (Alexander subbase lemma)
Let $\mathcal{S}$ be a subbasis of the topology of $X$ (@def:tsp-subbasis). If each cover of $X$ by members of $\mathcal{S}$ has a finite subcover, then $X$ is compact.
:::

The proof uses Zorn's lemma (@thm:cho-zorn). Assume that $X$ is not compact. Among the open covers of $X$ with no finite subcover, Zorn's lemma gives a maximal one $\mathcal{C}$. The members of $\mathcal{C}$ that lie in $\mathcal{S}$ cannot cover $X$, and a point that they miss leads to a finite subcover of $\mathcal{C}$. @exr:tych-alexander-proof asks for the details.

The product topology has the subbasis of the sets $p_i^{-1}(U)$ with $U$ open in $X_i$. With this subbasis the lemma gives a second proof of @thm:tych-tychonoff.

::: proof (Second proof of @thm:tych-tychonoff)
Let $\mathcal{C}$ be a cover of $\prod_i X_i$ by subbasic sets. For each $i$, let $\mathcal{C}_i$ be the family of the open sets $U \subseteq X_i$ with $p_i^{-1}(U) \in \mathcal{C}$. Assume that no $\mathcal{C}_i$ covers $X_i$. Then choose, for each $i$, a point $x_i \in X_i$ in no member of $\mathcal{C}_i$. The point $x = (x_i)$ lies in no member of $\mathcal{C}$, which is false. So some $\mathcal{C}_i$ covers $X_i$. As $X_i$ is compact, finitely many members $U_1, \dots, U_n$ of $\mathcal{C}_i$ cover $X_i$, and then $p_i^{-1}(U_1), \dots, p_i^{-1}(U_n)$ cover the product. By @thm:tych-alexander the product is compact.
:::

::: lean thm:tych-alexander
:::

Here choice enters again twice: in Zorn's lemma, and in the choice of the points $x_i$.

A third proof uses nets. Each net has a universal subnet (@exr:fil-universal-subnet), and a space is compact exactly when each universal net in it converges. The image of a universal net under a map is universal, so its projection to each compact factor converges. By @lem:tych-projection and part 1 of @thm:fil-nets-filters, the universal net converges in the product. This is the proof with ultrafilters, written in the language of nets.

## Tychonoff's theorem implies the axiom of choice

In 1950 J. L. Kelley showed that the theorem cannot be proved without the axiom of choice [@kelley1950]. We work in ZF, the axioms of F3 without the axiom of choice.

::: theorem thm:tych-kelley (Kelley's theorem)
Assume that each product of compact spaces is compact. Then each family $(X_i)_{i \in I}$ of nonempty sets has a choice function.
:::

::: proof
Fix a point $\infty$ that lies in no $X_i$. Let $Y_i = X_i \cup \{ \infty \}$, and let the open sets of $Y_i$ be $\emptyset$, $\{ \infty \}$ and the sets with a finite complement. These sets form a topology. The space $Y_i$ is compact: in an open cover, a member that contains a point of $X_i$ has a finite complement, and finitely many more members cover it. The set $X_i$ is closed, since its complement $\{ \infty \}$ is open.

The product $Y = \prod_i Y_i$ is not empty without any choice, since it holds the point with all coordinates $\infty$. By assumption $Y$ is compact. The sets $F_i = p_i^{-1}(X_i)$ are closed in $Y$. They have the finite intersection property: for indices $i_1, \dots, i_n$, choose $x_k \in X_{i_k}$ for $k = 1, \dots, n$, which needs only finitely many choices. The point with the coordinates $x_k$ at $i_k$ and $\infty$ elsewhere lies in $F_{i_1} \cap \dots \cap F_{i_n}$. By @thm:tcpt-fip the intersection of all $F_i$ is not empty. A point $y$ of it has $y_i \in X_i$ for each $i$, so $i \mapsto y_i$ is a choice function.
:::

@fig:tych-kelley draws the spaces of the proof. Each closed set $F_i$ holds the points whose coordinate $i$ is a genuine choice, and their intersection holds the choice functions.

::: figure fig:tych-kelley {fig=g1-tych-kelley width=0.85}
Kelley's spaces $Y_i = X_i \cup \{ \infty \}$ for four indices, each set $X_i$ in its own row. The dashed path takes points of $X_1$ and $X_2$ and the point $\infty$ in the other rows: it lies in $F_1 \cap F_2$. The solid path takes a point of each $X_i$: it lies in all the sets $F_i$, and it is a choice function.
:::

The spaces $Y_i$ are not Hausdorff, since each open set that holds a point of $X_i$ meets each other one when $X_i$ is infinite. This is no accident. The case of Tychonoff's theorem for compact Hausdorff spaces is equivalent, in ZF, to the ultrafilter lemma, and the ultrafilter lemma does not imply the axiom of choice. We state these two facts without proof. The table gives the cost of each statement of this chapter.

| Statement | Principle it needs, in ZF |
| --- | --- |
| Finite products of compact spaces are compact | none |
| Products of compact Hausdorff spaces are compact | the ultrafilter lemma, and it is equivalent to it |
| Products of compact spaces are compact | the axiom of choice, and it is equivalent to it |
| Products of finite discrete spaces, such as $\{ 0, 1 \}^J$, are compact | the ultrafilter lemma |

::: check chk:tych-choice
1. In the second proof, where are the points $x_i$ chosen, and why is a choice needed?
2. In Kelley's proof, why do the choices of the points $x_k$ need no axiom of choice?
3. Show that the closed sets of Kelley's space $Y_i$ are $\emptyset$, $Y_i$, $X_i$ and the finite sets, so that each point of $Y_i$ is closed.
:::
