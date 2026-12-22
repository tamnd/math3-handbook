---
title: Solutions
---

## Check yourself

::: answer chk:ssla-opening
1. $s = \operatorname{diag}(2, -1, -1)$ and $n = 5E_{23}$. They commute, since $s$ is the number $-1$ on the span of $e_2$ and $e_3$.
2. $\det(e - f) = 1 \neq 0$, so it is diagonalizable, with the eigenvalues $\pm i$. It is not nilpotent.
3. $x = I + E_{12}$, with the parts $I$ and $E_{12}$.
:::

::: answer chk:ssla-jordan
1. $\det(h + e) = -1 \neq 0$, so $h + e$ is diagonalizable. The parts are $x_s = h + e$ and $x_n = 0$.
2. $x_s = y_s + z_s$, with the parts taken in $L_1$ and $L_2$. The map $\operatorname{ad}(y_s + z_s)$ is diagonalizable on each of the two ideals, $\operatorname{ad}(y_n + z_n)$ is nilpotent on each, and all brackets between $L_1$ and $L_2$ are $0$. Uniqueness gives the claim.
3. $(ax)_s = ax_s$, since $ax_s$ and $ax_n$ have the three properties for $ax$.
:::

::: answer chk:ssla-trace-forms
1. The three elements are orthogonal to each other, and the traces of their squares are $2$, $-2$ and $2$. So the dual basis is $\tfrac12(e + f)$, $-\tfrac12(e - f)$, $\tfrac12h$.
2. Yes, since $x$ acts as $0$ on $V \oplus V$ only if it acts as $0$ on $V$. The trace adds over the two summands, so $\beta_{V \oplus V} = 2\beta_V$.
3. $-\tfrac12e_1$, $-\tfrac12e_2$, $-\tfrac12e_3$.
:::

::: answer chk:ssla-casimir
1. $\tfrac18m(m + 2) = 3$ gives $m(m + 2) = 24$, so $m = 4$.
2. All $x_i$ act as $0$, so $c_\beta = 0$.
3. $efv_m = 0$, $\tfrac12h^2v_m = \tfrac12m^2v_m$ and $fev_m = fv_{m-1} = mv_m$. The sum is $\tfrac12m(m + 2)v_m$, the same value as on $v_0$.
:::

::: answer chk:ssla-weyl
1. $L' = L/K$ is semisimple because $L$ is. So the trace form of the faithful module $V$ is nondegenerate, and the Casimir element exists. Also $L = [L, L]$ gives $LV \subseteq W$ and shows that $X$ is trivial.
2. $V = V(1) \oplus U$ with $\dim U = 2$. So $V$ is $V(1) \oplus V(1)$ or $V(1) \oplus V(0) \oplus V(0)$.
3. Yes. If $V = W \oplus U$, the quotient map gives an isomorphism from $U$ to $V/W$.
:::

