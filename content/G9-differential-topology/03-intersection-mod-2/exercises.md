---
title: Exercises
---

::: exercise exr:mint-great-circles {level=1}
Let $C_1 \neq C_2$ be two great circles on $S^2$.

1. Show that they are transverse, and find $C_1 \cdot C_2$ and $C_1 \cdot C_1$.
2. Their images in $\mathbb{R}P^2$ are two lines that meet once. Why does this not contradict part 1?
:::

::: exercise exr:mint-circle-plane {level=1}
How many common points can a circle and a plane in $\mathbb{R}^3$ have? In which cases are they transverse? Compare with @ex:mint-plane-curves.
:::

::: exercise exr:mint-torus-self {level=1}
Let $f$ be a loop of the class $(2, 1)$ on the torus.

1. Compute $I_2(f, f)$, and find a loop homotopic to $f$ that does not meet $f$, for the straight $f$.
2. For which classes $(c, d)$ is the number of $f$ and a loop of the class $(c, d)$ equal to $1$?
3. Which loops have the number $0$ with every loop?
:::

::: exercise exr:mint-two-colours {level=1}
A closed curve $f \colon S^1 \to \mathbb{R}^2$ is smooth with $f' \neq \mathbf{0}$, and it crosses itself in finitely many points. Give each region of the complement a colour, red or blue, such that the two regions along each arc of the curve have different colours. Prove that your rule works.
:::

::: exercise exr:mint-lean-parity {level=1 lean=true}
Prove in Lean the two facts behind the number of end points.

1. In a finite graph in which each vertex has the degree $1$ or $2$, the number of vertices of degree $1$ is even.
2. Finitely many disjoint closed intervals $[a_i, b_i]$ with $a_i < b_i$ have an even number of end points.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Order.Interval.Set.Basic

example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (h : ∀ v, G.degree v = 1 ∨ G.degree v = 2) :
    Even (Finset.univ.filter fun v => G.degree v = 1).card := by
  sorry

example {n : ℕ} (a b : Fin n → ℝ) (hab : ∀ i, a i < b i)
    (hd : Pairwise fun i j => Disjoint (Set.Icc (a i) (b i)) (Set.Icc (a j) (b j))) :
    Even (Finset.univ.image a ∪ Finset.univ.image b).card := by
  sorry
