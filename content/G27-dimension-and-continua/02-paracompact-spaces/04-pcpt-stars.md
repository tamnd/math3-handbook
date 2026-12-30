---
title: Star refinements
---

A star refinement replaces a cover by one whose stars are small. A. H. Stone showed that this property characterizes the paracompact Hausdorff spaces among the $T_1$ spaces.

## Stars

::: definition def:pcpt-star (Star, barycentric refinement, star refinement) {lean="none: Mathlib has no stars of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $\mathcal{U}$ be a cover of a space $X$ and $A \subseteq X$. The star of $A$ in $\mathcal{U}$ is
$$ \operatorname{St}(A, \mathcal{U}) = \bigcup \{ U \in \mathcal{U} : U \cap A \ne \emptyset \} , $$
and $\operatorname{St}(x, \mathcal{U}) = \operatorname{St}(\{ x \}, \mathcal{U})$. Let $\mathcal{V}$ be a refinement of $\mathcal{U}$.

1. $\mathcal{V}$ is a **barycentric refinement** of $\mathcal{U}$ when the stars $\operatorname{St}(x, \mathcal{V})$ with $x \in X$ form a refinement of $\mathcal{U}$.
2. $\mathcal{V}$ is a **star refinement** of $\mathcal{U}$ when the stars $\operatorname{St}(V, \mathcal{V})$ with $V \in \mathcal{V}$ form a refinement of $\mathcal{U}$.
:::

The star of a point is the union of the members that contain it (@fig:pcpt-stars). The star of an open set in an open cover is open. Since $\operatorname{St}(x, \mathcal{V}) \subseteq \operatorname{St}(V, \mathcal{V})$ for each $V \ni x$, a star refinement is a barycentric refinement.

::: figure fig:pcpt-stars {fig=g27-pcpt-stars width=0.85}
A cover of a part of the plane by discs. The point $x$ lies in three discs, and its star $\operatorname{St}(x, \mathcal{V})$ is their union, shaded. The star of one disc $V$ is the union of the discs that meet $V$, outlined.
:::

::: example ex:pcpt-star-line (A star refinement on the line)
Let $\mathcal{U}$ be the cover of $\mathbb{R}$ by the intervals $(n - 1, n + 1)$ with $n \in \mathbb{Z}$, and $\mathcal{V}$ the cover by the intervals $(j/4, j/4 + 1/2)$ with $j \in \mathbb{Z}$. The members of $\mathcal{V}$ that meet $V = (a, a + 1/2)$ are those with left end $b \in (a - 1/2, a + 1/2)$, so $b$ runs from $a - 1/4$ to $a + 1/4$ in steps of $1/4$. Their union is
$$ \operatorname{St}(V, \mathcal{V}) = (a - 1/4, a + 3/4) , $$
an interval of length $1$. The closed interval $[a - 1/4, a + 3/4]$ contains an integer $n$, and then $(a - 1/4, a + 3/4) \subseteq (n - 1, n + 1)$. So $\mathcal{V}$ is a star refinement of $\mathcal{U}$. The cover by the intervals $(j/2, j/2 + 1)$ is not one: the star of $(0, 1)$ is $(-1/2, 3/2)$, of length $2$, and it lies in no member of $\mathcal{U}$.
:::

Two barycentric steps make one star step.

::: lemma lem:pcpt-bary-star (Two barycentric refinements) {lean="none: Mathlib has no stars of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
If $\mathcal{W}$ is a barycentric refinement of $\mathcal{V}$ and $\mathcal{V}$ is a barycentric refinement of $\mathcal{U}$, then $\mathcal{W}$ is a star refinement of $\mathcal{U}$.
:::

::: proof
Let $W_0 \in \mathcal{W}$ be nonempty, and fix $y \in W_0$. Let $W \in \mathcal{W}$ meet $W_0$, and choose $z \in W \cap W_0$. Both $W$ and $W_0$ contain $z$, so $W \cup W_0 \subseteq \operatorname{St}(z, \mathcal{W})$, and this star lies in some $V \in \mathcal{V}$. This $V$ contains $y$, so $W \subseteq V \subseteq \operatorname{St}(y, \mathcal{V})$. Hence $\operatorname{St}(W_0, \mathcal{W}) \subseteq \operatorname{St}(y, \mathcal{V})$, which lies in a member of $\mathcal{U}$.
:::

## Stone's theorem on star refinements

With @def:metz-paracompact a compact space is paracompact. An infinite set with the cofinite topology is compact and $T_1$, and not Hausdorff. A $T_1$ space in which each open cover has an open star refinement is Hausdorff, as the proof below shows. So the theorem must name the Hausdorff property in condition 1.

::: theorem thm:pcpt-stone-star (Stone's theorem on star refinements) {lean="none: Mathlib has no stars of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $X$ be a $T_1$ space. The following conditions are equivalent.

1. $X$ is paracompact and Hausdorff.
2. Each open cover of $X$ has an open barycentric refinement.
3. Each open cover of $X$ has an open star refinement.
:::

::: proof
*(1) ⇒ (2).* By @thm:metz-paracompact-normal the space $X$ is normal. Let $\mathcal{U}$ be an open cover, and let $(V_s)_{s \in S}$ be a locally finite open refinement. It is point-finite, so @prop:pcpt-shrinking gives an open shrinking, and the closures $F_s$ of its members are closed sets with $F_s \subseteq V_s$ that cover $X$. The family $(F_s)$ is locally finite. For $x \in X$ put
$$ W_x = \bigcap_{s : x \in F_s} V_s \ \setminus \bigcup_{s : x \notin F_s} F_s . $$
The intersection is finite and over a nonempty set of indices. The union is closed by @lem:metz-closure-union. So $W_x$ is open, and $x \in W_x$.

We show that $\{ W_x \}$ is a barycentric refinement of $\mathcal{U}$. Let $y \in X$, and choose $s$ with $y \in F_s$. If $y \in W_x$, then $y$ lies in no $F_t$ with $x \notin F_t$. Since $y \in F_s$, this gives $x \in F_s$, and so $W_x \subseteq V_s$. Hence $\operatorname{St}(y, \{ W_x \}) \subseteq V_s$, which lies in a member of $\mathcal{U}$.

*(2) ⇒ (3).* Apply (2) twice and use @lem:pcpt-bary-star.

*(3) ⇒ (1).* First, $X$ is normal. Let $A$ and $B$ be disjoint closed sets, and let $\mathcal{W}$ be an open star refinement of the open cover $\{ X \setminus A, X \setminus B \}$. The open sets $\operatorname{St}(A, \mathcal{W}) \supseteq A$ and $\operatorname{St}(B, \mathcal{W}) \supseteq B$ are disjoint. Otherwise some $W_1 \in \mathcal{W}$ meets $A$, some $W_2$ meets $B$, and $W_1$ meets $W_2$. Then $\operatorname{St}(W_1, \mathcal{W}) \supseteq W_1 \cup W_2$ meets both $A$ and $B$, so it lies in neither $X \setminus A$ nor $X \setminus B$. Points are closed, so $X$ is Hausdorff and regular.

By Michael's theorem (@thm:pcpt-michael) it now suffices to find a σ-discrete open refinement of each open cover $\mathcal{U}$. Index it as $(U_\alpha)_{\alpha < \kappa}$ by ordinals (@thm:cho-well-ordering). By (3) choose open covers $\mathcal{V}_1, \mathcal{V}_2, \dots$ such that $\mathcal{V}_1$ is a star refinement of $\mathcal{U}$ and each $\mathcal{V}_{n+1}$ is a star refinement of $\mathcal{V}_n$. Write $S_n(A) = \operatorname{St}(A, \mathcal{V}_n)$ and $S_n(x) = S_n(\{ x \})$. Three facts follow from the definitions:

1. $y \in S_n(x)$ exactly when $x \in S_n(y)$.
2. $S_{n+1}(S_{n+1}(x)) \subseteq S_n(x)$. The left side is the union of the stars $\operatorname{St}(W, \mathcal{V}_{n+1})$ over the members $W \ni x$ of $\mathcal{V}_{n+1}$. Each such star lies in a member of $\mathcal{V}_n$, and that member contains $x$.
3. $S_{n+1}(x) \subseteq S_n(x)$, and $S_1(x)$ lies in some $U_\alpha$.

For $x \in X$ let $\alpha(x)$ be the least $\alpha$ such that $S_m(x) \subseteq U_\alpha$ for some $m$. For $n \ge 1$ and $\alpha < \kappa$ let
$$ E_{\alpha, n} = \{ x : \alpha(x) = \alpha \text{ and } S_n(x) \subseteq U_\alpha \} , \qquad D_{\alpha, n} = \bigcup_{x \in E_{\alpha, n}} S_{n+3}(x) . $$
Each $D_{\alpha, n}$ is open, and $D_{\alpha, n} \subseteq U_\alpha$ by fact 3. Each $x$ lies in $E_{\alpha(x), n}$ for some $n$, so in $D_{\alpha(x), n}$. So the sets $D_{\alpha, n}$ form an open refinement of $\mathcal{U}$.

Fix $n$. We show that the family $(D_{\alpha, n})_{\alpha}$ is discrete: the open set $S_{n+3}(z)$ about any point $z$ meets $D_{\alpha, n}$ for at most one $\alpha$. Suppose it meets $S_{n+3}(x)$ and $S_{n+3}(y)$ with $x \in E_{\alpha, n}$, $y \in E_{\beta, n}$ and $\alpha < \beta$. By facts 1 and 2, $x$ and $y$ lie in $S_{n+3}(S_{n+3}(z)) \subseteq S_{n+2}(z)$. Then $z \in S_{n+2}(x)$, and $y \in S_{n+2}(S_{n+2}(x)) \subseteq S_{n+1}(x)$. Each member of $\mathcal{V}_{n+1}$ that contains $y$ meets $S_{n+1}(x)$, so
$$ S_{n+1}(y) \subseteq S_{n+1}(S_{n+1}(x)) \subseteq S_n(x) \subseteq U_\alpha . $$
This gives $\alpha(y) \le \alpha < \beta$, a contradiction. So the refinement is σ-discrete, and $X$ is paracompact.
:::

::: corollary cor:pcpt-sigma-discrete (σ-discrete refinements) {lean="none: Mathlib has no σ-discrete families; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Each open cover of a paracompact Hausdorff space has a σ-discrete open refinement.
:::

::: proof
By (1) ⇒ (3) of @thm:pcpt-stone-star, each open cover of the space has an open star refinement. From these, the proof of (3) ⇒ (1) builds a σ-discrete open refinement of the given cover.
:::

::: check chk:pcpt-stars
1. Compute $\operatorname{St}(0, \mathcal{V})$ for the cover $\mathcal{V}$ of @ex:pcpt-star-line.
2. Show that the cofinite topology on $\mathbb{N}$ has an open cover with no open star refinement.
3. In the proof of (1) ⇒ (2), why is the index set of the intersection in $W_x$ nonempty?
:::
