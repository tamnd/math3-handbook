---
title: Solutions
---

## Check yourself

::: answer chk:wedge-multilinear
1. Both are alternating. The triple product is $\det[u \; v \; w]$, which is 0 when two vectors are equal, and $u \times u = 0$ by @def:cross-product.
2. $f(e_3, e_1, e_2) = 2$, because the cycle $(1\,2\,3) \mapsto (3\,1\,2)$ is two swaps. $f(e_1 + e_2, e_2, e_3) = f(e_1, e_2, e_3) + f(e_2, e_2, e_3) = 2 + 0 = 2$.
3. All 3-linear forms: $2^3 = 8$. Alternating ones: 0, because three vectors of $F^2$ are always dependent.
:::

::: answer chk:wedge-powers
1. $e_1 \wedge e_2 + 3\, e_1 \wedge e_3 + e_2 \wedge e_3$. The term $-2\, e_3 \wedge e_1$ becomes $+2\, e_1 \wedge e_3$, and $-e_3 \wedge e_2$ becomes $e_2 \wedge e_3$.
2. $1, 5, 10, 10, 5, 1$.
3. $+e_1 \wedge e_2 \wedge e_3 \wedge e_4$: the order $4, 2, 1, 3$ has the four pairs $(4, 2)$, $(4, 1)$, $(4, 3)$ and $(2, 1)$ out of order, so four swaps sort it.
:::

::: answer chk:wedge-determinant
1. $T e_1 = e_1$ and $T e_2 = e_1 + 2 e_2$, so $T e_1 \wedge T e_2 = 2\, e_1 \wedge e_2$ and $\det T = 2$.
2. $C_2(A)$ is $3 \times 3$, and $C_3(A)$ is the $1 \times 1$ matrix $[\det A]$.
3. The $2 \times 2$ minors of $A$ on the columns $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ are $1$, $1$ and $-1$, and those of $B = A^{\mathsf T}$ on the same rows are equal to them. So $\det(AB) = 1 + 1 + 1 = 3$. Directly, $AA^{\mathsf T} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ has the determinant 3.
:::

::: answer chk:wedge-algebra
1. $e_1 \wedge e_2 \wedge e_3 + e_2 \wedge e_3 \wedge e_4$, since $e_4 \wedge e_2 \wedge e_3$ needs two swaps.
2. The pairs $(2, 1)$, $(4, 1)$ and $(4, 3)$ are out of order, so $e_{\{2, 4\}} \wedge e_{\{1, 3\}} = -e_1 \wedge e_2 \wedge e_3 \wedge e_4$.
3. No. $(1, 1, 0) \wedge (0, 1, 1) = e_1 \wedge e_2 + e_1 \wedge e_3 + e_2 \wedge e_3$, and its wedge with $e_1 - e_3$ is $-e_{123} + e_{123} = 0$. Indeed $(1, 0, -1) = (1, 1, 0) - (0, 1, 1)$.
4. $2^5 = 32$, and the even part has $1 + 10 + 5 = 16$.
:::

::: answer chk:wedge-plucker
1. $(p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}) = (0, 1, 1, 1, 1, 0)$, and $0 \cdot 0 - 1 \cdot 1 + 1 \cdot 1 = 0$.
2. The first: it is $e_1 \wedge (e_2 + e_3 + e_4)$, and its relation is $0 - 0 + 0 = 0$. The second has $p_{13} = p_{24} = 1$, and the relation gives $0 - 1 + 0 = -1 \ne 0$.
3. They are all multiplied by 3, by part 1 of @prop:wedge-subspace.
:::

::: answer chk:wedge-volume
1. The Gram matrix is $\begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$ with the determinant 6. The wedge is $-e_1 \wedge e_2 - 2\, e_1 \wedge e_3 - e_2 \wedge e_3$, and $1 + 4 + 1 = 6$. The area is $\sqrt 6$.
2. $\star e_1 = e_2 \wedge e_3 \wedge e_4$, and $\star (e_1 \wedge e_3) = -e_2 \wedge e_4$, because $e_1 \wedge e_3 \wedge e_2 \wedge e_4 = -\mathrm{vol}$.
3. On $\Lambda^1 \mathbb{R}^4$, $\star \star = (-1)^{1 \cdot 3} = -\mathrm{id}$. On $\Lambda^2 \mathbb{R}^4$, $\star \star = (-1)^{2 \cdot 2} = \mathrm{id}$.
:::

