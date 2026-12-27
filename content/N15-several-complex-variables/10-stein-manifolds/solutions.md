---
title: Solutions
---

## Check yourself

::: answer chk:stei-opening
1. Let $\mathcal{R}$ be the sheaf of the relations between $f_1, f_2, f_3$. The sequence is $0 \to \mathcal{R} \to \mathcal{O}^3 \to \mathcal{O} \to 0$ with the map $(a_1, a_2, a_3) \mapsto a_1f_1 + a_2f_2 + a_3f_3$. It is onto on each stalk, since some $f_i$ is not $0$ at the point. The section of the third sheaf is $1$.
2. The function $m = 1/z$ on all of $\mathbb{C}$ is a solution: $m - m_1 = 0$ near $0$, and $m - m_2 = 1/z$ is holomorphic on $\mathbb{C} \setminus \{0\}$.
:::

::: answer chk:stei-manifolds
1. Let $(u_1, u_2) = (z_1/z_0, z_2/z_0)$ on $U_0$ and $(v_0, v_2) = (z_0/z_1, z_2/z_1)$ on $U_1$. Then $v_0 = 1/u_1$ and $v_2 = u_2/u_1$ where $u_1 \ne 0$.
2. In a chart around $a$ the function $f_i$ is holomorphic on a ball without its center. Since $n \ge 2$, it extends to the center by @cor:hart-isolated. So $f_i$ is the restriction of a holomorphic function on $X$, and this is constant by @prop:stei-constant.
3. The construction of the map $F$ fails. In Hopf's surface $E$ is the image of the boundary of a compact manifold of real dimension 3. If the torus contains a compact submanifold $E$ of complex dimension 1, then $\int_E\omega > 0$ for the Kähler form $\omega$ of the torus. So by Stokes's theorem there is no such map for $E$.
:::

::: answer chk:stei-stein
1. The first one is Stein, as a product of two open sets in $\mathbb{C}$ (@prop:stei-examples). The second one is $\mathbb{C}^2 \setminus \{0\}$, and it is not Stein.
2. At $[1 : 0 : 0]$ we have $q = 1$, and $S$ has the one entry $S_{00} = 1$. At $[1 : 1 : 0]$ we have $q = 2$, and $S_{00} = S_{01} = S_{10} = S_{11} = \frac12$, while the other entries are $0$. The entries of $S^2$ in the upper block are $\frac14 + \frac14 = \frac12$, so $S^2 = S$.
3. Yes, since the second component $x/2$ is injective. The function $x^2 - 2$ has the same values at $x$ and $-x$. So only $x/2$ separates the two intervals.
:::

::: answer chk:stei-dolbeault
1. The proof multiplies sections by functions $\chi_i$ of a partition of unity. The product of a holomorphic function with $\chi_i$ is not holomorphic in general, so $\mathcal{O}$ is not a module over $\mathcal{C}^\infty$.
2. The function is $w^{-2} + 2z^{-1}w^{-1} + z^{-2}$. The first term is in $\mathcal{O}(V)$ and the last one in $\mathcal{O}(U)$. So the class is that of $2/(zw)$, and it is not $0$.
3. Both are $0$ by @eq:stei-two-sets, since two sets cover the manifold.
:::

::: answer chk:stei-matrices
1. The first two factors give $\begin{pmatrix} 1 - \varepsilon^2 & \varepsilon z \\ 0 & 1 \end{pmatrix}$. The product with the third one has the first row $(1 - \varepsilon^2 + \varepsilon z \cdot \varepsilon/z, \, \varepsilon z) = (1, \varepsilon z)$ and the second row $(\varepsilon/z, 1)$.
2. The point is enlarged by $s - \eta/2 = \frac34$ on each side. So $R$ is the square $|\operatorname{Re}\zeta| \le \frac34$, $|\operatorname{Im}\zeta| \le \frac34$.
3. It uses the segments from the center $z_0$ to $z$, on which $M$ must be defined and invertible. It also uses the approximation by polynomials, and @lem:stei-close, whose integral runs over the edge of a rectangle.
:::

