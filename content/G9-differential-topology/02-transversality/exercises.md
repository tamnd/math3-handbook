---
title: Exercises
---

::: exercise exr:trnv-line-plane {level=1}
Let $\ell$ be the line of the points $\mathbf{p} + t\mathbf{v}$ in $\mathbb{R}^3$, with $\mathbf{v} \neq \mathbf{0}$, and let $E$ be the plane $\mathbf{a} \cdot \mathbf{x} = c$, with $\mathbf{a} \neq \mathbf{0}$. Show that $\ell$ and $E$ are transverse exactly if $\ell$ does not lie in $E$. When are two lines in $\mathbb{R}^3$ transverse?
:::

::: exercise exr:trnv-diagonal {level=1}
Let $f \colon \mathbb{R} \to \mathbb{R}$ be smooth. Show that its graph is transverse to the diagonal of $\mathbb{R} \times \mathbb{R}$ exactly if $f'(x) \neq 1$ at each fixed point $x$ of $f$. For which $c$ does this hold for $f(x) = x^2 + c$?
:::

::: exercise exr:trnv-subspaces {level=1}
Let $V$ and $W$ be linear subspaces of $\mathbb{R}^n$. Show that they are transverse exactly if $V + W = \mathbb{R}^n$. When are $\mathbf{p} + V$ and $\mathbf{q} + W$ transverse?
:::

::: exercise exr:trnv-sphere-hyperboloid {level=1}
For which $r > 0$ is the sphere of radius $r$ around $\mathbf{0}$ transverse to the hyperboloid $x^2 + y^2 - z^2 = 1$? Describe the intersection for each $r$.
:::

::: exercise exr:trnv-lean-dimension {level=1 lean=true}
Let two subspaces $V$ and $W$ of $\mathbb{R}^n$ span $\mathbb{R}^n$. Prove in Lean that $\dim(V \cap W) + n = \dim V + \dim W$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

example {n : ℕ} (V W : Submodule ℝ (Fin n → ℝ)) (h : V ⊔ W = ⊤) :
    Module.finrank ℝ ↥(V ⊓ W) + n = Module.finrank ℝ V + Module.finrank ℝ W := by
  sorry
