---
title: Solutions
---

## Check yourself

::: answer chk:sltw-opening
1. By @eq:sltw-on-monomials with $m = 5$ and $i = 1$, $e(x^4y) = x^5$, $h(x^4y) = 3x^4y$ and $f(x^4y) = 4x^3y^2$.
2. Only the multiples of $x^3$. The images of $x^2y$, $xy^2$, $y^3$ are $x^3$, $2x^2y$, $3xy^2$, which are linearly independent.
3. No. The constants span a submodule, and so do the polynomials of degree $1$.
:::

::: answer chk:sltw-weights
1. The weight of $f^3v$ is $5 - 6 = -1$. The weight of $e^2fv$ is $5 - 2 + 4 = 7$.
2. No, since $e(x^2y) = x^3 \ne 0$. The operator $e$ kills $x^3 + x^2$, but $h(x^3 + x^2) = 3x^3 + 2x^2$ is not a multiple of it. So it is not primitive.
3. By @eq:sltw-ef-primitive, $ef^4v = 4(3 - 4 + 1)f^3v = 0$.
:::

::: answer chk:sltw-irreducible
1. $e$ has the rows $(0, 1), (0, 0)$ and $f$ has the rows $(0, 0), (1, 0)$. They are the matrices of @eq:lalg-efh.
2. No. The weights of $V(m)$ are $m, m - 2, \dots, -m$, all of the same parity.
3. The dimension is at least $7$, since the vector generates a copy of $V(6)$.
:::

::: answer chk:sltw-weight-diagrams
1. $a_4 = 1$, $a_2 = 2 - 1 = 1$ and $a_0 = 2 - 2 = 0$. The module is $V(4) \oplus V(2)$.
2. No. Here $n_1 = 2$ and $n_{-1} = 1$, but $n_{-1} = n_1$ by @prop:sltw-symmetric.
3. Three. The weight $0$ occurs in $V(4)$ twice and the weight $1$ in $V(5)$ once, so $\dim V_0 + \dim V_1 = 2 + 1 = 3$.
:::

::: answer chk:sltw-triples
1. For $t = E_{11} - E_{33}$, $[t, E_{13}] = (1 + 1)E_{13} = 2E_{13}$ and $[t, E_{31}] = -2E_{31}$. Also $[E_{13}, E_{31}] = E_{11} - E_{33} = t$.
2. No, since $[2E_{12}, 2E_{21}] = 4(E_{11} - E_{22})$. The triple $(2E_{12}, E_{11} - E_{22}, \tfrac12 E_{21})$ is an sl2-triple.
3. No. If $L$ is abelian, then $t = [x, y] = 0$, $2x = [t, x] = 0$ and $2y = -[t, y] = 0$. But the three elements are not all $0$.
:::

::: answer chk:sltw-tensor
1. $V(4) \otimes V(1) = V(5) \oplus V(3)$, with $5 \cdot 2 = 10 = 6 + 4$.
2. There are $4$ summands: $V(10)$, $V(8)$, $V(6)$ and $V(4)$. The smallest one is $V(4)$.
3. $(V(2) \oplus V(0)) \otimes V(1) = V(3) \oplus V(1) \oplus V(1)$. So $V(3)$ occurs once and $V(1)$ twice.
:::

::: answer chk:sltw-casimir
1. On $V(8)$, $c = 8 \cdot 10/2 = 40$. For $c = 5$ we need $m(m + 2) = 10$. But $2 \cdot 4 = 8$ and $3 \cdot 5 = 15$, so there is no such $m$.
2. The trace is $3 \cdot 4 + 2 \cdot \tfrac32 = 15$.
3. In $f^mv \ne 0$, since $f^mv = m!\, v_m$, and at the end, where we divide by $m + 1$.
:::

::: answer chk:sltw-limits
1. The coefficient $5$ of $f(x^5) = 5x^4y$ and of $e(y^5) = 5xy^4$. The others are $1, 2, 3, 4$ and are not $0$.
2. Yes, since $-2$ is not an integer $\ge 0$. By $c = 2fe + h + \tfrac12h^2$ on $v_0$, the scalar is $-2 + 2 = 0$.
3. $L_k$ acts on $\mathbb{C}^3$ as $w \mapsto \mathbf{e}_k \times w$. The vector $v = \mathbf{e}_1 + i\mathbf{e}_2$ has $e'v = v \times v = \mathbf{0}$ and $h'v = 2i\, \mathbf{e}_3 \times v = 2i(\mathbf{e}_2 - i\mathbf{e}_1) = 2v$. So it is primitive of weight $2$.
:::