::: answer chk:stei-box
1. We cut a box of dimension $d$ into slabs. Two neighbors meet in a slice, where one more side has the length $0$. On the slice we use both theorems for the dimension $d - 1$.
2. From $s'' = s'A$ and $s' = s''B$ we can take $A = B = 1$. Then $T = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$, with the determinant $1$.
3. In the proof of part 3 from part 2 and in Step 4. There we apply the theorems to the kernel $\mathcal{R}$, and so we need finitely many generators for the relations too.
:::

::: answer chk:stei-theorem-b
1. The function $\sin\pi z$ has a zero of order $1$ at each integer and no other zeros. So it generates each stalk.
2. Put $x_1 = 0$ and $x_{\nu + 1} = x_\nu - Y_\nu$, restricted to $P_{\nu + 1}$. So $x_\nu = -(Y_1 + \dots + Y_{\nu - 1})$.
3. The exhaustion by the polyhedra $K_\nu$ and the maps $F$ into boxes, from @prop:stei-polyhedra. The approximation in @lem:stei-density uses that the components of $F$ are holomorphic on all of $X$.
:::

::: answer chk:stei-consequences
1. On the curve $z^{-3} = w^3$ and $z^2 = z^3w$. So $z^2 + w^3$ and $z^3w + w^3$ are extensions. Their difference is $z^3w - z^2 = z^2(zw - 1)$.
2. Take $a_1 = w$ and $a_2 = 1$: $wz + 1 - zw = 1$.
3. No. The group $H^3(\mathbb{C}^2 \setminus \{0\}, \mathbb{C}) \cong \mathbb{C}$ is not $0$, and $3 > 2$.
:::

::: answer chk:stei-further
1. Take $\varphi = |z|^2 + 1/|z|^2$, the function $|z|^2 + |w|^2$ on the curve. The Levi form is $1 + 1/|z|^4 > 0$. The set $\{\varphi \le c\}$ is closed in $\mathbb{C}$ and lies in $\{c^{-1/2} \le |z| \le c^{1/2}\}$ for $c > 0$, so it is compact.
2. For all $n \ge 1$, since $\frac{3n}{2} < 2n$. For $n = 1$ the theorem does not say that the smaller number is enough.
3. It is @thm:stei-picard. The group is $H^2(X, \mathbb{Z})$.
:::

## Exercises

::: solution exr:stei-six
1. Yes. It is the product of two copies of $\mathbb{C} \setminus \{0\}$.
2. No. By @thm:hart-extension each holomorphic function on the shell extends to the ball $\{|x| < 2\}$. So the shell is not a domain of holomorphy.
3. Yes. The derivatives $(2z, 2w)$ are not both $0$ on the set, so it is a closed submanifold of $\mathbb{C}^2$ by @prop:hsev-equations.
4. No. It contains the compact connected manifold $\{0\} \times \mathbb{C}/\Lambda$, and the functions are constant on it by @prop:stei-constant. So they do not separate points.
5. Yes. It is biholomorphic to $\mathbb{C}^2$ by the chart of @ex:stei-manifolds.
6. No. It contains each line $\mathbb{P}^1$ that does not go through the point, and the functions are constant on it.
:::

::: solution exr:stei-graph
Let $h(x, t) = t \, g(x) - 1$. At a zero of $h$ we have $g(x) \ne 0$, and this is $\partial h/\partial t$. So by @prop:hsev-equations in charts $Y = \{h = 0\}$ is a closed submanifold. The product $X \times \mathbb{C}$ is Stein, and so is $Y$, by @prop:stei-examples. The map $(x, t) \mapsto x$ takes $Y$ onto $X \setminus \{g = 0\}$, and its inverse $x \mapsto (x, 1/g(x))$ is holomorphic. The definition of a Stein manifold uses only the complex structure, so $X \setminus \{g = 0\}$ is Stein.
:::

::: solution exr:stei-punctured-hull
The extension is @cor:hart-isolated. Let $0 < |x| \le 1$ and $f \in \mathcal{O}(X)$ with the extension $\tilde f$. By the maximum principle on the ball $|f(x)| \le \max_K|\tilde f| = \max_K|f|$. So $x \in \hat K_X$. If $|x| > 1$, let $f(y) = \sum_j \bar x_jy_j/|x|$. Then $f(x) = |x| > 1$, and $|f| \le 1$ on $K$ by the inequality of Cauchy and Schwarz. So $x \notin \hat K_X$. Hence $\hat K_X = \{0 < |x| \le 1\}$. This set is not compact, because it is not closed in $\mathbb{C}^2$. So property 1 fails. Properties 2 and 3 hold, by the two coordinates.
:::