::: answer chk:ssla-consequences
1. Yes. First, $x \otimes 1$ and $1 \otimes x$ are nilpotent and commute, so their sum is nilpotent. Second, $x = x_n$ in $\mathfrak{sl}_n$, and @thm:ssla-preserve-jordan says that $x$ acts by a nilpotent operator on every module.
2. $\dim V_3 = 1$ and $\dim V_1 = 3$, so $n_3 = 1$ and $n_1 = 2$. So $V \cong V(3) \oplus V(1) \oplus V(1)$.
3. $x(v - v') = 0$ for all $x \in L$. So $v - v'$ spans a trivial submodule, or it is $0$. If $V$ has no trivial submodule other than $0$, then $v$ is unique.
:::

::: answer chk:ssla-limits
1. Yes. A submodule $W$ is the direct sum of its intersections with the eigenspaces $V_a$ of $h$. Choose a complement of $W \cap V_a$ in each $V_a$. Every subspace of $V_a$ is invariant, so the sum of these complements is a submodule.
2. $e$ sends $X^2 \mapsto 0$, $XY \mapsto X^2$ and $Y^2 \mapsto 2XY = 0$. $f$ sends $X^2 \mapsto 2XY = 0$, $XY \mapsto Y^2$ and $Y^2 \mapsto 0$. So $e = E_{12}$ and $f = E_{32}$.
3. $S = \mathfrak{sl}_n(\mathbb{C})$. The radical of $\mathfrak{gl}_n(\mathbb{C})$ is $\mathbb{C}I$, and $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus \mathbb{C}I$.
:::

::: answer chk:ssla-link-a8
1. The projection sends $(a, b)$ to $(a, a)$. Its conjugate by the exchange sends $(a, b)$ to $(b, b)$. The average sends $(a, b)$ to $\tfrac12(a + b, a + b)$, and its kernel is $\mathbb{C}(e_1 - e_2)$.
2. $x = \tfrac12(e - f)$ and $y = -\tfrac{i}{2}(e + f)$. Both are skew-hermitian with trace $0$, and $x + iy = \tfrac12(e - f) + \tfrac12(e + f) = e$.
3. $\lvert G \rvert = p = 0$ in the field, so we cannot divide by it.
:::

## Exercises

::: solution exr:ssla-parts
The block $\begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$ has trace $4$ and determinant $4$, so its characteristic polynomial is $(t - 2)^2$. Put
$$ s = \operatorname{diag}(2, 2, -4), \qquad n = x - s = \begin{bmatrix} 1 & 1 & 0 \\ -1 & -1 & 0 \\ 0 & 0 & 0 \end{bmatrix} . $$
Then $n^2 = 0$. Also $sn = 2n = ns$, and $s$ is diagonal. So these are the parts of $x$ as a matrix. Both have trace $0$, so both lie in $\mathfrak{sl}_3$, and by Section 5.2 $x_s = s$ and $x_n = n$.

The eigenvalues of $\operatorname{ad} x$ are those of $\operatorname{ad} s$. These are the differences of $2, 2, -4$: $0$ four times (twice from $E_{12}, E_{21}$ and twice from the diagonal matrices of trace $0$), $6$ twice and $-6$ twice.
:::

::: solution exr:ssla-casimir-c2
We have $(e + f)^2 = I$, $h^2 = I$ and $(e - f)^2 = -I$. So the traces of the squares are $2, 2, -2$. The products of two different basis vectors have trace $0$: $(e + f)(e - f) = fe - ef = -h$, and $eh$ and $fh$ have zero diagonal. So the dual basis is $\tfrac12(e + f)$, $\tfrac12h$, $-\tfrac12(e - f)$, and
$$ c = \tfrac12(e + f)^2 + \tfrac12h^2 - \tfrac12(e - f)^2 = \tfrac12I + \tfrac12I + \tfrac12I = \tfrac32I . $$
:::

::: solution exr:ssla-line-e
The spaces $0$ and $\mathbb{C}^2$ are always submodules, and each is a complement of the other.

For $\mathbb{C}e$, a line that is a submodule consists of eigenvectors of $e = E_{12}$. The only eigenvalue is $0$, with the eigenspace $\mathbb{C}e_1$. So $\mathbb{C}e_1$ is the only submodule of dimension $1$, and it has no complement.

For $\mathfrak{b}_2$, every submodule is a submodule for $\mathbb{C}e$. The line $\mathbb{C}e_1$ is invariant under upper triangular matrices. So the submodules are the same three, and again $\mathbb{C}e_1$ has no complement.

For $\mathfrak{sl}_2$, every submodule is again a submodule for $\mathbb{C}e$, and the line $\mathbb{C}e_1$ is not invariant, since $fe_1 = e_2$. So the only submodules are $0$ and $\mathbb{C}^2$, and both have complements.
:::

::: solution exr:ssla-cube
On $v_i \otimes v_j \otimes v_k$ the element $h$ has the eigenvalue $\pm 1 \pm 1 \pm 1$. So the eigenvalues are $3$ and $-3$, once each, and $1$ and $-1$, three times each. By @eq:ssla-multiplicity, $n_3 = 1$ and $n_1 = 3 - 1 = 2$, and all other $n_m$ are $0$. So
$$ V(1) \otimes V(1) \otimes V(1) \cong V(3) \oplus V(1) \oplus V(1) . $$
The Casimir element is $\tfrac12 \cdot 3 \cdot 5 = \tfrac{15}{2}$ on $V(3)$ and $\tfrac32$ on the two modules $V(1)$. Each eigenspace has dimension $4$.
:::

::: solution exr:ssla-derivation-parts
On $x \otimes y$ the equation $Db = bD'$ says $D[x, y] = [Dx, y] + [x, Dy]$. So it holds exactly when $D$ is a derivation.

Put $S' = D_s \otimes 1 + 1 \otimes D_s$ and $N' = D_n \otimes 1 + 1 \otimes D_n$. Then $D' = S' + N'$. The tensors of eigenvectors of $D_s$ span $L \otimes L$ and are eigenvectors of $S'$, so $S'$ is diagonalizable. The operators $D_n \otimes 1$ and $1 \otimes D_n$ are nilpotent and commute, so $N'$ is nilpotent. $S'$ and $N'$ commute because $D_s$ and $D_n$ do. So $S'$ and $N'$ are the parts of $D'$.

Let $r = (\dim L)^2$. By the Chinese remainder theorem there is a polynomial $p$ such that $p(t) - a$ is divisible by $(t - a)^r$ for each eigenvalue $a$ of $D$ or of $D'$. On the generalized eigenspace of $D$ for $a$, $p(D)$ is the number $a$. So $p(D) = D_s$, and in the same way $p(D') = S'$.