::: answer chk:sltw-link-d2
1. The partitions are $\emptyset$; $(1)$; $(2)$ and $(1, 1)$; $(2, 1)$; $(2, 2)$. So the weights $4, 2, 0, -2, -4$ have the multiplicities $1, 1, 2, 1, 1$, and $S^2V(2) = V(4) \oplus V(0)$.
2. The weight $ab$. The primitive vector is $v_0^a$.
3. In the $2 \times 4$ box the sizes $0, 1, 2, 3, 4$ have $1, 1, 2, 2, 3$ partitions. So $S^2V(4) = V(8) \oplus V(4) \oplus V(0)$, of dimension $15 = 9 + 5 + 1$.
:::

## Exercises

::: solution exr:sltw-v3-matrices
By @eq:sltw-action with $\lambda = 3$, $ev_1 = 3v_0$, $ev_2 = 2v_1$, $ev_3 = v_2$, and $fv_0 = v_1$, $fv_1 = 2v_2$, $fv_2 = 3v_3$. So
$$ e = \begin{bmatrix} 0 & 3 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}, \qquad f = \begin{bmatrix} 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 \\ 0 & 0 & 3 & 0 \end{bmatrix}, \qquad h = \operatorname{diag}(3, 1, -1, -3) . $$
The products are $ef = \operatorname{diag}(3 \cdot 1, 2 \cdot 2, 1 \cdot 3, 0) = \operatorname{diag}(3, 4, 3, 0)$ and $fe = \operatorname{diag}(0, 3, 4, 3)$. The difference is $\operatorname{diag}(3, 1, -1, -3) = h$.
:::

::: solution exr:sltw-weights-of-tensor
The weights of the factors are $2, 0, -2$ and $1, -1$. The six sums are $3, 1, 1, -1, -1, -3$. So $n_3 = 1$ and $n_1 = 2$, and @eq:sltw-multiplicity gives $a_3 = 1$ and $a_1 = 1$. The module is $V(3) \oplus V(1)$, of dimension $4 + 2 = 6$.
:::

::: solution exr:sltw-adjoint
The vector $v_0 = e$ has $[h, e] = 2e$ and $[e, e] = 0$, so it is primitive of weight $2$. Then $v_1 = [f, e] = -h$ and $v_2 = \tfrac12[f, -h] = \tfrac12[h, f] = -f$. By @thm:sltw-classification these three vectors follow @eq:sltw-action with $\lambda = 2$, and they form a basis of $\mathfrak{sl}_2$. So the linear map that sends the standard basis $x^2, 2xy, y^2$ of $V(2)$ to $e, -h, -f$ is an isomorphism of modules. For a check, $[e, v_1] = -[e, h] = 2e = 2v_0$ and $[e, v_2] = -[e, f] = -h = v_1$, as @eq:sltw-action says.
:::

::: solution exr:sltw-read-multiplicities
By @eq:sltw-multiplicity, $a_4 = 1$, $a_3 = 2$, $a_2 = 2 - 1 = 1$, $a_1 = 2 - 2 = 0$ and $a_0 = 3 - 2 = 1$. The module is $V(4) \oplus 2V(3) \oplus V(2) \oplus V(0)$. The dimension is $5 + 8 + 3 + 1 = 17$. The number of summands is $5 = n_0 + n_1$.
:::

::: solution exr:sltw-commutation
1. Both hold for $k = 1$: $[h, e] = 2e$ and $[f, e] = -h$. If they hold for $k$, then $[h, e^{k+1}] = [h, e^k]e + e^k[h, e] = 2ke^{k+1} + 2e^{k+1} = 2(k + 1)e^{k+1}$. For the second rule use $he = e(h + 2)$:
$$ \begin{aligned} [f, e^{k+1}] &= [f, e^k]e + e^k[f, e] = -ke^{k-1}(h + k - 1)e - e^kh \\ &= -ke^k(h + k + 1) - e^kh = -(k + 1)e^k(h + k) . \end{aligned} $$
This is the rule for $k + 1$.
2. By @eq:sltw-ef-primitive, $ef^kv = k(\lambda - k + 1)f^{k-1}v$. Apply $e$ again with $k - 1$ in the place of $k$, and so on. After $k$ steps,
$$ e^kf^kv = k!\, \lambda(\lambda - 1) \cdots (\lambda - k + 1)\, v . $$
So $s$ is the product $k!\, \lambda(\lambda - 1) \cdots (\lambda - k + 1)$.
:::