::: solution exr:stei-annulus-class
1. The open set $R \subseteq \mathbb{C}$ is Stein, so $H^1(R, \mathcal{O}) = 0$ by @thm:stei-b. By @cor:stei-topology $H^1(R, \mathbb{C})$ is the space of all forms $f \, dz$ with $f \in \mathcal{O}(R)$ modulo the forms $dF$. Let $f = \sum_k c_kz^k$. If $c_{-1} = 0$, then $F = \sum_{k \ne -1}c_kz^{k + 1}/(k + 1)$ converges on $R$ and $F' = f$. The integral of $f \, dz$ over a circle around $0$ is $2\pi ic_{-1}$, and it is $0$ for $f \, dz = dF$. So $f \, dz \mapsto c_{-1}$ gives an isomorphism $H^1(R, \mathbb{C}) \cong \mathbb{C}$, and $dz/z$ gives a basis.
2. Let $L_U$ be the logarithm on $U$ with imaginary part in $(-\pi, \pi)$, and $L_V$ the one on $V$ with imaginary part in $(0, 2\pi)$. On the upper half $L_U = L_V$, and on the lower half $L_V = L_U + 2\pi i$. So $a = -\frac{1}{2\pi i}L_U$ and $b = -\frac{1}{2\pi i}L_V$ give $a - b = \frac{1}{2\pi i}(L_V - L_U) = g$. Constants $a$ and $b$ do not exist, because $a - b$ would have the same value on both halves. So $g$ gives a class in $H^1(R, \mathbb{C})$ that is not $0$.
:::

::: solution exr:stei-line-times
*Functions.* On each compact connected manifold $\{z\} \times \mathbb{P}^1$ a function $f \in \mathcal{O}(X)$ is constant. So $f(z, p) = f(z, 0)$, and $\mathcal{O}(X)$ consists of the entire functions of $z$. They do not separate the points $(0, 0)$ and $(0, \infty)$, so $X$ is not Stein.

*Cohomology.* Let $w$ be the coordinate of $\mathbb{P}^1$. Cover $X$ by $U' = \mathbb{C} \times \{w \ne \infty\}$ and $V' = \mathbb{C} \times \{w \ne 0\}$, two copies of $\mathbb{C}^2$. Then $U' \cap V' = \mathbb{C} \times (\mathbb{C} \setminus \{0\})$ is pseudoconvex, so @eq:stei-two-sets holds for this cover. By @thm:hart-laurent a function on $U' \cap V'$ is a series $\sum_{j \ge 0, k \in \mathbb{Z}} c_{jk}z^jw^k$. As in @ex:stei-punctured the terms with $k \ge 0$ have their sum in $\mathcal{O}(U')$ and those with $k < 0$ in $\mathcal{O}(V')$. So $H^1(X, \mathcal{O}) = 0$, and $H^q(X, \mathcal{O}) = 0$ for $q \ge 2$.

*An ideal.* Let $D = \{(0, 0), (0, \infty)\}$ and $\mathcal{I} = \mathcal{I}_D$, a coherent sheaf by @thm:ochr-cartan. The sequence
$$ \mathcal{O}(X) \to (\mathcal{O}_X/\mathcal{I})(X) = \mathbb{C}^2 \to H^1(X, \mathcal{I}) $$
is exact. The first map is $f \mapsto (f(0, 0), f(0, \infty))$, and its image has only pairs $(c, c)$. So $H^1(X, \mathcal{I}) \ne 0$.
:::

::: solution exr:stei-hypersurface
Let $X = \mathbb{P}^n \setminus \{q = 0\}$. For each monomial $z^\alpha$ of degree $d$ the quotient $S_\alpha = z^\alpha/q$ is a holomorphic function on $X$.

