---
title: Elementary embeddings
---

The last section made from an ultrafilter a class $M$ and a map $j : \mathbf{V} \to M$. Here we study such maps by themselves. We shall see that $j$ and the ultrafilter have the same information about $\kappa$, and that $j$ is often easier to use.

## Embeddings and the first moved ordinal

::: definition def:msbl-embedding (Elementary embedding of the universe)
Let $M$ be a transitive class and $j : \mathbf{V} \to M$ a class function, both given by formulas with parameters. We call $j$ an **elementary embedding of the universe** into $M$ if for each formula $\varphi$ and all sets $x_1, \dots, x_n$
$$ \varphi(x_1, \dots, x_n) \iff \varphi^M(j(x_1), \dots, j(x_n)) . $$ {#eq:msbl-elementary-general}
It is *nontrivial* if it is not the identity. The **critical point of an elementary embedding** $j$ is the least ordinal $\alpha$ with $j(\alpha) \ne \alpha$. We write $\operatorname{crit}(j)$ for it.
:::

"For each formula" makes this a schema. When we say that such a $j$ exists, we always mean a definite one, or we use only finitely many formulas $\varphi$ and say so. The formulas $x = y$ and $x \in y$ show that $j$ is injective and that $x \in y$ if and only if $j(x) \in j(y)$. But the image $j(x)$ usually has more elements than the sets $j(y)$ for $y \in x$.

::: lemma lem:msbl-critical (There is a first moved ordinal)
Let $j : \mathbf{V} \to M$ be an elementary embedding of the universe.

1. $j(\alpha)$ is an ordinal and $j(\alpha) \ge \alpha$ for each ordinal $\alpha$. So $M$ contains all ordinals.
2. If $j$ is nontrivial, then $j(\alpha) > \alpha$ for some ordinal $\alpha$.
3. If $\operatorname{crit}(j) = \kappa$, then $j(x) = x$ for each $x \in V_\kappa$.
:::

::: proof
"$\alpha$ is an ordinal" is a $\Delta_0$ formula, so $j(\alpha)$ is an ordinal by @thm:absm-delta-zero. Suppose that $j(\alpha) < \alpha$ for some ordinal, and let $\alpha$ be the least such ordinal. We apply $j$ to $j(\alpha) < \alpha$ and get $j(j(\alpha)) < j(\alpha)$. So $j(\alpha)$ is a smaller ordinal of the same kind, which is a contradiction. Now $\alpha \le j(\alpha) \in M$ gives $\alpha \in M$.

For parts 2 and 3 let $\theta$ be an ordinal such that $j(\alpha) = \alpha$ for each $\alpha < \theta$. We show $j(x) = x$ for all sets $x$ of rank less than $\theta$. If this is false, let $x$ be a counterexample of least rank $\rho$. By elementarity $j(x)$ has the rank $j(\rho) = \rho$ in $M$, and rank is absolute for the inner model $M$ (@thm:absm-recursion). So all elements of $x$ and of $j(x)$ have a rank below $\rho$, and $j$ does not move them. For $y \in x$ we get $y = j(y) \in j(x)$. For $z \in j(x)$ we get $j(z) = z \in j(x)$, so $z \in x$. Hence $j(x) = x$, a contradiction. If $j$ moves no ordinal, then this holds for all $\theta$, and $j$ is the identity.
:::

## From an ultrafilter to an embedding, and back

Let $\kappa$ be measurable, and let $U$ be a nonprincipal $\kappa$-complete ultrafilter on $\kappa$. Let $M$ and $j$ be the class and the map of Section 10.4 for $S = \kappa$. So each element of $M$ is $[f]$ for a function $f$ with domain $\kappa$. We write $\mathrm{id}$ for the identity function on $\kappa$.

::: proposition prop:msbl-identity (The first moved ordinal is κ)
1. $j(\alpha) = \alpha$ for each $\alpha < \kappa$, and $\kappa \le [\mathrm{id}] < j(\kappa)$. So $\operatorname{crit}(j) = \kappa$.
2. $U$ is normal if and only if $[\mathrm{id}] = \kappa$.
3. $X \in U$ if and only if $[\mathrm{id}] \in j(X)$, for each $X \subseteq \kappa$.
:::

::: proof
*Part 1.* We show $j(\alpha) = \alpha$ by induction on $\alpha < \kappa$. By elementarity $j(\beta) \in j(\alpha)$ for $\beta < \alpha$. Conversely let $[f] \in j(\alpha)$. Then $f(\xi) < \alpha$ for all $\xi$ in a large set. This set is the union of the $|\alpha| < \kappa$ sets on which $f$ has a constant value $\beta < \alpha$. So one of them is large, and $[f] = j(\beta)$. Hence $j(\alpha) = \{j(\beta) : \beta < \alpha\} = \{\beta : \beta < \alpha\} = \alpha$.

For each $\alpha < \kappa$ the set $\{\xi < \kappa : \alpha < \xi\}$ is large, so $\alpha = j(\alpha) < [\mathrm{id}]$. Hence $\kappa \le [\mathrm{id}]$. And $\xi < \kappa$ for all $\xi$ gives $[\mathrm{id}] < j(\kappa)$.

*Part 2.* The ordinals below $[\mathrm{id}]$ are the $[f]$ for the functions $f : \kappa \to \kappa$ with $f(\xi) < \xi$ on a large set. Such an $f$ is constant on a large set if and only if $[f] = j(\gamma) = \gamma$ for some $\gamma < \kappa$, that is, $[f] < \kappa$. So $U$ is normal if and only if each ordinal below $[\mathrm{id}]$ is below $\kappa$. Since $\kappa \le [\mathrm{id}]$, this means $[\mathrm{id}] = \kappa$.

*Part 3.* By @eq:msbl-brackets, $[\mathrm{id}] \in [c_X]$ if and only if $\{\xi : \xi \in X\} \in U$.
:::

So for a normal ultrafilter the identity function represents $\kappa$. In general $\kappa = [h]$ for some $h : \kappa \to \kappa$, and this $h$ is the least function above all constants, the one from the proof of @thm:msbl-normal.

::: theorem thm:msbl-embedding (Measurable cardinals and embeddings)
1. Let $U$ be a nonprincipal $\kappa$-complete ultrafilter on an uncountable cardinal $\kappa$. Then $j : \mathbf{V} \to M$, defined from $U$ in Section 10.4, is an elementary embedding of the universe into an inner model, and $\operatorname{crit}(j) = \kappa$.
2. Conversely let $j : \mathbf{V} \to M$ be a class function into a transitive class, such that @eq:msbl-elementary-general is true for all $\Delta_0$ formulas. Suppose that $j(\alpha) = \alpha$ for each $\alpha < \kappa$ and $j(\kappa) > \kappa$, where $\kappa$ is an ordinal and $\kappa > \omega$. Then $\kappa$ is a measurable cardinal, and
$$ U_j = \{X \subseteq \kappa : \kappa \in j(X)\} $$ {#eq:msbl-ultrafilter-from-j}
is a normal ultrafilter on $\kappa$.
:::

::: proof
Part 1 is @eq:msbl-elementary, @thm:msbl-ultrapower-wf and part 1 of @prop:msbl-identity.

*Part 2.* The idea is this. The ordinal $\kappa$ is an element of $j(\kappa)$, and it is not of the form $j(\alpha)$ with $\alpha < \kappa$. So it is a new point, and we measure a set $X$ by asking if $j(X)$ contains this point.

We use only $\Delta_0$ formulas, and by @thm:absm-delta-zero they mean the same in $M$ and in $\mathbf{V}$. So $j$ respects each notion that has a $\Delta_0$ definition: $j(X \cap Y) = j(X) \cap j(Y)$, $j(X \setminus Y) = j(X) \setminus j(Y)$, and $X \subseteq Y$ implies $j(X) \subseteq j(Y)$. If $f$ is a function with domain $A$, then $j(f)$ is a function with domain $j(A)$, and $j(f)(j(a)) = j(f(a))$ for $a \in A$.

*$U_j$ is an ultrafilter.* We have $\kappa \in j(\kappa)$, so $\kappa \in U_j$. The set $j(\emptyset) = \emptyset$ does not contain $\kappa$. The rules above show that $U_j$ is closed under supersets and intersections. For $X \subseteq \kappa$ the ordinal $\kappa$ is in exactly one of $j(X)$ and $j(\kappa \setminus X) = j(\kappa) \setminus j(X)$. So $U_j$ is an ultrafilter. For $\alpha < \kappa$ we have $j(\{\alpha\}) = \{j(\alpha)\} = \{\alpha\}$, so $\{\alpha\} \notin U_j$.

*$U_j$ is closed under fewer than $\kappa$ intersections.* Let $\gamma < \kappa$, and let $s$ be a function with domain $\gamma$ and values $X_\alpha = s(\alpha) \in U_j$. Let $X = \bigcap_{\alpha < \gamma} X_\alpha$. Then $j(s)$ is a function with domain $j(\gamma) = \gamma$. For $\alpha < \gamma$ we have $j(s)(\alpha) = j(s)(j(\alpha)) = j(X_\alpha)$. The statement "$X$ is the intersection of the values of $s$" is $\Delta_0$. So $j(X) = \bigcap_{\alpha < \gamma} j(X_\alpha)$. Each of these sets contains $\kappa$, so $X \in U_j$.

*$\kappa$ is an uncountable cardinal.* If not, then $|\kappa| = \gamma < \kappa$, and $\kappa$ is a union of $\gamma$ sets with one element. Their complements are in $U_j$ and have an empty intersection, against the last step. So $\kappa$ is a cardinal, and it is uncountable since $\kappa > \omega$.

*$U_j$ is normal.* Let $f : \kappa \to \kappa$ and $A = \{\alpha < \kappa : f(\alpha) < \alpha\} \in U_j$. Then $j(A) = \{\alpha < j(\kappa) : j(f)(\alpha) < \alpha\}$ contains $\kappa$. So $\gamma = j(f)(\kappa) < \kappa$. Let $B = \{\alpha < \kappa : f(\alpha) = \gamma\}$. Then $j(B) = \{\alpha < j(\kappa) : j(f)(\alpha) = j(\gamma)\}$, and $j(\gamma) = \gamma$. So $\kappa \in j(B)$ and $B \in U_j$.
:::

The proof of part 2 needs a small and definite list of $\Delta_0$ formulas. So the existence of a class $j$ of this kind, for a given pair of defining formulas, is a statement of set theory. The theorem says that the first ordinal moved by *any* such map is measurable, no matter where the map comes from. @fig:msbl-embedding is the picture to remember.

::: figure fig:msbl-embedding {fig=f9-msbl-embedding width=0.75}
The universe $\mathbf{V}$, the inner model $M$ and the embedding $j$. Below $\kappa$ nothing moves. The first moved ordinal is $\kappa$, and $j(\kappa)$ is above it. Both classes have the same sets of rank up to $\kappa$, and $\mathbf{V}$ has more sets above.
:::

## How close is M to V?

We return to $M$ and $j$ for a nonprincipal $\kappa$-complete ultrafilter $U$ on $\kappa$.

::: proposition prop:msbl-closure (Sequences of length κ)
1. If $(a_\alpha)_{\alpha < \kappa}$ is a sequence of elements of $M$, then the sequence is an element of $M$. In particular each subset of $\kappa$ is in $M$.
2. $2^\kappa \le (2^\kappa)^M < j(\kappa) < (2^\kappa)^+$.
3. $U \notin M$. So $M \ne \mathbf{V}$.
:::

::: proof
This is the hardest proof of the section. You can skip it on a first reading.

*Part 1.* Let $a_\alpha = [f_\alpha]$ and $\kappa = [h]$ with $h : \kappa \to \kappa$. For $\xi < \kappa$ let $F(\xi)$ be the function with domain $h(\xi)$ and the values $F(\xi)(\alpha) = f_\alpha(\xi)$ for $\alpha < h(\xi)$. By @thm:msbl-los, $[F]$ is a function in $M$ with domain $[h] = \kappa$. Let $\alpha < \kappa$. For all $\xi$ in the large set $\{\xi : h(\xi) > \alpha\}$ we have $F(\xi)(\alpha) = f_\alpha(\xi)$. So the value of $[F]$ at $j(\alpha) = \alpha$ is $[f_\alpha] = a_\alpha$. Hence $[F]$ is the sequence. For $X \subseteq \kappa$ take the sequence of zeros and ones that describes $X$.

*Part 2.* By part 1, $M$ and $\mathbf{V}$ have the same subsets of $\kappa$. In $M$ there is a bijection between $\mathcal{P}(\kappa)$ and the ordinal $(2^\kappa)^M$. So $2^\kappa \le (2^\kappa)^M$ in $\mathbf{V}$. Since $\kappa$ is inaccessible in $\mathbf{V}$, the ordinal $j(\kappa)$ is inaccessible in $M$. In particular it is a strong limit there, and $\kappa < j(\kappa)$. So $(2^\kappa)^M < j(\kappa)$. Each ordinal below $j(\kappa)$ is $[f]$ for a function $f : \kappa \to \kappa$, and there are $\kappa^\kappa = 2^\kappa$ such functions. So $|j(\kappa)| \le 2^\kappa$, that is, $j(\kappa) < (2^\kappa)^+$.

*Part 3.* Suppose that $U \in M$. By part 1 all functions from $\kappa$ to $\kappa$ are in $M$, so they form a set $W \in M$. The relation $f <_U g$ on $W$ is defined from $U$, so it is in $M$. The map $f \mapsto [f]$ on $W$ is its collapse onto the ordinal $j(\kappa)$. By @thm:absm-recursion this map is in $M$. So in $M$ there is a map from $W$ onto $j(\kappa)$, and $W$ has $(2^\kappa)^M$ elements there. By part 2 this ordinal is less than $j(\kappa)$, and $j(\kappa)$ is a cardinal in $M$. This is a contradiction.
:::

Part 2 tells us exactly where $j(\kappa)$ is, up to its cardinality. In $M$ it is a large cardinal: inaccessible, and measurable by elementarity. In $\mathbf{V}$ it is not even a cardinal, since it is between $2^\kappa$ and the next cardinal. So $\mathbf{V}$ knows a map from $2^\kappa$ onto $j(\kappa)$, and $M$ does not.

## Reflection

The embedding sends facts about $\kappa$ from $M$ down to ordinals below $\kappa$. The next proof is the standard example.

::: proposition prop:msbl-many-inaccessibles (Inaccessible cardinals below κ)
Let $\kappa$ be measurable. Then there are $\kappa$ inaccessible cardinals below $\kappa$. If $U$ is a normal ultrafilter on $\kappa$, then $\{\alpha < \kappa : \alpha \text{ is inaccessible}\} \in U$.
:::

::: proof
Let $U$ be normal, and let $M$ and $j$ be as before. The cardinal $\kappa$ is inaccessible in $\mathbf{V}$. It is inaccessible in $M$ too: a short cofinal map in $M$ would be one in $\mathbf{V}$, and so would a map from $\mathcal{P}(\mu)^M$ onto $\kappa$ for some $\mu < \kappa$. By @prop:msbl-identity $\kappa = [\mathrm{id}]$. So "$[\mathrm{id}]$ is inaccessible" is true in $M$. By @thm:msbl-los this means that $\{\alpha < \kappa : \alpha \text{ is inaccessible}\} \in U$. This large set has $\kappa$ elements.
:::

So the least inaccessible cardinal is not measurable, and neither is the second, nor the $\aleph_1$-th. The same method gives more: each property of $\kappa$ that is still true in $M$ holds for a large set of $\alpha < \kappa$ (@exr:msbl-limits).

We can read the proof also without the ultrafilter. For $\alpha < \kappa$ the sentence "there is an inaccessible cardinal between $\alpha$ and $j(\kappa)$" is true in $M$, because $\kappa$ is one. Since $j(\alpha) = \alpha$, elementarity gives "there is an inaccessible cardinal between $\alpha$ and $\kappa$" in $\mathbf{V}$.

::: pitfall
Why does the same argument not prove that there is a measurable cardinal below $\kappa$? In $\mathbf{V}$ the cardinal $\kappa$ is measurable. But $U \notin M$, and perhaps no other nonprincipal $\kappa$-complete ultrafilter on $\kappa$ is in $M$. Then $\kappa$ is not measurable in $M$, and there is nothing to reflect. For the least measurable cardinal this is what happens.
:::

::: check chk:msbl-embedding
1. Let $\operatorname{crit}(j) = \kappa$ and $X \subseteq \kappa$. Show that $j(X) \cap \kappa = X$. What is $j(X)$ for a bounded $X$?
2. Which function represents the ordinal $\kappa + 1$ in the ultrapower by a normal ultrafilter? Which one represents $2^\kappa$ of $M$?
3. Is $j$ continuous at $\kappa$, that is, is $j(\kappa)$ the supremum of the $j(\alpha)$ for $\alpha < \kappa$?
4. Let $j : \mathbf{V} \to M$ be an elementary embedding of the universe with critical point $\kappa$. Can $\kappa$ be $\omega$ or $\omega_1$?
:::
