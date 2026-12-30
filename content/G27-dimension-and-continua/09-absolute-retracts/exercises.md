---
title: Exercises
---

::: exercise exr:anrs-cells {level=1}
Show that each space homeomorphic to $[0, 1]^n$ or to $\mathbb{R}^n$ is an AR, for $n \ge 1$.
:::

::: exercise exr:anrs-spheres {level=1}
Show that the sphere $S^n$ is an ANR and not an AR, for $n \ge 1$.
:::

::: exercise exr:anrs-finite-sets {level=1}
Show that each finite metric space is an ANR, and that it is an AR exactly when it has one point.
:::

::: exercise exr:anrs-close-sphere {level=2}
Let $f, g \colon T \to S^n$ be maps with $|f(t) - g(t)| < 2$ for all $t$. Show that $f \simeq g$.
:::

::: exercise exr:anrs-contractible {level=2}
Show that each AR is contractible.
:::

::: exercise exr:anrs-contractible-anr {level=2}
Show that each contractible ANR is an AR.
:::

::: exercise exr:anrs-cantor-cone {level=2}
Let $K$ be the Cantor set. Show that the cone $CK$ is contractible and is not an ANR.
:::

::: exercise exr:anrs-nonconvex {level=2}
Show that the identity of $S^1$ does not extend to a map $D^2 \to S^1$, and that each extension $D^2 \to \mathbb{R}^2$ takes the value $0$. So the values in @thm:anrs-dugundji cannot stay in $f(A)$.
:::

::: exercise exr:anrs-sine {level=2}
Show that the closed sine curve $S$ of @prop:mcon-sine-curve is not an ANR.
:::

::: exercise exr:anrs-graphs {level=2}
Show that each finite topological graph (@def:svk-graph) is an ANR, and that a connected finite topological graph is an AR exactly when it is a tree.
:::

::: exercise exr:anrs-path-components {level=2}
Show that each ANR is locally path-connected, and that a compact ANR has finitely many path components, each of them an ANR.
:::

::: exercise exr:anrs-earring-words {level=2 compute=true}
Run the tests of examples/G27/earring and print the images of the commutator loop $c$ in $F_n$ for $n \le 8$. Then prove that the image has reduced length $2n$ for each $n \ge 2$.
:::

::: exercise exr:anrs-circle-power {level=3}
Show that the compact metrizable space $(S^1)^{\mathbb{N}}$ is not an ANR.
:::

::: exercise exr:anrs-homology {level=3}
Show that each singular homology group of a compact ANR is finitely generated.
:::

::: exercise exr:anrs-locally-convex {level=4 source=dugundji1951}
Prove @thm:anrs-dugundji for a locally convex space $E$ in place of a normed space. (A locally convex space is a real vector space with a topology for which addition and scalar multiplication are continuous, and in which each neighbourhood of a point contains a convex neighbourhood of that point.)
:::

::: exercise exr:anrs-lean {level=2 lean=true}
State in Lean that the closed unit disc of $\mathbb{R}^2$ retracts onto each of its points, and prove it.

```lean
import Mathlib

example (p : Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1) :
    ∃ r : C(Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1,
      Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1),
      (∀ x, r x = p) ∧ r p = p := by
  sorry
```
:::

## Talk about it

- Explain to a friend why the circle extends maps only to a neighbourhood. Use the map $x \mapsto x / |x|$ on the punctured disc.
- Dugundji's proof uses balls of radius $d(x, A) / 2$. What goes wrong with balls of a fixed radius?
- The Hawaiian earring and the wedge of countably many circles with the CW topology have the same points. Why is the second space not metrizable, and why do their fundamental groups differ?
- *Teach it.* Draw the cone over a circle on a board, and show the extension of a map into it from the proof of @thm:anrs-polyhedra.
- Project: Extend examples/G27/earring to the loops that run round $C_k$ exactly $k$ times, and study their images in the free groups $F_n$.