::: answer chk:wedge-symmetric
1. $\dim S^2 F^3 = \binom{4}{2} = 6$ and $\dim S^3 F^2 = \binom{4}{3} = 4$. The basis of $S^2 F^3$ is $e_1^2, e_1 e_2, e_1 e_3, e_2^2, e_2 e_3, e_3^2$.
2. $\begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix}$: the term $4 x_1 x_2$ is split evenly between the two places off the diagonal.
3. $M = \begin{bmatrix} 1 & 1 \\ 1 & 3 \end{bmatrix} + \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$.
:::

## Exercises

::: solution exr:wedge-compute
1. $e_1 \wedge e_3 - e_1 \wedge e_4 + e_2 \wedge e_3 - e_2 \wedge e_4$.
2. First $(e_1 + 2e_3) \wedge (e_2 + e_3) = e_1 \wedge e_2 + e_1 \wedge e_3 - 2\, e_2 \wedge e_3$. The wedge with $e_1$ kills the first two terms and gives $-2\, e_2 \wedge e_3 \wedge e_1 = -2\, e_{123}$. The wedge with $-e_4$ gives $-e_{124} - e_{134} + 2\, e_{234}$. The result is $-2\, e_{123} - e_{124} - e_{134} + 2\, e_{234}$, where $e_{ijk} = e_i \wedge e_j \wedge e_k$.
3. The terms $e_1 \wedge e_1 \wedge e_2$ and $e_2 \wedge e_1 \wedge e_2$ are 0, so the result is $e_{134} + e_{234}$.
:::

::: solution exr:wedge-alternating-check
1. Bilinear and alternating: $u_1 u_2 - u_2 u_1 = 0$.
2. Bilinear and symmetric, not alternating: $u = v = e_1 + e_2$ gives 2.
3. Bilinear, because the matrix product is bilinear, and alternating, because $AA - AA = 0$.
4. Trilinear, because the cross product is bilinear. Not alternating: $e_1 \times (e_1 \times e_2) = e_1 \times e_3 = -e_2 \ne 0$. The map is 0 when $v = w$, but alternating asks for 0 at every pair of equal arguments.
5. Bilinear, because the derivative is linear, and alternating: $p p' - p' p = 0$.
:::

::: solution exr:wedge-dims
1. $1, 6, 15, 20, 15, 6, 1$, with the sum $2^6 = 64$. The largest is $\Lambda^3 V$.
2. $\binom{7}{2} = 21$ and $\binom{8}{3} = 56$.
3. $36 = 21 + 15$, as @prop:wedge-tensor-square says when $1 + 1 \ne 0$. The dimensions agree over every field.
:::

::: solution exr:wedge-independence-test
1. $\omega = (e_1 + e_3) \wedge (e_2 + e_4) = e_1 \wedge e_2 + e_1 \wedge e_4 - e_2 \wedge e_3 + e_3 \wedge e_4$.
2. $(1, 1, 1, 1) = v_1 + v_2$, and indeed $(v_1 + v_2) \wedge v_1 \wedge v_2 = 0$, so it is in the span. For $w = (1, 1, 0, 0)$ the computation gives $w \wedge \omega = -e_{123} - e_{124} + e_{134} + e_{234} \ne 0$, so $w$ is not in the span.
:::

::: solution exr:wedge-cauchy-binet-compute
$AB = \begin{bmatrix} 2 & 3 \\ 1 & 4 \end{bmatrix}$, so $\det(AB) = 5$. The minors of $A$ on the columns $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ are $1$, $1$, $2$, and those of $B$ on the same rows are $2$, $5$, $-1$. So $1 \cdot 2 + 1 \cdot 5 + 2 \cdot (-1) = 5$. The product $BA$ is $3 \times 3$ and passes through $F^2$, so the case $k = 3 > 2$ of @cor:wedge-cauchy-binet gives $\det(BA) = 0$.
:::

