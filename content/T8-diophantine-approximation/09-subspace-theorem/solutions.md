---
title: Solutions
---

## Check yourself

::: answer chk:dsub-opening
1. On $z = 0$ the product is $(x^2 - 2y^2)(x + \sqrt2\,y)$. At $(577, -408)$ we have $x^2 - 2y^2 = 1$, so the product is $577 - 408\sqrt2 = 1/(577 + 408\sqrt2) = 0.000867$. Since $577 + 408\sqrt2 = 1153.999\ldots$, this agrees with $1/1154$ to three digits.
2. The point $x = 1$ satisfies $\lvert x/10\rvert = 0.1 < 1 = \lvert x\rvert^{-\delta}$, and it does not lie in $0$. The solutions are finitely many, but they are not in the proper subspaces.
3. The step with $\alpha$ irrational, where Roth's theorem with $\varepsilon = \frac\delta2$ applies. The number $\alpha = -a/b$ is algebraic, since the coefficients are.
:::

::: answer chk:dsub-approximation
1. The integers $p_i$ are the nearest integers to $q\alpha_i$, so $q$ determines them. The nearest integer is unique, since $\alpha_i$ is irrational.
2. The numbers $1, \sqrt2, \sqrt8$ are dependent, since $\sqrt8 = 2\sqrt2$. All points $q = k(2, -1)$ give $q \cdot \alpha = 0$, so infinitely many $q$ satisfy @eq:dsub-linear-form.
3. Both say that $q^{1+\delta}\lVert q\alpha_1\rVert < 1$ has finitely many solutions $q \neq 0$. This is Roth's theorem.
:::

::: answer chk:dsub-parametric
1. The matrix has the rows $(1, 0, 0)$, $(\sqrt2, -1, 0)$, $(\sqrt3, 0, -1)$, with the determinant $1$. So the volume is $2^3/1 = 8$ for all $Q$.
2. A value $L_i(x) \neq 0$ is an element of $K$ with a bounded denominator and conjugates at most $B\lvert x\rvert$. Liouville's inequality gives $\lvert L_i(x)\rvert \geq \lvert x\rvert^{-d}$ for large $\lvert x\rvert$, so $a_i \geq -d$.
3. The constant $C_2/4$. Here $C_2 = 4^2 \cdot 2/V_2 = 32/\pi$, so $C_2/4 = 8/\pi = 2.546\ldots$.
:::

::: answer chk:dsub-index
1. Here $\beta = 1$ and $T_i(J) = j_{1i}/8 - \frac12$. The condition $\lvert T_1(J)\rvert > \frac14$ means $j_{11} \in \{0, 1, 7, 8\}$, and $T_2$ gives the same $J$, since $j_{12} = 8 - j_{11}$. So the bad $J$ are $(0, 8)$, $(1, 7)$, $(7, 1)$ and $(8, 0)$.
2. Since $Q_1 \leq Q_h$, we have $\prod_hQ_h^{-\delta r_h/2} \leq Q_1^{-\delta\sum r_h/2}$.
3. The variables $y_{hk}$ belong to all $n - 1$ vectors $v_{hk}$. The bound $\lvert u_{hik}\rvert \leq Q_h^{-\delta}$ needs $\lambda_k(Q_h) \leq Q_h^{-\delta}$ for every $k \leq n - 1$.
:::

::: answer chk:dsub-heights
1. $(1, 2, 0) \times (0, 1, 2) = (4, -2, 1)$, which is primitive. So the height is $\sqrt{21}$.
2. Since $\sum c_i = 0$, some $c_i \geq 0 \geq -\eta/2$.
3. In the bound $\lvert L_i(v_j)\rvert \leq \lambda_jQ^{c_i} \leq Q^{c_i-\delta}$ for all $j \leq n - 1$.
:::

