---
title: Solutions
---

## Check yourself

::: answer chk:hadj-hom
1. $\gcd(6, 9) = 3$, so the group is $\mathbb{Z}/3$. Its maps are $x \mapsto 3cx$ for $c = 0, 1, 2$, that is, $0$, $x \mapsto 3x$ and $x \mapsto 6x$.
2. By part 1 of @prop:hadj-sums-products and @ex:hadj-cyclic, it is $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z}) \times \operatorname{Hom}(\mathbb{Z}, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/4 \oplus \mathbb{Q}/\mathbb{Z}$.
3. Each element $y$ of $\mathbb{Q}/\mathbb{Z}$ has $ny = 0$ for some $n \geq 1$. Then $nf(y) = 0$ in $\mathbb{Z}$, so $f(y) = 0$.
4. By @eq:hadj-hom-groups the gcds are $3, 3, 3, 9$, so the order is $3 \cdot 3 \cdot 3 \cdot 9 = 243$.
:::

::: answer chk:hadj-left-exact
1. $\operatorname{Hom}(\mathbb{Z}/3, \mathbb{Z}) = 0$ and $\operatorname{Hom}(\mathbb{Z}/3, \mathbb{Z}/3) \cong \mathbb{Z}/3$. The result is $0 \to 0 \to 0 \to \mathbb{Z}/3 \to 0$. Exactness fails at $\mathbb{Z}/3$, since the map $0 \to \mathbb{Z}/3$ is not onto.
2. $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}) = 0$ and $\operatorname{Hom}(\mathbb{Z}, \mathbb{Q}) \cong \mathbb{Q}$. The result is $0 \to 0 \to \mathbb{Q} \xrightarrow{2} \mathbb{Q}$, and multiplication by $2$ is one to one and onto. So the sequence is exact, even with $\to 0$ at the end. Chapter 7 explains this: $\mathbb{Q}$ is injective.
3. $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0$, but $x \mapsto 2x$ is a nonzero map $\mathbb{Z}/2 \to \mathbb{Z}/4$.
:::

::: answer chk:hadj-dual
1. The rank is $2$ by @ex:hadj-duals, and the kernel is the torsion $\mathbb{Z}/5$ by part 3 of @prop:hadj-double-dual.
2. $\varphi = 2e_1^* + 3e_2^*$, since $\varphi(e_1) = 2$ and $\varphi(e_2) = 3$.
3. By part 1 of @prop:hadj-cyclic-hom with $I = (2)$, $(\mathbb{Z}/2)^*$ is the set of elements of $\mathbb{Z}/4$ killed by $2$, that is, $\{0, 2\} \cong \mathbb{Z}/2$.
4. The matrix sends $(x, y)$ to $(x + 2y)e_1$. So it is $\theta\bigl((e_1^* + 2e_2^*) \otimes e_1\bigr)$.
:::

::: answer chk:hadj-adjunction
1. $\gcd(6, 10, 4) = 2$, so the group is $\mathbb{Z}/2$.
2. $\Phi(\beta)(e_1)$ is $x \mapsto -x_2$, and $\Phi(\beta)(e_2)$ is $x \mapsto x_1$. So $\Phi(\beta)(e_1) = -e_2^*$ and $\Phi(\beta)(e_2) = e_1^*$, and the matrix is $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. This is $B$ for $\beta(x, y) = x^{\mathsf T} B y$.
3. By @thm:hadj-adjunction for $R = S = \mathbb{Z}$, the group is $\operatorname{Hom}(N, \operatorname{Hom}(\mathbb{Z}/n, P))$. By part 1 of @prop:hadj-cyclic-hom, $\operatorname{Hom}(\mathbb{Z}/n, P) \cong P[n]$.
:::

::: answer chk:hadj-scalars
1. By @thm:hadj-scalars it is $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}^2 \oplus \mathbb{Z}/3, \mathbb{Q}) \cong \mathbb{Q}^2 \oplus 0$, of dimension $2$.
2. The representatives are $e$ and $g$, so $x_0 = e \otimes 1$ and $x_1 = g \otimes 1$ are a basis. Then $gx_0 = x_1$ and $gx_1 = g^2 \otimes 1 = e \otimes g^2 \cdot 1 = x_0$. So $g$ swaps the two basis vectors.
3. It is $\dim \operatorname{Hom}_{k[H]}(k, k^3)$, the dimension of the vectors fixed by $(1\,2)$. These are the $(a, a, c)$, so the dimension is $2$.
:::

