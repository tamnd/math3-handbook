---
title: Exercises
---

::: exercise exr:exot-zero-bundle {level=1}
Show that $M_{0,0} \cong S^4 \times S^3$, and write down its homology groups with the theorem of Künneth. Compare them with @prop:exot-homology-sphere. Which other $M_{h,j}$ have the same homology groups?
:::

::: exercise exr:exot-seven-values {level=1}
Compute $\ell(M_{h,1-h})$ for $h = 1, 2, \dots, 7$. For which of these $h$ does the number prove that the manifold is exotic?
:::

::: exercise exr:exot-chain-determinant {level=1}
Plumb $m$ copies of the disc bundle of $TS^4$ along a chain with $m$ vertices. Show that the matrix of the intersection form has the determinant $m + 1$. Which group is $H_3$ of the boundary?
:::

::: exercise exr:exot-standard-classes {level=1}
Show that $28\mu(M_{h,1-h}) = 0$ exactly if $h$ is $0$, $1$, $8$ or $49$ modulo $56$. Find the smallest $h > 1$ for which $M_{h,1-h}$ is diffeomorphic to $S^7$.
:::

::: exercise exr:exot-mirror-bundle {level=2}
1. Show that $(u, v) \mapsto (\bar{u}, v)$ in the first chart extends to a diffeomorphism $M_{h,j} \to M_{-h,-j}$ that reverses the orientation. The orientation comes from the coordinates $u$ and $v$ of the first chart in both manifolds.
2. Do the same with $(u, v) \mapsto (u, \bar{v})$. What is the target?
3. Conclude that $M_{h,1-h}$ and $M_{1-h,h}$ are diffeomorphic with the orientation preserved. Compare this with the number $\ell$.
:::

::: exercise exr:exot-euler-number {level=2}
Let $e = h + j > 0$, and let $c_1, \dots, c_e$ be different real numbers. Put
$$ v = s(u) = \frac{(\bar{u} - c_1) \cdots (\bar{u} - c_e)}{(1 + |u|^2)^{e/2}} . $$

1. Show that $s$ extends to a smooth section of $E_{h,j}$ over all of $S^4$. Show that it has no zero at the point $u' = 0$.
2. Find its zeros and the sign of each zero. Show that the Euler number of $E_{h,j}$ is $\pm e$. What is the sign?
3. Find a section for $e < 0$ and for $e = 0$.
:::

::: exercise exr:exot-tree-boundary {level=2}
Let $W$ be the plumbing of disc bundles over $S^m$ along a tree, with arbitrary oriented vector bundles of rank $m$ at the vertices, $m \geq 3$. Show with the theorem of van Kampen that $\partial W$ is simply connected. Do not use dual handles. Which step fails for $m = 2$? Give an example.

*Hint.* Cut $\partial W$ along the products $S^{m-1} \times S^{m-1}$ over the boundaries of the discs.
:::

::: exercise exr:exot-times-line {level=2}
Let $\Sigma$ be an exotic sphere of dimension $7$. Show that $\Sigma \times \mathbb{R}$ is homeomorphic and not diffeomorphic to $S^7 \times \mathbb{R}$.

*Hint.* Suppose that $F$ is a diffeomorphism. Look at the piece between $F(\Sigma \times 0)$ and a sphere $S^7 \times a$ that is far away.
:::

::: exercise exr:exot-codimension-one {level=2}
Let $\Sigma$ be a homotopy sphere of dimension $n \geq 5$. Show that the following are equivalent.

1. $\Sigma$ is diffeomorphic to $S^n$.
2. $\Sigma$ is the boundary of a compact simply connected manifold with the homology of a point.
3. $\Sigma$ is diffeomorphic to a submanifold of $S^{n+1}$.

So no exotic sphere of dimension $n \geq 5$ is a hypersurface in $\mathbb{R}^{n+1}$.
:::

::: exercise exr:exot-other-functions {level=3}
1. Let $h + j = -1$. Show without @exr:exot-mirror-bundle that $f = \operatorname{Re}(v)/\sqrt{1 + |u|^2}$ is a smooth function on $M_{h,j}$. Use the coordinate $u'' = v'u'$. Find its critical points, its critical values and the indices.
2. Let $h + j = 1$. Show that $g = \operatorname{Re}(v')/\sqrt{1 + |u'|^2}$ is also a smooth function on $M_{h,j}$ with exactly two critical points, and that both are nondegenerate. Where are they?
:::

::: exercise exr:exot-e8-minors {level=3}
Let $T_q$ be the tree with a middle vertex and three arms of the lengths $1$, $2$ and $q$. Let $A_q$ be its matrix, with $2$ on the diagonal and $1$ for each edge. So $T_4$ is the graph $E_8$.

