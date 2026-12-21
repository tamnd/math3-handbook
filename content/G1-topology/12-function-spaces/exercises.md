---
title: Exercises
---

::: exercise exr:fsp-neighbourhoods {level=1}
Let $f = 0$ in $C(\mathbb{R}, \mathbb{R})$. Write down a basic neighbourhood of $f$ in the pointwise topology, one in the topology of compact convergence and one in the uniform topology. Which of the three contains the map $g(x) = x^2/100$?
:::

::: exercise exr:fsp-powers {level=1}
On $[0, 1)$ let $f_n(x) = x^n$. Does $(f_n)$ converge in $C([0, 1), \mathbb{R})$ with the pointwise topology? With the compact-open topology? With the uniform metric?
:::

::: exercise exr:fsp-homotopy-plane {level=1}
Let $f, g \colon S^1 \to \mathbb{R}^2$ be $f(\cos s, \sin s) = (\cos s, \sin s)$ and $g(\cos s, \sin s) = (2 + \cos s, \sin s)$. Write down a homotopy from $f$ to $g$. Is each map $H_t$ injective?
:::

::: exercise exr:fsp-pointwise-product {level=2}
Prove @prop:fsp-pointwise-product.
:::

::: exercise exr:fsp-discrete {level=2}
Let $X$ be a discrete space and $Y$ a space. Show that every map $X \to Y$ is continuous, and that the compact-open topology on $C(X, Y) = Y^X$ is the product topology.
:::

::: exercise exr:fsp-convex {level=2}
Let $C \subseteq \mathbb{R}^n$ be convex and $X$ a space. Show that any two continuous maps $X \to C$ are homotopic, and that $C(X, C)$ is path-connected when $X$ is locally compact Hausdorff.
:::

::: exercise exr:fsp-lean {level=2 lean=true}
In Lean with Mathlib, prove that evaluation $C(X, Y) \times X \to Y$ is continuous for a locally compact space $X$, that a continuous map $X \times Y \to Z$ gives a continuous map $X \to C(Y, Z)$, and the converse for a locally compact $Y$. Print the axioms that the proofs use.
:::

::: lean exr:fsp-lean
:::

::: exercise exr:fsp-closure-dense {level=3}
Show that $C([0, 1], \mathbb{R})$ is dense in $\mathbb{R}^{[0, 1]}$ with the pointwise topology.
:::

::: exercise exr:fsp-eval-rationals {level=3}
Show that evaluation $C(\mathbb{Q}, \mathbb{R}) \times \mathbb{Q} \to \mathbb{R}$ is not continuous at $(0, 0)$ for the compact-open topology. Hint: a compact subset of $\mathbb{Q}$ has empty interior.
:::

::: exercise exr:fsp-metric-r {level=3}
For $f, g \in C(\mathbb{R}, \mathbb{R})$ let
$$ D(f, g) = \sum_{n \ge 1} 2^{-n} \min \Bigl( \sup_{|x| \le n} |f(x) - g(x)|, 1 \Bigr) . $$
Show that $D$ is a complete metric whose topology is the compact-open topology.
:::

::: exercise exr:fsp-regular {level=3}
Let $Y$ be a regular space. Show that $C(X, Y)$ is a regular space. Hint: show first that $\{ f : f(K) \subseteq F \}$ is closed for $K$ compact and $F$ closed.
:::

::: exercise exr:fsp-ascoli-sin {level=3}
For $t \in \mathbb{R}$ let $f_t(x) = \sin(t x)$. Show that the family $\{ f_t : t \in \mathbb{R} \}$ of $C(\mathbb{R}, \mathbb{R})$ does not have a compact closure, and that the family $\{ f_t : |t| \le 1 \}$ is compact.
:::

::: exercise exr:fsp-fox-paper {level=4 source=fox1945}
Read Fox's paper of 1945. Which property of a topology on a space of maps does he ask for, and how does he use it for homotopies? Compare his result with @thm:fsp-exponential-law.
:::

::: exercise exr:fsp-arens-paper {level=4 source=arens1946}
Read Arens's paper of 1946. Show that for a locally compact Hausdorff $X$ the compact-open topology is the coarsest topology on $C(X, Y)$ for which evaluation is continuous, as Arens proved.
:::

::: exercise exr:fsp-ascoli-paper {level=4 source=ascoli1884}
Ascoli in 1884 and Arzelà in 1895 [@arzela1895] wrote about families of curves. Find in Ascoli's paper the condition that became equicontinuity, and state it in the words of this chapter.
:::
