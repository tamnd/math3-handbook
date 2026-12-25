---
title: Measurable cardinals
---

An ultrafilter that is closed under countable intersections can be closed under much larger ones. We give this a name with a cardinal in it.

::: definition def:msbl-measurable (Measurable cardinal)
Let $\kappa$ be an infinite cardinal and $U$ an ultrafilter on a set $S$. We call $U$ a **κ-complete ultrafilter** if $\bigcap_{i \in I} A_i \in U$ for each family $(A_i)_{i \in I}$ of sets in $U$ with $|I| < \kappa$.

An *uncountable* cardinal $\kappa$ is a **measurable cardinal** if there is a nonprincipal $\kappa$-complete ultrafilter on $\kappa$.
:::

In the definition of $\kappa$-complete, fewer than $\kappa$ sets are allowed, and $\kappa$ sets are not. Each ultrafilter is $\aleph_0$-complete, since it is closed under finite intersections. "Closed under countable intersections" is the same as "$\aleph_1$-complete". We also say *countably complete* for it. For a set $A \in U$ we say that $A$ is *large*, or that $A$ has measure $1$, and the sets that are not in $U$ have measure $0$.

By De Morgan's laws an ultrafilter $U$ is $\kappa$-complete if and only if a union of fewer than $\kappa$ sets of measure $0$ has measure $0$ (@exr:msbl-small-unions). We mostly use this form:

*If a large set is cut into fewer than* $\kappa$ *parts, then exactly one part is large.*

One part is large, since the union of the parts would have measure $0$ if all of them had. Two parts cannot be large, since they are disjoint.

No theorem of ZFC says that a measurable cardinal exists. In the rest of the section we see why: such a cardinal is inaccessible.

## The least cardinal with a countably complete ultrafilter

Ulam's question asks only for countable intersections. The least cardinal that gives a positive answer gives much more.

::: proposition prop:msbl-least (The least cardinal is measurable)
Suppose that some set has a nonprincipal countably complete ultrafilter. Let $\kappa$ be the least cardinal of such a set. Then each nonprincipal countably complete ultrafilter on $\kappa$ is $\kappa$-complete. So $\kappa$ is measurable.
:::

::: proof
By Section 10.1, $\kappa$ is uncountable. Let $U$ be a nonprincipal countably complete ultrafilter on $\kappa$. Suppose that $U$ is not $\kappa$-complete. Then there are $\gamma < \kappa$ and sets $N_\alpha$ of measure $0$ for $\alpha < \gamma$ such that $N = \bigcup_{\alpha < \gamma} N_\alpha$ has measure $1$. Define $f : \kappa \to \gamma$ as follows. If $\xi \in N$, then $f(\xi)$ is the least $\alpha$ with $\xi \in N_\alpha$. If $\xi \notin N$, then $f(\xi) = 0$. The set $f^{-1}(\{\alpha\})$ is contained in $N_\alpha$ for $\alpha > 0$, and in $N_0 \cup (\kappa \setminus N)$ for $\alpha = 0$. So it has measure $0$ in both cases.

Let $D = \{X \subseteq \gamma : f^{-1}(X) \in U\}$. Preimages respect complements and intersections, so $D$ is a countably complete ultrafilter on $\gamma$. It contains no set with one element, so it is nonprincipal. Hence a set with fewer than $\kappa$ elements has such an ultrafilter, against the choice of $\kappa$.
:::

The proof moved an ultrafilter from $\kappa$ to $\gamma$ along the map $f$. The ultrafilter $D$ is the *image* of $U$ under $f$. We shall meet it again in the next section.

So if the answer to Ulam's question for two values is yes, then there is a measurable cardinal, and the least set of this kind has a measurable size. The answer is no for all sets if there is no measurable cardinal.

## A measurable cardinal is inaccessible

Fix a nonprincipal $\kappa$-complete ultrafilter $U$ on $\kappa$. Each set $\{\xi\}$ has measure $0$. A set $A \subseteq \kappa$ with $|A| < \kappa$ is a union of fewer than $\kappa$ such sets. So it has measure $0$ too, and each large set has exactly $\kappa$ elements.

::: theorem thm:msbl-inaccessible (Measurable cardinals are inaccessible)
Each measurable cardinal is inaccessible.
:::