::: solution exr:sltw-c-scalar
By @eq:sltw-action with $\lambda = m$, $efv_i = (i + 1)(m - i)v_i$, $fev_i = i(m - i + 1)v_i$ and $h^2v_i = (m - 2i)^2v_i$. So $cv_i = s_iv_i$ with
$$ \begin{aligned} s_i &= (im - i^2 + m - i) + (im - i^2 + i) + \tfrac12(m^2 - 4im + 4i^2) \\ &= m + \tfrac12m^2 = \tfrac12m(m + 2) . \end{aligned} $$
All terms with $i$ cancel, so $c$ is this scalar. The trace is $(m + 1) \cdot \tfrac12m(m + 2) = \tfrac12m(m + 1)(m + 2)$.
:::

::: solution exr:sltw-count
1. By @prop:sltw-complete-reducibility, $V$ is a direct sum of modules $V(m_j)$, and $\ker e$ is the direct sum of the kernels in the summands. In $V(m)$, $ev_0 = 0$ and $ev_i = (m - i + 1)v_{i-1}$, with a coefficient that is not $0$, for $1 \le i \le m$. So $\ker e$ is spanned by $v_0$ there and has dimension $1$. So $\dim \ker e$ is the number of summands.
2. It is enough to prove this for $V = V(m)$. Let $\lambda \ge -1$. If $\lambda + 2$ is not a weight of $V(m)$, there is nothing to show. If it is, $V_{\lambda+2}$ is spanned by some $v_i$ with $m - 2i = \lambda + 2 \ge 1$. So $i < m$, and $ev_{i+1} = (m - i)v_i$ with $m - i \ne 0$ shows that $e$ is surjective.
3. Since $h(ev) = (\lambda + 2)ev$ for $v \in V_\lambda$, a vector is in $\ker e$ exactly when its components in the weight spaces are. So $\dim \ker e$ is the sum over $\lambda$ of the dimension of the kernel of $e$ on $V_\lambda$. For $\lambda < 0$ this kernel is $0$, since the weight of a primitive vector is at least $0$. For $\lambda \ge 0$ it is $\dim V_\lambda - \dim V_{\lambda+2}$ by part 2. In the sum over $\lambda = 0, 1, 2, \dots$ all terms cancel except $\dim V_0 + \dim V_1$.
:::

::: solution exr:sltw-square-of-v2
1. The six products $v_iv_j$ with $i \le j$ form a basis of $S^2V(2)$, and their weights are $4, 2, 0, 0, -2, -4$. So $a_4 = 1$, $a_2 = 1 - 1 = 0$ and $a_0 = 2 - 1 = 1$, which gives $V(4) \oplus V(0)$. The products $v_0 \wedge v_1$, $v_0 \wedge v_2$, $v_1 \wedge v_2$ form a basis of $\Lambda^2V(2)$, with the weights $2, 0, -2$. So $\Lambda^2V(2) \cong V(2)$.
2. The weight $0$ belongs to $v_1^2$ and $v_0v_2$. With $ev_1 = 2v_0$ and $ev_2 = v_1$ we get $e(v_1^2) = 2v_1 \cdot 2v_0 = 4v_0v_1$ and $e(v_0v_2) = v_0v_1$. So $v_1^2 - 4v_0v_2$ is primitive of weight $0$. It is the discriminant of the quadratic polynomial with the coefficients $v_0, v_1, v_2$.
:::

