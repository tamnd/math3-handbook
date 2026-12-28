---
title: Further theorems
---

We state four theorems about Stein manifolds without proof. The first one says that the connected ones are submanifolds of some $\mathbb{C}^N$. The second one finds them by a real function. The third one contains all open Riemann surfaces, and the fourth one compares holomorphic problems with continuous ones.

::: theorem thm:stei-embedding (Embedding) {lean="none: stated without proof, Mathlib has no Stein manifolds"}
Let $X$ be a connected Stein manifold of dimension $n \ge 1$. Then $X$ is biholomorphic to a closed submanifold of $\mathbb{C}^{2n + 1}$. For $n \ge 2$ it is biholomorphic to a closed submanifold of $\mathbb{C}^N$ with $N = \lfloor 3n/2 \rfloor + 1$.
:::

In @prop:stei-polyhedra we embedded pieces of $X$ in boxes. Bishop and Narasimhan found one map for all of $X$ [@bishop1961; @narasimhan1960]. Eliashberg and Gromov [@eliashberggromov1992] and Schürmann proved the second statement. For each $n \ge 2$ there are examples for which no smaller $N$ is possible. For $n = 1$ the theorem gives $\mathbb{C}^3$. We do not know if each open Riemann surface is a closed submanifold of $\mathbb{C}^2$. The survey [@forstnericlarusson2011, Section 2] lists these results.

## Real functions

A smooth function $\varphi : X \to \mathbb{R}$ is strictly plurisubharmonic if it is so in each chart, that is, if its Levi form is positive definite at each point. By the chain rule this does not depend on the chart. It is an exhaustion if all sets $\{\varphi \le c\}$ are compact.

::: theorem thm:stei-grauert (Grauert) {lean="none: stated without proof, Mathlib has no Stein manifolds"}
A complex manifold is a Stein manifold exactly if it has a smooth strictly plurisubharmonic exhaustion function.
:::

For open sets in $\mathbb{C}^n$ this is the solution of the Levi problem in @sec:lvpb-theorem, together with @thm:plsh-exhaustion. Grauert proved it for manifolds [@grauert1958]. For connected $X$ one direction follows from @thm:stei-embedding: on a closed submanifold of $\mathbb{C}^N$ the function $|z|^2$ is such an exhaustion. In a chart $\frac{i}{2}\partial\bar\partial\varphi$ is the form @eq:stei-kahler with the matrix of the Levi form. So each Stein manifold has a Kähler form.

By the methods of Morse theory the function $\varphi$ also shows that a Stein manifold of dimension $n$ has the homotopy type of a CW complex of dimension at most $n$ [@forstnericlarusson2011, Section 2]. This is stronger than @cor:stei-topology.

::: theorem thm:stei-surfaces (Behnke and Stein) {lean="none: stated without proof, Mathlib has no Stein manifolds"}
Each connected complex manifold of dimension $1$ that is not compact is a Stein manifold.
:::

This was proved before the definition of a Stein manifold [@behnkestein1949]. In dimension $2$ this fails, for example for $\mathbb{C}^2 \setminus \{0\}$.

## The principle of Oka

By @thm:stei-picard line bundles on a Stein manifold have the same classification in the holomorphic and in the continuous sense. A *vector bundle* of rank $r$ is glued from products $U_j \times \mathbb{C}^r$ by invertible matrices $g_{jk}$ on $U_j \cap U_k$ with $g_{jk}g_{k\ell} = g_{j\ell}$. It is a holomorphic bundle if the $g_{jk}$ are holomorphic, and a continuous one if they are continuous. For $r \ge 2$ matrices do not commute. So $H^1$ is no group, and there is no exponential sequence.

::: theorem thm:stei-bundles (Grauert, vector bundles) {lean="none: stated without proof, Mathlib has no Stein manifolds"}
Let $X$ be a Stein manifold.

1. Each continuous complex vector bundle on $X$ is isomorphic, as a continuous bundle, to a holomorphic one.
2. Two holomorphic vector bundles on $X$ that are isomorphic as continuous bundles are isomorphic as holomorphic bundles.
:::

The theorem is from [@grauert1958b]. The lemma of Cartan is its case for two boxes. A bundle with one matrix $M$ on $K' \cap K''$ is trivial, and $M = c'c''$ says that it is trivial in the holomorphic sense.

An isomorphism of two bundles is a section of a third bundle, whose fibers are copies of the group of the invertible matrices. So part 2 says that a continuous section can be replaced by a holomorphic one. The **Oka principle** is this statement in general: *on a Stein manifold, a problem that has a solution in continuous functions has one in holomorphic functions*. It is a rule for finding theorems, and each case needs a proof.

You see in @fig:stei-oka the modern form, which also has the deformation. Which fibers are allowed? Let $Y$ be a complex manifold and let $K \subseteq \mathbb{C}^m$ be compact and convex. Let $g$ be a holomorphic map from a neighborhood of $K$ to $Y$. We call $Y$ an *Oka manifold* if each such $g$, for all $m$ and $K$, is on $K$ a uniform limit of holomorphic maps $\mathbb{C}^m \to Y$. Then each continuous map from a Stein manifold to $Y$ can be deformed to a holomorphic map [@forstneric2023, Theorem 1.2]. The book [@forstneric2017] has the proof. For $Y = \mathbb{C}$ the condition is Runge's theorem for convex sets. The plane without two points is not an Oka manifold, since all entire functions with values in it are constant (Picard's little theorem, @sec:laur-essential).

::: figure fig:stei-oka {fig=n15-stei-oka width=0.85}
Sections of a bundle over $X$, drawn over a line. Each vertical line is a fiber. A continuous section $\sigma_0$ is deformed through continuous sections to a holomorphic section $\sigma_1$.
:::

A *K3 surface* is a compact connected complex manifold of dimension $2$ that is simply connected and has a holomorphic form of type $(2, 0)$ without zeros. A preprint of September 23, 2026 claims that each K3 surface is an Oka manifold [@openai2026k3].

## A question of Shafarevich

Let $Y$ be a connected closed submanifold of $\mathbb{P}^N$, and let $X$ be its universal cover. Shafarevich asked if $X$ is always holomorphically convex. A special case is the question whether $X$ is a Stein manifold if it has no compact analytic subsets of positive dimension. Two preprints claim that both answers are no. The first one, of September 23, 2026, claims a $Y$ of dimension $2$ such that $X$ is not holomorphically convex [@openai2026shafsurface]. The second one, of October 5, 2026, claims a $Y$ of dimension $4$ such that $X$ has no compact analytic subset of positive dimension and is not a Stein manifold [@openai2026shaffourfold].

::: check chk:stei-further
1. Find a strictly plurisubharmonic exhaustion function on $\{zw = 1\}$ in the coordinate $z \in \mathbb{C} \setminus \{0\}$.
2. For which $n$ is $\lfloor 3n/2 \rfloor + 1$ smaller than $2n + 1$?
3. Which theorem of @sec:stei-consequences is the case $r = 1$ of @thm:stei-bundles? Which group classifies the bundles there?
:::
