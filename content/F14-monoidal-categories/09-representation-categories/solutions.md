---
title: Solutions
---

## Check yourself

::: answer chk:rphf-opening
1. Both composites send $v \otimes w$ to $gw \otimes gv$.
2. In $D_4$ there are six: $1$, $r^2$ and the four reflections. In $Q_8$ there are two, $1$ and $-1$.
3. The symmetries are orthogonal matrices. In an orthonormal basis $e_1 \otimes e_1 + e_2 \otimes e_2$ is invariant, as for $D_4$.
:::

::: answer chk:rphf-modules
1. The line $K$ on which each $g \in G$ acts as 1, the trivial representation.
2. Let $k$ span $K_-$. By $\Delta(x) = 1 \otimes x + x \otimes g$ we get $x (e_0 \otimes k) = -e_1 \otimes k$ and $x (k \otimes e_0) = k \otimes e_1$. In both cases $x$ sends the other basis vector to 0.
3. If $x$ is primitive, then $x (v \otimes w) = xv \otimes w + v \otimes xw$. If it is group-like, then $x (v \otimes w) = xv \otimes xw$.
:::

::: answer chk:rphf-comodules
1. The space $K^2$ with $\rho(e_1) = e_1 \otimes 1$ and $\rho(e_2) = e_1 \otimes x + e_2 \otimes 1$. For the entry in the corner, @eq:rphf-coefficients says $\Delta(x) = 1 \otimes x + x \otimes 1$ and $\varepsilon(x) = 0$. The other entries are clear.
2. We have $\Delta(x^2) = x^2 \otimes 1 + 2 x \otimes x + 1 \otimes x^2$. In characteristic different from 2 it is the span of $1$, $x$ and $x^2$. In characteristic 2 it is the span of $1$ and $x^2$.
3. It takes a basis of $C$ and compares coefficients. A module over a ring need not have a basis.
:::

::: answer chk:rphf-fusion
1. The product $s \otimes V$ is irreducible, since a subrepresentation of it gives one of $V$. Its dimension is 2, and $V$ is the only irreducible representation of this dimension.
2. They are the columns of the character table in the order $1, s, V$: $(1, 1, 2)$ with the eigenvalue $2$, $(1, -1, 0)$ with $0$, and $(1, 1, -1)$ with $-1$.
3. It is $\mathbb{Z}[s] / (s^2 - 1)$ for the sign $s$.
:::

::: answer chk:rphf-indicators
1. It is the mean of $\chi^2$, which is again a character. So $\nu = 1$ if $\chi^2 = 1$, and $\nu = 0$ if not.
2. The identity and the three transpositions. The two 3-cycles have squares that are 3-cycles. So $\nu = \frac{1}{6} (4 \cdot 2 + 2 \cdot (-1)) = 1$.
3. In the equation $\sigma \circ \varphi_{V, V}^{-1} = \varphi_{V, V}^{-1} \circ F(\sigma)$. It carries the sign from one category to the other.
:::

::: answer chk:rphf-integrals
1. Since $th = ht = \varepsilon(h) t$.
2. The equation $\sum a_i \otimes \Delta(b_i) = \sum a_i \otimes b_i \otimes 1$ gives $\sum a_i \otimes b_i \in H \otimes 1$, if we apply $\varepsilon$ to the middle factor. So the coinvariants are $H \otimes 1$, and $\Phi((a \otimes 1) \otimes h) = \sum a h_1 \otimes h_2$. This is a shear map, which is invertible because $H$ has an antipode.
3. Here $\sum t_1 \otimes S(t_2) = \sum_g \delta_g \otimes \delta_g$. So $\bar{\pi}(m) = \sum_g \delta_g \pi(\delta_g m)$. It keeps the part of $\pi$ that preserves the degree and removes the rest.
:::

::: answer chk:rphf-r-matrices
1. With $r = (\varepsilon \otimes 1)(R)$ the left side becomes $R$ and the right side $(1 \otimes r) R$. Since $R$ is invertible, $r = 1$.
2. Then $A \otimes A$ is commutative, so $\Delta(a) R = \Delta^{\mathrm{op}}(a) R$ and $\Delta = \Delta^{\mathrm{op}}$.
3. For $R = 1 \otimes 1$. The other one gives $-1$.
:::