::: solution exr:sltw-sl3
1. Let $U_i$ be the submodule generated by $u_i$. By @thm:sltw-classification it is irreducible, and it has a standard basis that starts with $u_i$. In this basis $e$ kills only the multiples of $u_i$. Let $N$ be the kernel of the map $U_1 \oplus \dots \oplus U_r \to V$ that adds the components. If $N \ne 0$, then $N$ contains a primitive vector $(w_1, \dots, w_r)$, by @prop:sltw-primitive-exists. Each $w_i \in U_i$ is killed by $e$, so $w_i = b_iu_i$ for a scalar $b_i$. Then $b_1u_1 + \dots + b_ru_r = 0$, so all $b_i$ are $0$, a contradiction. So $N = 0$ and the sum is direct.
2. For the triple @eq:sltw-root-triple, $\operatorname{ad} E_{12}$ kills $E_{12}$, $E_{13}$, $E_{32}$ and $\operatorname{diag}(1, 1, -2)$. Their weights are $2, 1, 1, 0$. They are linearly independent, so by part 1 they generate $V(2) \oplus V(1) \oplus V(1) \oplus V(0)$, of dimension $3 + 2 + 2 + 1 = 8 = \dim \mathfrak{sl}_3$. For the triple @eq:sltw-principal-triple, $[x', E_{13}] = 0$ and $[x', x'] = 0$, with the weights $4$ and $2$. So $E_{13}$ and $x'$ generate $V(4) \oplus V(2)$, of dimension $5 + 3 = 8$. In both cases the sum is all of $\mathfrak{sl}_3$.
:::

::: solution exr:sltw-dual
The dual module has $(z\varphi)(v) = -\varphi(zv)$. We evaluate on $v_j$ with @eq:sltw-action, where $\varphi_{-1} = \varphi_{m+1} = 0$. First, $(h\varphi_i)(v_j) = -(m - 2j)\varphi_i(v_j)$, so $h\varphi_i = -(m - 2i)\varphi_i$. Next, $(e\varphi_i)(v_j) = -(m - j + 1)\varphi_i(v_{j-1})$ is not $0$ only for $j = i + 1$, so $e\varphi_i = -(m - i)\varphi_{i+1}$. Last, $(f\varphi_i)(v_j) = -(j + 1)\varphi_i(v_{j+1})$ is not $0$ only for $j = i - 1$, so $f\varphi_i = -i\varphi_{i-1}$.

So $e\varphi_m = 0$ and $h\varphi_m = m\varphi_m$, and $\varphi_m$ is primitive of weight $m$. By @thm:sltw-classification it generates a copy of $V(m)$, which has dimension $m + 1 = \dim V(m)^*$ and so is all of $V(m)^*$. The isomorphism sends $v_k$ to
$$ \frac{1}{k!}f^k\varphi_m = \frac{(-1)^k}{k!}m(m - 1) \cdots (m - k + 1)\, \varphi_{m-k} = (-1)^k\binom{m}{k}\varphi_{m-k} . $$
:::

::: solution exr:sltw-triple-product
The Go call `Tensor(Tensor(Irreducible(4), Irreducible(3)), Irreducible(2))` gives a module of dimension $60$. The multiplicities of the weights $9, 7, 5, 3, 1$ are $1, 3, 6, 9, 11$. The function `Summands` returns
$$ V(9) \oplus 2V(7) \oplus 3V(5) \oplus 3V(3) \oplus 2V(1) . $$
The dimensions add to $10 + 16 + 18 + 12 + 4 = 60 = 5 \cdot 4 \cdot 3$. The number of summands is $1 + 2 + 3 + 3 + 2 = 11$. All weights are odd, so $\dim V_0 + \dim V_1 = 0 + 11$, as @cor:sltw-count says.
:::

::: solution exr:sltw-lean
```lean
import Mathlib.Algebra.Lie.Sl2

example (K L V : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [AddCommGroup V] [Module K V] [LieRingModule L V] [LieModule K L V]
    [FiniteDimensional K V] {h e f : L} (t : IsSl2Triple h e f) (v : V) (μ : K)
    (P : t.HasPrimitiveVectorWith v μ) : ∃ n : ℕ, μ = n := by
  exact P.exists_nat
```

The name `exists_nat` is the part $\lambda = m$ of @thm:sltw-classification. Mathlib states it for a ring of scalars without zero divisors, of characteristic $0$, and for a Noetherian module without torsion. A vector space of finite dimension over $K$ has these properties, and Lean finds them.
:::

::: solution exr:sltw-clebsch-gordan-vectors
1. By @eq:sltw-action, $e(v_i \otimes w_{s-i}) = (m - i + 1)v_{i-1} \otimes w_{s-i} + (n - s + i + 1)v_i \otimes w_{s-i-1}$. The coefficient of $v_i \otimes w_{s-1-i}$ in $eu_s$ is
$$ c_{i+1}(m - i) + c_i(n - s + i + 1) \qquad (0 \le i \le s - 1) . $$
For $i \le s - 1 < m$ we have $m - i \ne 0$. So $eu_s = 0$ exactly when $c_{i+1} = -c_i(n - s + i + 1)/(m - i)$ for all these $i$. So $c_0$ fixes all $c_i$, and the solutions are the multiples of
$$ c_i = (-1)^i(n - s + i)!\,(m - i)! \qquad (0 \le i \le s) . $$
2. All $c_i$ are nonzero, so $u_s \ne 0$. It is a primitive vector of weight $m + n - 2s$. The weights for $s = 0, \dots, n$ are different, so the $u_s$ are linearly independent. By part 1 of @exr:sltw-sl3 the sum of the submodules that they generate is direct, and $u_s$ generates a copy of $V(m + n - 2s)$. The dimension of the sum is
$$ \sum_{s=0}^{n}(m + n - 2s + 1) = (n + 1)(m + n + 1) - n(n + 1) = (n + 1)(m + 1) , $$
the dimension of $V(m) \otimes V(n)$. So the sum is the whole module.
3. Here $m = 3$, $n = 2$ and $s = 1$, so $c_0 = 1! \cdot 3! = 6$ and $c_1 = -2! \cdot 2! = -4$. After division by $2$, $u_1 = 3v_0 \otimes w_1 - 2v_1 \otimes w_0$. For a check, $eu_1 = 3 \cdot 2\, v_0 \otimes w_0 - 2 \cdot 3\, v_0 \otimes w_0 = 0$.
:::

::: solution exr:sltw-second-proof
1. The quotient $V/W$ has dimension $1$, so it is $V(0)$ and $\mathfrak{sl}_2$ acts on it by $0$. Let $W \cong V(m)$.

   If $m \ge 1$, then $c$ is $0$ on $V/W$, so $cV \subseteq W$. On $W$ it is the scalar $m(m + 2)/2 \ne 0$, so $cV = W$ and $W \cap \ker c = 0$. The kernel of $c$ has dimension $\dim V - \dim W = 1$, and it is a submodule because $c$ is central. So $V = W \oplus \ker c$.

   If $m = 0$, each element of $\mathfrak{sl}_2$ maps $V$ into $W$ and $W$ to $0$. So a product of two of the operators is $0$. Then $h = ef - fe = 0$, and $2e = [h, e] = 0$ and $2f = -[h, f] = 0$. The action is $0$, and every line other than $W$ is a complement.
2. If $W = 0$ or $W$ is irreducible, we are done by part 1. Otherwise take a submodule $W'$ with $0 \ne W' \ne W$. In $V/W'$ the submodule $W/W'$ has codimension $1$ and smaller dimension than $W$. By induction it has a complement $V'/W'$, with $V' + W = V$, $V' \cap W = W'$ and $\dim V' = \dim W' + 1$. Since $\dim W' < \dim W$, by induction $V' = W' \oplus X$ for a submodule $X$ of dimension $1$. Then $X \cap W \subseteq X \cap V' \cap W = X \cap W' = 0$. So $V = W \oplus X$.
3. The linear maps $V \to W$ form a module, since in $z(z'\varphi) - z'(z\varphi)$ the terms $z\varphi(z'v)$ and $z'\varphi(zv)$ cancel. What remains is $[z, z']\varphi(v) - \varphi([z, z']v)$.

   Let $A$ be the space of the maps $\varphi$ that are a scalar on $W$, and $B$ the space of those that are $0$ on $W$. If $\varphi$ is the scalar $a$ on $W$, then $(z\varphi)(w) = z(aw) - a(zw) = 0$ for $w \in W$. So $zA \subseteq B$, and $A$ and $B$ are submodules. The dimension of $A$ is $\dim B + 1$, since $W \ne 0$ and a linear projection of $V$ onto $W$ is in $A$ and not in $B$. By part 2, $A = B \oplus \mathbb{C}\psi$ for a submodule $\mathbb{C}\psi$. We scale $\psi$ so that it is the identity on $W$. A module of dimension $1$ is trivial, so $z\psi = 0$, which says $z\psi(v) = \psi(zv)$. So $\psi : V \to W$ is a homomorphism of modules with $\psi(w) = w$ for $w \in W$. Its kernel is a submodule, and $V = W \oplus \ker \psi$.

Now induction on $\dim V$ gives the proposition: if $V$ is not $0$ and not irreducible, it is $W \oplus W'$ for two smaller nonzero submodules.
:::

::: solution exr:sltw-char-three
1. In $K$ the eigenvalues of $h$ on $x^3, x^2y, xy^2, y^3$ are $0, 1, -1, 0$, and $1 \ne -1$. Suppose that $V = T \oplus C$ for a submodule $C$. Since $h$ is diagonalizable on $V$, it is diagonalizable on $C$. On $V/T \cong C$ it has the eigenvalue $1$, so $C$ contains an eigenvector for $1$. The eigenspace for $1$ in $V$ is $Kx^2y$, so $x^2y \in C$. Then $e(x^2y) = x^3 \in C \cap T = 0$, a contradiction. In a semisimple module each submodule has a complement (@thm:ssm-equivalent), so $V$ is not semisimple.
2. The operators $e$, $h$, $f$ kill $T$, so every subspace of $T$ is a submodule. Let $W$ be a submodule that is not contained in $T$. It is the sum of its intersections with the eigenspaces of $h$. So it contains $x^2y$ or $xy^2$. Since $f(x^2y) = 2xy^2$ and $e(xy^2) = 2x^2y$ with $2 \ne 0$ in $K$, it contains both. Then $e(x^2y) = x^3$ and $f(xy^2) = y^3$ are in $W$, and $W = V$. So the submodules are $V$ and the subspaces of $T$.
:::

::: solution exr:sltw-verma
1. By @eq:sltw-action, $efv_i = (i + 1)(\lambda - i)v_i$ and $fev_i = i(\lambda - i + 1)v_i$. The computation in the solution of @exr:sltw-c-scalar with $\lambda$ in the place of $m$ gives $cv_i = (\lambda + \tfrac12\lambda^2)v_i$ for all $i$.
2. Here $ev_{m+1} = 0$, so $N$ is stable under $e$, and it is stable under $h$ and $f$. Let $W$ be a submodule other than $0$ and $M_m$. The $v_i$ are eigenvectors of $h$ with different eigenvalues, so $W$ is spanned by the $v_i$ that it contains. Let $i$ be the least index with $v_i \in W$. By the formula for $f$, $v_j \in W$ for all $j \ge i$. Since $W \ne M_m$, $i \ge 1$. Then $ev_i = (m - i + 1)v_{i-1} \in W$ and $v_{i-1} \notin W$, so $i = m + 1$ and $W = N$.

   The vector $v_{m+1}$ is primitive of weight $m - 2(m + 1) = -m - 2$. The vectors $f^jv_{m+1}/j!$ for $j \ge 0$ are nonzero multiples of $v_{m+1+j}$, so they form a basis of $N$. By @thm:sltw-classification, part 1, they follow @eq:sltw-action with $-m - 2$ in the place of $\lambda$. So $N \cong M_{-m-2}$. Since $N$ is the only submodule besides $0$ and $M_m$, it has no complement.
3. The weights of $M_\lambda$ are $\lambda, \lambda - 2, \dots$. Each one but $\lambda$ becomes a weight when $2$ is added, so $M_\lambda$ fixes $\lambda$. So $M_\lambda \not\cong M_\mu$ for $\lambda \ne \mu$. The scalars agree when $\lambda(\lambda + 2) = \mu(\mu + 2)$, that is, $(\lambda - \mu)(\lambda + \mu + 2) = 0$. So for $\lambda \ne \mu$ they agree exactly when $\mu = -\lambda - 2$, as for $M_m$ and its submodule $N$.
:::

::: solution exr:sltw-partitions-in-a-box
1. Let $v_\pi = v_{i_1} \cdots v_{i_a}$, where $\pi$ has the parts $i_1 \ge \dots \ge i_a \ge 0$. By @eq:sltw-symmetric-action, $f$ replaces one factor $v_i$ at a time by $(i + 1)v_{i+1}$, or by $0$ if $i = b$. If the index $i < b$ occurs $q_i$ times, the $q_i$ replacements give the same product. So
$$ fv_\pi = \sum_{i < b,\ q_i > 0} q_i(i + 1)\, v_{\pi'_i} , $$
where $\pi'_i$ comes from $\pi$ when one part $i$ becomes $i + 1$. In the diagram this adds one cell to the first row of length $i$. These are all the ways to add a cell to $\pi$ inside the box, and the coefficients are positive integers.
2. The span of $P_s$ is the weight space for $\lambda = ab - 2s > 0$, by @eq:sltw-box-weight. The module is a direct sum of modules $V(k)$. In $V(k)$ the operator $f$ kills only the multiples of $v_k$, of weight $-k \le 0$. So $f$ is injective on every weight space of positive weight. It maps the span of $P_s$ into the span of $P_{s+1}$, so $p(s) \le p(s + 1)$.
3. The matrix of $f$ from the span of $P_s$ to the span of $P_{s+1}$ has rank $p(s)$. So it has a square submatrix of size $p(s)$ whose determinant is not $0$. In the expansion of this determinant some product of entries is not $0$. It chooses for each $\pi \in P_s$ a different $\pi' \in P_{s+1}$ with a nonzero entry. By part 1, $\pi'$ is $\pi$ with one more cell.
4. Put $M = \lfloor ab/2 \rfloor$. For $s < M$ we have $2s < ab$, and part 3 gives an injective map $P_s \to P_{s+1}$. The complement in the box turns $P_s$ into $P_{ab-s}$ and reverses inclusion. If $s \ge M$, then $2(ab - s - 1) < ab$. So part 3 for the size $ab - s - 1$ gives an injective map $P_{s+1} \to P_s$ that removes one cell.

   Join each partition to its image under these maps. Below size $M$ each partition is joined to exactly one of the next larger size, and to at most one of the next smaller size, since the maps are injective. Above $M$ the same holds with larger and smaller exchanged. So the partitions in the box split into disjoint chains for inclusion, and each chain contains exactly one element of $P_M$. There are $p(M)$ chains. An antichain has at most one element in each chain, so at most $p(M)$ elements.
:::

::: solution exr:sltw-spin
1. Every complex matrix $z$ of trace $0$ is $a + ib$ with $a = \tfrac12(z - z^*)$ and $b = \tfrac{1}{2i}(z + z^*)$ in $\mathfrak{su}_2$. The two parts are unique, since $i\,\mathfrak{su}_2$ consists of the matrices with $z^* = z$ and trace $0$. So $\mathfrak{sl}_2(\mathbb{C}) = \mathfrak{su}_2 \oplus i\,\mathfrak{su}_2$. If $\mathfrak{su}_2$ acts on $V$ by complex linear maps, put $(a + ib)v = av + i(bv)$. The module rule holds for $\mathfrak{su}_2$ and both sides are complex bilinear, so it holds for $\mathfrak{sl}_2(\mathbb{C})$. In the other direction we restrict the action. The complex subspaces that are stable are the same for both algebras. So the irreducible modules are the $V(m)$, one for each dimension $m + 1 = 2j + 1$, with $j = m/2$.
2. $J_k = iu_k = \tfrac12\sigma_k$. So $J_1 = \tfrac12(e + f)$, $J_2 = \tfrac12(-ie + if)$ and $J_3 = \tfrac12h$. As operators on a module,
$$ J_1^2 + J_2^2 = \tfrac14(e + f)^2 - \tfrac14(e - f)^2 = \tfrac12(ef + fe), \qquad J_3^2 = \tfrac14h^2 . $$
The sum is $\tfrac12(ef + fe + \tfrac12h^2) = \tfrac12c$. On $V(2j)$ the eigenvalues of $J_3$ are $j, j - 1, \dots, -j$. The operator $\tfrac12c$ is the scalar $\tfrac14 \cdot 2j(2j + 2) = j(j + 1)$.
3. $V(1) \otimes V(1) = V(2) \oplus V(0)$, so the total spin is $1$ or $0$. With the basis $x, y$ of $V(1)$, spin $1$ has the states spanned by $x \otimes x$, $x \otimes y + y \otimes x$, $y \otimes y$, and spin $0$ the state $x \otimes y - y \otimes x$.
4. $u_3 = -iJ_3 = -\tfrac{i}{2}h$ acts on $v_k$ by $-\tfrac{i}{2}(m - 2k)$. So $e^{2\pi u_3}$ acts on $v_k$ by $e^{-\pi i(m - 2k)} = (-1)^{m - 2k} = (-1)^m$. In $SU(2)$ the matrix $e^{2\pi u_3}$ is $-I$, and it stands for a full turn about the third axis. For spin $\tfrac12$, $m = 1$, and a full turn multiplies the state vector by $-1$. Two full turns give the identity.
:::
