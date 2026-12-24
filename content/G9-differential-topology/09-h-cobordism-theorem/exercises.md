---
title: Exercises
---

::: exercise exr:hcob-count {level=1}
Let $W$ be an h-cobordism with $c_\lambda$ handles of index $\lambda$ relative to $V$.

1. Show that $\sum_\lambda (-1)^\lambda c_\lambda = 0$.
2. Let $\dim W = 6$, and let all indices lie between $2$ and $4$. Which ranks do $D_3$ and $D_4$ have?
3. Let all handles have the index $3$ or $4$. What do you know about $c_3$, $c_4$ and $D_4$?
:::

::: exercise exr:hcob-one-five {level=1}
Two $\lambda$-handles and two $(\lambda+1)$-handles have the matrix $D_{\lambda+1} = \begin{pmatrix} 1 & 5 \\ 0 & 1 \end{pmatrix}$.

1. Which slides bring it to the identity matrix?
2. Write down $P$ and $P^{-1}$ as in @eq:hcob-basis.
3. Suppose that there is also a handle of index $\lambda + 2$. What is its column in $D_{\lambda+2}$?
:::

::: exercise exr:hcob-dimensions {level=1}
1. Let $P$ be a manifold of dimension $6$ that contains two embedded spheres of the dimensions $r \leq s$ with $r + s = 6$. For which $r$ and $s$ can you use @thm:hcob-whitney-trick, and with which condition on fundamental groups?
2. Let $\dim W = 6$ and $\lambda = 2$. Which dimensions have the level $N_2$, the attaching spheres of the 3-handles and the belt spheres of the 2-handles?
3. Which hypothesis of the trick fails for $\dim W = 6$ and $\lambda = 3$?
:::

::: exercise exr:hcob-cylinder-pair {level=1}
Take the annulus $S^1 \times [0, 1]$ with $V = S^1 \times 0$. Draw a decomposition with one cancelling pair of the indices $0$ and $1$, and one with a pair of the indices $1$ and $2$. Mark the attaching sphere, the belt sphere and their common point in both pictures, and write down the matrices.
:::

::: exercise exr:hcob-three-slides {level=2}
1. Bring $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ to the identity matrix with three slides, each with one of the signs $\pm 1$.
2. Show that no list of slides brings $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ to the identity matrix. Do it with slides and one change of orientation.
3. What do the slides of part 1 do to the basis $e_1$, $e_2$ of $C_{\lambda+1}$?
:::

::: exercise exr:hcob-other-side {level=2}
Let $W$ be a compact oriented manifold with $\partial W = V \sqcup V'$ and $H_*(W, V) = 0$.

