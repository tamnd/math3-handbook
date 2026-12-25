---
title: Normal ultrafilters
---

Fodor's lemma (@thm:club-fodor) says that a regressive function is constant on a stationary set. For a good ultrafilter on a measurable cardinal more is true: such a function is constant on a *large* set. This section finds such an ultrafilter and then uses it for a partition theorem.

## Functions below the identity

::: definition def:msbl-normal (Normal ultrafilter)
Let $\kappa$ be an uncountable cardinal. A **normal ultrafilter** on $\kappa$ is a nonprincipal $\kappa$-complete ultrafilter $U$ on $\kappa$ with this property: if $f : \kappa \to \kappa$ and $\{\alpha < \kappa : f(\alpha) < \alpha\} \in U$, then there is a $\gamma < \kappa$ with $\{\alpha < \kappa : f(\alpha) = \gamma\} \in U$.
:::

So "nonprincipal" and "$\kappa$-complete" are parts of the definition. If $f$ is regressive in the sense of @def:club-regressive, then $f(\alpha) < \alpha$ for all $\alpha > 0$, and this is a large set. @fig:msbl-normal shows what the definition asks for. The graph of $f$ is below the diagonal, and on a large set it is a horizontal line.

::: figure fig:msbl-normal {fig=f9-msbl-normal width=0.6}
A function $f$ below the identity. For a normal ultrafilter it takes one value $\gamma$ on a large set. The thick marks on the axis are points of this set.
:::

There is an equal form with sets in place of functions. Recall the [[diagonal-intersection]] of sets $X_\alpha \subseteq \kappa$: it is the set of all $\xi < \kappa$ such that $\xi \in X_\alpha$ for each $\alpha < \xi$.

::: proposition prop:msbl-diagonal (Normality and diagonal intersections)
Let $U$ be a nonprincipal $\kappa$-complete ultrafilter on an uncountable cardinal $\kappa$. Then $U$ is normal if and only if the diagonal intersection of each sequence $(X_\alpha)_{\alpha < \kappa}$ of sets in $U$ is in $U$.
:::

::: proof
Let $U$ be normal, let $X_\alpha \in U$ for each $\alpha < \kappa$, and let $X$ be the diagonal intersection. Suppose that $X \notin U$. For $\xi \notin X$ let $f(\xi)$ be the least $\alpha < \xi$ with $\xi \notin X_\alpha$. For $\xi \in X$ let $f(\xi) = 0$. Then $f(\xi) < \xi$ for all $\xi$ in the large set $\kappa \setminus X$. So there is a $\gamma$ such that $\{\xi : f(\xi) = \gamma\}$ is large. This set and $\kappa \setminus X$ have a large intersection, and it is disjoint from $X_\gamma$. So $X_\gamma \notin U$, a contradiction.

Conversely let $U$ be closed under diagonal intersections, and let $A = \{\alpha : f(\alpha) < \alpha\} \in U$. Suppose that no set $\{\alpha : f(\alpha) = \gamma\}$ is large. Then $X_\gamma = \{\alpha : f(\alpha) \ne \gamma\} \in U$ for each $\gamma < \kappa$. The diagonal intersection $X$ of these sets is large, so there is an $\alpha \in A \cap X$. For each $\gamma < \alpha$ we have $\alpha \in X_\gamma$, so $f(\alpha) \ne \gamma$. Hence $f(\alpha) \ge \alpha$, against $\alpha \in A$.
:::

An ultrafilter that comes from @def:msbl-measurable does not have to be normal (check question 1). But we can always repair it.

## Each measurable cardinal has a normal ultrafilter

Look at the functions $f : \kappa \to \kappa$. The constant functions are small. The identity is not small: it is above each constant function on a large set. The idea is to take a *least* function that is above all the constants, and to pretend that it is the identity.

::: theorem thm:msbl-normal (Normal ultrafilters exist)
Each measurable cardinal has a normal ultrafilter.
:::

::: proof
Let $U$ be a nonprincipal $\kappa$-complete ultrafilter on $\kappa$. For $f, g : \kappa \to \kappa$ we write $f <_U g$ if $\{\xi : f(\xi) < g(\xi)\} \in U$. By Section 10.1 there is no infinite sequence $f_0 >_U f_1 >_U f_2 >_U \dots$, since $U$ is countably complete.

