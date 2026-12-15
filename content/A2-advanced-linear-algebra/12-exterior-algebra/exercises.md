---
title: Exercises
---

::: exercise exr:wedge-compute {level=1}
Work in $\Lambda F^4$ with the basis $e_S$.

1. Write $(e_1 + e_2) \wedge (e_3 - e_4)$ in the basis of $\Lambda^2 F^4$.
2. Write $(e_1 + 2e_3) \wedge (e_2 + e_3) \wedge (e_1 - e_4)$ in the basis of $\Lambda^3 F^4$.
3. Find $(e_1 + e_2) \wedge (e_1 \wedge e_2 + e_3 \wedge e_4)$.
:::

::: exercise exr:wedge-alternating-check {level=1}
Which of these maps are multilinear, and which of the multilinear ones are alternating? For a map that is not alternating, give arguments that show it.

1. $(u, v) \mapsto u_1 v_2 - u_2 v_1$ on $F^2 \times F^2$.
2. $(u, v) \mapsto u_1 v_2 + u_2 v_1$ on $F^2 \times F^2$, with $F = \mathbb{R}$.
3. $(A, B) \mapsto AB - BA$ on pairs of $n \times n$ matrices.
4. $(u, v, w) \mapsto u \times (v \times w)$ on $(\mathbb{R}^3)^3$.
5. $(p, q) \mapsto p\, q' - p'\, q$ on pairs of real polynomials, where $p'$ is the derivative.
:::

::: exercise exr:wedge-dims {level=1}
Let $\dim V = 6$.

1. Find $\dim \Lambda^k V$ for $k = 0, \dots, 6$, and $\dim \Lambda V$. For which $k$ is $\Lambda^k V$ largest?
2. Find $\dim S^2 V$ and $\dim S^3 V$.
3. Check that $\dim V \otimes V = \dim S^2 V + \dim \Lambda^2 V$.
:::

::: exercise exr:wedge-independence-test {level=1}
In $\mathbb{R}^4$ let $v_1 = (1, 0, 1, 0)$ and $v_2 = (0, 1, 0, 1)$.

1. Compute $\omega = v_1 \wedge v_2$.
2. Use @cor:wedge-span to decide if $(1, 1, 1, 1)$ and $(1, 1, 0, 0)$ lie in the span of $v_1$ and $v_2$.
:::

::: exercise exr:wedge-cauchy-binet-compute {level=1}
Let $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 1 \\ 0 & 1 \\ 1 & 3 \end{bmatrix}$. Compute $\det(AB)$ directly and by @eq:wedge-cauchy-binet. What does the formula give for $\det(BA)$?
:::

::: exercise exr:wedge-triangle-area {level=1}
Find the area of the triangle in $\mathbb{R}^4$ with the vertices $(1, 0, 0, 0)$, $(0, 1, 0, 0)$ and $(0, 0, 1, 1)$ in two ways: by the Gram determinant and by the coefficients of a wedge.
:::

::: exercise exr:wedge-planes-meet {level=2}
Let $U$ and $W$ be subspaces of $V$ of dimensions $k$ and $l$, and let $\omega_U$ and $\omega_W$ be the wedges of bases of $U$ and of $W$.

1. Prove that $U \cap W = 0$ if and only if $\omega_U \wedge \omega_W \ne 0$.
2. In $F^4$, decide if the plane $U$ spanned by $e_1 + e_2$ and $e_3 + e_4$ meets the plane spanned by $e_1 + e_3$ and $e_2 + e_4$ in a nonzero vector, and the same for the plane spanned by $e_1$ and $e_3$.
3. Show that the planes in $F^4$ that meet $U$ in a nonzero vector have Plücker coordinates that satisfy one linear equation, and find it.
:::

::: exercise exr:wedge-lagrange {level=2}
1. Prove the Lagrange identity @eq:wedge-lagrange for $u, v \in \mathbb{R}^n$ by expanding both sides.
2. Deduce the Cauchy-Schwarz inequality $|\langle u, v \rangle| \le |u|\, |v|$, with equality if and only if $u$ and $v$ are dependent.
3. For $n = 3$, deduce $|u \times v|^2 = |u|^2 |v|^2 - \langle u, v \rangle^2$.
:::

