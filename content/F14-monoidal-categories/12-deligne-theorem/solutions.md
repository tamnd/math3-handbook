---
title: Solutions
---

## Check yourself

::: answer chk:dlgn-opening
1. $\frac{1}{2}(-2)(-1) = 1$ and $\frac{1}{2}(-2)(-3) = 3$. A super space with two odd basis vectors has these numbers.
2. For $k \geq 4$, and the product contains the factor $t - 3$ for the same $k$.
3. Both are $1_X$: $v_i \mapsto v_i \otimes v_i \mapsto v_i$, and $v_j \mapsto \sum_i v_i \otimes v_j \mapsto v_j$.
:::

::: answer chk:dlgn-permutations
1. The cycles are $(1 \ 3)$, $(2 \ 5 \ 4)$ and $(6)$, so the trace is $t^3$.
2. It is $t$. The product $J_2 J_3 = (1 \ 2)(1 \ 3) + (1 \ 2)(2 \ 3)$ has the coefficient 1 at both 3-cycles, and the only other factor is $t + J_1 = t$.
3. In step 2, for the trace of a tensor product of endomorphisms.
:::

::: answer chk:dlgn-schur
1. The contents are $0, 1, -1, 0$ and the hook lengths $3, 2, 2, 1$. So the dimension is $\frac{1}{12} t^2 (t^2 - 1)$. It is $0$ for $t \in \{0, 1, -1\}$.
2. The box that is removed has the content $1$ or $-1$, and these are the eigenvalues. A tabloid of this shape is given by the number in its second row. We write $[3], [2], [1]$ for them. Then $e_{12|3} = [3] - [1]$ and $e_{13|2} = [2] - [1]$. With $J_3 = (1 \ 3) + (2 \ 3)$ we get $J_3 e_{13|2} = e_{13|2}$ and $J_3 e_{12|3} = - e_{12|3} + e_{13|2}$. The eigenvector for $-1$ is $2 e_{12|3} - e_{13|2}$.
3. Only $(2, 2)$. The box $(2, 2)$ must be in $\lambda$.
:::

::: answer chk:dlgn-growth
1. $1 + 3 + 2 + 3 + 1 = 10$, and $\sqrt{24} < 5$.
2. The number for $n = 6$ is $76 > 2^6 = 64$. So $S_\lambda(X) = 0$ for some $\lambda$ with 6 boxes, and for each diagram that contains it. For $n \leq 5$ the numbers are at most $2^n$, and we get nothing.
3. The dimension of $S_{(2, 2)}(X)$ is $0$, so $\dim X \in \{0, 1, -1\}$. All three occur: a super space of dimension $1|1$, a line and an odd line.
:::

::: answer chk:dlgn-theorem
1. The category of the spaces of finite dimension: $\varepsilon = 1$, and there are no odd vectors. For $\mathbb{Z}/4$ the odd lines are the two on which the generator acts as $i$ and $-i$.
2. We have $D(Dv \otimes w) = (-1)^{\lvert v \rvert + 1} Dv \otimes Dw$ and $D((-1)^{\lvert v \rvert} v \otimes Dw) = (-1)^{\lvert v \rvert} Dv \otimes Dw$. The sum is $0$. Without the sign it is $2 \, Dv \otimes Dw$.
3. All except the tensor generator. The group of this category is $\mathbb{G}_a \times D(K^\times)$ by @thm:tnag-integers. It is not algebraic, since $K^\times$ is not finitely generated, so by @prop:tnag-algebraic there is no tensor generator. The conditions 2 and 3 of the theorem hold too.
:::

::: answer chk:dlgn-partitions
1. There are 5, the partitions of 3 points. For $n = 2$ the functor kills the one $x_\pi$ with 3 blocks.
2. The lower block of the first $b$ and the upper block of the second one form a lost component. So $b \circ b = t b$. For $t \neq 0$ the multiple $\frac{1}{t} b$ is an idempotent. For $t = 0$ no nonzero multiple is.
3. The functor is not faithful, so the bound $\dim \operatorname{End}(X^{\otimes n}) \leq N^{2n}$ fails. The proof takes faithfulness from the semisimplicity in @thm:dlgn-generic, and this theorem does not cover $t = 3$.
:::