*Points and coordinates.* At a point with $z_j \ne 0$ the function $z_j^d/q$ is not $0$. Near it the quotients
$$ \frac{z_k}{z_j} = \frac{z_kz_j^{d - 1}/q}{z_j^d/q} , \qquad k \ne j , $$
are a chart. So their $n$ independent differentials are combinations of the differentials of the $S_\alpha$, and $n$ of the $S_\alpha$ have independent differentials. If all $S_\alpha$ agree at two points, choose $j$ with $z_j \ne 0$ at the first one. Then $z_j \ne 0$ at the second one too, the quotients $z_k/z_j$ agree, and the points are equal.

*Hulls.* Let $K \ne \emptyset$ be compact and $c > 0$ with $|z_j^d/q| \le c$ on $K$ for all $j$. A point of $\hat K_X$ has a representative with $|z| = 1$. Some $j$ has $|z_j| \ge (n + 1)^{-1/2}$. So $(n + 1)^{-d/2} \le |z_j|^d \le c|q(z)|$. The set of all $z$ with $|z| = 1$ and $|q(z)| \ge (n + 1)^{-d/2}/c$ is compact, and its image in $X$ is compact and contains $\hat K_X$. The hull is closed in $X$, so it is compact.
:::

::: solution exr:stei-taylor
Let $\mathcal{I}$ be the sheaf of the functions whose germ at each $x \in D$ is in $\mathfrak{m}_x^{m_x + 1}$. Near $x \in D$ take a ball in the chart without other points of $D$. The monomials of degree $m_x + 1$ in the coordinates centered at $x$ generate $\mathcal{I}$ there: at $x$ this is the definition, and at the other points some coordinate is a unit. Away from $D$ we have $\mathcal{I} = \mathcal{O}_X$. So $\mathcal{I} \subseteq \mathcal{O}_X$ is of finite type, and it is coherent by @cor:ochr-calculus. The sections of $\mathcal{O}_X/\mathcal{I}$ are the families in $\prod_{x \in D}\mathcal{O}_{X, x}/\mathfrak{m}_x^{m_x + 1}$. Since $H^1(X, \mathcal{I}) = 0$ by @thm:stei-b, the family of the classes of the $p_x$ comes from some $f \in \mathcal{O}(X)$. Then $f - p_x \in \mathfrak{m}_x^{m_x + 1}$, so $p_x$ is the Taylor polynomial of degree $m_x$ of $f$ at $x$.
:::

::: solution exr:stei-hypersurfaces
1. The manifold $\mathbb{C}^n$ is Stein, and $H^2(\mathbb{C}^n, \mathbb{Z}) = 0$ by @lem:stei-annuli. So $H^1(\mathbb{C}^n, \mathcal{O}^\ast) = 0$ by @thm:stei-picard.
2. For $A = \mathbb{C}^n$ take $f = 0$. Let $A \ne \mathbb{C}^n$. Then $A$ has no interior points by @lem:aset-identity. Let $f_j$ generate $\mathcal{I}_A$ on $U_j$, for an open cover $(U_j)$. On $U_j \cap U_k$ we have locally $f_j = uf_k$ and $f_k = vf_j$, so $f_j(1 - uv) = 0$. The zeros of $f_j$ are the points of $A$ in $U_j$. So $uv = 1$ on a dense set, and hence everywhere. Thus $f_j/f_k$ is a holomorphic function without zeros on $U_j \cap U_k$, and the $f_j$ are data for the second Cousin problem. By @thm:stei-picard there is a solution $f = f_jh_j$ with $h_j \in \mathcal{O}^\ast(U_j)$. It is holomorphic and generates $\mathcal{I}_A$ at each point.
3. This manifold is a product of two annuli with $r_1 = 0$ and $r_2 = \infty$. It is Stein by @prop:stei-examples, and $H^2 \cong \mathbb{Z}$ by @lem:stei-annuli. By @thm:stei-picard the group of the line bundles is isomorphic to it.
:::

::: solution exr:stei-line-bundle
The bundle is trivial exactly if $g = g_1g_2$ with functions $g_1$ on $U$ and $g_2$ on $V$ without zeros, which are continuous in part 1 and holomorphic in part 2. This is the criterion $h_k/h_j = g_{jk}$ for two sets.