::: solution exr:wedge-triangle-area
The edges from the first vertex are $u = (-1, 1, 0, 0)$ and $v = (-1, 0, 1, 1)$. The Gram matrix is $\begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$ with the determinant 5. The coefficients of $u \wedge v$ are $(p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}) = (1, -1, -1, 1, 1, 0)$, and the sum of their squares is 5. The parallelogram has the area $\sqrt 5$, and the triangle has half of it, $\sqrt 5 / 2$.
:::

::: solution exr:wedge-planes-meet
1. Let $u_1, \dots, u_k$ and $w_1, \dots, w_l$ be the bases. If $x \ne 0$ lies in $U \cap W$, then $x = \sum a_i u_i = \sum b_j w_j$ with coefficients that are not all 0, and the $k + l$ vectors are dependent. Conversely, a dependence $\sum a_i u_i + \sum b_j w_j = 0$ with coefficients not all 0 gives $x = \sum a_i u_i = -\sum b_j w_j$ in $U \cap W$, and $x \ne 0$ because each basis is independent. So $U \cap W = 0$ if and only if the $k + l$ vectors are independent, and @thm:wedge-independence finishes the proof.
2. $\omega_U = e_{13} + e_{14} + e_{23} + e_{24}$. The first pair meets: $e_1 + e_2 + e_3 + e_4$ lies in both planes, and the wedge $\omega_U \wedge (e_1 + e_3) \wedge (e_2 + e_4)$ is 0. For the plane of $e_1$ and $e_3$, only $e_{24} \wedge e_{13} = -e_{1234}$ survives, so the planes meet only in 0.
3. A plane with the coordinates $p_{ij}$ meets $U$ if and only if $\omega \wedge \omega_U = 0$. With the signs of @thm:wedge-decomposable this is $(-p_{13} + p_{14} + p_{23} - p_{24})\, e_{1234} = 0$, one linear equation $p_{14} + p_{23} - p_{13} - p_{24} = 0$. For the two planes of part 2 its left side is $0$ and $-1$.
:::

::: solution exr:wedge-lagrange
1. The left side is $\sum_{i, j} u_i^2 v_j^2 - \sum_{i, j} u_i v_i u_j v_j$. The terms with $i = j$ cancel. For $i < j$ the four remaining terms with the indices $i$ and $j$ are $u_i^2 v_j^2 + u_j^2 v_i^2 - 2 u_i v_i u_j v_j = (u_i v_j - u_j v_i)^2$.
2. The right side is not negative, so $\langle u, v \rangle^2 \le |u|^2 |v|^2$. Equality holds if and only if all $u_i v_j - u_j v_i$ are 0, that is $u \wedge v = 0$, and by @thm:wedge-independence this means that $u$ and $v$ are dependent.
3. By @ex:wedge-cross the coordinates of $u \times v$ are $p_{23}$, $-p_{13}$ and $p_{12}$, so $|u \times v|^2$ is the right side of the identity.
:::

::: solution exr:wedge-hodge-r4
1. $\star e_{12} = e_{34}$, $\star e_{13} = -e_{24}$, $\star e_{14} = e_{23}$, $\star e_{23} = e_{14}$, $\star e_{24} = -e_{13}$, $\star e_{34} = e_{12}$. For example $e_{14} \wedge e_{23} = e_1 \wedge e_4 \wedge e_2 \wedge e_3$ needs two swaps, so $\varepsilon(\{1, 4\}) = 1$.
2. Here $k(n - k) = 4$, so $\star \star = \mathrm{id}$, and the eigenvalues are $\pm 1$. A basis for $1$ is $e_{12} + e_{34}$, $e_{13} - e_{24}$, $e_{14} + e_{23}$, and a basis for $-1$ is $e_{12} - e_{34}$, $e_{13} + e_{24}$, $e_{14} - e_{23}$.
3. Put $\alpha = \omega$ and $\beta = \star \omega$ in @eq:wedge-hodge: $\omega \wedge \star \star \omega = \langle \omega, \star \omega \rangle \mathrm{vol}$, and $\star \star \omega = \omega$. If $\star \omega = \omega \ne 0$, then $\omega \wedge \omega = |\omega|^2 \mathrm{vol} \ne 0$, while a decomposable $\omega = u \wedge v$ has $\omega \wedge \omega = 0$.
:::