::: answer chk:dsub-roth-lemma
1. $H = 9$ and $a = 3$. Then $g_1 = \gcd(9, 4) = 1$ and $g_2 = \gcd(9, 6) = 3$. Since $H^{1/2} = 3$, both $b = 1$ (with $q = 9$) and $b = 2$ (with $q = 3$) are good.
2. All terms of $P$ may contain $X_D$. Then $P = 0$ at $X_D = 0$, and $G$ would be $0$.
3. Hypothesis 4 fails: the coefficient of $X_{1a}^{r_1}$ is $N_{1a}^{r_1}$, so $H(P) \geq H_1^{r_1}$. In the coordinates of Step 1, $P = y_1^{r_1}$, with the index $r_1/r_1 = 1$.
:::

::: answer chk:dsub-three
1. $\sum c''_i = \sum c_i + \frac\delta2 - \frac\delta2 = 0$. The bounds of $\Pi_{c''}(Q)$ are $Q^{\delta/6}Q^{c_i}$ for $i \neq k$ and $Q^{\delta/6}Q^{c_k}/R$ with $R = Q^{\delta/2}$. These are $Q^{\delta/6}$ times the bounds of $K'$.
2. The point $x$ satisfies two independent linear equations $w_1 \cdot x = w_2 \cdot x = 0$, and their solutions in $\mathbb{Q}^3$ form a line.
3. @lem:dsub-vanishing bounds the coefficients by a power of $Q_1$, and this needs $Q_1 \leq Q_h$ for all $h$.
:::

::: answer chk:dsub-general
1. The sets are $\{1, 2\}$, $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$, $\{2, 4\}$, $\{3, 4\}$, with $c_I = c_i + c_j$. Each $c_i$ occurs three times, so the sum is $3\sum c_i = 0$.
2. Such an $I$ has $p$ elements and is not $\{q + 1, \dots, n\}$, so it contains some $i \leq q$. Then $v_I\wedge v_1\wedge\dots\wedge v_q$ contains $v_i$ twice, and it is $0$.
3. At $\infty$ the maximum is $6$, at $2$ it is $\max(\frac14, \frac12) = \frac12$, at $3$ it is $1$, and at all other places $1$. So $H(x) = 3$.
:::

::: answer chk:dsub-uses
1. $N(5, 4, 3) = 125 + 128 + 108 - 360 = 1$.
2. The number $e$ divides $d = 5$, and $e \leq 2$. So $e = 1$.
3. $\xi = \frac14 + \frac1{16} + \dots = \frac13$. It is rational, and the proposition assumes that $\xi$ is irrational.
:::

## Exercises

::: solution exr:dsub-one
For $x \neq 0$ we have $\lvert x\rvert^{-\delta} \leq 1$, so $\lvert\alpha\rvert\lvert x\rvert < 1$ and $\lvert x\rvert < 1/\lvert\alpha\rvert$. These are finitely many integers. For $\alpha = \frac1{10}$ the integer $x = 1$ is a solution, and it is not in $0$.
:::

::: solution exr:dsub-plane-y
Here $L_1 = 7 + 4\sqrt3$ and $L_2 = L_3 = 7 - 4\sqrt3$. Since $49 - 48 = 1$, the product is $7 - 4\sqrt3 = 0.071796\ldots$, and $7 \cdot 0.071796\ldots = 0.50257\ldots < 1$.
:::

::: solution exr:dsub-height-x2y
The primitive normal is $(1, -2, 0)$, so $H = \sqrt5$ by @eq:dsub-height. The integer points are $(2y, y, z) = y\,(2, 1, 0) + z\,(0, 0, 1)$, so these two vectors are a basis. Their cross product is $(1, -2, 0)$, which confirms the index $1$.
:::