## Exercises

::: solution exr:rphf-fourth-power
From $V^3 = 1 + s + 3V$ we get $V^4 = V + sV + 3V^2 = 2V + 3 (1 + s + V) = 3 + 3s + 5V$. The dimension is $3 + 3 + 10 = 16 = 2^4$.
:::

::: solution exr:rphf-function-integrals
Since $\lambda(\delta_a) = 1$ for each $a$, the left side is $\sum_b \delta_b \, \lambda(\delta_{b^{-1} a}) = \sum_b \delta_b = 1$, and the right side is $\lambda(\delta_a) 1 = 1$. We have $\lambda(1) = |G|$. It is 0 exactly if the characteristic of $K$ divides $|G|$. By @thm:rphf-maschke for the dual $K[G]$, these are the fields for which $K[G]$ is not semisimple.
:::

::: solution exr:rphf-laurent
The coalgebra $C$ is $K[\mathbb{Z}]$ with $x^n$ for $n \in \mathbb{Z}$. By @ex:rphf-comodules a comodule is a $\mathbb{Z}$-graded space. One of dimension 2 is given by the two degrees $a \leq b$ of its basis vectors. For $V$ with the degrees $a, b$ the comodule $V \otimes V$ has the degrees $2a, a + b, a + b, 2b$, and $V^*$ has the degrees $-a, -b$, since $S(x) = x^{-1}$.
:::

::: solution exr:rphf-cyclic-ring
The irreducible characters are $\chi_j(k) = \zeta^{jk}$ for $j = 0, 1, 2$ with $\zeta = e^{2 \pi \mathrm{i} / 3}$, and $\chi_i \chi_j = \chi_{i + j}$. So $R(\mathbb{Z}/3) = \mathbb{Z}[y] / (y^3 - 1)$ with $y = \chi_1$. For $y$ the matrix is
$$ N = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix} . $$
The columns of the character table are $(1, \zeta^k, \zeta^{2k})$ for $k = 0, 1, 2$, and $N$ multiplies such a column by $\zeta^k$.
:::

::: solution exr:rphf-sweedler-dual
1. We have $(gf)(v) = f(gv)$, so $g e^0 = e^0$ and $g e^1 = -e^1$. Next $(x e^1)(e_0) = e^1(gx e_0) = e^1(-e_1) = -1$, and all other values of $x e^0$ and $x e^1$ are 0. So $x e^1 = -e^0$ and $x e^0 = 0$.
2. In $P$ each eigenvector of $g$ that $x$ does not kill has the eigenvalue 1. In $P^*$ the vector $e^1$ is not killed and has the eigenvalue $-1$. So the modules are not isomorphic. In $P \otimes K_-$ we have $g (e_0 \otimes k) = -e_0 \otimes k$, $g(e_1 \otimes k) = e_1 \otimes k$ and $x (e_0 \otimes k) = -e_1 \otimes k$. So $e^1 \mapsto e_0 \otimes k$, $e^0 \mapsto e_1 \otimes k$ is an isomorphism.
3. We have $S^2(x) = S(gx) = S(x) S(g) = gxg = gxg^{-1}$, so $v \mapsto \widehat{gv}$ is an isomorphism, as we saw after @prop:rphf-dual. The usual map is not, since $S^2(x) = -x$ and $h \hat{v}$ is the image of $S^2(h) v$. For $h = x$ and $v = e_0$ the two sides differ by a sign.
:::

::: solution exr:rphf-fusion-d4
Let $E$ be the sum of the four lines. Then $V^2 = E$ and $E V = 4V$. By induction $V^{2m} = 4^{m - 1} E$ and $V^{2m - 1} = 4^{m - 1} V$ for $m \geq 1$. So in an even power each line has the multiplicity $4^{m - 1}$ and $V$ does not occur, and in an odd power only $V$ occurs.
:::