*The function $h$.* Let $\mathcal{F}$ be the set of all $f : \kappa \to \kappa$ such that $\{\xi : f(\xi) > \gamma\} \in U$ for each $\gamma < \kappa$. The identity is in $\mathcal{F}$, since $\{\xi : \xi \le \gamma\}$ has fewer than $\kappa$ elements. So there is an $h \in \mathcal{F}$ such that no $g \in \mathcal{F}$ satisfies $g <_U h$. Otherwise we could choose an infinite decreasing sequence in $\mathcal{F}$, step by step.

*The ultrafilter $D$.* Let $D$ be the image of $U$ under $h$:
$$ D = \{X \subseteq \kappa : h^{-1}(X) \in U\} . $$ {#eq:msbl-image}
Preimages respect intersections and complements, so $D$ is a $\kappa$-complete ultrafilter on $\kappa$. For $\gamma < \kappa$ the set $h^{-1}(\{\gamma\})$ is disjoint from the large set $\{\xi : h(\xi) > \gamma\}$. So $\{\gamma\} \notin D$, and $D$ is nonprincipal.

*$D$ is normal.* Let $f : \kappa \to \kappa$ with $\{\alpha : f(\alpha) < \alpha\} \in D$. By the definition of $D$ this means that $\{\xi : f(h(\xi)) < h(\xi)\} \in U$, so $f \circ h <_U h$. By the choice of $h$ the function $f \circ h$ is not in $\mathcal{F}$. So there is a $\gamma < \kappa$ with $\{\xi : f(h(\xi)) \le \gamma\} \in U$, and this means that $\{\alpha : f(\alpha) \le \gamma\} \in D$. This set is the union of the sets $\{\alpha : f(\alpha) = \delta\}$ for $\delta \le \gamma$. These are fewer than $\kappa$ sets, so one of them is in $D$.
:::

The proof used $\kappa$-completeness in the last step, and countable completeness to find $h$. We shall see the function $h$ again. In Section 10.5 the ultrafilter $U$ gives an ultrapower of the universe, and there $h$ represents the ordinal $\kappa$.

How do the sets in a normal ultrafilter look? Let $C$ be a [[club-set|club]] in $\kappa$. Then $C$ is in each normal ultrafilter (@exr:msbl-club). So each set in a normal ultrafilter meets each club, and it is stationary.

## Homogeneous sets

For a set $A$ and a number $n$ let $[A]^n$ be the set of all subsets of $A$ with exactly $n$ elements, and let $[A]^{<\omega}$ be the set of all finite subsets of $A$. A *coloring* is a function on $[A]^n$ or $[A]^{<\omega}$, and its values are called colors. A set $H \subseteq A$ is *homogeneous* for a coloring of $[A]^n$ if all members of $[H]^n$ have the same color. Ramsey's theorem (@thm:club-ramsey) gives an infinite homogeneous set for pairs of natural numbers and finitely many colors.

Does an uncountable set have homogeneous sets that are uncountable? In general it does not, even for two colors.

::: example ex:msbl-sierpinski (A coloring of the pairs of countable ordinals)
Choose $\aleph_1$ different real numbers $r_\alpha$ for $\alpha < \omega_1$. For $\alpha < \beta < \omega_1$ color the pair $\{\alpha, \beta\}$ *white* if $r_\alpha < r_\beta$, and *black* if $r_\alpha > r_\beta$. So a white pair says that the two orders agree, and a black pair says that they do not. We claim that no uncountable $H \subseteq \omega_1$ is homogeneous.

Suppose that $H$ is uncountable and all its pairs are white. Then $\alpha \mapsto r_\alpha$ is increasing on $H$. For $\alpha \in H$ let $\alpha'$ be the next element of $H$. The open intervals $(r_\alpha, r_{\alpha'})$ for $\alpha \in H$ are not empty and pairwise disjoint. Each of them contains a rational number, and these numbers are different. So $H$ is countable, a contradiction. If all pairs are black, use the numbers $-r_\alpha$ in the same way.
:::

This coloring is from Wacław Sierpiński [@sierpinski1933]. It works for the pairs of any set of at most $2^{\aleph_0}$ ordinals. So a cardinal with a good partition property must be large. For a measurable cardinal the best property that we can hope for is true, and the homogeneous set is even in the ultrafilter.