::: answer chk:hadj-commuting
1. The invariant factors are $x - 3$, $(x - 2)(x - 3)$ and $(x - 2)(x - 3)$, so @eq:hadj-commutant gives $5 \cdot 1 + 3 \cdot 2 + 1 \cdot 2 = 13$. Directly, $X$ commutes with the matrix exactly when it keeps the two eigenspaces, so $X$ is block diagonal with blocks of sizes $2$ and $3$: $4 + 9 = 13$.
2. The matrices $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix} = aI + bN$.
3. The invariant factors are $x^2$ and $x - \lambda$, with gcd $1$ exactly when $\lambda \neq 0$.
:::

::: answer chk:hadj-functors
1. Apply part 4 of @prop:hadj-left-adjoint to the $(S, R)$-bimodule $M = S$.
2. The proof uses that $u^*$ is onto for $P = X$, to find $v$, and that $u^*$ is one to one for $P = Y$.
3. The sequence $\mathbb{Z}/4 \xrightarrow{6} \mathbb{Z}/4 \to \mathbb{Z}/4 \otimes \mathbb{Z}/6 \to 0$ is exact, with $\mathbb{Z}/4 \otimes \mathbb{Z} \cong \mathbb{Z}/4$. The image of multiplication by $6$ is $\{0, 2\}$, so $\mathbb{Z}/4 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/2$.
:::

## Exercises

::: solution exr:hadj-z6-z4
1. $\gcd(6, 4) = 2$, and the maps are $x \mapsto 2cx$: the zero map and $x \mapsto 2x$.
2. The order is $\gcd(12, 18) = 6$, and $x \mapsto 3x$ generates the group.
3. The map with $1 \mapsto \tfrac16$ (@ex:hadj-cyclic).
:::

::: solution exr:hadj-q-q
1. For $n \geq 1$, $nf(\tfrac mn) = f(m) = mf(1)$, so $f(\tfrac mn) = \tfrac mn f(1)$. The sum of two maps $x \mapsto qx$ and $x \mapsto q'x$ is $x \mapsto (q + q')x$, and the composite is $x \mapsto qq'x$.
2. If $f: \mathbb{Z}/n \to \mathbb{Q}$, then $nf(y) = f(ny) = 0$, so $f(y) = 0$. The quotient map $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ is not $0$.
:::

::: solution exr:hadj-dual-z3
1. The forms $(x, y, t) \mapsto x$ and $(x, y, t) \mapsto y$ are a basis of $A^* \cong \mathbb{Z}^2$ (@ex:hadj-duals). By @prop:hadj-sums-products and @ex:hadj-cyclic, $\operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z}) \cong (\mathbb{Q}/\mathbb{Z})^2 \oplus \mathbb{Z}/3$. Only this second group sees $\mathbb{Z}/3$.
2. By @prop:hadj-sums-products, $\operatorname{Hom}(A, \mathbb{Z}/3) \cong (\mathbb{Z}/3)^2 \oplus \mathbb{Z}/3$ has order $27$, and $\operatorname{Hom}(A, \mathbb{Z}/2) \cong (\mathbb{Z}/2)^2 \oplus 0$ has order $4$.
:::

::: solution exr:hadj-end-zn
1. By part 3 of @prop:hadj-sums-products, an endomorphism is a $2 \times 2$ matrix of maps $\mathbb{Z}/n \to \mathbb{Z}/n$, and composition is the matrix product. Each such map is $x \mapsto cx$ for one $c \in \mathbb{Z}/n$, and composing $x \mapsto cx$ with $x \mapsto c'x$ gives $x \mapsto cc'x$.
2. The automorphisms are the units of $M_2(\mathbb{Z}/n)$. There are $6$ invertible matrices over $\mathbb{F}_2$. A matrix over $\mathbb{Z}/4$ is invertible exactly when its determinant is odd, that is, when its reduction modulo $2$ is invertible. Each of the $6$ matrices over $\mathbb{F}_2$ has $2^4$ lifts, so there are $96$.
:::

::: solution exr:hadj-diag-112
1. $d_1 = x - 1$ and $d_2 = (x - 1)(x - 2)$, and @eq:hadj-commutant gives $3 \cdot 1 + 1 \cdot 2 = 5$.
2. $XA = AX$ exactly when $X$ keeps the eigenspaces $\langle e_1, e_2 \rangle$ and $\langle e_3 \rangle$. So $X$ is block diagonal, with any $2 \times 2$ block and any $1 \times 1$ block: $4 + 1 = 5$.
3. $p(A) = \operatorname{diag}(p(1), p(1), p(2))$. These are the $X$ whose $2 \times 2$ block is a scalar, a space of dimension $2 = \deg d_2$.
:::