::: solution exr:wedge-symmetric-construction
1. The map $(v_1, \dots, v_k) \mapsto$ the class of $v_1 \otimes \dots \otimes v_k$ is $k$-linear. A swap of two arguments changes the tensor by an element of $B_k$, so the class does not change, and the map is symmetric. For a symmetric $f$, the linear map $\tilde L$ on $V^{\otimes k}$ with $\tilde L(v_1 \otimes \dots \otimes v_k) = f(v_1, \dots, v_k)$ is 0 on the spanning differences of $B_k$, so it is 0 on $B_k$, and @thm:quo-universal gives $L$ on the quotient. The classes of the pure tensors span the quotient, so $L$ is unique.
2. A difference $u \otimes v - v \otimes u$ is bilinear in $(u, v)$, so it is a combination of the differences for basis vectors, and these are $0$ and $\pm(e_1 \otimes e_2 - e_2 \otimes e_1)$. So $B_2$ has the basis $e_1 \otimes e_2 - e_2 \otimes e_1$, and the quotient has the dimension $4 - 1 = 3 = \binom{3}{2}$.
:::

::: solution exr:wedge-lean-finrank
1. With `import Mathlib`:
```lean
example : Module.finrank ℚ (⋀[ℚ]^2 (Fin 4 → ℚ)) = 6 := by
  rw [exteriorPower.finrank_eq, Module.finrank_fin_fun]
  rfl
```
After the two rewrites the goal is `Nat.choose 4 2 = 6`, which `rfl` closes by computation.
2. It checks the formula $\dim \Lambda^k V = \binom{n}{k}$ for $n = 4$ and $k = 2$. It does not name the basis $e_S$.
:::

::: solution exr:wedge-lean-dependent
```lean
example {M N : Type*} [AddCommGroup M] [Module ℚ M] [AddCommGroup N] [Module ℚ N]
    (f : M [⋀^Fin 3]→ₗ[ℚ] N) (v : Fin 3 → M) (h : ¬ LinearIndependent ℚ v) : f v = 0 :=
  f.map_linearDependent v h
```
This is part 4 of @prop:wedge-alternating-rules. Mathlib states the lemma for a ring with no zero divisors (`IsDomain`) and a target without torsion (`IsTorsionFree`). The proof gets $g\, f(v) = 0$ for a nonzero coefficient $g$ of a dependence, and it must cancel $g$.
:::

::: solution exr:wedge-go-volume
1. A test with `math/rand` draws the entries uniformly from $[-s, s]$ and records $|a - b| / a$ for $a$ = `Norm(WedgeVectors(u, v, w))` and $b$ = `GramVolume(u, v, w)`. In one run with 1000 triples, the largest relative difference was about $1.5 \cdot 10^{-14}$ for $s = 1$ and about $3 \cdot 10^{-13}$ for $s = 10^6$. Scaling the vectors by $s$ multiplies both values by $s^3$, so the scale itself does not matter. The largest differences come from triples that are close to dependent, where the Gram determinant loses digits by cancellation.
2. In one run with 1000 planes, the largest value of `PluckerRelation` was about $3 \cdot 10^{-16}$, the size of one rounding error.
3. The wedge of a $j$-vector and a vector looks at $\binom{n}{j} \cdot n$ pairs of terms, with two products for each pair that survives. So `WedgeVectors` uses about $2n \sum_{j=1}^{k-1} \binom{n}{j}$ products. `Plucker` computes $\binom{n}{k}$ determinants of size $k$, with about $k^3/3$ products each. For $k = 2$ both are of the order $n^2$; for larger $k$ the repeated wedge does less work.
:::

::: hint exr:wedge-n-minus-one
The map $v \mapsto v \wedge \omega$ is linear in $v$ and lands in the line $\Lambda^n V$, so $\varphi_\omega$ is a linear form, and it is linear in $\omega$. It is one-to-one: for $\omega = \sum_T c_T e_T$, $e_i \wedge \omega = \pm c_{T} e_{1 \cdots n}$ for the set $T$ that misses $i$, so $\varphi_\omega = 0$ forces all $c_T = 0$. Both spaces have dimension $n$, so it is an isomorphism. For $\omega \ne 0$ let $U = \ker \varphi_\omega$, of dimension $n - 1$, with a basis $u_1, \dots, u_{n-1}$, and let $\eta = u_1 \wedge \dots \wedge u_{n-1} \ne 0$. Then $\varphi_\eta$ is a nonzero form that is 0 on $U$, so $\varphi_\eta = c\, \varphi_\omega$ with $c \ne 0$, and $\omega = c^{-1} \eta$.
:::

