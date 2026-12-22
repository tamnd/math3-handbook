---
title: Solutions
---

## Check yourself

::: answer chk:lieh-opening
1. The coefficient of $t$ in $(a \ast b) \ast c$ is $m_1(a, b)c + m_1(ab, c)$. In $a \ast (b \ast c)$ it is $a\,m_1(b, c) + m_1(a, bc)$. The difference is @eq:lieh-opening-cocycle.
2. For $t < 0$. Then $x^2 - t$ has no real root. For $t > 0$ the algebra is $\mathbb{R} \times \mathbb{R}$, and for $t = 0$ it has $x^2 = 0$.
3. A bilinear map is $m_1(a, b) = abm$ with $m = m_1(1, 1)$. Take $\varphi(a) = am$. Then @eq:lieh-opening-coboundary is $abm - abm + abm = abm$.
:::

::: answer chk:lieh-lie
1. The sum has the twelve products of $a, b, c$ in some order with brackets. Each of the six orders occurs twice, with opposite signs.
2. From $yx = xy - y = (x - 1)y$ we get $yx^2 = (x - 1)^2y = x^2y - 2xy + y$.
3. Let $xm = \lambda(x)m$. By @eq:lieh-module $\lambda([x, y]) = \lambda(x)\lambda(y) - \lambda(y)\lambda(x) = 0$, and each such $\lambda$ gives a module. For $\mathfrak{b}$ this is $\lambda(y) = 0$ with any $\lambda(x)$, the modules $k_\lambda$. For $\mathfrak{sl}_2$ the brackets span everything if $2 \neq 0$, so $\lambda = 0$.
:::