::: solution exr:dsub-subfield
On $y = 0$ the four forms are $x \pm \sqrt3\,z$, each sign twice, so $N = (x^2 - 3z^2)^2$. With $t_1 = (1, 0, 0)$ and $t_2 = (0, 0, 1)$ we get $\gamma = \sqrt3$, $e = [K : \mathbb{Q}(\sqrt3)] = 2$, $f = 2$ and $g = a^2 - 3b^2$. The points $(2, 0, 1)$, $(7, 0, 4)$, $(26, 0, 15)$ give $N = 1$.
:::

::: solution exr:dsub-roth-back
Let $\alpha$ be algebraic and irrational, $\varepsilon > 0$, and $\lvert\alpha - p/q\rvert < q^{-2-\varepsilon}$ with $q \geq 1$. Take $x = (q, p)$ and the independent forms $x_1$ and $\alpha x_1 - x_2$. Their product is $q\lvert q\alpha - p\rvert < q^{-\varepsilon}$. With $A = \lvert\alpha\rvert + 1$ we have $\lvert x\rvert \leq Aq$, so the product is less than $A^\varepsilon\lvert x\rvert^{-\varepsilon} < \lvert x\rvert^{-\varepsilon/2}$ for $\lvert x\rvert > A^2$. By @thm:dsub-subspace with $\frac\varepsilon2$ these $x$ lie on finitely many lines, and the others are finitely many. All points $(q, p)$ with $q > 0$ on one line give the same fraction $p/q$. So finitely many fractions occur.
:::

::: solution exr:dsub-independent
For a convergent $p/q$ of $\sqrt2$ we have $\lvert\sqrt2\,q - p\rvert < 1/q$ and $p < 2q$, so $\lvert x\rvert = p$ and
$$ \lvert L_1L_2(q, p)\rvert < q^{-2} < 4\lvert x\rvert^{-2} \leq \lvert x\rvert^{-1} \qquad (\lvert x\rvert \geq 4) . $$
The points $(q, p)$ are primitive and pairwise not proportional. A line holds only two primitive points, so no finite set of lines holds them all.
:::

::: solution exr:dsub-algebraic
Let $q_k = 10^{k!}$ and $p_k = q_k\sum_{j\leq k}10^{-j!}$, an integer. Then $0 < q_k\xi - p_k < 2q_k10^{-(k+1)!}$, and $\lvert x\rvert = q_k$ for $x = (q_k, p_k)$. So the product is less than $2q_k^210^{-(k+1)!} = 2 \cdot 10^{-(k-1)k!}$, which is less than $q_k^{-1} = 10^{-k!}$ for $k \geq 3$. The fractions $p_k/q_k$ increase, so the points lie on different lines. The forms are independent, and $\xi$ is a Liouville number, so it is transcendental.
:::

::: solution exr:dsub-exceptional
The matrix of the forms has the determinant $1$. On $x = 0$ and on $y = 0$ the product is $0$, so every integer point of these planes is a solution. Let $xy \neq 0$. Since $x + z$ is an integer, $\lvert x - \sqrt2\,y + z\rvert \geq \lVert\sqrt2\,y\rVert$. For the integer $p$ nearest to $\sqrt2\lvert y\rvert$ we have $\lvert 2y^2 - p^2\rvert \geq 1$ and $\sqrt2\lvert y\rvert + p < 4\lvert y\rvert$, so $\lVert\sqrt2\,y\rVert > 1/(4\lvert y\rvert)$. So the product is more than $\lvert x\rvert/4 \geq \frac14$. A solution needs $\lvert u\rvert^{-1/2} > \frac14$, that is $\lvert u\rvert < 16$. These are finitely many points, such as $(1, 1, 0)$.
:::

::: solution exr:dsub-two-roots
We have $41\sqrt2 = 57.98275\ldots$ and $41\sqrt3 = 71.01408\ldots$, so the value is $41^{3/2} \cdot 0.017244 \cdot 0.014083 = 0.0637\ldots$. For $q = 10864$ the distances are $0.016141\ldots$ and $0.00002657\ldots$, and the value is $0.4856\ldots$. The corollary says only that the list is finite. A longer list and a shorter list both agree with it, since the proof gives no bound for $q$.
:::