::: hint exr:wedge-charpoly
For part 1, the entry of $C_k(A)$ in the row $S$ and the column $S$ is $\det A[S, S]$ by @prop:wedge-compound. For part 2, the column $j$ of $tI - A$ is $t e_j - a_j$. Expand the determinant by linearity in each column. For each set $S$, choose $-a_j$ for $j \in S$ and $t e_j$ for $j \notin S$. Expanding along the columns $t e_j$ leaves $t^{n - k} (-1)^k \det A[S, S]$. For part 3, $A[S, S]$ is triangular with the diagonal $\lambda_s$, $s \in S$.
:::

::: hint exr:wedge-compound-det
$\det C_k(A) = \det C_k(P) \det C_k(T) \det C_k(P)^{-1} = \det C_k(T)$. If $s_i > r_i$ for some $i$, the rows $s_i, \dots, s_k$ and the columns $r_1, \dots, r_i$ of $T[S, R]$ form a block of zeros of size $(k - i + 1) \times i$, and $(k - i + 1) + i > k$ forces $\det T[S, R] = 0$. So a nonzero entry has $s_i \le r_i$ for all $i$, and then $S$ comes before $R$ or equals it in the lexicographic order. The diagonal entry for $S$ is $\prod_{s \in S} \lambda_s$, and each index lies in $\binom{n-1}{k-1}$ of the sets $S$. For @fig:wedge-compound, $(-7)^{\binom{2}{1}} = 49$.
:::

::: hint exr:wedge-cubic-polarization
Expand $c(u + v + w)$ into the 27 values $f(x, y, z)$ with $x, y, z \in \{u, v, w\}$. A value that uses all three vectors appears only there, and the six of them are equal to $f(u, v, w)$. A value that uses exactly two of the vectors appears in $c(u + v + w)$ and in one of the pair terms, and cancels. A value that uses one vector appears with $1 - 2 + 1 = 0$. For part 3 try $f(x, y, z) = x_1 y_1 z_2 + x_1 y_2 z_1 + x_2 y_1 z_1$, for which $c(v) = 3 v_1^2 v_2$.
:::

::: solution exr:wedge-lean-swap
```lean
example {M N : Type*} [AddCommGroup M] [Module ℚ M] [AddCommGroup N] [Module ℚ N]
    (f : M [⋀^Fin 2]→ₗ[ℚ] N) (u w : M) : f ![u, w] = - f ![w, u] := by
  have e : ![w, u] = ![u, w] ∘ Equiv.swap (0 : Fin 2) 1 := by
    ext i
    fin_cases i <;> rfl
  rw [e, f.map_swap ![u, w] (by decide : (0 : Fin 2) ≠ 1), neg_neg]
```
The lemma `map_swap` turns `f (![u, w] ∘ swap 0 1)` into `- f ![u, w]`, and `neg_neg` closes the goal. This is part 1 of @prop:wedge-alternating-rules.
:::

::: hint exr:wedge-plucker-general
Source: J. Harris, Algebraic Geometry: A First Course [@harris1992], Lecture 6, where the Grassmannian and its Plücker embedding are treated. One route: show that $\omega \ne 0$ is decomposable if and only if the space of $v$ with $v \wedge \omega = 0$ has dimension $k$, and express this condition through the contractions of $\omega$ with elements of $\Lambda^{k-1} V^*$. The relations come from writing $(\iota_\xi \omega) \wedge \omega = 0$ in coordinates.
:::

::: hint exr:wedge-forms-r3
Source: H. Flanders, Differential Forms with Applications to the Physical Sciences [@flanders1963], the chapters on exterior algebra and on the exterior derivative. For $d(d\omega) = 0$, the second derivatives $\partial_i \partial_j f$ are symmetric in $i$ and $j$ while $dx_i \wedge dx_j$ is alternating, so the terms cancel in pairs.
:::