::: exercise exr:wedge-hodge-r4 {level=2}
Let $V = \mathbb{R}^4$ with the standard inner product and orientation.

1. Find $\star e_S$ for the six sets $S$ with two elements.
2. Show that $\star \star = \mathrm{id}$ on $\Lambda^2 \mathbb{R}^4$, and find bases of the two eigenspaces of $\star$, for the eigenvalues $1$ and $-1$.
3. Show that $\omega \wedge \omega = \langle \omega, \star \omega \rangle \, \mathrm{vol}$ for $\omega \in \Lambda^2 \mathbb{R}^4$. Deduce that a nonzero $\omega$ with $\star \omega = \omega$ is not decomposable.
:::

::: exercise exr:wedge-symmetric-construction {level=2}
Let $B_k$ be the subspace of $V^{\otimes k}$ spanned by the differences of two pure tensors that differ by the swap of two factors.

1. Prove that $V^{\otimes k} / B_k$, with $v_1 \cdots v_k$ the class of $v_1 \otimes \dots \otimes v_k$, is a symmetric power of $V$.
2. For $V = F^2$ and $k = 2$, find a basis of $B_2$ and check that $\dim V^{\otimes 2} / B_2 = 3$.
:::

::: exercise exr:wedge-lean-finrank {level=2 lean=true}
In Mathlib the exterior power is `⋀[R]^n M`, and `exteriorPower.finrank_eq` says that its `finrank` is `(finrank R M).choose n`.

1. State and prove in Lean that `Module.finrank ℚ (⋀[ℚ]^2 (Fin 4 → ℚ)) = 6`.
2. Which part of @thm:wedge-basis does this check?
:::

::: exercise exr:wedge-lean-dependent {level=2 lean=true}
In Mathlib an alternating map of the vectors $v : \iota \to M$ is a term of `M [⋀^ι]→ₗ[R] N`. Find the lemma `AlternatingMap.map_linearDependent` and use it to prove: if `f : M [⋀^Fin 3]→ₗ[ℚ] N` and `¬ LinearIndependent ℚ v`, then `f v = 0`. Which part of @prop:wedge-alternating-rules is this?
:::

::: exercise exr:wedge-go-volume {level=2 compute=true}
Use the package `examples/A2/exterior`.

1. Write a test that draws three random vectors of $\mathbb{R}^5$ and compares `Norm(WedgeVectors(u, v, w))` with `GramVolume(u, v, w)`. How large is the difference for entries of size 1, and for entries of size $10^6$?
2. Draw two random vectors of $\mathbb{R}^4$ and evaluate `PluckerRelation` on their Plücker coordinates. It should be 0; how far from 0 is it?
3. How many products of numbers does `WedgeVectors` use for $k$ vectors of $\mathbb{R}^n$? Compare with the $\binom{n}{k}$ determinants of size $k$ in `Plucker`.
:::

::: exercise exr:wedge-n-minus-one {level=3}
Let $\dim V = n$. Prove that every element of $\Lambda^{n-1} V$ is decomposable. (For $n = 3$ this says that every 2-vector in space is the wedge of two vectors, so it is a parallelogram.) Hint: for $\omega \in \Lambda^{n-1} V$ let $\varphi_\omega$ be the linear form with $v \wedge \omega = \varphi_\omega(v)\, e_1 \wedge \dots \wedge e_n$. Show that $\omega \mapsto \varphi_\omega$ is an isomorphism $\Lambda^{n-1} V \to V^*$.
:::

::: exercise exr:wedge-charpoly {level=3}
Let $A$ be an $n \times n$ matrix.

1. Show that the diagonal entries of $C_k(A)$ are the principal minors $\det A[S, S]$, so that $\operatorname{tr} C_k(A)$ is their sum.
2. Prove that $\det(tI - A) = \sum_{k=0}^{n} (-1)^k \operatorname{tr} C_k(A) \; t^{n-k}$, with $C_0(A) = [1]$.
3. If $A$ is triangular with the diagonal $\lambda_1, \dots, \lambda_n$, show that $\operatorname{tr} C_k(A)$ is the sum of the products $\lambda_{s_1} \cdots \lambda_{s_k}$ over the $k$-element sets $S$.
:::

