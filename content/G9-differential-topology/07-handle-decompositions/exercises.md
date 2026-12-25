---
title: Exercises
---

::: exercise exr:hndl-annulus-mobius {level=1}
1. Find handle decompositions with the least number of handles for the annulus $S^1 \times [0, 1]$ and for the Möbius band.
2. Find such decompositions of the annulus relative to one boundary circle, and relative to both circles.
:::

::: exercise exr:hndl-extreme-index {level=1}
Describe the attaching sphere and the belt sphere of a handle of index $0$ and of a handle of index $n$. What happens in both cases to the number of components of the upper boundary? What is special for $n = 1$?
:::

::: exercise exr:hndl-count {level=1}
Let $c_\lambda$ be the numbers of handles in a decomposition.

1. A closed connected 3-manifold has a decomposition with one 0-handle, five 1-handles and one 3-handle. How many 2-handles are there?
2. A closed 4-manifold has a decomposition with one 0-handle, $b$ handles of index $2$ and one 4-handle. Find $\chi$ and all homology groups.
3. What is the least number of handles of a closed oriented surface of genus $g$?
:::

::: exercise exr:hndl-dual-projective {level=1}
Take the decomposition of $\mathbb{R}P^2$ with one handle of each index $0$, $1$, $2$.

1. Describe the dual decomposition and its matrices.
2. Put the matrices into @eq:hndl-dual-matrix. Why does the formula fail? For which coefficients does it hold?
:::

::: exercise exr:hndl-sphere-product {level=2}
Let $p, q \geq 1$.

1. Find a decomposition of $S^p \times S^q$ with four handles, of the indices $0$, $p$, $q$ and $p + q$. What are the attaching spheres of the two handles in the middle, and how do they lie in the boundary $S^{p+q-1}$ of the 0-handle?
2. Show that all matrices $D_\lambda$ of this decomposition are $0$, and find the homology.
:::

::: exercise exr:hndl-torus-slope {level=2}
Attach a 2-handle to the solid torus $V = S^1 \times D^2$ along a straight curve on the torus $\partial V$ that runs $p \geq 0$ times along $V$ and $q$ times around the meridian, with $p$ and $q$ coprime. Call the result $W$.

1. Show that $\partial W$ is a sphere.
2. Compute $\pi_1(W)$ and $H_2(W)$.
3. Show that $W$ is a ball for $p = 1$. Describe $W$ for $p = 0$ and for $p \geq 2$ with a closed manifold.
:::

::: exercise exr:hndl-surface-one-disc {level=2}
Prove @prop:hndl-one-zero-handle for closed connected surfaces without the text. Draw a picture for each step: a disc with a strip that leads to another disc, the graph of all discs and strips, and the same from above.
:::

::: exercise exr:hndl-simply-connected {level=2}
1. Show with @thm:hndl-surfaces that a closed connected surface with the trivial fundamental group is diffeomorphic to $S^2$.
2. Let $F$ be a compact connected surface with a boundary that is not empty, and let $\pi_1(F)$ be trivial. Show that $F$ is diffeomorphic to $D^2$.
:::

::: exercise exr:hndl-boundary-sum {level=2}
Let $W$ and $W'$ be compact connected oriented $4k$-manifolds with boundary, $k \geq 1$. Show that the intersection form of the boundary connected sum $W \natural W'$ is the orthogonal sum $Q_W \oplus Q_{W'}$, and that $\sigma(W \natural W') = \sigma(W) + \sigma(W')$. Which framed link gives $W_L \natural W_{L'}$?
:::

::: exercise exr:hndl-free-group {level=2}
1. A compact connected manifold $W$ of dimension $n \geq 2$ has a decomposition with one 0-handle and $g$ handles of index $1$. Show that $\pi_1(W)$ is free with $g$ generators.
2. Show that the thick torus $T^2 \times [0, 1]$ and the closed 3-manifolds have no decomposition of this kind.
:::

::: exercise exr:hndl-lens-sum {level=2}
Let $M = L(p, q) \# L(p', q')$ with $p, p' \geq 2$.

1. Find a decomposition of $M$ with one 0-handle and one 3-handle, its matrices and its homology.
2. Let $p = 2$ and $p' = 3$. Find a list of column and row operations of the kind of @eq:hndl-slide-action that changes $D_2$ to a matrix with the entries $1$ and $6$. Compare the homology of $M$ with that of $L(6, 1)$.
3. Are $M$ and $L(6, 1)$ homotopy equivalent?
:::

::: exercise exr:hndl-heegaard-genus {level=3}
1. Show that each closed connected 3-manifold, oriented or not, has $\chi = 0$. Use one surface that divides it.
2. Let $M$ have a Heegaard splitting of genus $g$. Show that $\pi_1(M)$ has $g$ generators. So $g \geq 3$ for the torus $T^3$.
3. Find a Heegaard splitting of $T^3$ of genus $3$.
:::

::: exercise exr:hndl-hopf-attaching {level=3}
Let $p_2 = [0, 0, 1] \in \mathbb{C}P^2$ and let $W$ be $\mathbb{C}P^2$ without a small open ball around $p_2$.