```
:::

::: exercise exr:mint-homotopy-point {level=2}
Let $X$ be compact without boundary, $\dim X = \dim N$, and let $y$ be a regular value of the homotopic smooth maps $g_0, g_1 \colon X \to N$.

1. Prove part 1 of @thm:mint-homotopy for $Z = \{y\}$ without @cor:trnv-fixed-boundary. Move the point $y$ instead of the homotopy, with @lem:pou-stack and Sard's theorem.
2. For $X = S^1$, $N = \mathbb{R}$ and $y = 0$ find a smooth homotopy $G$ such that $0$ is a regular value of $g_0$ and $g_1$, but $G^{-1}(0)$ is not a manifold.
:::

::: exercise exr:mint-core-complement {level=2}
1. Show that the complement of the core in the Möbius band $E_1$ is connected.
2. Let $C$ be a one-sided curve in a connected surface $N$. Show that $N \setminus C$ is connected.
:::

::: exercise exr:mint-mobius-sphere {level=2}
1. Let $S \subset S^3$ be a compact surface without boundary. Suppose that $S$ contains a one-sided curve $C$. Push $C$ along the normal bundle of $S$ in $S^3$ to a loop that meets $S$ exactly once, and get a contradiction. Do not use @thm:mint-separation.
2. Show that $S^1 \times S^2$ has a submanifold that is a Klein bottle.
:::

::: exercise exr:mint-loops {level=2}
Let $N$ be a surface without boundary, and let $f, g \colon S^1 \to N$ be loops with $I_2(f, g) = 1$. Show:

1. neither $f$ nor $g$ is homotopic to a constant map;
2. there is no loop $h$ such that $f$ is homotopic to $z \mapsto h(z^2)$.
:::

::: exercise exr:mint-no-antipode {level=2}
Let $n \geq 1$ and let $f \colon S^n \to S^n$ be continuous with $f(\mathbf{x}) \neq -\mathbf{x}$ for all $\mathbf{x}$. Show that $\deg_2 f = 1$. Is the converse true?
:::

::: exercise exr:mint-antipodal {level=2}
Let $n \geq 1$. Show that the antipodal map of $S^n$ is not homotopic to a constant map. Deduce that each continuous $f \colon S^n \to S^n$ with $\deg_2 f = 0$ has a point with $f(\mathbf{x}) = \mathbf{x}$ and a point with $f(\mathbf{x}) = -\mathbf{x}$.
:::

::: exercise exr:mint-square-root {level=2}
Let $m \geq 2$ be an integer. Show that there is no continuous $s \colon S^1 \to S^1$ with $s(z)^m = z$ for all $z$ if $m$ is even. What does the argument give for $m = 3$?
:::

::: exercise exr:mint-ray-torus {level=2 compute=true}
Let $T$ be the torus of all points with $(\sqrt{x^2 + y^2} - 2)^2 + z^2 = 1$. Divide the square of the two angles into $n \times k$ rectangles and each of them into two triangles. This gives a closed mesh whose corners lie on $T$.

1. Take $10000$ random points in the box $|x|, |y| \leq 3.2$, $|z| \leq 1.2$. Compare the answer of @alg:mint-ray-parity with the sign of $(\sqrt{x^2 + y^2} - 2)^2 + z^2 - 1$, for the meshes $12 \times 6$, $24 \times 12$ and $48 \times 24$. How many points differ?
2. The mesh is not the torus. Find a $\delta$ for each mesh such that the two answers must agree at each point whose distance from $T$ is more than $\delta$, and prove it.
:::

::: exercise exr:mint-diagonal-euler {level=3}
Let $M$ be a compact manifold without boundary of dimension $1$ or $2$, with the diagonal $\Delta \subset M \times M$. Show that $\Delta \cdot \Delta \equiv \chi(M) \pmod 2$. For a surface take a smooth triangulation, and on each triangle with the barycentric coordinates $b_0, b_1, b_2$ the vector field with
$$ \dot b_i = b_i (b_i - b_0^2 - b_1^2 - b_2^2) . $$
:::

::: exercise exr:mint-projective-boundary {level=3}
Let $n \geq 2$ be even. Show that $\mathbb{R}P^n$ is not the boundary of a compact manifold. Suppose that $\mathbb{R}P^n = \partial W$, glue two copies of $W$ along the boundary, and use @prop:pdual-odd-euler. What about $n = 1$ and $n = 3$?
:::

::: exercise exr:mint-odd-polynomial {level=3}
1. Deduce from @prop:mint-bezout that a real polynomial of odd degree has a real root.
2. Let $q_1, \dots, q_n$ be real polynomials in $n$ variables of odd degrees $d_1, \dots, d_n$. Let the homogeneous parts of these highest degrees have only $\mathbf{0}$ as a common zero in $\mathbb{R}^n$. Show that $q_1, \dots, q_n$ have a common zero in $\mathbb{R}^n$.
3. Show by an example that the condition on the highest parts is needed.
:::

::: exercise exr:mint-lusternik {level=3}
1. Let $S^2 = F_1 \cup F_2 \cup F_3$ with closed sets $F_i$. Show that one of them contains two antipodal points. State and prove the same for $S^n$ and $n + 1$ closed sets.
2. Cover $S^2$ by four closed sets such that none contains two antipodal points.
:::

::: exercise exr:mint-necklace {level=4 source=matousek2003}
An open necklace has beads of $m$ colours, with an even number of beads of each colour. Two thieves want to cut it between beads and to share the pieces such that both get the same number of beads of each colour. Show that $m$ cuts are enough. First allow cuts through beads: a point $\mathbf{x} \in S^m$ gives $m + 1$ pieces of the lengths $x_0^2, \dots, x_m^2$ (for a necklace of length $1$), and the signs of the $x_j$ give the owners.
:::

## Talk about it

- Your friend draws a long tangled closed curve and puts a coin somewhere. You may lay one straight stick on the paper. How do you find out whether the coin is inside? What do you do if the stick touches the curve or lies on a crossing?
- Cut a paper Möbius band along its core, and then an annulus along its core. How many pieces do you get? Explain both results with $C \cdot C$.
- A sandwich has bread, cheese and ham. Which part of the statement about halving changes if you allow a bent cut, for example two half planes with a common edge? How many sets do you expect to halve? Give a reason and say what would be needed for a proof.

*Project.* Write a program for polygons in the plane that colours the regions of a closed curve as in @fig:mint-winding, pixel by pixel, with the ray test. Compare the time and the errors of the exact push with those of floating-point numbers, for a polygon with corners on the pixels.
