---
title: The Stone-Čech compactification
---

Chapter 6 built the Stone-Čech compactification $\beta X$ as the closure of $X$ in a cube $[0, 1]^J$ (@prop:adj-stone-cech). This section proves that it exists by @thm:aft-general, with no cube. The inputs are Tychonoff's theorem and a bound on the size of a Hausdorff space with a dense subset of a given size.

## Compact Hausdorff spaces are complete

Let $\mathsf{CHaus}$ be the full subcategory of $\mathsf{Top}$ of the compact [[hausdorff-space|Hausdorff spaces]], with the inclusion $I \colon \mathsf{CHaus} \to \mathsf{Top}$.

::: proposition prop:aft-compact-complete (Limits of compact Hausdorff spaces)
The category $\mathsf{CHaus}$ is complete, and $I$ preserves limits.
:::

::: proof
Let $(K_i)_{i \in J}$ be a family of compact Hausdorff spaces. The product space $\prod_i K_i$ is compact by Tychonoff's theorem (@thm:tych-tychonoff). It is Hausdorff. Two points $y \ne z$ differ at some $i$. If $U$ and $V$ are disjoint open neighbourhoods of $y_i$ and $z_i$ in $K_i$, then $\pi_i^{-1}(U)$ and $\pi_i^{-1}(V)$ are disjoint open neighbourhoods of $y$ and $z$. It is a product in $\mathsf{Top}$ (@thm:lim-top), and so a product in the full subcategory $\mathsf{CHaus}$.

Let $f, g \colon K \to L$ be continuous maps of compact Hausdorff spaces. Their equalizer in $\mathsf{Top}$ is $E = \{ x \in K : f(x) = g(x) \}$, with the subspace topology. It is the inverse image of the diagonal $\{ (y, y) : y \in L \}$ under the continuous map $x \mapsto (f(x), g(x))$ into $L \times L$. The diagonal is closed since $L$ is Hausdorff, so $E$ is closed in $K$. Then $E$ is compact by @thm:tcpt-closed-subset, and Hausdorff as a subspace of $K$. So $E$ is an equalizer in $\mathsf{CHaus}$.

By @thm:lim-products-equalizers, $\mathsf{CHaus}$ is complete, with each limit built from products and equalizers that are the same as in $\mathsf{Top}$. So $I$ preserves limits.
:::

::: lean prop:aft-compact-complete
:::

The Hausdorff condition is used twice: for the closed diagonal, and later for the bound on size. Compact spaces that are not Hausdorff have the same products, by Tychonoff's theorem, but an equalizer of two maps into a space that is not Hausdorff need not be closed.

## A bound on size

@fig:aft-stone-cech shows the two facts that give the solution set. A map into a compact Hausdorff space factors through the closure of its image. A Hausdorff space with a dense set $D$ is not much larger than $D$.

::: figure fig:aft-stone-cech {fig=f6-aft-stone-cech width=0.95}
A space with a dense image in a compact Hausdorff space, and the bound on its size. Left: a continuous map $f \colon X \to K$ into a compact Hausdorff space factors through the closure $K'$ of $f(X)$, which is compact and Hausdorff, and in which $f(X)$ is dense. Right: why $K'$ is not too large. Two points $y$ and $z$ of a Hausdorff space with a dense set $D$ have disjoint open neighbourhoods $U$ and $V$, and the traces $U \cap D$ and $V \cap D$ tell them apart. So $y \mapsto \{U \cap D : U \text{ an open set that contains } y\}$ is one to one, and the space has at most $2^{2^{|D|}}$ points. The program takes each topology on at most $4$ points and each dense set $D$. It checks that the map is one to one when the space is Hausdorff, and it finds the Sierpiński space and the indiscrete space with $2$ points among the spaces where it is not.
:::

::: lemma lem:aft-dense-bound (Size of a Hausdorff space)
Let $Y$ be a Hausdorff space with a [[dense-subset|dense subset]] $D$. Then $|Y| \le 2^{2^{|D|}}$.
:::

::: proof
For $y \in Y$, let $\tau(y) = \{ U \cap D : U \text{ open}, \ y \in U \}$, a set of subsets of $D$. So $\tau$ is a map $Y \to \mathcal{P}(\mathcal{P}(D))$, and it suffices to show that $\tau$ is one to one.