::: solution exr:hadj-nilpotent
1. The invariant factors are $x^{p_s} \mid \dots \mid x^{p_1}$, and $\gcd(x^a, x^b) = x^{\min(a, b)}$. Apply @thm:hadj-commuting-dimension.
2. $\min(p_i, p_j)$ is the number of $l \geq 1$ with $l \leq p_i$ and $l \leq p_j$. Summing over $i$ and $j$ first gives $\sum_l q_l^2$.
3. The table of $\min(p_i, p_j)$ has rows $3, 2, 1$; $2, 2, 1$; $1, 1, 1$, with sum $14$. Also $q = (3, 2, 1)$ and $9 + 4 + 1 = 14$.
:::

::: solution exr:hadj-compute
1. The minimal polynomial has every root of $\chi_A$ as a root (@cor:canf-char-min). With $6$ distinct roots it has degree $6$, so $s = 1$ and @eq:hadj-commutant gives $6$. On random integer matrices the two functions agree, and the test `TestExercises` finds $6$ for each matrix whose $\chi_A$ has no repeated root.
2. Each $P$ gives $10$, since $X \mapsto PXP^{-1}$ maps the commutant of $J$ onto that of $A$. For each eigenvalue the blocks are $(2, 1)$, with $5$ as in @fig:hadj-commuting.
3. $d_1 = (x - 1)(x - 2)$, $d_2 = (x - 1)^2(x - 2)^2$, and $e_1 = e_2 = e_3 = (x - 1)(x - 2)$. Each of the $6$ gcds has degree $2$, so the dimension is $12$.
:::

::: solution exr:hadj-lean
The first statement is `TensorProduct.lift.equiv` with $\sigma$ the identity of $R$. The second is `TensorProduct.lift.equiv_apply`, and it also holds by `rfl`.

```lean
open scoped TensorProduct

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] :
    (M →ₗ[R] N →ₗ[R] P) ≃ₗ[R] (M ⊗[R] N →ₗ[R] P) :=
  TensorProduct.lift.equiv (RingHom.id R) M N P

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] (f : M →ₗ[R] N →ₗ[R] P) (m : M) (n : N) :
    TensorProduct.lift.equiv (RingHom.id R) M N P f (m ⊗ₜ n) = f m n :=
  TensorProduct.lift.equiv_apply (RingHom.id R) M N P f m n
```
:::

::: solution exr:hadj-finite-rank
1. Write $t \in V^* \otimes W$ as $\sum_i \varphi_i \otimes w_i$. Express each $w_i$ in a basis of the span of the $w_i$ and collect terms. Then $t = \sum_{i=1}^r \varphi_i \otimes w_i$ with $w_1, \dots, w_r$ linearly independent. If $\theta(t) = 0$, then $\sum_i \varphi_i(v) w_i = 0$ for each $v$, so each $\varphi_i = 0$ and $t = 0$. The image of $\theta(t)$ lies in the span of the $w_i$, so $\theta(t)$ has finite rank. Conversely, let $f$ have an image with basis $w_1, \dots, w_r$. Write $f(v) = \sum_i \varphi_i(v) w_i$. The coordinates $\varphi_i$ are linear, so $f = \theta\bigl(\sum_i \varphi_i \otimes w_i\bigr)$.
2. If $V$ or $W$ has finite dimension, every map $V \to W$ has finite rank. If both have infinite dimension, take infinitely many vectors $v_1, v_2, \dots$ of a basis of $V$ and linearly independent $w_1, w_2, \dots$ in $W$. The map with $v_i \mapsto w_i$ that is $0$ on the other basis vectors has infinite rank.
:::

::: solution exr:hadj-right-adjunction
1. $gr$ is $S$-linear, since $(gr)(ns) = g(rns) = g(rn)s$. Also $((gr)r')(n) = (gr)(r'n) = g(rr'n) = (g(rr'))(n)$. The rules for sums are checked in the same way.
2. As in the proof of @thm:hadj-adjunction, with the sides exchanged. The map $n \mapsto f(m \otimes n)$ is $S$-linear, and $f(mr \otimes n) = f(m \otimes rn)$ says that $m \mapsto f(m \otimes -)$ is $R$-linear. Conversely, for $g$ the map $\beta(m, n) = g(m)(n)$ is balanced, since $g(mr)(n) = (g(m)r)(n) = g(m)(rn)$. So @thm:tnsm-universal gives an additive map, which is $S$-linear since $g(m)(ns) = g(m)(n)s$. The two maps are inverse to each other.
3. For $u: M' \to M$ and $v: P \to P'$, the isomorphism of part 2 turns $v f (u \otimes 1)$ into $v_* \Phi(f) u$, as in part 3 of @thm:hadj-adjunction. Now repeat the proofs of parts 3 and 4 of @prop:hadj-left-adjoint, with right modules.
:::