::: answer chk:dlgn-negligible
1. It gives $R \subseteq \mathcal{N}(X, X)$. So the endomorphism algebras of the quotient are quotients of the semisimple algebras $A / R$. Part 3 uses it once more.
2. Let $f(1) = x - 1$. A morphism $g \colon J_2 \to J_1$ is $0$ on $x - 1$, since $g((x - 1) v) = (x - 1) g(v) = 0$. So $g f = 0$ for all $g$. The functor is not exact: the exact sequence $0 \to J_1 \to J_2 \to J_1 \to 0$ goes to a sequence in which both maps are $0$, but $L_1 \neq 0$.
3. $J_4 \otimes J_4 \cong J_1 \oplus J_5^3$, so $L_4 \otimes L_4 \cong I$. The dimension is $4 = -1$, and as in the proof for $p = 3$ the symmetry of $L_4 \otimes L_4$ is $-1$. So $L_4$ behaves like the odd line.
:::

## Exercises

::: solution exr:dlgn-shapes-of-three
By @ex:dlgn-three-factors the dimensions are $\frac{4 \cdot 5 \cdot 6}{6} = 20$, $\frac{4 \cdot 5 \cdot 3}{3} = 20$ and $\frac{4 \cdot 3 \cdot 2}{6} = 4$. The check is $20 + 2 \cdot 20 + 4 = 64 = 4^3$.
:::

::: solution exr:dlgn-powers-of-a-cycle
Number the places by $\mathbb{Z}/n$ such that $c$ is $i \mapsto i + 1$. Then $c^k$ is $i \mapsto i + k$. Its cycles are the cosets of the subgroup of $\mathbb{Z}/n$ that $k$ generates, and there are $\gcd(n, k)$ of them. By @prop:dlgn-cycles the trace is $t^{\gcd(n, k)}$.
:::

::: solution exr:dlgn-composites
For $\sigma_1$ the middle points 2 and 3 are a component without an outer point. So $\sigma_1 \circ \pi = t \, \{1, 1'\}\{2\}$. For $\sigma_2$ the middle point 1 is joined to the upper point 1, and the middle points 2 and 3 are joined to the lower point. Nothing is lost, and $\sigma_2 \circ \pi = \{1\}\{2\}\{1'\}$.
:::

::: solution exr:dlgn-rectangle
A diagram that contains the box $(p + 1, q + 1)$ contains the whole rectangle with $p + 1$ rows and $q + 1$ columns. So the smallest one is this rectangle, with $(p + 1)(q + 1)$ boxes. For $2|1$ it is $(2, 2, 2)$. With one more box we get $(3, 2, 2)$ and $(2, 2, 2, 1)$.
:::

::: solution exr:dlgn-sum-of-dimensions
Take the dimension of both sides of @eq:dlgn-schur-decomposition. The trace is additive on direct sums, so the right side has the dimension $\sum_\lambda f^\lambda \dim S_\lambda(X)$. The left side has $t^n$ by @prop:rgpv-trace-rules.

By @eq:dlgn-dimension both sides are polynomials in $t$. For $t = d$ a natural number the space $K^d$ shows that they are equal. So they are equal as polynomials, since $K$ is infinite. The coefficient of $t^n$ in $\dim S_\lambda$ is $1 / \prod h(i, j) = f^\lambda / n!$ by the hook length formula. So $\sum_\lambda (f^\lambda)^2 / n! = 1$.
:::

::: solution exr:dlgn-square-of-a-sum
The symmetry of $Z = X \oplus Y$ is natural. On $Z \otimes Z = X \otimes X \oplus Y \otimes Y \oplus (X \otimes Y \oplus Y \otimes X)$ it is $\sigma_{X, X}$ and $\sigma_{Y, Y}$ on the first two parts, and on the third part it is the exchange $\tau$ with the entries $\sigma_{X, Y}$ and $\sigma_{Y, X}$. The image of $\frac{1}{2}(1 + \sigma)$ on the first two parts is $S^2 X$ and $S^2 Y$. On the third part put
$$ \iota = \begin{pmatrix} 1 \\ \sigma_{X, Y} \end{pmatrix} \colon X \otimes Y \to X \otimes Y \oplus Y \otimes X , \qquad \pi = \tfrac{1}{2} (1, \sigma_{Y, X}) . $$
Since $\sigma_{Y, X} \sigma_{X, Y} = 1$, we have $\pi \iota = 1$ and $\iota \pi = \frac{1}{2}(1 + \tau)$. So the image there is $X \otimes Y$. For the dimensions $s$ and $t$ this is
$$ \tfrac{1}{2} (s + t)(s + t + 1) = \tfrac{1}{2} s(s + 1) + \tfrac{1}{2} t(t + 1) + s t . $$
:::