1. By @eq:stei-kernel $\frac{1}{zw} = A + B$ with $A = \frac{\bar w}{zN}$ continuous on $U$ and $B = \frac{\bar z}{wN}$ continuous on $V$. So $g = e^A \cdot e^B$.
2. Suppose $g = g_1g_2$ with holomorphic $g_1$ and $g_2$. Look at winding numbers on the circles $|z| = 1$ with fixed $w$, $|w| = 1$. For $g = e^{1/(zw)}$ the number is $0$. For $g_2$ it is $0$ too, since $g_2(\cdot, w)$ has no zeros on the disc $|z| \le 1$. So it is $0$ for $g_1$. For $g_1$ the number
$$ c(w) = \frac{1}{2\pi i}\int_{|z| = 1} \frac{\partial_zg_1}{g_1} \, dz $$
is an integer and continuous in $w \in \mathbb{C}$, so $c(w) = 0$ for all $w$. This is the coefficient of $z^{-1}$ in the Laurent series of $\partial_zg_1/g_1$ on $U$. So we can integrate the series term by term in $z$, and we get $\Phi \in \mathcal{O}(U)$ with $\partial_z\Phi = \partial_zg_1/g_1$. Then $\partial_z(e^{-\Phi}g_1) = 0$. So $e^{-\Phi}g_1$ is an entire function of $w$ without zeros, and it has the form $e^{\psi(w)}$. Hence $g_1 = e^a$ with $a = \Phi + \psi \in \mathcal{O}(U)$. In the same way $g_2 = e^b$ with $b \in \mathcal{O}(V)$. Then $\frac{1}{zw} - a - b$ has values in $2\pi i\mathbb{Z}$ on the connected set $U \cap V$, so it is constant. Hence $\frac{1}{zw} \in \mathcal{O}(U) + \mathcal{O}(V)$. This contradicts @ex:stei-punctured.
:::

::: solution exr:stei-intersection
Let $W = U \cap V$. The restrictions of the functions in $\mathcal{O}(U)$ separate the points of $W$ and give charts. Let $K \subseteq W$ be compact. Functions of $\mathcal{O}(U)$ and of $\mathcal{O}(V)$ restrict to $W$, so $\hat K_W \subseteq \hat K_U \cap \hat K_V$. The two hulls on the right are compact, one in $U$ and the other in $V$. So their intersection is a compact subset of $U \cap V = W$. The hull $\hat K_W$ is closed in $W$, so it is compact.
:::

::: solution exr:stei-compact-set
Let $A \subseteq X$ be a compact analytic set. The open sets $P_\nu$ of @prop:stei-polyhedra increase and cover $X$, so $A \subseteq P_\nu$ for some $\nu$. The map $F$ of this proposition takes a neighborhood $P'$ of $A$ biholomorphically onto a closed submanifold $Y$ of a box $B \subseteq \mathbb{C}^N$. So $F(A)$ is a compact set. It is analytic in $B$. Near a point of $Y$ it is given by the equations of $Y$ and by extensions of the equations of $A$. The other points of $B$ have a neighborhood without points of $F(A)$. By @prop:aset-compact $F(A)$ is finite. Since $F$ is injective on $P'$, $A$ is finite.
:::

::: solution exr:stei-iteration
1. We have $M - I = \frac14 \begin{pmatrix} 0 & z \\ z & \bar z \end{pmatrix}$ for $|z| = 1$. Let $T$ be this matrix without the factor $\frac14$, and let $T^\ast$ be its conjugate transpose. The matrix $T^\ast T$ has the trace $3$ and the determinant $|\det T|^2 = 1$. So its eigenvalues are $\frac{3 \pm \sqrt 5}{2}$, and the larger one is $\bigl(\frac{1 + \sqrt 5}{2}\bigr)^2$. Hence $|M - I| = \frac{1 + \sqrt 5}{8} \approx 0.405$ for all $z$. The two parts are $a' = \frac z4 \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $a'' = \frac{1}{4z} \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$, each with the norm $\frac14$. The inverses of $I + a'$ and $I + a''$ have norms at most $\frac43$. By @eq:stei-step
$$ |M_1 - I| \le \frac43 \cdot \frac14 \cdot \frac14 \cdot \frac43 = \frac19 . $$
2. The function `Errors` gives $0.405$, $0.0916$, $9.51 \cdot 10^{-5}$ and $1.98 \cdot 10^{-10}$. The test `TestExercise` contains this matrix. The value $0.0916$ is below $\frac19 \approx 0.111$.
3. No. The entries on the diagonal of $M_4$ are close to $1$, and there the distance between neighboring numbers of $53$ bits is at least $2^{-53} \approx 1.1 \cdot 10^{-16}$. So the program shows an error of about $10^{-16}$, which comes from rounding.
:::