::: solution exr:hadj-pontryagin
1. Write $A \cong \bigoplus_i \mathbb{Z}/n_i$ (@cor:snf-abelian-groups). By @prop:hadj-sums-products and @ex:hadj-cyclic, $\widehat{A} \cong \bigoplus_i \operatorname{Hom}(\mathbb{Z}/n_i, \mathbb{Q}/\mathbb{Z}) \cong \bigoplus_i \mathbb{Z}/n_i$.
2. In this form $a = (a_i)$ with some $a_j \neq 0$, say $0 < a_j < n_j$. Let $\chi(x) = x_j/n_j$. Then $\chi(a) = a_j/n_j \neq 0$ in $\mathbb{Q}/\mathbb{Z}$.
3. $\mathrm{ev}$ is additive. If $\mathrm{ev}(a) = 0$, then $\chi(a) = 0$ for each $\chi$, so $a = 0$ by part 2. By part 1 twice, $\widehat{\widehat{A}}$ has the same order as $A$, so $\mathrm{ev}$ is onto. Last, $\mathrm{ev}_A(a)(\widehat{f}(\chi)) = \chi(f(a)) = \mathrm{ev}_B(f(a))(\chi)$.
:::

::: solution exr:hadj-frobenius1910
1. By @eq:hadj-commutant the dimension is $n + \sum_i 2(s - i) \deg d_i$. Each $d_i$ has degree at least $1$, so the sum is $0$ exactly when $s = 1$.
2. By @thm:canf-jordan, $A$ is similar to the direct sum of the blocks $J_{p_i(\lambda)}(\lambda)$, and similar matrices have commutants of the same dimension. A block $J_e(\lambda)$ has the one invariant factor $(x - \lambda)^e$, so $V_A \cong \bigoplus_{\lambda, i} k[x]/\bigl((x - \lambda)^{p_i(\lambda)}\bigr)$. By @prop:hadj-sums-products and @prop:hadj-cyclic-hom, the dimension is the sum of $\deg \gcd\bigl((x - \lambda)^a, (x - \mu)^b\bigr)$ over pairs of summands. This is $0$ for $\lambda \neq \mu$ and $\min(a, b)$ for $\lambda = \mu$.
3. By @thm:canf-rational, $V_A = \bigoplus_i k[x]v_i$ with $v_i$ of annihilator $(d_i)$. Since $A$ commutes with $A$, $Y$ commutes with $A$, so $Y$ is $k[x]$-linear. The projection onto the summand $k[x]v_i$ commutes with $A$, so $Y$ maps each summand into itself. Thus $Yv_s = pv_s$ for a polynomial $p$. Since $d_i \mid d_s$, there is a $k[x]$-linear map $\psi_i$ with $\psi_i(qv_s) = qv_i$ and $\psi_i = 0$ on the other summands. It commutes with $A$, so $Yv_i = Y\psi_i(v_s) = \psi_i(pv_s) = pv_i$. So the $k[x]$-linear maps $Y$ and $p(A)$ agree on the generators $v_i$, and $Y = p(A)$.
:::

::: solution exr:hadj-kan1958
1. Apply the rule to $v = f: X \to P$ and to $1_X$: $\beta_P(f) = \beta_P(f 1_X) = f\beta_X(1_X) = fu$. So $\beta_P = u^*$ is one to one and onto for each $P$, and $u$ is an isomorphism by part 2 of @prop:hadj-left-adjoint.
2. Put $\beta_P = \Phi^{-1}\alpha_P: \operatorname{Hom}_S(T, P) \to \operatorname{Hom}_S(M \otimes_R N, P)$. By part 3 of @thm:hadj-adjunction with $u = 1$, $\Phi(vf) = v_*\Phi(f)$, so $\Phi^{-1}(v_*g) = v\Phi^{-1}(g)$. Then $\beta_{P'}(vf) = \Phi^{-1}(v_*\alpha_P(f)) = v\beta_P(f)$, and part 1 gives an isomorphism $M \otimes_R N \to T$.
:::