::: solution exr:dsub-product-two
Let $v_1, v_2$ attain the minima. They are independent integer vectors, so $\lvert\det(v_1, v_2)\rvert \geq 1$. Since $\lvert L_i(v_j)\rvert \leq \lambda_jQ^{c_i}$ and $c_1 + c_2 = 0$,
$$ \lvert D\rvert \leq \lvert\det(Mv_1, Mv_2)\rvert = \lvert L_1(v_1)L_2(v_2) - L_1(v_2)L_2(v_1)\rvert \leq 2\lambda_1\lambda_2 . $$
For the body of @fig:dsub-body the norm at $Q = 3$ is $\max(\lvert x_1\rvert/3, 3\lvert\sqrt2\,x_1 - x_2\rvert)$. It is $\frac23$ at $(2, 3)$ and $1$ at $(3, 4)$. Points with $\lvert x_1\rvert \leq 1$ have a norm of at least $3(\sqrt2 - 1) = 1.24\ldots$, so $\lambda_1 = \frac23$ and $\lambda_2 = 1$. The product $\frac23$ lies between $\frac12$ and $8/\pi$.
:::

::: solution exr:dsub-dual-body
The matrix $M$ has the rows $(1, 0)$ and $(\sqrt2, -1)$, and $M^2 = I$. So $M^{-\mathsf T} = M^{\mathsf T}$, and $L^*_1(y) = y_1 + \sqrt2\,y_2$, $L^*_2(y) = -y_2$. Indeed $L^*_1L_1 + L^*_2L_2 = y_1x_1 + y_2x_2$. The body $\Pi^\dagger$ is $\lvert y_1 + \sqrt2\,y_2\rvert \leq Q^{-1}$, $\lvert y_2\rvert \leq Q$. At $Q = 3$ the norm is $\frac23$ at $(-3, 2)$ and $1$ at $(-4, 3)$, and the points with $\lvert y_2\rvert \leq 1$ have a norm of at least $1.24\ldots$. So $\mu_1 = \frac23$ and $\mu_2 = 1$. Then $\lambda_1\mu_2 = \lambda_2\mu_1 = \frac23$, which lies in $[\frac12, c(2)]$.
:::

::: solution exr:dsub-cross-four
Let $V$ be the $4 \times 3$ matrix with the columns $v_j$. Without its last row it is the identity, with the minor $1$. Without its first row the minor is $\det\begin{pmatrix}0&1&0\\0&0&1\\1&1&1\end{pmatrix} = 1$, and the other two minors are $\pm1$ too. The cross product is orthogonal to the $v_j$, so it is $\pm(1, 1, 1, -1)$. It is primitive, so the index is $k = 1$, the vectors are a basis, and $H(S) = \lvert(1, 1, 1, -1)\rvert_2 = 2$.
:::

::: solution exr:dsub-dichotomy-lines
For $n = 2$ the plane $S(Q)$ is the line of $v_1 = (q, p)$. The vector $v_1$ is primitive, so $N(Q) = \pm(p, -q)$ and $H(S(Q)) = \lvert v_1\rvert_2$. Here $\eta = \frac12$ and $I = \{i : c_i \geq -\frac14\} = \{1\}$. By @exr:dsub-dual-body, $L^*_1(y) = y_1 + \sqrt2\,y_2$, with no integer zero except $0$, so $V(I) = 0$. With $d = 2$ we get $\gamma = \frac18$.

If $\lambda_1(Q) \leq Q^{-1/2}$, then $\lvert q\rvert \leq Q^{1/2}$ and $\lvert\sqrt2\,q - p\rvert \leq Q^{-3/2}$, so $q \neq 0$. As in @exr:dsub-exceptional, $\lvert\sqrt2\,q - p\rvert > 1/(4\lvert q\rvert)$. So $Q^{3/2} < 4\lvert q\rvert \leq 4Q^{1/2}$, and $Q < 4$. So the set $\mathcal{Q}$ is bounded, as the proof of @thm:dsub-penultimate shows for $V(I) = 0$.
:::