::: solution exr:stei-lean
Let `f` be holomorphic. The statement of Mathlib says that `f` has the same value at any two points of a compact connected manifold. We take a point `a`, and `f a` is the constant. For the second part suppose $x \ne y$. A function that separates $x$ and $y$ is constant, which is a contradiction.

```lean
import Mathlib.Geometry.Manifold.Complex

open scoped Manifold

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  {H : Type*} [TopologicalSpace H] {I : ModelWithCorners ℂ E H} [I.Boundaryless]
  {M : Type*} [TopologicalSpace M] [ChartedSpace H M] [IsManifold I 1 M]
  [CompactSpace M] [ConnectedSpace M]

theorem constant_of_compact {f : M → ℂ} (hf : MDifferentiable I 𝓘(ℂ, ℂ) f) :
    ∃ c : ℂ, ∀ x, f x = c := by
  obtain ⟨a⟩ := (inferInstance : Nonempty M)
  exact ⟨f a, fun x => hf.apply_eq_of_compactSpace x a⟩

theorem subsingleton_of_separates
    (h : ∀ x y : M, x ≠ y → ∃ f : M → ℂ, MDifferentiable I 𝓘(ℂ, ℂ) f ∧ f x ≠ f y) :
    Subsingleton M := by
  refine ⟨fun x y => ?_⟩
  by_contra hxy
  obtain ⟨f, hf, hne⟩ := h x y hxy
  obtain ⟨c, hc⟩ := constant_of_compact hf
  exact hne ((hc x).trans (hc y).symm)
```
:::

::: solution exr:stei-quotient
Let $\mathcal{D} \subseteq \mathcal{O}_X$ be the sheaf of the functions $d$ for which $dh$ is holomorphic. Where $h = f/g$, this says $df \in g\mathcal{O}$, so $\mathcal{D} = (g\mathcal{O} : f)$. By @cor:ochr-calculus this sheaf is coherent. It contains $g$, so no stalk of $\mathcal{D}$ is $0$. Take a point $x \in X$. By Theorem A (@thm:stei-b) the germs of the global sections generate $\mathcal{D}_x \ne 0$. So there is a section $G \in \mathcal{D}(X) \subseteq \mathcal{O}(X)$ with a germ at $x$ that is not $0$. The points near which $G$ is $0$ form an open set, and this set is also closed by @thm:hsev-identity in charts. It does not contain $x$ and $X$ is connected, so it is empty. Thus $G$ is not $0$ on any open set, $F = Gh$ is holomorphic on $X$, and $h = F/G$.
:::

::: solution exr:stei-covering
1. First, $\pi^{-1}(L)$ is compact for each compact $L \subseteq X$. Each $x \in L$ has a compact neighborhood $C$ inside a set $V$ of the covering, and $\pi^{-1}(C)$ is the union of $r$ copies of $C$. Finitely many $C$ cover $L$. Now let $K \subseteq Y$ be compact, and let $L$ be the hull of $\pi(K)$ in $X$. For $f \in \mathcal{O}(X)$ the function $f \circ \pi$ is in $\mathcal{O}(Y)$. So a point $y \in \hat K_Y$ satisfies $|f(\pi(y))| \le \max_{\pi(K)}|f|$ for all $f$, that is, $\pi(y) \in L$. Hence $\hat K_Y$ is a closed subset of the compact set $\pi^{-1}(L)$, and it is compact.
2. Over a set $V$ of the covering a function on $\pi^{-1}(V)$ is a family of $r$ functions on $V$. So $\mathcal{G} \cong \mathcal{O}_X^r$ on $V$, and $\mathcal{G}$ is coherent by @thm:ochr-oka.
3. Let $x \in X$, and let $\mathfrak{m} \subseteq \mathcal{O}_X$ be the sheaf of the functions that vanish at $x$. The subsheaf $\mathfrak{m}^2\mathcal{G}$ of $\mathcal{G}$ is of finite type, so it is coherent, and $H^1(X, \mathfrak{m}^2\mathcal{G}) = 0$ by @thm:stei-b. The quotient $\mathcal{G}/\mathfrak{m}^2\mathcal{G}$ is $0$ away from $x$. By part 2 its stalk at $x$ is the product of the rings $\mathcal{O}_{Y, y}/\mathfrak{m}_y^2$ over the $r$ points $y$ of $\pi^{-1}(x)$. So
$$ \mathcal{O}(Y) = \mathcal{G}(X) \to \prod_{\pi(y) = x}\mathcal{O}_{Y, y}/\mathfrak{m}_y^2 $$
is onto. Hence functions on $Y$ separate the points of $\pi^{-1}(x)$, and at each of these points there are functions with prescribed first derivatives. By @thm:hsev-inverse they give charts. Points $y, y'$ with $\pi(y) \ne \pi(y')$ are separated by some $f \circ \pi$. With part 1 this shows that $Y$ is Stein.
:::