1. Number the vertices such that the single vertex of the first arm is the last one. Show that the leading principal minors are $2, 3, \dots, q + 4$ and at the end $\det A_q = 5 - q$.
2. Conclude again that $E_8$ is positive definite, so that its signature is $8$.
3. Plumb copies of the disc bundle of $TS^4$ along $T_6$. Show that the boundary is a homotopy sphere, and compute its number $\ell$. Which oriented class in $\Theta_7$ is it, by @thm:exot-eells-kuiper?
:::

::: exercise exr:exot-seven-classes {level=3}
Use only $\ell$, connected sums and one of Milnor's bundles.

1. Show that there are at least seven oriented homotopy spheres of dimension $7$ such that no two of them are diffeomorphic with the orientation preserved.
2. Show that the topological manifold $S^7$ has at least four smooth structures such that no two of the four manifolds are diffeomorphic.
:::

::: exercise exr:exot-minus-point {level=3}
Let $\Sigma$ be a homotopy sphere of dimension $n \geq 6$, and let $p \in \Sigma$. Show that $\Sigma \setminus \{p\}$ is diffeomorphic to $\mathbb{R}^n$. So an exotic sphere of dimension $7$ is $\mathbb{R}^7$ with one more point. What is exotic then?
:::

::: exercise exr:exot-mapping-class {level=3}
Let $G$ be the group of all diffeomorphisms of $S^6$ that preserve the orientation, up to isotopy.

1. Show that $\varphi \mapsto [\Sigma_\varphi]$ is a well defined map from $G$ to $\Theta_7$.
2. Show that $\Sigma_\varphi \# \Sigma_\psi \cong \Sigma_{\psi\varphi}$. So the map is a homomorphism.
3. Show that it is onto. Which diffeomorphisms represent its kernel?

*Hint for part 2.* Remove the second disc of $\Sigma_\varphi$ and the first disc of $\Sigma_\psi$.
:::

::: exercise exr:exot-brieskorn {level=4 source=brieskorn1966}
Show that the links $\Sigma(6r - 1, 3, 2, 2, 2)$ of @eq:exot-brieskorn with $r = 1, \dots, 28$ are homotopy spheres and represent the $28$ elements of $\Theta_7$.
:::

::: exercise exr:exot-gromoll-meyer {level=4 source=gromollmeyer1974}
Let $Sp(2)$ be the group of all quaternionic $2 \times 2$ matrices $A$ with $A\bar{A}^{T} = I$. The group $S^3$ acts on it by
$$ q \cdot A = \begin{pmatrix} q & 0 \\ 0 & q \end{pmatrix} A \begin{pmatrix} \bar{q} & 0 \\ 0 & 1 \end{pmatrix} . $$
Show that the quotient is an exotic sphere of dimension $7$ and that it has a metric whose sectional curvature is nowhere negative.
:::

::: exercise exr:exot-boundary-orders {level=2 compute=true}
Extend the table of @sec:exot-computing. Compute the order of $bP_{4k}$ for all dimensions $4k - 1 \leq 99$. For which of these $k$ is the order the product of a power of $2$ and one prime? How many digits has the order in dimension $99$?
:::

::: exercise exr:exot-lean-values {level=2 lean=true}
Prove in Lean that $k^2 - 1$ modulo $7$ is $0$, $1$, $3$ or $6$ for each odd integer $k$, and that $45 \cdot 8$ is not divisible by $7$. An infinite set of integers $k$ must become a finite list first. How do you do this?

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic

theorem milnor_values (k : ℤ) (hk : Odd k) :
    (k ^ 2 - 1) % 7 = 0 ∨ (k ^ 2 - 1) % 7 = 1 ∨
      (k ^ 2 - 1) % 7 = 3 ∨ (k ^ 2 - 1) % 7 = 6 := by
  sorry

theorem all_values : ∀ r ∈ ({0, 1, 3, 6} : Finset ℤ),
    ∃ k : ℤ, Odd k ∧ (k ^ 2 - 1) % 7 = r := by
  sorry

theorem plumbing_does_not_close (p₂ : ℤ) : 45 * 8 ≠ 7 * p₂ := by
  sorry
```
:::

## Talk about it

- A homeomorphism $M_{2,-1} \to S^7$ exists. Explain to a friend how it can be that no such map is smooth with a smooth inverse. Where does the picture of a "corner" help, and where is it misleading?
- Milnor found the exotic spheres when he looked for something else. He wanted to understand 8-manifolds with $H^4 = \mathbb{Z}$. In which step of this chapter can you still see the first question?
- The proof that a manifold is exotic is short, once $W$ is known. Why is it so important that we know $W$, and not only $M$?
- For $n = 12$ there is one smooth sphere and for $n = 11$ there are $992$. Which part of $\Theta_n$ makes the difference?

*Project.* Write a program that takes a tree with even numbers at its vertices. It computes the determinant and the signature of the plumbing matrix. If the determinant is $\pm 1$, it also computes the class of the boundary in $\Theta_7$. For this you need bundles over $S^4$ with other Euler numbers and their classes $p_1$. Which bundles $E_{h,j}$ have $p_1 = 0$? Find the smallest trees for as many of the $28$ classes as you can.