::: solution exr:dsub-quadratic
Let $f(t) = x_2t^2 + x_1t + x_0$ be the primitive minimal polynomial of $\beta$, $x = (x_0, x_1, x_2)$, so $H(\beta) = \lvert x\rvert$ and $x_2 \neq 0$. Let $\beta'$ be the other root, and assume $\lvert\alpha - \beta\rvert \leq \lvert x\rvert^{-3-\delta}$. From $x_2(\beta + \beta') = -x_1$ we get $\lvert x_2(\alpha - \beta')\rvert \leq A\lvert x\rvert$ with $A = 2\lvert\alpha\rvert + 2$. So
$$ \lvert x_0 + x_1\alpha + x_2\alpha^2\rvert = \lvert x_2(\alpha - \beta)(\alpha - \beta')\rvert \leq A\lvert x\rvert^{-2-\delta} . $$
Let $q = (x_1, x_2)$. Then $\lvert q\rvert \leq \lvert x\rvert$, so $\lvert q\rvert^{2+\delta/2}\lVert q \cdot (\alpha, \alpha^2)\rVert \leq A\lvert x\rvert^{-\delta/2} < 1$ for large $\lvert x\rvert$. The numbers $1, \alpha, \alpha^2$ are independent, since the degree is at least $3$. By @cor:dsub-linear-form for $n = 2$, which rests on @thm:dsub-three, finitely many $q$ occur. Each $q$ gives $x_0$ as the integer nearest to $-q \cdot (\alpha, \alpha^2)$, and $x$ gives two numbers $\beta$. Finitely many $x$ have a bounded $\lvert x\rvert$.
:::

::: solution exr:dsub-two-forms
The matrix $M$ has the rows $(1, 0, 0)$, $(\alpha_1, -1, 0)$, $(\alpha_2, 0, -1)$, and $M^2 = I$. So $M^{-\mathsf T} = M^{\mathsf T}$, and the dual forms are $y_0 + \alpha_1y_1 + \alpha_2y_2$, $-y_1$ and $-y_2$. With $y_0 = -x_0$, $y_1 = x_1$, $y_2 = x_2$ these are the forms $\alpha_1x_1 + \alpha_2x_2 - x_0$, $x_1$, $x_2$ of the proof of @cor:dsub-linear-form, up to signs.

Let $\lambda_1(Q) \leq Q^{-\delta}$ for $\Pi_c(Q)$. By @eq:dsub-dual-minima, $\mu_3 \geq 1/(3\lambda_1) \geq Q^\delta/3$. Since $\det M^{-\mathsf T} = 1$, @eq:dsub-product for $\Pi^\dagger$ gives $\mu_1\mu_2 \leq 9.93/\mu_3 \leq 30Q^{-\delta}$. The roles of the systems can be exchanged, since the dual of the dual system is the first one. So both corollaries for $n = 2$ rest on @thm:dsub-three for two systems that are dual to each other.
:::

::: solution exr:dsub-lacunary
The digit $a_j$ is $1$ exactly when $j$ is a power of $2$. There are infinitely many $1$s, and the gaps between them are not bounded. An eventually periodic sequence with infinitely many $1$s has bounded gaps, so $\xi$ is irrational. For $k \geq 2$ let $U = a_1\cdots a_{2^k}$ and $V = 0^{2^{k-1}}$. The digits at the places $2^k + 1, \dots, 2^{k+1} - 1$ are $0$, and $2^k + \frac32 \cdot 2^{k-1} \leq 2^{k+1} - 1$. So the digits begin with $UV^{3/2}$, with $\lvert U\rvert = 2\lvert V\rvert$ and $\lvert V\rvert \to \infty$. @prop:dsub-repetitions with $w = \frac32$ and $C = 2$ shows that $\xi$ is transcendental. This rests on @thm:dsub-p-adic, which is stated.
:::

::: solution exr:dsub-two-places
Multiply each point by a power of $\ell$, and divide it by the common factor of its coordinates, so that $x \in \mathbb{Z}^3$ is primitive and $H(x) = \lvert x\rvert$. The power of $\ell$ changes neither side of @eq:dsub-p-adic. A factor $g$ prime to $\ell$ divides the left side by $g^3$ and does not change $H$. The changes:

1. *Bodies.* There are exponents $c_{iv}$ for $i \leq 3$ and $v \in \{\infty, \ell\}$ with sum $0$. The conditions $\lvert L_{i\ell}(x)\rvert_\ell \leq Q^{c_{i\ell}}$ define a sublattice $\Lambda(Q)$ of $\mathbb{Z}^3$ (if all $c_{i\ell} \leq 0$; in general a lattice in $\mathbb{Z}[\frac1\ell]^3$). Its covolume is the product of the $\ell$-adic factors, and the real conditions give a parallelepiped. @eq:dsub-product holds for this body and lattice.
2. *Reduction.* The exponents $\log\lvert L_{iv}(x)\rvert_v/\log\lvert x\rvert$ lie in a compact set. Liouville's inequality at $\ell$ uses the product formula for the values $L_{i\ell}(x) \neq 0$.
3. *Polynomial.* Count with @eq:dsub-count for the three forms at each place. Siegel's lemma is unchanged.
4. *Small, so zero.* A coefficient $r \neq 0$ of $G$ in $\mathbb{Z}[\frac1\ell]$ has $\lvert r\rvert_\infty\lvert r\rvert_\ell \geq 1$ by the product formula. The proof shows $\lvert r\rvert_\infty\lvert r\rvert_\ell < 1$.
5. *Heights and Roth's lemma.* The planes are rational, so @prop:dsub-dichotomy needs the dual forms at both places, and @thm:dsub-roth-lemma is unchanged.
6. *Davenport and duality.* Davenport's lemma changes the exponent $c_{kv}$ at the place where the first minimum is attained. The dual body uses the polar body at $\infty$ and the dual lattice at $\ell$.
:::

::: solution exr:dsub-one-lean
The proof of the first claim of @exr:dsub-one in Lean.

```lean
import Mathlib.Analysis.SpecialFunctions.Pow.Real

example (α δ : ℝ) (hα : α ≠ 0) (hδ : 0 < δ) :
    Set.Finite {x : ℤ | x ≠ 0 ∧ |α * x| < |(x : ℝ)| ^ (-δ)} := by
  obtain ⟨N, hN⟩ := exists_nat_gt (1 / |α|)
  apply (Set.finite_Icc (-(N : ℤ)) N).subset
  rintro x ⟨hx0, hx⟩
  have h1 : (1 : ℝ) ≤ |(x : ℝ)| := by
    rw [← Int.cast_abs]; exact_mod_cast Int.one_le_abs hx0
  have h2 : |(x : ℝ)| ^ (-δ) ≤ 1 :=
    Real.rpow_le_one_of_one_le_of_nonpos h1 (by linarith)
  have hpos : 0 < |α| := abs_pos.mpr hα
  have h3 : |(x : ℝ)| < 1 / |α| := by
    rw [lt_div_iff₀ hpos, mul_comm, ← abs_mul]; linarith
  have h4 : ((|x| : ℤ) : ℝ) < (N : ℤ) := by
    rw [Int.cast_abs]; push_cast; linarith
  obtain ⟨h5, h6⟩ := abs_lt.mp (by exact_mod_cast h4 : |x| < (N : ℤ))
  exact ⟨h5.le, h6.le⟩
```
:::