::: solution exr:stei-top-degree
Cover $\Omega$ by the $n$ sets $U_j = \{z_j \ne 0\}$. Each intersection of some of them is a product of copies of $\mathbb{C}$ and $\mathbb{C} \setminus \{0\}$, so it is pseudoconvex. By @cor:stei-vanishing and @cor:grss-leray-cover the Čech complex of the cover computes $H^q(\Omega, \mathcal{O})$. It has no terms in the degrees $q \ge n$, so $H^q(\Omega, \mathcal{O}) = 0$ for $q \ge n$. Let $W = U_1 \cap \dots \cap U_n$ and let $W_k$ be the intersection of the $U_j$ with $j \ne k$. The last two terms of the complex give
$$ H^{n - 1}(\Omega, \mathcal{O}) \cong \mathcal{O}(W)/\bigl(\mathcal{O}(W_1) + \dots + \mathcal{O}(W_n)\bigr) , $$
where the signs in the complex do not change the sum. By @thm:hart-laurent each $f \in \mathcal{O}(W)$ is a series $\sum_{\nu \in \mathbb{Z}^n} c_\nu z^\nu$ that converges normally on compact subsets of $W$. Take the terms with $\nu_k \ge 0$ and $\nu_1, \dots, \nu_{k - 1} < 0$. They converge normally on the compact subsets of $W_k$, because $|z_k|^{\nu_k}$ grows with $|z_k|$. So their sum is in $\mathcal{O}(W_k)$. This holds for $k = 1, \dots, n$, and only the terms with all $\nu_j \le -1$ are left. Conversely, a function in $\mathcal{O}(W_k)$ has only terms with $\nu_k \ge 0$, by part 2 of @thm:hart-laurent. The coefficients are unique, so a series with all $\nu_j \le -1$ is in the sum of the $\mathcal{O}(W_k)$ only if it is $0$. This proves the statement.
:::

::: solution exr:stei-surface-bundles
1. By @thm:stei-surfaces $X$ is Stein. By part 2 of @thm:stei-bundles it is enough that each continuous vector bundle $E$ of rank $r$ on $X$ is trivial. By @sec:stei-further $X$ has the homotopy type of a CW complex $\Gamma$ of dimension at most $1$. So there are continuous maps $h : X \to \Gamma$ and $k : \Gamma \to X$ such that $k \circ h$ is homotopic to the identity. Then $E \cong (k \circ h)^\ast E = h^\ast(k^\ast E)$, and we show that $E' = k^\ast E$ is trivial on $\Gamma$. Choose a basis of the fiber at each vertex. On an edge, pulled back to $[0, 1]$, the bundle is trivial, because $[0, 1]$ is contractible. So the bases at its two ends are two matrices in $GL_r(\mathbb{C})$. This group is path connected, as we saw in the proof of @lem:stei-cartan. A path between the two matrices gives a basis of each fiber over the edge that fits at the ends. All edges together give $r$ sections on $\Gamma$. They are continuous, since a map on a CW complex is continuous if it is so on each closed cell. So $E'$ is trivial.
2. Choose disjoint discs $U_x$ in charts around the points $x \in D$, with a coordinate $t_x$ that is $0$ at $x$. Let $f_x = t_x^{m_x}$ on $U_x$ and $f_0 = 1$ on $U_0 = X \setminus D$. On $U_x \cap U_0 = U_x \setminus \{x\}$ the quotients have no zeros and no poles. So these are data for the second Cousin problem. They have a solution exactly if the line bundle of their quotients is trivial, and this holds by part 1. The solution is $f_x$ or $f_0$ times a function without zeros, so it has the order $m_x$ at $x$ and no zeros and poles outside $D$.
:::