::: solution exr:dlgn-transpose
The box $(i, j)$ of $\lambda$ is the box $(j, i)$ of $\lambda'$. The hook length is the same, and the content changes its sign. So
$$ \prod_{\lambda} \frac{- t + c}{h} = \prod_{\lambda'} \frac{- t - c}{h} = (-1)^{\lvert \lambda \rvert} \prod_{\lambda'} \frac{t + c}{h} . $$
With $t = d$ the object of dimension $-d$ can be a super space $V$ of dimension $0|d$. Then $S_\lambda(V)$ and $S_{\lambda'}(K^d)$ have the same dimension up to the sign $(-1)^{\lvert \lambda \rvert}$. All vectors of $V^{\otimes n}$ have the degree $n$ modulo 2, so the number of basis vectors is the same. By @cor:dlgn-rows $S_\lambda(V) \neq 0$ exactly if $\lambda$ has at most $d$ columns. This is the rule of Berele and Regev for $p = 0$.
:::

::: solution exr:dlgn-golden
Let $d = \dim X$. The dimension is multiplicative on $\otimes$ and additive on sums, so $d^2 = 1 + d$. For $L_3$ we have $d = 3$ and $9 = 4$ in characteristic 5.

In characteristic 0 this equation has no solution in the integers: $d(d - 1) = 1$ needs $d$ to be a divisor of 1, and $d = 1$ and $d = -1$ give $0$ and $2$. So $d$ is not an integer. By @cor:dlgn-integer $X$ does not have moderate growth. But in a symmetric fusion category all objects have moderate growth, as we saw after @cor:dlgn-fusion.
:::

::: solution exr:dlgn-two-points
By @ex:dlgn-standard it is $K[e] / (e^2 - t e)$.

For $t = 1$ it is $K[e] / (e^2 - e) \cong K \times K$. So $X \cong I \oplus X'$ with $\dim X' = 0$ and $\operatorname{End}(X') = K$. By part 3 of @thm:dlgn-semisimplification $X'$ becomes $0$, and $X$ becomes $I$. In $\operatorname{Rep}_K(S_1)$ this is the line $K^1$. The theorem applies, since the functor $F$ keeps traces and nilpotent matrices have the trace 0.

For $t = 0$ it is $K[e] / (e^2)$, which is $K$ plus a nilpotent ideal. So $X$ is indecomposable with $\dim X = 0$, and it becomes $0$. In $\operatorname{Rep}_K(S_0)$ this is the space $K^0$.
:::

::: solution exr:dlgn-six-points
*With partitions.* By @thm:dlgn-partition-functor the dimension is the number of partitions of 6 points with at most 3 blocks. There is 1 with one block. There are $2^5 - 1 = 31$ with two blocks. With three blocks we count the surjective maps to 3 colors and divide by $3!$: $(3^6 - 3 \cdot 2^6 + 3) / 6 = 540 / 6 = 90$. The sum is $122$.

*With the character.* The value $\chi(w)$ is the number of fixed points: 3 for the identity, 1 for the three transpositions and 0 for the two 3-cycles. The space of maps is $V^{\otimes 3} \otimes (V^{\otimes 3})^*$, and its character is $\chi^6$, since $\chi$ is real. The dimension of the invariant part is $\frac{1}{6}(3^6 + 3 \cdot 1 + 0) = 122$.
:::

::: solution exr:dlgn-lean
We compute the trace in the basis $b_i \otimes b_j$. The simplifier reduces it to the number of pairs with $i = j$.

```lean
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.TensorProduct.Basis
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

open TensorProduct

example {K M : Type*} [Field K] [AddCommGroup M] [Module K M] [FiniteDimensional K M] :
    LinearMap.trace K (M ⊗[K] M) (TensorProduct.comm K M M).toLinearMap =
      Module.finrank K M := by
  classical
  let b := Module.finBasis K M
  rw [LinearMap.trace_eq_matrix_trace K (b.tensorProduct b), Matrix.trace]
  simp [LinearMap.toMatrix_apply, Fintype.sum_prod_type, Finsupp.single_apply]
```
:::

::: solution exr:dlgn-super-negligible
Let $f \colon V \to W$ be a morphism of super spaces with $f \neq 0$. It keeps the degrees, so there is a homogeneous $v$ with $f(v) \neq 0$, and $f(v)$ has the same degree. Choose a basis of $W$ of homogeneous vectors that contains $f(v)$. Let $g \colon W \to V$ send $f(v)$ to $v$ and the other basis vectors to $0$. Then $g$ keeps the degrees, and $g f$ has rank 1 with $g f(v) = v$. Its trace on the space of the degree of $v$ is $1$, and on the other one it is $0$. So $\operatorname{tr}(g f) = \pm 1 \neq 0$.

The functor $F$ keeps duals and the symmetry, so it keeps traces. If $F(f) = 0$, then $\operatorname{tr}(g f) = \operatorname{tr}(F(g) F(f)) = 0$ for all $g$.

The converse is true if $F$ is full: then each morphism $F(Y) \to F(X)$ is some $F(g)$, so $F(f)$ is negligible and hence $0$. In general it is false. Take the forgetful functor from $\operatorname{Rep}_K(\mathbb{Z}/p)$ to spaces, in characteristic $p$. The morphism $J_1 \to J_2$ of the last check in @sec:dlgn-negligible is negligible, and the functor is faithful.
:::

::: solution exr:dlgn-killed-powers
None is $0$ in $\operatorname{Rep}(S_t)$. The proof of part 2 of @prop:dlgn-no-fibre shows this for each $t$: the permutations of $k$ points are linearly independent diagrams, so $P \colon K[S_k] \to \operatorname{End}(X^{\otimes k})$ is injective and $P(e_\lambda) \neq 0$ for $\lambda \vdash k$.

For $t = n$ the quotient is $\operatorname{Rep}_K(S_n)$ by @ex:dlgn-natural-quotient, and $X$ goes to $K^n$. The functor keeps Schur functors. So by @cor:dlgn-rows exactly the $S_\lambda(X)$ with more than $n$ rows become $0$.

There is no contradiction. Part 2 of the proposition compares the growth and the Schur functors of an object in one and the same abelian category. In the quotient $\operatorname{length}(X^{\otimes k}) \leq n^k$, and some $S_\lambda(X)$ are $0$. Before the quotient we know nothing about the growth: we did not show that $\operatorname{Rep}(S_t)$ is abelian for $t = n$. If it is, then $X$ does not have moderate growth there.
:::

::: solution exr:dlgn-temperley-lieb-one
Send the object $n$ to the space $K$ and each diagram to the number $1$. A closed circle has the value $\delta = 1$, so this respects the composition. It also respects $\otimes$. We get a $K$-linear strong monoidal functor $F$ to spaces, with $F(\sum_i a_i D_i) = \sum_i a_i$. A closed diagram is a power of $\delta$, so it has the value $1$, and $\operatorname{tr}(D' D) = 1$ for all diagrams $D$ from $n$ to $m$ and $D'$ from $m$ to $n$.

Let $f = \sum_i a_i D_i$ go from $n$ to $m$. If there is a diagram from $n$ to $m$, then there is one from $m$ to $n$, its reflection. So $\operatorname{tr}(D' f) = \sum_i a_i$ for each $D'$, and $f$ is negligible exactly if $\sum_i a_i = 0$.

In the quotient all diagrams from $n$ to $m$ are equal. So $\operatorname{Hom}(n, m)$ is $K$ if $n - m$ is even and $0$ otherwise. In particular $1 - U$ is negligible for the diagram $U$ with a cap and a cup, and $X \otimes X \cong I$. The composition and $\otimes$ are the multiplication of scalars. If we add finite direct sums, we get the $\mathbb{Z}/2$-graded spaces of finite dimension with the ordinary associator.
:::

::: solution exr:dlgn-verlinde-products
*The product with $J_p$.* Here $J_p = K[\mathbb{Z}/p]$ is the regular representation. For a representation $V$ the map $v \otimes h \mapsto h^{-1} v \otimes h$ is an isomorphism from $V \otimes K[\mathbb{Z}/p]$ to the same space where $\mathbb{Z}/p$ acts only on the second factor: $g v \otimes g h$ goes to $h^{-1} v \otimes g h$. So $J_2 \otimes J_p$ is a sum of two copies of $J_p$.

*The recursion.* In the free abelian group with the basis $[L_1], \dots, [L_{p - 1}]$ we define $[L_k]$ for all $k \in \mathbb{Z}$ by $[L_0] = [L_p] = 0$, $[L_{-k}] = - [L_k]$ and $[L_{k + 2p}] = [L_k]$. So $[L_{2p - k}] = - [L_k]$. The product of classes, given by $\otimes$, is commutative. By @lem:dlgn-jordan-two
$$ [L_2][L_k] = [L_{k - 1}] + [L_{k + 1}] $$
for $1 \leq k < p$. For $k = 0$ and $k = p$ both sides are $0$, and the other $k$ follow from the two rules of sign and period. We claim that for $1 \leq r < p$ and all $s$
$$ [L_r][L_s] = \sum_{j = 0}^{r - 1} [L_{s - r + 1 + 2j}] . $$
This holds for $r = 1$, and it is the last formula for $r = 2$. For $r \geq 2$ use $[L_{r + 1}] = [L_2][L_r] - [L_{r - 1}]$. The product $[L_2][L_r][L_s]$ is the sum of the terms for $s - 1$ and for $s + 1$. These are the terms with the indices $s - r, \dots, s + r - 2$ and $s - r + 2, \dots, s + r$ in steps of 2. We subtract the indices $s - r + 2, \dots, s + r - 2$ of $[L_{r - 1}][L_s]$, and $s - r, s - r + 2, \dots, s + r$ are left.

*The cancellation.* Let $r \leq s$. The indices go from $s - r + 1 \geq 1$ to $s + r - 1$. If $s + r - 1 < p$, nothing cancels, and there are $r$ terms. Otherwise an index $k > p$ cancels the index $2p - k$, which has the same parity, and $[L_p] = 0$. The largest index is $s + r - 1$, so the indices from $2p - s - r + 1$ on cancel. The terms from $s - r + 1$ to $2p - s - r - 1$ are left, and these are $p - s$ terms. So the number of terms is $\min(r, p - s)$. This is $m$, because $r \leq s$ and $p - s \leq p - r$. The coefficients are the numbers of the simple summands, so the equation of classes gives the isomorphism.
:::

::: solution exr:dlgn-jucys-murphy
*Part 1.* Let $T_i$ be the sum of the transpositions of $S_i$. Then $J_i = T_i - T_{i - 1}$. The element $T_i$ commutes with $S_i$, so it commutes with $T_j$ for $j \leq i$. So all $T_i$ commute, and the $J_i$ too.

*Part 2.* By induction on $n$. For $n = 1$ there is one tableau and $J_1 = 0$. Let $n > 1$. We use the branching rule (@thm:ytab-branching), which holds over $K$ by @sec:dlgn-schur. The restriction of $S^\lambda$ to $S_{n - 1}$ is a direct sum of one copy of $S^\mu$ for each $\mu$ that we get from $\lambda$ if we remove one corner box. By @lem:dlgn-contents $J_n$ acts on $S^\mu$ as the content of this box. By induction $S^\mu$ has a basis $(v_{T'})$ for the standard tableaux $T'$ of shape $\mu$. We add the box with the number $n$ to $T'$ and call the result $T$. Each standard tableau of shape $\lambda$ comes from exactly one pair $(\mu, T')$, since $n$ is in a corner box. We put $v_T = v_{T'}$. For $i < n$ we have $J_i \in K[S_{n - 1}]$, and $J_i v_T = c_{T'}(i) v_T = c_T(i) v_T$.

*Part 3.* The boxes $1, \dots, i$ of $T$ form a diagram $\lambda_i$. We show by induction that the contents determine $\lambda_i$. The box $i$ is added to $\lambda_{i - 1}$. A box can be added at the end of a diagonal only: the box $(a, b)$ can be added only if all other boxes $(a - k, b - k)$ on its diagonal are in the diagram, and $(a, b)$ is not. So each diagonal has at most one box that can be added. The content $c_T(i)$ is the number of the diagonal, and so it determines the box.

Hence the joint eigenvalues are different for different $T$, also for two different shapes. The $J_i$ find the bases of all $S^\lambda$ up to scalars.
:::