```
:::

::: exercise exr:trnv-near-homotopic {level=2}
Let $N \subset \mathbb{R}^K$ be a compact submanifold without boundary.

1. Show that there is an $\varepsilon > 0$ such that any two continuous maps $f, g \colon X \to N$ with $|f(x) - g(x)| < \varepsilon$ for all $x$ are homotopic, by a homotopy that is constant in $t$ at each $x$ with $f(x) = g(x)$. Show that it is smooth if $f$ and $g$ are smooth.
2. Show that $\varepsilon = 2$ works for $N = S^n$, and that no larger number works for $S^1$.
:::

::: exercise exr:trnv-composite {level=2}
Let $g \colon N \to P$ be smooth, let $c$ be a regular value of $g$, and let $Z = g^{-1}(c)$. Show that $f \colon M \to N$ is transverse to $Z$ exactly if $c$ is a regular value of $g \circ f$.
:::

::: exercise exr:trnv-special-linear {level=2}
Show that $SL(n, \mathbb{R})$ is transverse to every linear subspace $V$ of the space of the $n \times n$ matrices. Find the dimension of the intersection for the diagonal matrices and for the matrices $A$ with $A^{\mathsf T} = -A$. For which $n$ is the second intersection empty?
:::

::: exercise exr:trnv-sphere-off {level=2}
Let $Z \subseteq N$ be a submanifold of codimension $c$ that is a closed subset, and let $k < c$. Show that each continuous map $S^k \to N$ is homotopic to a map that misses $Z$. Let also $k + 1 < c$. Show that two maps $S^k \to N \setminus Z$ that are homotopic in $N$ are homotopic in $N \setminus Z$.
:::

::: exercise exr:trnv-sphere-null {level=2}
Let $k < n$. Use Sard's theorem to show that each continuous map $S^k \to S^n$ is homotopic to a constant map.
:::

::: exercise exr:trnv-compute-cubic {level=2 compute=true}
The equation $y^3 + ay + b = 0$ has three real roots or one, as the sign of $4a^3 + 27b^2$ says.

1. Let $0 < c \leq 27/4$. Compute the part of the square $|a| \leq c$, $|b| \leq c$ in which there are three roots.
2. Write a program that takes $1000$ random pairs from the square, for $c = 1/4$, $1$ and $4$. Count the roots for each pair from the values of $y^3 + ay + b$ at its critical points. Compare with the sign and with part 1.
3. Which map of @sec:trnv-generic do these cubics describe, and why do the pairs with a double root not occur?
:::

::: exercise exr:trnv-noncompact {level=3}
Let $f \colon \mathbb{R} \to \mathbb{R}^2$, $f(x) = (x, 1/(1 + x^2))$, and let $Z$ be the $x$-axis. Construct smooth maps $g_n$ that are not transverse to $Z$, such that $g_n \to f$ and $g_n' \to f'$ uniformly on $\mathbb{R}$. Then find a continuous $\delta > 0$ on $\mathbb{R}$ such that $|g - f| < \delta$ implies $g \pitchfork Z$.
:::

::: exercise exr:trnv-embeddings-open {level=3}
1. Let $\gamma(t) = (\cos t, \sin t)$, and let $g \colon \mathbb{R} \to \mathbb{R}^2$ be smooth with the period $2\pi$ and $|g'(t) - \gamma'(t)| < 2/\pi$ for all $t$. Show that $g$ defines an embedding of the circle.
2. Show that $2/\pi$ cannot be replaced by a larger number.
3. Let $M \subset \mathbb{R}^q$ be compact and let $f \colon M \to \mathbb{R}^K$ be an embedding. Show that there are $a > 0$ with $|f(x) - f(y)| \geq a |x - y|$, and $C$ with $|u(x) - u(y)| \leq C \, d_1(f, g) \, |x - y|$ for $u = g - f$ and every smooth $g$. Deduce a number $\delta$ for @thm:trnv-stability.
:::

::: exercise exr:trnv-symmetric-rank {level=3}
Show that the symmetric $n \times n$ matrices of rank $i$ form a submanifold of codimension $\tfrac12 (n - i)(n - i + 1)$ in the space of all symmetric $n \times n$ matrices. Show that its tangent space at $A$ consists of the symmetric $B$ with $\mathbf{v}^{\mathsf T} B \mathbf{w} = 0$ for all $\mathbf{v}, \mathbf{w} \in \ker A$. How large is the kernel of a matrix in a family in general position with one or with two parameters?
:::

::: exercise exr:trnv-distinct-values {level=3}
Let $M$ be compact without boundary. Show that the functions $M \to \mathbb{R}$ with invertible Hessians at all critical points and with different values at different critical points form an open and dense set in the $C^\infty$ topology.
:::

::: exercise exr:trnv-circle-maps {level=3}
Show that a smooth map $f \colon S^1 \to S^1$ is stable exactly if $f''(x) \neq 0$ at each critical point $x$ and different critical points have different values. You may use the method of @exr:trnv-distinct-values for maps to $S^1$, since it changes $f$ and its values only locally. Its first step is then @thm:trnv-jet for $L_0(S^1, S^1)$.
:::

::: exercise exr:trnv-triple-points {level=3}
Let $S$ be a compact surface without boundary and let $f \colon S \to \mathbb{R}^3$ be an immersion. Show that near $f$, in every distance $d_q$, there is an immersion $g$ with these properties. Where two sheets of $g(S)$ meet, they cross at an angle. The pairs $(x, y)$ with $x \neq y$ and $g(x) = g(y)$ form a compact submanifold of $S \times S$ of dimension $1$. There are finitely many points in $\mathbb{R}^3$ with three preimages, and none with four.
:::

::: exercise exr:trnv-cusp-form {level=4 source=whitney1955}
Let $\mathbf{0}$ be a cusp point of $f(x, y) = (x, g(x, y))$ with $g(\mathbf{0}) = 0$. A special case of the division theorem of Malgrange [@golubitsky1973, Chapter IV] says the following. Since $g(0, y)$ has a zero of order $3$ at $0$, each smooth function $u$ near $\mathbf{0}$ has the form
$$ u = \alpha(f) \, y^2 + \beta(f) \, y + \gamma(f) $$
with smooth functions $\alpha$, $\beta$, $\gamma$ near $\mathbf{0} \in \mathbb{R}^2$. Use this for $u = y^3$ to find coordinates in which $f$ is the map $(x, y^3 - xy)$.
:::

## Talk about it

- Your friend says: "A tangent line is so rare that we can forget it." Show an experiment in which a line moves and must become tangent on its way. Which theorem of this chapter speaks about one line, and which one about a moving line?
- A drawing of a knot on paper has crossings, and the knot in space has none. Explain both with one count of dimensions. Why can the drawing avoid triple points?
- Hold a cup of coffee in the sun and look at the bright curve at the bottom. Where do you see a fold, and where a cusp? Move the cup. Does the cusp disappear?

*Project.* Choose two closed curves with a slider, for example a circle and a moving ellipse, and use the program of @sec:trnv-computing for many positions of the slider. Plot the number of crossings, and mark the positions where the answer is "undecided". Describe how the number changes at such a position.