::: theorem thm:msbl-rowbottom (Rowbottom)
Let $U$ be a normal ultrafilter on $\kappa$, and let $\gamma < \kappa$.

1. Let $n \ge 1$ and $F : [\kappa]^n \to \gamma$. Then there is a set $H \in U$ that is homogeneous for $F$.
2. Let $F : [\kappa]^{<\omega} \to \gamma$. Then there is a set $H \in U$ such that for each $n$ all members of $[H]^n$ have the same color. The color of a finite subset of $H$ depends only on the number of its elements.
:::

::: proof
This is the hardest proof of the section. You can skip it on a first reading.

*Part 1.* We use induction on $n$, for the fixed $U$ and all functions $F$. For $n = 1$ the function $F$ cuts $\kappa$ into at most $|\gamma|$ parts. This is less than $\kappa$, so one part is large.

Let the claim be true for $n$, and let $F : [\kappa]^{n + 1} \to \gamma$. For each $\alpha < \kappa$ define a coloring $F_\alpha$ of the sets $x \in [\kappa]^n$ by
$$ F_\alpha(x) = F(\{\alpha\} \cup x) \quad \text{if all elements of } x \text{ are above } \alpha, $$ {#eq:msbl-slice}
and $F_\alpha(x) = 0$ for the other $x$. By the induction hypothesis there is a set $H'_\alpha \in U$ that is homogeneous for $F_\alpha$. Let $H_\alpha = \{\xi \in H'_\alpha : \xi > \alpha\}$. This set is in $U$ as well. Let $c(\alpha)$ be the color that $F_\alpha$ has on $[H_\alpha]^n$.

The function $c : \kappa \to \gamma$ cuts $\kappa$ into fewer than $\kappa$ parts. So there are a color $c_0$ and a set $A \in U$ with $c(\alpha) = c_0$ for all $\alpha \in A$. Let $X$ be the diagonal intersection of the sets $H_\alpha$, and let $H = A \cap X$. By @prop:msbl-diagonal the set $H$ is in $U$.

We show that $H$ is homogeneous for $F$. Let $\alpha < \alpha_1 < \dots < \alpha_n$ be elements of $H$. For each $i$ we have $\alpha_i \in X$ and $\alpha < \alpha_i$, so $\alpha_i \in H_\alpha$. Hence
$$ F(\{\alpha, \alpha_1, \dots, \alpha_n\}) = F_\alpha(\{\alpha_1, \dots, \alpha_n\}) = c(\alpha) = c_0 , $$
since $\alpha \in A$.

*Part 2.* For each $n \ge 1$ part 1 gives a set $H_n \in U$ that is homogeneous for the restriction of $F$ to $[\kappa]^n$. Let $H = \bigcap_{n \ge 1} H_n$. Since $U$ is countably complete, $H \in U$. The case $n = 0$ is about the empty set only.
:::

@fig:msbl-rowbottom shows the step from points to pairs. For each $\alpha$ the ultrafilter chooses a large set $H_\alpha$ to the right of $\alpha$, on which $\alpha$ sees only one color. The diagonal intersection combines all these choices.

::: figure fig:msbl-rowbottom {fig=f9-msbl-rowbottom width=0.9}
A coloring of pairs made constant step by step. The row of $\alpha$ marks the points of $H_\alpha$, to which $\alpha$ has pairs of one color. A point $\beta$ of the diagonal intersection is marked in all rows of $\alpha < \beta$. In the last step we keep only the points whose rows have the same color.
:::

In $\mathbf{L}$ there are no such cardinals, as we shall see in Section 10.6. In fact a weaker partition property is enough there: an uncountable homogeneous set for each coloring as in part 2. This is how Frederick Rowbottom improved Scott's theorem [@rowbottom1971].

::: check chk:msbl-normal
1. Let $U$ be a normal ultrafilter on $\kappa$. Let $f(\alpha) = \alpha + 1$, and let $D$ be the image of $U$ under $f$. Show that $D$ is nonprincipal and $\kappa$-complete, and not normal. (Which function is regressive on a set in $D$?)
2. In the proof of @thm:msbl-normal, what is $h$ if $U$ is already normal?
3. Where does the proof of @thm:msbl-rowbottom fail for the coloring of @ex:msbl-sierpinski?
4. Can there be infinitely many colors in @thm:msbl-rowbottom? Can there be $\kappa$ colors?
:::