::: answer chk:lieh-complex
1. $d(1 \otimes x \wedge y) = x \otimes y - y \otimes x - 1 \otimes [x, y]$. The next $d$ gives $xy - yx - [x, y] = 0$ in $U$.
2. By @eq:lieh-low $(df)(e, f', h) = -f(h, h) + f([e, h], f') - f([f', h], e)$, where $f'$ is the basis element of $\mathfrak{sl}_2$. This is $0 - 2f(e, f') - 2f(f', e) = 0$.
3. It is $1$. All differentials are $0$, and $C^n$ has dimension $1$.
:::

::: answer chk:lieh-low
1. Take $x \mapsto x$, $y \mapsto 0$, $z \mapsto z$. The inner derivations have values in $kz$, so this one is not inner.
2. Yes for the trivial action, since $H^2(\mathfrak{b}, k) = 0$ by @ex:lieh-affine.
3. A section $s$ on a basis element $x$ is a homomorphism, since $[s(x), s(x)] = 0$. A derivation is given by any $f(x) \in M$. So $H^1(\mathfrak{g}, M) = M/xM$.
:::

::: answer chk:lieh-whitehead
1. Here $e = E_{12}$, $f = E_{21}$ and $h = E_{11} - E_{22}$. So $ef + fe = 1$ and $h^2 = 1$, and $c = \tfrac32 = \tfrac12 \cdot 1 \cdot 3$.
2. By @cor:lieh-reducible $M$ is a sum of simple modules. The sum of the trivial ones is $M^{\mathfrak{sl}_2}$, and the others have no cohomology.
3. It uses that $\lambda, \lambda + 2, \lambda + 4, \dots$ are different, that $m + 1 \neq 0$, and that $m(m + 2) \neq 0$ for $m \geq 1$.
:::

::: answer chk:lieh-hochschild
1. $(b^2m)(a, a') = a(a'm - ma') - (aa'm - maa') + (am - ma)a' = 0$.
2. Degree $0$ consists of the $f$ with $af = fa$ for all $a$. These are the homomorphisms of $A$-modules.
3. For $e = (1, 0)$ we get $D(e) = 2eD(e)$. In each factor this is $d = 2d$ or $d = 0$. So $D(e) = 0$, and $D(1) = 0$. Hence $HH^1(k \times k) = 0$.
:::

::: answer chk:lieh-deformation
1. The product is $(m, a)(n, b) = (mb + an, ab)$. It is associative because $M$ is a bimodule, and $(0, 1)$ is the identity.
2. The product $a \ast b = ab + tm_1(a, b)$ is associative with no further terms. So it is a formal deformation with $m_i = 0$ for $i \geq 2$.
3. $HH^2(k) = 0$, so all are equivalent to the product of $k[t]/(t^2)$.
:::

::: answer chk:lieh-forms
1. The commutators span $kE_{12}$. So $\dim HH_0 = 2$.
2. The form $a_0\,da_1$ goes to the class of $a_0 \otimes a_1$.
3. Here $x^2 - 1 = (x - 1)^2$. So the algebra is isomorphic to $k[x]/(x^2)$, and all dimensions are $2$.
:::

::: answer chk:lieh-semisimple
1. $\mathfrak{r}$ is the set of scalar matrices, and $\mathfrak{s} = \mathfrak{sl}_n$.
2. No. For $v \in \mathfrak{r}$ the elements $a + [a, v]$ with $a \in \mathfrak{s}$ form another subalgebra with the same property.
:::

## Exercises

::: solution exr:lieh-abelian
Both sums in @eq:lieh-ce are $0$. So $H^q(\mathfrak{g}, k) = C^q(\mathfrak{g}, k)$ has the dimension $\binom{n}{q}$.
:::

::: solution exr:lieh-d-squared
Put $f = dm$, so $f(x) = xm$. Then $(df)(x, y) = x(ym) - y(xm) - [x, y]m = 0$ by @eq:lieh-module. The third term of $df$ has the bracket. Without it the sum is $0$ only when the actions of $x$ and $y$ commute.
:::

::: solution exr:lieh-center
Let $m$ commute with all matrices. From $E_{ij}m = mE_{ij}$ we get $m_{jl} = 0$ for $l \neq j$ and $m_{jj} = m_{ii}$. So $m$ is a scalar matrix, and $HH^0(M_n(k)) = k$.
:::

::: solution exr:lieh-kxk
We have $e' \ast e' = e + t(\alpha + \beta e) + 2te(\gamma + \delta e) = e + t(\alpha + (\beta + 2\gamma + 2\delta)e)$. This is $e'$ when $\gamma = \alpha$ and $\delta = -\beta - 2\alpha$. The map with $1 \mapsto 1$ and $e \mapsto e'$ is an equivalence from the product with $m_1 = 0$ to $\ast$.
:::

::: solution exr:lieh-commutator
For all matrices the brackets have trace $0$. Further $E_{ij} = [E_{ii}, E_{ij}]$ for $i \neq j$ and $E_{ii} - E_{jj} = [E_{ij}, E_{ji}]$. So the brackets span the matrices of trace $0$, and $\dim H^1 = 1$. In the second algebra $[E_{ij}, E_{jl}] = E_{il}$ with $l - i \geq 2$, and each such $E_{il}$ is a bracket. So $\dim H^1 = n - 1$, the number of the $E_{i,i+1}$.
:::

::: solution exr:lieh-inner
Let $a = E_{rs}$. Since $aD(E_{i1}) = D(aE_{i1}) - D(a)E_{i1}$, we get
$$ ab = \sum_i D(E_{rs}E_{i1})E_{1i} - D(a)\sum_i E_{i1}E_{1i} = D(E_{r1})E_{1s} - D(a) . $$
Also $ba = \sum_i D(E_{i1})E_{1i}E_{rs} = D(E_{r1})E_{1s}$. So $ba - ab = D(a)$. The derivations are $M_n(k)$ modulo the center, of dimension $n^2 - 1$.
:::

::: solution exr:lieh-euler
The alternating sum of the dimensions of the cohomology of a complex of finite dimension is that of its terms. So it is $\dim M \cdot \sum_q (-1)^q\binom{n}{q} = \dim M \cdot (1 - 1)^n = 0$ for $n \geq 1$.
:::

::: solution exr:lieh-affine
Let $w$ be a basis of $k_1$. Take the cocycle with $f(x, y) = w$. Then $[x, w] = w$, $[y, w] = 0$ and $[x, y] = y + w$. A splitting has $s(x) = x + \beta w$ and $s(y) = y + \alpha w$. But $[s(x), s(y)] = y + w + \alpha w$ is not $s(y)$. So no splitting exists.
:::

::: solution exr:lieh-trace
As in @exr:lieh-commutator, the space $[A, A]$ is the kernel of the trace. The trace is onto $k$, so $HH_0(M_n(k)) \cong k$. For $k[G]$ the elements $gh - hg$ span $[A, A]$. With $u = gh$ this is $u - g^{-1}ug$. So $HH_0(k[G])$ has one basis element for each conjugacy class of $G$.
:::

::: solution exr:lieh-product
Let $C = A \times B$. Then $C^e$ is the product of the rings $A^e$, $B^e$, $A \otimes B^{\mathrm{op}}$ and $B \otimes A^{\mathrm{op}}$. A module over a product of rings is a product of modules, and $\operatorname{Ext}$ is computed in each factor. The module $C$ is $A$ over the first factor, $B$ over the second, and $0$ over the other two.
:::

::: solution exr:lieh-truncated
Here $A^e = k[x, y]/(x^m, y^m)$ has dimension $m^2$. Let $v = \sum_{i=0}^{m-1} x^iy^{m-1-i}$, so $(x - y)v = x^m - y^m = 0$. The quotient $A^e/(x - y) = A$ has dimension $m$, so the kernel of $x - y$ has dimension $m$. It contains $(v)$. As $xv = yv$, the ideal $(v)$ is spanned by the $y^jv$, and these are independent for $j < m$, because the coefficient of $x^{m-1}$ in $y^jv$ is $y^j$. So the kernel of $x - y$ is $(v)$. The kernel of $v$ has dimension $m^2 - m$ and contains $(x - y)$, which has the same dimension. Hence $\cdots \xrightarrow{v} A^e \xrightarrow{x - y} A^e \to A$ is a resolution. On $A$ the element $x - y$ acts as $0$, and $v$ as $mx^{m-1}$.

If $m \neq 0$ in $k$, then $mx^{m-1}$ has the kernel $(x)$ of dimension $m - 1$ and an image of dimension $1$. So the dimensions are $m, m - 1, m - 1, \dots$. If $m = 0$ in $k$, all dimensions are $m$. So all are equal exactly when the characteristic of $k$ divides $m$.
:::

::: solution exr:lieh-obstructed
Let $D$ and $E$ be derivations of $S$, and $f(a, b) = D(a)E(b)$. Then
$$ (bf)(a, b, c) = aD(b)E(c) - D(ab)E(c) + D(a)E(bc) - D(a)E(b)c = 0 . $$
The map $m_1$ is a sum of two such maps, since $y\,\partial/\partial y$ is a derivation. Put $\{a, b\} = m_1(a, b) - m_1(b, a)$. Then $\{x, y\} = 1$, $\{y, z\} = y$ and $\{x, z\} = 0$.

Let $\ast$ be an associative product modulo $t^3$ with this $m_1$. The commutator $[a, b] = a \ast b - b \ast a$ satisfies the Jacobi identity. Since $[a, b] = t\{a, b\} + t^2(\cdots)$, the coefficient of $t^2$ gives the Jacobi identity for $\{\ ,\ \}$. But
$$ \{\{x, y\}, z\} + \{\{y, z\}, x\} + \{\{z, x\}, y\} = \{1, z\} + \{y, x\} + 0 = -1 . $$
This is a contradiction.
:::

::: solution exr:lieh-char-p
In characteristic $p$ we have $e(v^p) = pu v^{p-1} = 0$, and also $e(u^p) = 0$. In the same way $f$ and $h$ act as $0$ on $u^p$ and $v^p$. So $W$ is trivial. Suppose that $V = W \oplus W'$ with a submodule $W'$. Write $u^{p-1}v = w + w'$. Then $ew' = e(u^{p-1}v) - ew = u^p$. So $u^p \in W' \cap W = 0$, a contradiction. By the proof of @cor:lieh-reducible $H^1(\mathfrak{sl}_2, \operatorname{Hom}_k(V/W, W)) \neq 0$.
:::

::: solution exr:lieh-morita
Let $B = M_r(A)$. To an $A$-bimodule $M$ we give the $B$-bimodule $M_r(M)$ of matrices with entries in $M$. To a $B$-bimodule $N$ we give the $A$-bimodule $E_{11}NE_{11}$. As $\sum_i E_{i1}E_{1i} = 1$, an element of $N$ is given by its entries $E_{1i}nE_{j1} \in E_{11}NE_{11}$. So the two functors are inverse equivalences. They are exact, they keep projective modules, and $A$ goes to $B$. So $\operatorname{Ext}^n_{A^e}(A, A) \cong \operatorname{Ext}^n_{B^e}(B, B)$.
:::

::: solution exr:lieh-poisson
A map $\{a, b\}$ that is a derivation in each variable is $\sum_{i,j} \{x_i, x_j\}\,\partial_ia\,\partial_jb$. This is a sum of maps $D(a)E(b)$, so it is a cocycle by the solution of @exr:lieh-obstructed. If all $c_{ij} = \{x_i, x_j\}$ are constant, let $\mu$ be the product of $S$, and $P = \sum c_{ij}\,\partial_i \otimes \partial_j$ on $S \otimes S$. Put $a \ast b = \mu\exp(\tfrac{t}{2}P)(a \otimes b)$. The operators $\partial_i$ commute and are derivations, so both $(a \ast b) \ast c$ and $a \ast (b \ast c)$ are the product of the three factors of $\exp(\tfrac{t}{2}(P_{12} + P_{13} + P_{23}))(a \otimes b \otimes c)$, where $P_{rs}$ acts on the factors $r$ and $s$. For a general bracket the theorem says that $m_2, m_3, \dots$ can be chosen such that every obstruction class is $0$. By the solution of @exr:lieh-obstructed, the Jacobi identity is necessary for the first step.
:::

::: solution exr:lieh-happel
The relations bring each word to a multiple of $1$, $x$, $y$ or $yx$. These are independent, as one sees from the matrices of the left multiplications on a space with this basis. Let $J$ be the ideal $(x, y)$. It is nilpotent, and $A/J = k$. Suppose that $k$ has a finite projective resolution. The projective modules of finite dimension over $A$ are free, and we can take the resolution minimal, with $d(P_n) \subseteq JP_{n-1}$. Let $P_n \neq 0$ be the last term. Since $k$ is not projective, $n \geq 1$. For $s = yx$ we have $sJ = 0$, so $d(se) = sd(e) = 0$ for a basis element $e$ of $P_n$. This contradicts the injectivity of $d$. So the global dimension is infinite.

The elements $1$ and $yx$ are central. For $m = \alpha x + \beta y$ we get $my - ym = -\alpha(q + 1)yx$ and $xm - mx = -\beta(q + 1)yx$. As $q \neq -1$, this is $0$ only for $\alpha = \beta = 0$. So $\dim HH^0(A) = 2$.

The example of the paper is this algebra $A$. The authors prove that $HH^n(A)$ has the dimension $2$, $2$ and $1$ for $n = 0, 1, 2$, and that it is $0$ for $n \geq 3$. So the cohomology ends, but $A$ has infinite global dimension.
:::

::: solution exr:lieh-nilpotent
The dimensions for $q = 0, \dots, 4$ are the same over all four fields.

| Algebra | $\dim H^q(\mathfrak{g}, k)$ |
| --- | --- |
| abelian | 1, 4, 6, 4, 1 |
| $\mathfrak{h} \oplus k$ | 1, 3, 4, 3, 1 |
| $[x, y] = z$, $[x, z] = w$ | 1, 2, 2, 2, 1 |

The numbers for $q$ and $4 - q$ agree. The sum with signs is $0$, as in @exr:lieh-euler.
:::

::: solution exr:lieh-lean
An element of the submodule `maxTrivSubmodule` is an invariant element. For $x \in \mathfrak{g}$ we have $x f(m) = f(xm) = f(0) = 0$, and the proof says this in three steps.

```lean
import Mathlib

variable {R L M N : Type*} [CommRing R] [LieRing L] [LieAlgebra R L]
  [AddCommGroup M] [Module R M] [LieRingModule L M] [LieModule R L M]
  [AddCommGroup N] [Module R N] [LieRingModule L N] [LieModule R L N]

theorem map_invariants (f : M →ₗ⁅R,L⁆ N) {m : M}
    (hm : m ∈ LieModule.maxTrivSubmodule R L M) :
    f m ∈ LieModule.maxTrivSubmodule R L N := by
  rw [LieModule.mem_maxTrivSubmodule] at hm ⊢
  intro x
  rw [← LieModuleHom.map_lie, hm x, map_zero]
```
:::