1. Show with @thm:hndl-duality that $H_*(W, V') = 0$.
2. Show the same with the matrices of a handle decomposition and of its dual.
3. Complete the proof of the equivalence of the conditions 2 and 3 in @prop:hcob-homology-form.
:::

::: exercise exr:hcob-contractible {level=2}
Let $M$ be a compact oriented $n$-manifold, $n \geq 2$, with the homology of a point.

1. Show that $\partial M$ is not empty.
2. Show that $\partial M$ has the homology of $S^{n-1}$.
3. Let $n = 3$. Show that each component of $\partial M$ is a sphere, and that there is only one.
:::

::: exercise exr:hcob-minus-disc {level=2}
Let $\Sigma$ be a homotopy sphere of dimension $n \geq 3$, and let $f \colon D^n \to \Sigma$ be a smooth embedding. Show that $M = \Sigma \setminus f(\operatorname{int} D^n)$ is simply connected and has the homology of a point.
:::

::: exercise exr:hcob-linear-gluing {level=2}
Glue two discs along their boundary with a diffeomorphism $\varphi$ of $S^{n-1}$.

1. Let $\varphi$ be the restriction of an orthogonal map. Show that $D^n \cup_\varphi D^n$ is diffeomorphic to $S^n$.
2. Show the same if $\varphi$ is the restriction of a diffeomorphism of $D^n$.
3. Let $\varphi$ and $\psi$ be diffeomorphisms of $S^{n-1}$, and let $\psi$ be isotopic to the identity. Show that $D^n \cup_{\varphi\psi} D^n \cong D^n \cup_\varphi D^n$.
:::

::: exercise exr:hcob-four-handles {level=3}
Let $M$ be a closed simply connected 6-manifold with the homology groups of $S^3 \times S^3$. Show that $M$ has a handle decomposition with four handles, of the indices $0$, $3$, $3$ and $6$.

*Hint.* Take out two discs. The proof of the h-cobordism theorem uses only one homology group for each index that it removes.
:::

::: exercise exr:hcob-slice-exterior {level=3}
Let $\Delta \subset D^{n+3}$ be a smooth disc of dimension $n + 1$, $n \geq 1$, that meets $S^{n+2} = \partial D^{n+3}$ transversally and exactly in its boundary $K \cong S^n$. Let $X$ be the complement of a thin open tube around $\Delta$ in $D^{n+3}$, and $Y = X \cap S^{n+2}$ the complement of the tube around $K$.

1. Show that $X$ has the homology of a circle. Which circle generates $H_1(X)$?
2. Show that $Y$ has the homology of a circle too, and that $H_*(X, Y) = 0$.

*Hint.* Compute $H_*(D^{n+3}, X)$ by excision. The normal bundle of a disc is trivial.
:::

::: exercise exr:hcob-surface-curves {level=3}
Let $F$ be a closed oriented surface of genus $2$ and $M \subset F$ a circle that cuts it into two parts $F_1$ and $F_2$ of genus $1$. Find a circle $N \subset F$ that meets $M$ transversally in two points with opposite signs, such that no isotopy of $F$ moves $M$ away from $N$. Which hypothesis of the Whitney trick is missing in addition to the dimensions?

*Hint.* Look at the class of $N$ in $H_1(F) = H_1(F_1) \oplus H_1(F_2)$.
:::

::: exercise exr:hcob-schoenflies {level=3}
Let $S \subset S^n$ be a smooth submanifold that is diffeomorphic to $S^{n-1}$, and let $n \geq 6$. Show that $S$ cuts $S^n$ into two parts, and that the closure of each part is diffeomorphic to $D^n$.

*Hint.* Use the theorem of van Kampen and the sequence of Mayer and Vietoris for the two parts, then @thm:hcob-disc.
:::

::: exercise exr:hcob-no-one-handles {level=3}
Let $M$ be a closed simply connected manifold of dimension $n \geq 5$.

1. Show that $M$ has a handle decomposition with one 0-handle, one $n$-handle and all other indices between $2$ and $n - 2$.
2. Let $n = 5$. Show that the numbers of 2-handles and of 3-handles in this decomposition are equal, and that $H_2(M)$ is the cokernel of a square matrix.
3. Show conversely that a closed manifold with a decomposition as in part 1 is simply connected.

*Hint.* Take out two discs and use @prop:hcob-index-0-1.
:::

::: exercise exr:hcob-with-boundary {level=4 source=kosinski1993}
The ends of an h-cobordism can have a boundary. Let $W$ be a compact manifold with corners whose boundary is $V \cup Q \cup V'$. Here $Q \cong \partial V \times [0, 1]$ meets $V$ in $\partial V \times 0$ and $V'$ in $\partial V' = \partial V \times 1$. Let $W$, $V$ and $V'$ be simply connected, let $H_*(W, V) = 0$ and $\dim W \geq 6$. Show that the diffeomorphism $Q \cong \partial V \times [0, 1]$ extends to a diffeomorphism $W \cong V \times [0, 1]$. Go through the proof of this chapter and say what changes. Does the boundary $\partial V$ have to be connected?
:::

::: exercise exr:hcob-mazur {level=4 source=mazur1961}
Let $K$ be a circle in $S^1 \times S^2 = \partial(S^1 \times D^3)$ that is homotopic to $S^1 \times \mathrm{pt}$. Attach a 2-handle to $S^1 \times D^3$ along $K$ with some framing, and call the result $M$.

1. Show that $M$ is contractible and that $\partial M$ has the homology of $S^3$.
2. Show that $M \cong D^4$ if $K = S^1 \times \mathrm{pt}$, for each framing.
3. Mazur finds a circle $K$ such that $\pi_1(\partial M)$ is not trivial. Read his construction, and draw $K$. Conclude that $M$ is not homeomorphic to $D^4$.
4. Show that $M \times [0, 1] \cong D^5$ for each $K$.
:::

::: exercise exr:hcob-random-matrices {level=2 compute=true}
Take 500 random matrices of determinant $1$ and of the sizes $2$ to $8$. Make each of size $c$ as a product of $6c$ random elementary matrices $I \pm E_{ij}$. Bring them to the identity matrix with @alg:hcob-reduce, and check the lists with @alg:hcob-check. How does the number of lines depend on the size? How large do the entries become on the way?
:::

::: exercise exr:hcob-lean-matrices {level=2 lean=true}
Prove in Lean that the two elementary matrices $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ generate the group of integral $2 \times 2$ matrices with determinant $1$. So slides are enough for size $2$. Mathlib knows that the matrices `S` and `T` generate it.

```lean
import Mathlib.LinearAlgebra.Matrix.FixedDetMatrices

open Matrix ModularGroup Subgroup
open scoped MatrixGroups

def upper (m : ℤ) : SL(2, ℤ) := ⟨!![1, m; 0, 1], by simp [Matrix.det_fin_two]⟩

def lower (m : ℤ) : SL(2, ℤ) := ⟨!![1, 0; m, 1], by simp [Matrix.det_fin_two]⟩

theorem S_eq : S = upper (-1) * lower 1 * upper (-1) := by
  sorry

theorem slides_generate :
    closure {upper 1, lower 1} = (⊤ : Subgroup SL(2, ℤ)) := by
  sorry
```
:::

## Talk about it

- The h-cobordism theorem says that the manifold is a cylinder. It does not say which slides show it. Which steps of the proof can a computer make, and which ones need more than the matrices?
- In dimension $3$ the Poincaré conjecture was the hard case, in high dimensions it was solved forty years earlier. Explain to a friend why more dimensions can make a problem easier.
- "Homology decides everything for simply connected manifolds." Find the exact statement that is true, and an example against the sentence as it stands.

*Project.* Read Sections 5 to 9 of Milnor's lectures [@milnor1965b]. Make a table of his steps beside the steps of this chapter. Where does he use a gradient-like field, and where do we use an attaching map?