::: proof
Let $\kappa$ and $U$ be as above. By definition $\kappa$ is uncountable.

*$\kappa$ is regular.* If not, then $\kappa = \bigcup_{\alpha < \gamma} A_\alpha$ with $\gamma < \kappa$ and $|A_\alpha| < \kappa$ for each $\alpha$. Each $A_\alpha$ has measure $0$. Since $U$ is $\kappa$-complete, the union $\kappa$ of these fewer than $\kappa$ sets has measure $0$. This is false.

*$\kappa$ is a strong limit.* Suppose that $\lambda < \kappa$ is a cardinal with $2^\lambda \ge \kappa$. Then we can choose $\kappa$ different functions $s_\xi : \lambda \to 2$ for $\xi < \kappa$. For each $\alpha < \lambda$ the set $\kappa$ is the disjoint union of the two sets
$$ \{\xi < \kappa : s_\xi(\alpha) = 0\} \quad \text{and} \quad \{\xi < \kappa : s_\xi(\alpha) = 1\} . $$ {#eq:msbl-decision}
Exactly one of them is large. Call it $A_\alpha$, and let $t(\alpha) \in \{0, 1\}$ be its value. This defines a function $t : \lambda \to 2$. The set $A = \bigcap_{\alpha < \lambda} A_\alpha$ is an intersection of $\lambda < \kappa$ large sets, so it is large. But $\xi \in A$ means that $s_\xi(\alpha) = t(\alpha)$ for all $\alpha < \lambda$, so $s_\xi = t$. At most one $\xi$ has this property. So $A$ has at most one element, and it has measure $0$. This is a contradiction.
:::

The second part is a walk in the tree of all sequences of zeros and ones of length at most $\lambda$. @fig:msbl-inaccessible shows it. At each node the ultrafilter decides if we go to the left or to the right. The walk has $\lambda$ steps, and after all of them the set is still large. But it consists of one branch only.

::: figure fig:msbl-inaccessible {fig=f9-msbl-inaccessible width=0.75}
The first levels of the tree of decisions. Each $\xi < \kappa$ is a branch $s_\xi$. At each step one of the two halves is large, and the thick path $t$ goes there. After $\lambda < \kappa$ steps the points that are still on the path form a large set, but they all have the same branch.
:::

Apart from the remark on small sets, the proof used completeness twice. For regularity it was used for $\gamma = \operatorname{cf} \kappa$ sets, and for the strong limit it was used for $\lambda$ sets. Both numbers are less than $\kappa$, and nothing more is needed.

By @prop:gchl-inaccessible-strength, if ZFC is consistent, then it does not prove that an inaccessible cardinal exists. So it does not prove that a measurable cardinal exists. We also cannot hope to prove in ZFC that measurable cardinals are consistent if ZFC is. Each use of a measurable cardinal is a hypothesis. We write it in the statement of the theorem.

::: pitfall
"Measurable" is a property of a cardinal, not of a set of reals. A measurable cardinal $\kappa$ is far larger than the continuum, since $2^{\aleph_0} < \kappa$. So a two-valued measure of this kind never lives on $[0, 1]$. For measures with all values in $[0, 1]$ this is different, as @exr:msbl-real-valued shows.
:::

Is the least inaccessible cardinal measurable? For thirty years nobody could say. The answer is no. By @prop:msbl-many-inaccessibles, below a measurable cardinal $\kappa$ there are $\kappa$ inaccessible cardinals. For the proof we need a better ultrafilter, or an embedding.

::: check chk:msbl-measurable
1. Is the principal ultrafilter $\langle \{0\} \rangle$ on $\omega_1$ an $\aleph_7$-complete one? Why does the definition of a measurable cardinal say "nonprincipal"?
2. Let $\kappa$ be measurable with the ultrafilter $U$, and let $\kappa = \bigcup_{n \in \omega} B_n$. What do you know about the sets $B_n$?
3. Let $U$ be a nonprincipal $\kappa$-complete ultrafilter on $\kappa$. Show that $U$ is not $\kappa^+$-complete.
4. Where does the proof that $\kappa$ is a strong limit fail for $\kappa = \omega_1$ and $\lambda = \omega$ if $U$ is only $\aleph_1$-complete? (If you find no place, what follows?)
:::