From $Db = bD'$ we get $D^ib = b(D')^i$ for all $i$, and so $p(D)b = bp(D')$. This is $D_sb = bS'$. By the first paragraph, applied to $D_s$, the operator $D_s$ is a derivation. So $D_n = D - D_s$ is a derivation too.
:::

::: solution exr:ssla-casimir-commutes
Let $\Phi(u \otimes v)$ be the map $z \mapsto \beta(v, z)u$. Since $\beta$ is nondegenerate, $v \mapsto \beta(v, \,\cdot\,)$ is an isomorphism $L \to L^*$, so $\Phi$ is an isomorphism from $L \otimes L$ to $\operatorname{End}(L)$. The algebra $L$ acts on $L \otimes L$ by $x(u \otimes v) = [x, u] \otimes v + u \otimes [x, v]$, and on $\operatorname{End}(L)$ by $xT = \operatorname{ad} x\, T - T\operatorname{ad} x$.

$\Phi$ respects the actions. The map $\Phi(x(u \otimes v))$ sends $z$ to $\beta(v, z)[x, u] + \beta([x, v], z)u$. By invariance $\beta([x, v], z) = -\beta([v, x], z) = -\beta(v, [x, z])$. So the image of $z$ is $[x, \Phi(u \otimes v)(z)] - \Phi(u \otimes v)([x, z])$, which is $(x\Phi(u \otimes v))(z)$.

Let $q = \sum_i x_i \otimes y_i$. By @eq:ssla-coordinates, $\Phi(q)(z) = \sum_i \beta(y_i, z)x_i = z$. So $q$ goes to $\operatorname{id}$. Since $x\operatorname{id} = \operatorname{ad} x - \operatorname{ad} x = 0$ and $\Phi$ is injective, $xq = 0$, that is,
$$ \sum_i \left([x, x_i] \otimes y_i + x_i \otimes [x, y_i]\right) = 0 . $$
The linear map $L \otimes L \to \operatorname{End}(W)$ with $u \otimes v \mapsto u_Wv_W$ sends the left side to $\sum_i ([x, x_i]y_i + x_i[x, y_i]) = [x_W, c_\beta]$. So this commutator is $0$.
:::

::: solution exr:ssla-casimir-scalar
1. The Killing form is nondegenerate, so there is a linear map $T : L \to L$ with $\beta_V(x, y) = \kappa(Tx, y)$ for all $x, y$. Both forms are invariant, so
$$ \kappa(T[z, x], y) = \beta_V([z, x], y) = -\beta_V(x, [z, y]) = -\kappa(Tx, [z, y]) = \kappa([z, Tx], y) . $$
So $T$ commutes with every $\operatorname{ad} z$. An eigenspace of $T$ is an ideal and not $0$, so it is $L$, and $T$ is a number $j$. The kernel of the action on $V$ is an ideal and not $L$, so it is $0$, and $V$ is faithful. By @prop:ssla-trace-nondegenerate, $\beta_V \neq 0$, so $j \neq 0$.
2. $c_V = c_{j\kappa} = j^{-1}c_\kappa$. So $c_\kappa = jc_V = j\dim L/\dim V$ on $V$. For $V(m)$, $\beta_{V(m)} = \tfrac16m(m + 1)(m + 2)\operatorname{tr}(xy)$ and $\kappa = 4\operatorname{tr}(xy)$. So $j = \tfrac1{24}m(m + 1)(m + 2)$. Then $c_\kappa = j \cdot 3/(m + 1) = \tfrac18m(m + 2)$, as in @ex:ssla-casimir-sl2.
:::

::: solution exr:ssla-sl-n
The form $\operatorname{tr}(xy)$ is nondegenerate and invariant on $\mathfrak{gl}_n$ as well. There the dual basis of the $E_{ij}$ is $E_{ji}$. So the Casimir element of $\mathfrak{gl}_n$ on $\mathbb{C}^n$ is
$$ \sum_{i,j} E_{ij}E_{ji} = \sum_{i,j} E_{ii} = nI . $$
Now take another basis of $\mathfrak{gl}_n$: a basis $x_1, \dots, x_d$ of $\mathfrak{sl}_n$ and the matrix $I$. Since $\operatorname{tr}(xI) = 0$ for $x \in \mathfrak{sl}_n$ and $\operatorname{tr}(I \cdot I) = n$, the dual basis is $y_1, \dots, y_d, \tfrac1nI$, where the $y_i$ are the dual basis in $\mathfrak{sl}_n$. The Casimir element does not depend on the basis. So $nI = c + \tfrac1nI$, and $c = (n - \tfrac1n)I = \frac{n^2 - 1}{n}I$. For $n = 3$ this is $\tfrac83I$.
:::

::: solution exr:ssla-codim-one
As in the text, $LV \subseteq W$. If $\dim V = 1$, then $W = 0$ and $X = V$. Let $\dim V > 1$, and suppose that the lemma holds for all modules of smaller dimension over all semisimple algebras. If $L$ acts as $0$ on $V$, take any complement.

Otherwise let $K \neq L$ be the kernel of the action. The algebra $L/K$ is semisimple and has the same submodules, so we may assume that $V$ is faithful. Let $c = c_V$ and $N = \dim V$. By the splitting of a space under an operator,
$$ V = V_0 \oplus V_1, \qquad V_0 = \ker c^N, \quad V_1 = \operatorname{im} c^N . $$
Both are submodules, since $c$ commutes with $L$. The trace of $c$ is $\dim L \neq 0$, so $c$ is not nilpotent, and $V_1 \neq 0$. From $cV \subseteq W$ we get $V_1 \subseteq W$.

So $V_0 \not\subseteq W$, because otherwise $W = V$. Then $W \cap V_0$ has codimension $1$ in $V_0$, and $\dim V_0 < \dim V$. By induction $V_0 = (W \cap V_0) \oplus X$ with a trivial submodule $X$ of dimension $1$. Since $X \cap W \subseteq X \cap (W \cap V_0) = 0$ and $\dim W + \dim X = \dim V$, we have $V = W \oplus X$.
:::

::: solution exr:ssla-converse
By @prop:nsol-no-abelian it is enough to show that $L$ has no abelian ideal $I \neq 0$. Suppose that it has one. The adjoint module has the submodule $I$, so $L = I \oplus J$ with a submodule $J$ of the adjoint module, that is, an ideal. Then $L/J \cong I$ is abelian. Let $\lambda : L \to \mathbb{C}$ be a linear map with $\lambda(J) = 0$ and $\lambda \neq 0$. Since $[L, L] \subseteq J$, $\lambda([x, y]) = 0$ for all $x, y$.

Let $x \in L$ act on $\mathbb{C}^2$ by $\lambda(x)E_{12}$. These operators commute, and $[x, y]$ acts as $0$. So $\mathbb{C}^2$ is a module. For an $x$ with $\lambda(x) = 1$ the action is that of $E_{12}$, so $\mathbb{C}e_1$ has no complement by @ex:ssla-no-complement. This is a contradiction.
:::

::: solution exr:ssla-compute-sl3
Take `l := algebras.SL(3)` and the module `c3 := casimir.Natural(l)`. Then `q, _ := casimir.Dual(casimir.Gram(c3))` is the matrix of the dual basis. The matrix `casimir.Casimir(q, c3)` is $\tfrac83$ times the identity of size $3$. The matrix `casimir.Casimir(q, casimir.Adjoint(l))` is $6$ times the identity of size $8$. The function `casimir.Scalar` checks both. The test `TestCasimirSL3` of the package does the same. With `casimir.Gram(casimir.Adjoint(l))` for the form, the second scalar becomes $1$.
:::

::: solution exr:ssla-lean
```lean
import Mathlib

example (K V : Type*) [Field K] [PerfectField K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (f : Module.End K V) :
    ∃ s n : Module.End K V, s.IsSemisimple ∧ IsNilpotent n ∧ Commute s n ∧ f = s + n := by
  obtain ⟨n, hn, s, hs, hnil, hss, h⟩ := f.exists_isNilpotent_isSemisimple
  refine ⟨s, n, hss, hnil, ?_, h.trans (add_comm n s)⟩
  exact Algebra.commute_of_mem_adjoin_singleton_of_commute hn
    (Algebra.commute_of_mem_adjoin_self hs).symm
```

The theorem of Mathlib gives $n$ and $s$ in the algebra generated by $f$, with $f = n + s$. Here `hn` and `hs` say that they lie in this algebra. An element that commutes with $f$ commutes with every polynomial in $f$. We use this twice: $s$ commutes with $f$, and so $s$ commutes with $n$.
:::

::: solution exr:ssla-weyl
Let $W \subseteq V$ be a submodule and $\pi : V \to W$ a linear projection. The space $\mathcal{W}$ of the $\varphi \in \operatorname{Hom}(V, W)$ with $\varphi|_W = 0$ is a submodule: for $\varphi \in \mathcal{W}$ and $w \in W$, $(x\varphi)(w) = x\varphi(w) - \varphi(xw) = 0$.

Put $\delta(x) = x\pi$ in $\operatorname{Hom}(V, W)$. For $w \in W$ we have $(x\pi)(w) = x\pi(w) - \pi(xw) = xw - xw = 0$. So $\delta$ is a linear map $L \to \mathcal{W}$. Since $\operatorname{Hom}(V, W)$ is a module, $\delta([x, y]) = [x, y]\pi = x(y\pi) - y(x\pi) = x\delta(y) - y\delta(x)$. By @prop:ssla-whitehead for the module $\mathcal{W}$, there is a $\varphi \in \mathcal{W}$ with $x\pi = x\varphi$ for all $x \in L$.

Let $\psi = \pi - \varphi$. Then $x\psi = 0$ for all $x$, so $\psi : V \to W$ is a homomorphism of modules. Also $\psi|_W = \pi|_W - 0 = \operatorname{id}_W$. So $V = W \oplus \ker \psi$, and $\ker \psi$ is a submodule.

As in the text, the splitting into irreducible submodules follows by induction on $\dim V$. The argument is not circular, since the proof of @prop:ssla-whitehead uses only @lem:ssla-codim-one.
:::

::: solution exr:ssla-preserve-jordan
Let $L' = \varphi(L)$, and let $\varphi(x) = s + n$ be the Jordan-Chevalley decomposition on $V$. By @eq:ssla-ad-parts, $\operatorname{ad} s$ and $\operatorname{ad} n$ are the parts of $\operatorname{ad} \varphi(x)$ on $\mathfrak{gl}(V)$. They are polynomials in $\operatorname{ad} \varphi(x)$, so they map $L'$ into $L'$. So on $L'$ they are the parts of the restriction of $\operatorname{ad} \varphi(x)$ to $L'$.

The operators $\operatorname{ad} \varphi(x_s)$ and $\operatorname{ad} \varphi(x_n)$ also map $L'$ into $L'$, with the sum $\operatorname{ad} \varphi(x)$. They commute. The first is diagonalizable on $L'$, since $\varphi$ sends a basis of eigenvectors of $\operatorname{ad} x_s$ to eigenvectors, or $0$, that span $L'$. The second is nilpotent on $L'$ since $\operatorname{ad} x_n$ is nilpotent. By uniqueness, $\operatorname{ad} s$ and $\operatorname{ad} \varphi(x_s)$ agree on $L'$. So $a = s - \varphi(x_s)$ commutes with $L'$.

Let $W$ be an irreducible submodule of $V$. The operator $s$ is a polynomial in $\varphi(x)$, so $aW \subseteq W$. Since $a$ commutes with $L'$, each eigenspace of $a|_W$ is a submodule, and $a|_W$ is a number. Its trace is $\operatorname{tr}(\varphi(x)|_W) - \operatorname{tr}(n|_W) - \operatorname{tr}(\varphi(x_s)|_W)$. The first and the third trace are $0$ because $L = [L, L]$, and the second because $n$ is nilpotent. So $a|_W = 0$. By @thm:ssla-weyl, $V$ is a sum of irreducible submodules, so $a = 0$. This gives $s = \varphi(x_s)$ and $n = \varphi(x) - s = \varphi(x_n)$.
:::

::: solution exr:ssla-whitehead
1. Let $u = \sum_i x_i\delta(y_i)$ with dual bases under $\beta_V$, and let $x \in L$. We use $x\delta(y_i) = \delta([x, y_i]) + y_i\delta(x)$:
$$ xu = \sum_i [x, x_i]\delta(y_i) + \sum_i x_i(x\delta(y_i)) = \sum_i [x, x_i]\delta(y_i) + \sum_i x_i\delta([x, y_i]) + \sum_i x_iy_i\delta(x) . $$
With $[x, x_i] = \sum_j a_{ij}x_j$ and $[x, y_i] = -\sum_j a_{ji}y_j$, the first two sums are $\sum_{i,j} a_{ij}x_j\delta(y_i)$ and $-\sum_{i,j} a_{ji}x_i\delta(y_j)$. They cancel. The third is $c_V\delta(x) = \lambda\delta(x)$. By @prop:ssla-casimir-scalar, $\lambda = \dim L/\dim V \neq 0$. So $\delta(x) = x(\lambda^{-1}u)$.
2. Let $V$ be irreducible. If $V$ is trivial, then $\delta([x, y]) = 0$ for all $x, y$. Since $L = [L, L]$, $\delta = 0$, and $v = 0$ works.

   Now let $V$ be irreducible and not trivial, and let $K$ be the kernel of the action. By @lem:kill-split, $L = K \oplus K^{\perp}$ with ideals $K$ and $K^{\perp}$, and $L' = K^{\perp}$ is semisimple. $V$ is a faithful irreducible module of $L'$. By part 1 there is a $v \in V$ with $\delta(y) = yv$ for all $y \in L'$. The map $\delta'(x) = \delta(x) - xv$ satisfies the same equation as $\delta$, and it is $0$ on $L'$. For $x \in K$ and $y \in L'$ we have $[x, y] = 0$. So $0 = \delta'([x, y]) = x\delta'(y) - y\delta'(x) = -y\delta'(x)$. So $L'$, and then $L$, acts as $0$ on $\delta'(x)$. The vectors on which $L$ acts as $0$ form a submodule that is not $V$, so it is $0$. So $\delta'(x) = 0$ and $\delta(x) = xv$ for all $x \in L$.

   For general $V$ we use induction on $\dim V$. The cases $V = 0$ and $V$ irreducible are done. Otherwise let $U$ be a submodule with $0 \neq U \neq V$. The map $x \mapsto \delta(x) + U$ from $L$ to $V/U$ satisfies @eq:ssla-cocycle. By induction there is a $v_1 \in V$ with $\delta(x) - xv_1 \in U$ for all $x$. The map $x \mapsto \delta(x) - xv_1$ from $L$ to $U$ also satisfies @eq:ssla-cocycle. By induction it is $x \mapsto xv_2$ with $v_2 \in U$. So $\delta(x) = x(v_1 + v_2)$.
:::

::: solution exr:ssla-so4
*Irreducible.* Let $S = V(m) \otimes V(n)$ and let $W \neq 0$ be a submodule. The elements $(h, 0)$ and $(0, h)$ are diagonal in the basis $v_i \otimes v_j$, with the pairs of eigenvalues $(m - 2i, n - 2j)$. These pairs are different. So $W$ is spanned by some of the vectors $v_i \otimes v_j$ (@thm:inv-simultaneous-diagonal). Let $v_i \otimes v_j \in W$. The element $(e, 0)$ sends it to $(m - i + 1)v_{i-1} \otimes v_j$, with a coefficient that is not $0$ for $i \ge 1$. The element $(0, e)$ does the same for $j$. So $v_0 \otimes v_0 \in W$. Then $(f, 0)$ and $(0, f)$ give every $v_i \otimes v_j$. So $W = S$.

*Not isomorphic.* The largest eigenvalue of $(h, 0)$ on $S$ is $m$, and that of $(0, h)$ is $n$. So the module fixes $m$ and $n$.

*Every one.* Let $V$ be an irreducible $L$-module. We write $a$ and $b$ for the actions of $(a, 0)$ and $(0, b)$. As an $A$-module, $V$ has an irreducible submodule, isomorphic to some $S = V(m)$ (@thm:sltw-classification). Let $H$ be the space of the homomorphisms $\varphi : S \to V$ of $A$-modules. It is not $0$. For $b \in B$ and $\varphi \in H$ let $(b\varphi)(s) = b\varphi(s)$. This is again in $H$, because $a$ and $b$ commute on $V$. So $H$ is a $B$-module. The map
$$ \varepsilon : S \otimes H \to V, \qquad \varepsilon(s \otimes \varphi) = \varphi(s) $$
is a homomorphism of $L$-modules: $\varepsilon(as \otimes \varphi + s \otimes b\varphi) = \varphi(as) + b\varphi(s) = (a + b)\varphi(s)$. Let $H' \subseteq H$ be an irreducible $B$-submodule, so $H' \cong V(n)$ for some $n$. By the first part, $S \otimes H' \cong V(m) \otimes V(n)$ is irreducible. On it $\varepsilon$ is not $0$, since $\varphi(s) \neq 0$ for some $s$ when $\varphi \neq 0$. So the kernel of $\varepsilon$ on $S \otimes H'$ is $0$, and the image is a submodule of $V$ that is not $0$. So it is $V$, and $V \cong V(m) \otimes V(n)$.
:::

::: solution exr:ssla-casimir-waerden
We write $\gamma_m = \tfrac12m(m + 2)$ for the value of $c$ on $V(m)$ (@prop:sltw-c-scalar). By @prop:ssla-casimir-commutes, $c$ commutes with $\mathfrak{sl}_2$ on every module.

1. The numbers $\gamma_m$ and $\gamma_n$ are different. Since $c$ is $\gamma_n$ on $V/W$, $(c - \gamma_n)V \subseteq W$, and so $(c - \gamma_m)(c - \gamma_n) = 0$ on $V$. So $V = V' \oplus V''$ with $V' = \ker(c - \gamma_m)$ and $V'' = \ker(c - \gamma_n)$, and both are submodules. We have $W \subseteq V'$. The operator $c$ has the eigenvalue $\gamma_m$ on $V$ exactly $\dim W$ times, since on $V/W$ it is $\gamma_n$. So $V' = W$, and $V''$ is a complement.
2. First the formula. From $hf = f(h - 2)$ we get $hf^j = f^j(h - 2j)$. For $k \ge 1$ and $ev = 0$,
$$ ef^kv = \sum_{i=0}^{k-1} f^i[e, f]f^{k-1-i}v = \sum_{i=0}^{k-1} f^{k-1}(h - 2(k - 1 - i))v = kf^{k-1}(h - (k - 1))v . $$
For $k = m + 1$ this is the claim.

   On $W$ and on $V/W$ the operator $h$ has the eigenvalues $m, m - 2, \dots, -m$, each once. So on $V$ each of these is an eigenvalue with a generalized eigenspace of dimension $2$, and there are no others. Let $E$ be the generalized eigenspace for $m$. Since $(h - a - 2)e = e(h - a)$, $e$ maps the generalized eigenspace for $a$ into the one for $a + 2$. In the same way $f$ maps it into the one for $a - 2$. So $eE = 0$ and $f^{m+1}E = 0$. For $v \in E$ the formula gives $f^m(h - m)v = 0$. The vector $(h - m)v$ lies in $W \cap E$, since $h$ is $m$ on the line $(E + W)/W$. This space is the line of $v_0 \in W \cong V(m)$, and $f^mv_0 = m!\,v_m \neq 0$. So $(h - m)v = 0$, and $h$ is diagonal on $E$.

   Take $v \in E$ with $v \notin W$. Then $ev = 0$, $hv = mv$ and $f^{m+1}v = 0$. Let $U$ be the span of $v, fv, \dots, f^mv$. It is invariant under $f$ and $h$. By the formula $ef^kv = k(m - k + 1)f^{k-1}v$, it is invariant under $e$ too. So $U$ is a submodule. Its image in $V/W$ is not $0$, so it is all of the irreducible module $V/W$. Since $\dim U \le m + 1 = \dim V/W$, the map $U \to V/W$ is an isomorphism. So $U \cap W = 0$ and $V = W \oplus U$.
3. We show by induction on $\dim V$ that $V$ is a sum of irreducible submodules. For $V = 0$ or $V$ irreducible this holds. Otherwise let $W$ be an irreducible submodule. By induction $V/W$ is the sum of irreducible submodules $V_i/W$, where $W \subseteq V_i \subseteq V$. By @thm:sltw-classification, $W$ and $V_i/W$ are isomorphic to modules $V(m)$ and $V(n)$. By parts 1 and 2, $V_i = W \oplus U_i$ with $U_i \cong V_i/W$ irreducible. So $V = W + \sum_i U_i$ is a sum of irreducible submodules. By @thm:ssm-equivalent, every submodule of $V$ then has a complement.
:::

::: solution exr:ssla-weyl-su2
1. Let $(\ ,\ )$ be any hermitian inner product on $V$, and put
$$ \langle v, w \rangle = \int (\Phi(g^{-1})v, \Phi(g^{-1})w)\,dg . $$
The function under the integral is continuous. The form is linear in one variable and conjugate linear in the other, as $(\ ,\ )$ is. For $v \neq 0$ the function $(\Phi(g^{-1})v, \Phi(g^{-1})v)$ is positive and continuous on the compact group $G$. So it is at least some $\epsilon > 0$, and $\langle v, v \rangle \ge \epsilon$. So this is an inner product. Let $F(g)$ be the function under the integral for $v$ and $w$. For $u \in G$, $\Phi(g^{-1})\Phi(u) = \Phi((u^{-1}g)^{-1})$. So $\langle \Phi(u)v, \Phi(u)w \rangle = \int F(u^{-1}g)\,dg = \int F(g)\,dg = \langle v, w \rangle$.
2. Let $x \in \mathfrak{su}_2$. Then $\exp(tx) \in G$ for real $t$, and $\langle \exp(tx_V)v, \exp(tx_V)w \rangle = \langle v, w \rangle$. The derivative at $t = 0$ is
$$ \langle xv, w \rangle + \langle v, xw \rangle = 0 . $$
So $x_V$ is skew-hermitian. Let $W$ be a submodule of $V$, and $W^{\perp}$ its orthogonal space for $\langle\ ,\ \rangle$. For $v \in W^{\perp}$, $w \in W$ and $x \in \mathfrak{su}_2$, $\langle xv, w \rangle = -\langle v, xw \rangle = 0$, since $xw \in W$. So $xW^{\perp} \subseteq W^{\perp}$. The space $W^{\perp}$ is a complex subspace, so it is also invariant under $ix$. By @eq:ssla-su2 it is invariant under $\mathfrak{sl}_2(\mathbb{C})$. So $W^{\perp}$ is a complement of $W$.
3. The matrix $ih = \operatorname{diag}(i, -i)$ is in $\mathfrak{su}_2$. So $ih_V$ is skew-hermitian, and $h_V$ is hermitian. A hermitian operator is diagonalizable with real eigenvalues. Also $\exp(2\pi ih) = \operatorname{diag}(e^{2\pi i}, e^{-2\pi i}) = I$ in $G$, so $\exp(2\pi ih_V) = \Phi(I) = \operatorname{id}$. If $a$ is an eigenvalue of $h_V$, then $e^{2\pi ia} = 1$. So $a$ is an integer.
:::