Let $y \ne z$, and let $U \ni y$ and $V \ni z$ be disjoint open sets. Then $U \cap D \in \tau(y)$. Suppose that $U \cap D \in \tau(z)$, so $U \cap D = W \cap D$ for an open set $W \ni z$. The open set $W \cap V$ contains $z$, so it meets the dense set $D$ at some point $d$. Then $d \in W \cap D = U \cap D$, so $d \in U \cap V$, which is empty. So $U \cap D \notin \tau(z)$, and $\tau(y) \ne \tau(z)$.
:::

::: lean lem:aft-dense-bound
:::

The Hausdorff condition is needed. An indiscrete space $Y$ of any size has the dense subset $\{y\}$ for each $y \in Y$, and $\tau$ is constant. The program behind @fig:aft-stone-cech finds the smallest such failures: the indiscrete space with $2$ points, and the Sierpiński space $\{0, 1\}$ with the open sets $\varnothing$, $\{1\}$, $\{0, 1\}$ and $D = \{1\}$.

## The compactification

::: proposition prop:aft-stone-cech (Stone-Čech compactification by the general theorem)
The inclusion $I \colon \mathsf{CHaus} \to \mathsf{Top}$ has a left adjoint $\beta$.
:::

::: proof
By @prop:aft-compact-complete, $\mathsf{CHaus}$ is complete and $I$ preserves limits. Let $X$ be a space, let $\kappa = 2^{2^{|X|}}$, and let $M$ be a set with $|M| = \kappa$. Let $\Sigma$ be the set of the pairs $(K, f)$ of a compact Hausdorff space $K$ whose underlying set is a subset of $M$ and a continuous map $f \colon X \to K$. A topology on $A \subseteq M$ is a subset of $\mathcal{P}(A)$, so $\Sigma$ is a set.

Let $g \colon X \to L$ be a continuous map into a compact Hausdorff space. Let $L'$ be the closure of $g(X)$ in $L$. It is compact by @thm:tcpt-closed-subset and Hausdorff as a subspace, and $g(X)$ is dense in $L'$. By @lem:aft-dense-bound, $|L'| \le 2^{2^{|g(X)|}} \le \kappa$. Move the topology of $L'$ to a subset of $M$ by a bijection $\beta'$, and let $K$ be the result and $f = \beta' \circ g$. Then $(K, f) \in \Sigma$, and $g$ is $f$ followed by the homeomorphism $K \to L'$ and the inclusion $L' \to L$. So $\Sigma$ is a solution set at $X$, and @thm:aft-general gives a left adjoint.
:::

::: lean prop:aft-stone-cech
:::

By @thm:adj-unique, this $\beta X$ is the space of @prop:adj-stone-cech, up to a unique homeomorphism that respects the maps from $X$. The two proofs use different tools. The proof of Chapter 6 needs the interval $[0, 1]$ and the maps into it, and it gives a concrete model. The proof here needs only Tychonoff's theorem and @lem:aft-dense-bound, and the interval does not appear. @sec:aft-special gives a third proof, by the special adjoint functor theorem, in which the interval returns as a coseparator.

Three instances show what the unit $\eta_X \colon X \to \beta X$ does.

1. If $X$ is compact Hausdorff, then the identity of $X$ is a universal arrow from $X$ to $I$, since $I$ is full. So $\eta_X$ is a homeomorphism, by @thm:adj-unique.
2. If $X$ is [[completely-regular-space|completely regular]], for instance a metric space, then $\eta_X$ is an embedding onto a dense subspace. This is the compactification of G1, Chapter 9.
3. If $X$ is an indiscrete space with two points, then each continuous map from $X$ to a Hausdorff space is constant. So $\beta X$ is a single point.

::: check chk:aft-stone-cech
1. Give a compact space that is not Hausdorff, and two continuous maps into it whose equalizer is not closed.
2. Let $X = \mathbb{N}$ with the discrete topology. What bound does @lem:aft-dense-bound give for $|\beta \mathbb{N}|$?
3. Let $X$ be the Sierpiński space. Describe $\beta X$.
:::