::: solution exr:stei-vanishing-converse
The statement is a case of Corollary 4.6 in [@abe2007], which credits it to Laufer and also refers to Serre. We prove it with the sequence of Koszul for the functions $z_j - a_j$.

1. Let $u_j = z_j - a_j$. Let $\Lambda_i$ be the free sheaf over $\mathcal{O}$ whose basis are the symbols $e_J$ for the sets $J \subseteq \{1, \dots, n\}$ with $i$ elements, so $\Lambda_i \cong \mathcal{O}^{N_i}$ with $N_i = \binom ni$. We write $e_J = e_{j_1} \wedge \dots \wedge e_{j_i}$ for $j_1 < \dots < j_i$ and let $\partial : \Lambda_i \to \Lambda_{i - 1}$ be
$$ \partial(e_{j_1} \wedge \dots \wedge e_{j_i}) = \sum_{k = 1}^i (-1)^{k - 1}u_{j_k} \, e_{j_1} \wedge \dots \widehat{e_{j_k}} \dots \wedge e_{j_i} . $$
Then $\partial(\alpha \wedge \beta) = \partial\alpha \wedge \beta + (-1)^i\alpha \wedge \partial\beta$ for $\alpha \in \Lambda_i$. So $\partial\partial = 0$ and $\partial(e_j \wedge \beta) = u_j\beta - e_j \wedge \partial\beta$. Since $a \notin \Omega$, at each point of $\Omega$ some $u_j$ is a unit. If $\partial\beta = 0$ there, then $\beta = \partial(u_j^{-1}e_j \wedge \beta)$. So the sequence $0 \to \Lambda_n \to \dots \to \Lambda_1 \to \Lambda_0 = \mathcal{O} \to 0$ is exact on $\Omega$. Let $\mathcal{K}_0 = \mathcal{O}$ and let $\mathcal{K}_i$ be the kernel of $\partial : \Lambda_i \to \Lambda_{i - 1}$ for $1 \le i \le n - 1$. The image of this map is the kernel of the next one, which is $\mathcal{K}_{i - 1}$. This gives the exact sequences, and $\mathcal{K}_{n - 1}$ is the image of the injective map $\Lambda_n \to \Lambda_{n - 1}$, so it is isomorphic to $\mathcal{O}$.
2. For $2 \le i \le n - 1$ the sequence for $i$ gives the exact sequence
$$ H^{i - 1}(\Omega, \mathcal{O})^{N_i} \to H^{i - 1}(\Omega, \mathcal{K}_{i - 1}) \to H^i(\Omega, \mathcal{K}_i) . $$
The first group is $0$. So $H^1(\Omega, \mathcal{K}_1)$ is isomorphic to a subgroup of $H^2(\Omega, \mathcal{K}_2)$, and so on, up to $H^{n - 1}(\Omega, \mathcal{K}_{n - 1}) \cong H^{n - 1}(\Omega, \mathcal{O}) = 0$. Hence $H^1(\Omega, \mathcal{K}_1) = 0$. By the sequence for $i = 1$ the map $\mathcal{O}(\Omega)^n \to \mathcal{O}(\Omega)$, $(f_j) \mapsto \sum_j u_jf_j$, is onto. A preimage of $1$ is the solution.
3. Suppose that $\Omega$ is not a domain of holomorphy. Then there are $V$ and $W$ as in @def:dhol-domain such that each $f \in \mathcal{O}(\Omega)$ has a $\tilde f \in \mathcal{O}(V)$ with $\tilde f = f$ on $W$. Since $V \not\subseteq \Omega$, there is a point $a \in V \setminus \Omega$. Take the functions $f_j$ of part 2 for this $a$. On $W$ we have $\sum_j (z_j - a_j)\tilde f_j = 1$. By the identity theorem (@thm:hsev-identity) this holds on the connected set $V$. At the point $a$ it says $0 = 1$, a contradiction.
:::