::: exercise exr:wedge-compound-det {level=3}
Let $A$ be a complex $n \times n$ matrix and $1 \le k \le n$. Prove that $\det C_k(A) = (\det A)^{\binom{n-1}{k-1}}$. Check it on @fig:wedge-compound. Hint: by @thm:inv-triangularization, $A = P T P^{-1}$ with $T$ upper triangular, and $C_k$ respects products. Show that $C_k(T)$ is upper triangular when the sets $S$ are in lexicographic order.
:::

::: exercise exr:wedge-cubic-polarization {level=3}
Let $f$ be a symmetric 3-linear form on $V$ and $c(v) = f(v, v, v)$.

1. Prove that $6 f(u, v, w) = c(u + v + w) - c(u + v) - c(u + w) - c(v + w) + c(u) + c(v) + c(w)$.
2. Conclude that if $6 \ne 0$ in $F$, then $c$ determines $f$, so that $(S^3 V)^*$ is the space of cubic forms on $V$.
3. Over $\mathbb{F}_3$, find a symmetric 3-linear form $f \ne 0$ on $\mathbb{F}_3^2$ with $c = 0$.
:::

::: exercise exr:wedge-lean-swap {level=3 lean=true}
In Lean, prove for `f : M [⋀^Fin 2]→ₗ[ℚ] N` and `u w : M` that `f ![u, w] = - f ![w, u]`. Use `AlternatingMap.map_swap`, which needs the swapped family written as `![u, w] ∘ Equiv.swap 0 1`. Which part of @prop:wedge-alternating-rules does this prove?
:::

::: exercise exr:wedge-plucker-general {level=4 source=harris1992}
For $k > 2$ the decomposable $k$-vectors are also cut out by quadratic equations. For a $k$-vector with the coordinates $p_S$, extend $p$ to sequences of $k$ indices by the sign of the sorting permutation, with $p = 0$ on sequences with a repeated index. Prove that $\omega$ is decomposable if and only if, for all sequences $i_1, \dots, i_{k-1}$ and $j_1, \dots, j_{k+1}$,
$$ \sum_{r=1}^{k+1} (-1)^r \, p_{i_1 \cdots i_{k-1} j_r} \; p_{j_1 \cdots \widehat{j_r} \cdots j_{k+1}} = 0 , $$
where the hat means that $j_r$ is left out. Check that for $k = 2$ these are the relations of @thm:wedge-decomposable.
:::

::: exercise exr:wedge-forms-r3 {level=4 source=flanders1963}
A differential form of degree $k$ on $\mathbb{R}^3$ is a field $\omega(x) = \sum_S f_S(x)\, dx_S$ of elements of $\Lambda^k (\mathbb{R}^3)^*$ whose coefficients are smooth functions, and the exterior derivative is $d\omega = \sum_S \sum_i \partial_i f_S \, dx_i \wedge dx_S$. Read the first chapters of Flanders' book and show:

1. Under $f\, dx_1 + g\, dx_2 + h\, dx_3 \leftrightarrow (f, g, h)$ and the Hodge star, $d$ on forms of degree 0, 1 and 2 becomes the gradient, the curl and the divergence.
2. $d(d\omega) = 0$ for every form, and this gives $\operatorname{curl} \operatorname{grad} = 0$ and $\operatorname{div} \operatorname{curl} = 0$.
:::

## Talk about it

- Explain to a friend why $u \wedge v$ in $\mathbb{R}^3$ carries the same information as the cross product $u \times v$, and why only the wedge makes sense in $\mathbb{R}^4$. Use @fig:wedge-hodge and @pit:wedge-cross-only-3.
- A1 defined the determinant by three rules and proved the product rule with elementary matrices. This chapter defined it by the action on $\Lambda^n V$. Discuss which definition you would teach first, and what each one makes easy.
- The Plücker coordinates turn the set of all planes through 0 in $F^4$ into the solutions of one quadratic equation. Discuss why it is useful to describe a set of subspaces by equations, and what is lost when you pass from a plane to its coordinates.
- Small project: build a cardboard or paper model of a parallelogram in space and its three shadows, as in @fig:wedge-projections, and check the identity $|u \wedge v|^2 = \sum_{i<j} p_{ij}^2$ with a ruler.
