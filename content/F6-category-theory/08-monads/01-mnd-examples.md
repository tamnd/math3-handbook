---
title: Four examples
---

This section describes four functors $T \colon \mathsf{Set} \to \mathsf{Set}$. Each comes with a map $\eta_X \colon X \to T(X)$ and a map $\mu_X \colon T(T(X)) \to T(X)$ for each set $X$. We check three equations for each of them on a set with two elements. @sec:mnd-definition turns the equations into a definition.

## Lists

For a set $X$, let $X^\ast$ be the set of the finite lists $[x_1, \dots, x_n]$ of elements of $X$, with the empty list $[\,]$ for $n = 0$. A map $f \colon X \to Y$ gives the map $f^\ast \colon X^\ast \to Y^\ast$ that applies $f$ to each entry. This is a functor, the list functor $T(X) = X^\ast$. The map $\eta_X$ sends $x$ to the list $[x]$ of length one. The map $\mu_X \colon (X^\ast)^\ast \to X^\ast$ flattens a list of lists: it writes the entries of the first list, then those of the second, and so on. The opening of the chapter, in @fig:mnd-list, shows $\mu_X$ on one list of lists.

Let $X = \{a, b\}$ and $w = [a, b]$. Three equations hold.

1. $\mu_X(\eta_{X^\ast}(w)) = \mu_X([[a, b]]) = [a, b]$. Wrapping the whole list and then flattening does nothing.
2. $\mu_X(\eta_X^\ast(w)) = \mu_X([[a], [b]]) = [a, b]$. Wrapping each entry and then flattening does nothing.
3. For a list of lists of lists, it does not matter whether we flatten the inner level first or the outer level first. For $[[[a], [b]], [[a, b]]]$, the first way gives $[[a, b], [a, b]]$ and the second gives $[[a], [b], [a, b]]$. Both flatten to $[a, b, a, b]$.

The maps $\eta$ and $\mu$ are natural. Renaming the entries by $f$ and then wrapping is the same as wrapping and then renaming. The same holds for flattening.

## Values that may be missing

For a set $X$, let $X + 1 = X \sqcup \{\ast\}$, the set $X$ with one new point. A map $f \colon X \to Y$ gives the map $f + 1$ that agrees with $f$ on $X$ and sends $\ast$ to $\ast$. We call $T(X) = X + 1$ the maybe functor, since an element of $T(X)$ is an element of $X$ or nothing. The map $\eta_X \colon X \to X + 1$ is the inclusion. The set $T(T(X)) = X \sqcup \{\ast\} \sqcup \{\ast'\}$ has two new points, the inner one $\ast$ and the outer one $\ast'$. The map $\mu_X$ keeps the points of $X$ and sends both $\ast$ and $\ast'$ to $\ast$.

For $X = \{a, b\}$ the set $T(X) = \{a, b, \ast\}$ has $3$ elements and $T(T(X))$ has $4$. The map $\mu_X \circ \eta_{T(X)}$ sends $a$, $b$ and $\ast$ to themselves, and so does $\mu_X \circ T(\eta_X)$. On $T(T(T(X)))$, which has $5$ elements, both $\mu_X \circ T(\mu_X)$ and $\mu_X \circ \mu_{T(X)}$ keep $a$ and $b$ and send the $3$ new points to $\ast$.

## Subsets

The [[power-set|power set]] $\mathcal{P}(X)$ is the set of all subsets of $X$. A map $f$ gives the image map $\mathcal{P}(f)(A) = f(A)$. The map $\eta_X$ sends $x$ to $\{x\}$. An element of $\mathcal{P}(\mathcal{P}(X))$ is a set $\mathcal{A}$ of subsets, and $\mu_X(\mathcal{A}) = \bigcup \mathcal{A}$ is their union. For $X = \{a, b\}$, the set $\mathcal{P}(X)$ has $4$ elements and $\mathcal{P}(\mathcal{P}(X))$ has $16$. @fig:mnd-power-set shows the union map on these $16$ sets.

::: figure fig:mnd-power-set {fig=f6-mnd-power-set width=0.95}
The multiplication of the power set monad on $X = \{a, b\}$ is the union map from $\mathcal{P}(\mathcal{P}(X))$ to $\mathcal{P}(X)$. Each of the $16$ sets of subsets of $X$ stands above its union. The fibres over $\varnothing$, $\{a\}$, $\{b\}$ and $X$ have $2$, $2$, $2$ and $10$ members. A set of subsets has union $X$ when it contains $X$, which gives $8$, or when it contains $\{a\}$ and $\{b\}$ but not $X$, which gives $2$ more. The program forms the union of each of the $16$ sets of subsets and counts the fibres.
:::

The three equations hold. The union of $\{A\}$ is $A$, the union of the singletons $\{x\}$ for $x \in A$ is $A$, and a union of unions is the union of all the sets involved.

## Actions of a group

Let $G$ be a group with identity $e$. Let $T(X) = G \times X$, with $T(f)(g, x) = (g, f(x))$. Put $\eta_X(x) = (e, x)$ and $\mu_X(h, (g, x)) = (hg, x)$. For $G = \mathbb{Z}/2 = \{0, 1\}$ and $X = \{a, b\}$, the set $T(X)$ has $4$ elements and $T(T(X))$ has $8$. For example $\mu_X(1, (1, a)) = (0, a)$. The unit equations say $(e g, x) = (g, x) = (g e, x)$. The third equation says $((kh)g, x) = (k(hg), x)$, the associative law of $G$.

## What the examples share

In each example $T$ is a functor, and $\eta$ and $\mu$ are natural transformations. The three equations are
$$ \mu_X \circ \eta_{T(X)} = 1_{T(X)} , \qquad \mu_X \circ T(\eta_X) = 1_{T(X)} , \qquad \mu_X \circ T(\mu_X) = \mu_X \circ \mu_{T(X)} . $$
They look like the laws of a monoid, with $\mu$ as the product and $\eta$ as the unit. For the action monad they are the laws of the group $G$. The next section makes them a definition.

::: check chk:mnd-examples
1. Compute $\mu_X$ of $[[b], [\,], [a, b], [a]]$ for the list monad, and compute $\eta_X^\ast([b, a])$.
2. In the power set monad on $\{a, b\}$, list the two sets of subsets whose union is $\{a\}$.
3. For the action monad with $G = \mathbb{Z}/3$, compute $\mu_X(2, (2, x))$ and $\mu_X(\eta_{T(X)}(1, x))$.
:::