::: solution exr:rphf-subcomodule
1. By the first law $\Delta(\varphi_f(v)) = \sum f(v_0) v_1 \otimes v_2 = \sum \varphi_f(v_0) \otimes v_1 = (\varphi_f \otimes 1)(\rho(v))$. By the second law $\varepsilon(\varphi_f(v)) = f\bigl( \sum v_0 \varepsilon(v_1) \bigr) = f(v)$.
2. For the dual basis $e^1, \dots, e^n$ the map $v \mapsto (\varphi_{e^1}(v), \dots, \varphi_{e^n}(v))$ is one of comodules. If $v$ goes to 0, then $e^i(v) = \varepsilon(\varphi_{e^i}(v)) = 0$ for all $i$, so $v = 0$. For the second claim take $f \neq 0$. Then $\varphi_f \neq 0$, and its kernel is a subcomodule, by the usual argument for a map over a field. So the kernel is 0.
:::

::: solution exr:rphf-tensor-coefficients
The coefficient $c_{ij}$ is $\varphi_f(e_j)$ for $f = e^i$ in @exr:rphf-subcomodule. So $C(V)$ is the span of all $\varphi_f(v)$ with $f \in V^*$ and $v \in V$, and no basis is needed. A basis of $V \oplus W$ from bases of $V$ and $W$ has the coefficients of $V$, those of $W$ and zeros. By @eq:rphf-comodule-tensor $\rho(e_j \otimes e'_l) = \sum_{i, k} e_i \otimes e'_k \otimes c_{ij} c'_{kl}$. So the coefficients of $V \otimes W$ are the products $c_{ij} c'_{kl}$, and these span the space of all combinations of products $ab$.
:::

::: solution exr:rphf-modular
1. We have $\varepsilon(t) = p = 0$ and $t^2 = \varepsilon(t) t = 0$. Put $y = g - 1$. In $K[z]$ we have $(z - 1)^p = z^p - 1$, so $(z - 1)^{p - 1} = (z^p - 1) / (z - 1) = 1 + z + \dots + z^{p - 1}$. Now put $z = g$.
2. The algebra is $K[y] / (y^p)$ with the basis $1, y, \dots, y^{p - 1}$. Let $a \neq 0$ be in the submodule $N$, and let $y^i$ be the lowest power in $a$. Then $y^{p - 1 - i} a$ is a nonzero multiple of $y^{p - 1} = t$. If $N$ is a complement of $K t$, then $N \neq 0$, so $t \in N$, a contradiction.
:::

::: solution exr:rphf-z2-matrices
The $p_i$ satisfy $p_0 + p_1 = 1$, $p_i^2 = p_i$ and $p_0 p_1 = 0$. On $V_i \otimes W_j$ the element $R$ acts by $r_{ij}$. The coproduct is $\Delta(p_i) = \sum_{a + b = i} p_a \otimes p_b$, with $a + b$ in $\mathbb{Z}/2$. The coefficients of $p_a \otimes p_b \otimes p_c$ in @eq:rphf-r-hexagons are
$$ r_{a + b, c} = r_{ac} \, r_{bc} , \qquad r_{a, b + c} = r_{ac} \, r_{ab} . $$
Since $R$ is invertible, no $r_{ij}$ is 0. So $r_{0c} = r_{0c}^2$ gives $r_{0c} = 1$, and in the same way $r_{a0} = 1$. Last $r_{11}^2 = r_{01} = 1$, so $r_{11} = 1$ or $r_{11} = -1$. Both satisfy the equations, and @eq:rphf-r-intertwiner holds because the algebra is commutative and cocommutative. The two elements are $1 \otimes 1$ and @eq:rphf-super.
:::

::: solution exr:rphf-sweedler-r
1. With $p_0, p_1$ as in @exr:rphf-z2-matrices, $R_0 = p_0 \otimes 1 + p_1 \otimes g$. Now $xg = -gx$ gives $(1 \otimes x) R_0 = p_0 \otimes x - p_1 \otimes gx$. Since $p_0 g = p_0$ and $p_1 g = -p_1$, this is $R_0 (g \otimes x)$. The other equation is the mirror image, since $R_0 = 1 \otimes p_0 + g \otimes p_1$. We also use them in the forms $(g \otimes x) R_0 = R_0 (1 \otimes x)$ and $(x \otimes g) R_0 = R_0 (x \otimes 1)$, since $R_0$ commutes with $g \otimes 1$ and $1 \otimes g$.
2. For $a = g$: $R_0$ and $u$ commute with $g \otimes g$. For $a = x$ we have
$$ R_0 \, \Delta(x) = R_0 (1 \otimes x) + R_0 (x \otimes g) = (g \otimes x + x \otimes 1) R_0 = \Delta^{\mathrm{op}}(x) R_0 . $$
Moreover $u \, \Delta(x) = 0 = \Delta(x) u$, since each term contains $x^2$ or $x g x = -g x^2$. So $R_b \Delta(x) = R_0 \Delta(x) = R_0 \Delta(x) (1 \otimes 1 + bu) = \Delta^{\mathrm{op}}(x) R_b$. The elements $a$ that satisfy @eq:rphf-r-intertwiner form a subalgebra, because $\Delta$ and $\Delta^{\mathrm{op}}$ are homomorphisms, and $g$ and $x$ generate $H$.
3. For $R_0$ the equations hold in the tensor powers of $K[\mathbb{Z}/2]$, by @prop:rphf-super. Let $w = x \otimes g \otimes gx$. Then $(\Delta \otimes 1)(u) = u_{23} + w$, and since $\Delta(gx) = g \otimes gx + gx \otimes 1$, also $(1 \otimes \Delta)(u) = w + u_{12}$. By part 1, $(1 \otimes gx) R_0 = R_0 (g \otimes gx)$, so $u_{13} (R_0)_{23} = (R_0)_{23} w$. In the same way $u_{13} (R_0)_{12} = (R_0)_{12} w$. Hence
$$ \begin{aligned} (R_b)_{13} (R_b)_{23} &= (R_0)_{13} (R_0)_{23} (1 + bw) (1 + b u_{23}) , \\ (R_b)_{13} (R_b)_{12} &= (R_0)_{13} (R_0)_{12} (1 + bw) (1 + b u_{12}) . \end{aligned} $$
Here $w u_{23} = 0$ since $(gx)^2 = 0$, and $w u_{12} = 0$ since $x^2 = 0$. So both products are what @eq:rphf-r-hexagons asks for. For the last claim, $R_0$ does not change under the flip and $R_0^2 = 1$. By part 1
$$ (gx \otimes x) R_0 = (gx \otimes 1) R_0 (g \otimes x) = R_0 (gx \otimes g) (g \otimes x) = R_0 (gxg \otimes gx) = -R_0 u . $$
So $(R_b)_{21} R_b = R_0 (1 + b \, gx \otimes x) R_0 (1 + bu) = R_0^2 (1 - bu) (1 + bu) = 1$, since $u^2 = 0$. If we flip this equation, we get $R_b (R_b)_{21} = 1$, so $R_b$ is invertible.
:::

::: solution exr:rphf-taft
1. Let $t = \sum_{j = 0}^{n - 1} g^j x^{n - 1}$. Then $gt = t = \varepsilon(g) t$. The relation $gx = qxg$ gives $x g^j = q^{-j} g^j x$, so $xt = \sum_j q^{-j} g^j x^n = 0 = \varepsilon(x) t$. The elements $h$ with $ht = \varepsilon(h) t$ form a subalgebra, and $g$ and $x$ generate $H$. So $t$ is a left integral. It is not 0, since the $g^j x^{n - 1}$ are multiples of different basis elements. As $n \geq 2$, $\varepsilon(t) = 0$, and @thm:rphf-maschke applies.
2. Let $M$ be a simple module. The kernel of $x$ on $M$ is a submodule, because $xv = 0$ gives $x g v = q^{-1} g x v = 0$. It is not 0, since $x^n = 0$. So it is $M$. If $H$ were semisimple, then $H$ would be a sum of simple modules, and $x$ would act on it by 0. But $x \cdot 1 = x \neq 0$.
:::

::: solution exr:rphf-faithful
Let $a_1 = \chi(1), a_2, \dots, a_m$ be the values of $\chi$, and let $\psi$ be an irreducible character. The multiplicity of $\psi$ in $V^{\otimes n}$ is $\frac{1}{|G|} \sum_k a_k^n s_k$ with $s_k = \sum_{\chi(g) = a_k} \overline{\psi(g)}$. Suppose that it is 0 for $n = 0, \dots, m - 1$. These are $m$ linear equations for $s_1, \dots, s_m$, and their matrix $(a_k^n)$ is a Vandermonde matrix with different $a_k$, so it is invertible. Hence $s_1 = 0$. The number $\chi(g)$ is a sum of $\chi(1)$ roots of unity, the eigenvalues of $g$. If it is $\chi(1)$, then all of them are 1. Since $g$ acts by a diagonalizable matrix, it acts as the identity, and $g = 1$. So $s_1 = \overline{\psi(1)} \neq 0$, a contradiction.
:::

::: hint exr:rphf-sub-hopf
Write $g \sim h$ if $f(g) = f(h)$ for all $f \in A$. Show first that $A$ contains the function that is 1 on one class and 0 elsewhere.
:::

::: solution exr:rphf-sub-hopf
*The algebra.* Each $f \in A$ is constant on the classes of $\sim$. Let $C$ and $D$ be different classes. There is $f \in A$ with $f(C) \neq f(D)$, and then $(f - f(D)) / (f(C) - f(D))$ is an element of $A$ with the value 1 on $C$ and 0 on $D$. For a fixed $C$ multiply these functions over all $D \neq C$. The product is 1 on $C$ and 0 elsewhere. So $A$ is the space of all functions that are constant on the classes.

*The group.* For $f \in A$ write $\Delta(f) = \sum f_1 \otimes f_2$ with $f_1, f_2 \in A$. Then $f(gk) = \sum f_1(g) f_2(k)$. So $g \sim g'$ and $k \sim k'$ give $gk \sim g'k'$. Let $N$ be the class of $1$. It is closed under products, and since $G$ is finite it is a subgroup. For $n \in N$ we have $gng^{-1} \sim g 1 g^{-1} = 1$, so $N$ is normal. Last $g \sim h$ holds exactly if $g^{-1} h \sim 1$, so the classes are the cosets of $N$. Hence $A$ is the space of functions on $G/N$, and $\dim A = |G| / |N|$.
:::

::: solution exr:rphf-lean
The three maps in the text are composed in the order $\Delta$, then the two actions, then $f \otimes g$.

```lean
import Mathlib.RingTheory.Bialgebra.Basic
import Mathlib.RingTheory.Coalgebra.GroupLike
import Mathlib.RingTheory.TensorProduct.Maps
import Mathlib.Algebra.Algebra.Bilinear
open scoped TensorProduct

variable (K A V W : Type*) [Field K] [Ring A] [Bialgebra K A]
  [AddCommGroup V] [Module K V] [Module A V] [IsScalarTower K A V]
  [AddCommGroup W] [Module K W] [Module A W] [IsScalarTower K A W]

noncomputable def tensorAction : A →ₐ[K] Module.End K (V ⊗[K] W) :=
  (Module.endTensorEndAlgHom.comp
    (Algebra.TensorProduct.map (Algebra.lsmul K K V) (Algebra.lsmul K K W))).comp
    (Bialgebra.comulAlgHom K A)

example (g : A) (hg : IsGroupLikeElem K g) (v : V) (w : W) :
    tensorAction K A V W g (v ⊗ₜ w) = (g • v) ⊗ₜ (g • w) := by
  simp only [tensorAction, AlgHom.comp_apply, Bialgebra.comulAlgHom_apply,
    hg.comul_eq_tmul_self]
  rfl
```
:::