1. Show that $W$ has the line $\mathbb{C}P^1 = \{ z_2 = 0 \}$ as a deformation retract. Show that the attaching map of the 4-handle, followed by the retraction, is the Hopf map $h \colon S^3 \to \mathbb{C}P^1$, $h(z_0, z_1) = [z_0, z_1]$.
2. Look at the attaching map $\varphi_1$ of the 2-handle in @eq:hndl-unknot-framing, $\varphi_1(z, y)$ with $y$ fixed. Show that these circles are fibres of $h$. So any two fibres of $h$ are linked once.
3. Show that $h$ is not homotopic to a constant map.
:::

::: exercise exr:hndl-surgery-product {level=3}
Let $p \geq 0$ and $q \geq 1$, and let $S^p \times D^q \subset S^{p+q}$ be the standard tube of the sphere $S^p \subset \mathbb{R}^{p+1} \times 0$.

1. Show that surgery on it gives $S^{p+1} \times S^{q-1}$.
2. Glue a ball to the trace along $S^{p+q} \times 0$. Which manifold is this?
3. Let $A \colon S^p \to \mathrm{SO}(q)$ be smooth and use the framing $(x, y) \mapsto (x, A(x)y)$. Show that the result of the surgery is the total space of a bundle over $S^{p+1}$ with the fibre $S^{q-1}$.
:::

::: exercise exr:hndl-unimodular {level=3}
1. Show that each symmetric integer matrix $Q$ is the linking matrix of a framed link.
2. For which $Q$ does the boundary of the 4-manifold have the homology of $S^3$? Find all such matrices with two rows.
3. Find a framed link with two components, with linking number $1$ and framings $n_1$, $n_2$, for each finite cyclic group as $H_1(\partial W_L)$.
:::

::: exercise exr:hndl-poincare-sphere {level=4 source=gompfstipsicz1999}
Let $M = \partial W$ be the boundary of the 4-manifold of @ex:hndl-e8. Let $P$ be a sphere $S^2$ without three open discs.

1. Show that $M$ is the union of $P \times S^1$ and three solid tori $T_1$, $T_2$, $T_3$. Show that the class of the circle $t = x \times S^1$ is $\pm 2$, $\pm 3$ and $\pm 5$ times a generator in $H_1(T_1)$, $H_1(T_2)$ and $H_1(T_3)$.
2. Find a Heegaard splitting of $M$ of genus $2$. (Join $T_1$ and $T_2$ with a tube.)
3. Show that $\pi_1(M)$ has a homomorphism onto the alternating group $A_5$. So $M$ has the homology of $S^3$, but it is not homotopy equivalent to $S^3$.
:::

::: exercise exr:hndl-random-links {level=2 compute=true}
Choose $100$ random symmetric matrices with four rows and with entries between $-s$ and $s$. By @exr:hndl-unimodular each of them belongs to a framed link with four components.

1. Compute $H_1$ of the boundary for each matrix, with @alg:hndl-homology. Check the order of each finite group with the determinant.
2. For $s = 1$ and $s = 3$ count the finite groups and the trivial groups. For $s = 1$ compute the exact share of all matrices too. What do you expect for large $s$?
:::

::: exercise exr:hndl-lean-matrices {level=2 lean=true}
Prove two algebraic facts in Lean. If the determinant of an integer matrix $A$ is $\pm 1$, then each integer vector is $Aw$ for an integer vector $w$, so the cokernel is $0$. For a finite complex of finite dimensional vector spaces over $\mathbb{Q}$ the alternating sum of the dimensions is equal to that of the homology. In the code the space `C (k + 1)` stands at place $k$, the complex ends at place $n$, and the maps at both ends are $0$.

```lean
example {n : ℕ} (A : Matrix (Fin n) (Fin n) ℤ) (h : A.det = 1 ∨ A.det = -1)
    (v : Fin n → ℤ) : ∃ w, A.mulVec w = v := by
  sorry

/-- The dimension of the homology at `B` for `A → B → C`. -/
noncomputable def homologyDim {A B C : Type} [AddCommGroup A] [Module ℚ A]
    [AddCommGroup B] [Module ℚ B] [AddCommGroup C] [Module ℚ C]
    (f : A →ₗ[ℚ] B) (g : B →ₗ[ℚ] C) : ℕ :=
  finrank ℚ (LinearMap.ker g ⧸ (LinearMap.range f).submoduleOf (LinearMap.ker g))

example (C : ℕ → Type) [∀ k, AddCommGroup (C k)] [∀ k, Module ℚ (C k)]
    [∀ k, FiniteDimensional ℚ (C k)] (d : ∀ k, C (k + 1) →ₗ[ℚ] C k)
    (hd : ∀ k, d k ∘ₗ d (k + 1) = 0) (n : ℕ) (h0 : d 0 = 0) (hn : d (n + 1) = 0) :
    ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * finrank ℚ (C (k + 1)) =
      ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * homologyDim (d (k + 1)) (d k) := by
  sorry
```
:::

## Talk about it

- A friend says: "The matrices tell me everything about the manifold." Which examples of this chapter show that this is wrong? What do the matrices tell you, and what is in the pictures only?
- Cut a long paper strip, make some full turns in it and glue its ends. How can you measure the number of turns with a thread along the edge? What does the number have to do with a framing?
- You have a ball of clay, some sticks of clay and some plates. In which order would you build a hollow torus, and in which order does a potter build it? Compare the two with the order of the handles by their index.

*Project.* Choose a small house or a machine part and describe its surface as a boundary of a solid with handles. Count the 0-handles, the 1-handles and the 2-handles of the solid, and compute the genus of each boundary surface from these numbers. Then write the matrices, run the program of @sec:hndl-computing, and compare the homology with what you see.
