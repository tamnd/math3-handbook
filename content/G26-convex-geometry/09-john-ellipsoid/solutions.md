---
title: Solutions
---

## Check yourself

::: answer chk:jhne-opening

1. The triangle is an affine image of $\Delta$, so by Section 9.1 its largest ellipse is its Steiner inellipse. The center is the centroid $(2/3, 2/3)$. The area is the part $\pi/(3\sqrt{3})$ of the area $2$ of the triangle, that is $2\pi/(3\sqrt{3}) \approx 1.2092$.
2. The rotation $R$ by $\pi/2$ maps the square onto itself, so it maps the largest ellipse $\mathcal{E}$ onto an ellipse in the square with the same area. By uniqueness $R\mathcal{E} = \mathcal{E}$. An ellipse that a rotation by $\pi/2$ keeps has equal axes, so it is a disc.
3. The first coordinates of the $u_i$ are $0$, $-\sqrt{3}/2$ and $\sqrt{3}/2$. So the sum is $0 + \frac{3}{4} + \frac{3}{4} = \frac{3}{2}$.
:::

::: answer chk:jhne-ellipsoid

1. The ellipse is $\{ x : x^T M x \le 1 \}$ with $M = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, so it is $AB$ with $A = M^{-1/2}$. The matrix $M$ has the eigenvalue $3/2$ on $(1, 1)$ and $1/2$ on $(1, -1)$. So $A$ has the eigenvalues $a = \sqrt{2/3}$ and $b = \sqrt{2}$ on these vectors, and $A = \frac{1}{2} \begin{pmatrix} a + b & a - b \\ a - b & a + b \end{pmatrix}$. The area is $\pi \det A = \pi a b = 2\pi/\sqrt{3}$.
2. Here $n = 2$. The left side is $\det(\operatorname{diag}(5, 5))^{1/2} = 5$, and the right side is $\sqrt{4} + \sqrt{4} = 4$. The inequality is strict, since $C$ is not a multiple of $A$.
3. The map $T = -I$ maps the square onto itself. By @eq:jhne-affine, $-\mathcal{E}_K = \mathcal{E}_K$, so the center $b$ satisfies $-b = b$.
:::

::: answer chk:jhne-john

1. The square contains $B$. A unit vector $u$ lies on the boundary of the square only if $\max(|u_1|, |u_2|) = 1$, so the contact points are $\pm e_1$ and $\pm e_2$.
2. The weights are $n/2^n = 1/2$. For $u = (\varepsilon_1, \varepsilon_2)/\sqrt{2}$ we have $u u^T = \frac{1}{2} \begin{pmatrix} 1 & \varepsilon_1 \varepsilon_2 \\ \varepsilon_1 \varepsilon_2 & 1 \end{pmatrix}$. Two of the four points have $\varepsilon_1 \varepsilon_2 = 1$ and two have $\varepsilon_1 \varepsilon_2 = -1$. So the sum of the four matrices is $2I$, and the weights $1/2$ give $I$. The four points add to $0$.
3. No. The body contains $B$, and its only contact points are $\pm e_1$: a unit vector $u$ on the boundary of $K$ has $|u_1| = 1$ or $|u_2| = 2$, and only $\pm e_1$ satisfy this. Each sum $\sum_i c_i u_i u_i^T$ of these points is a multiple of $e_1 e_1^T$, of rank $1$. So by @thm:jhne-john, $\mathcal{E}_K \ne B$. By @eq:jhne-affine with $T = \operatorname{diag}(1, 2)$, the John ellipse is $x^2 + y^2/4 \le 1$.
:::

::: answer chk:jhne-distance

1. With $T = \operatorname{diag}(1, 2)$ we have $K = T[-1, 1]^2$, so $\mathcal{E}_K = TB$ is the ellipse $x^2 + y^2/4 \le 1$. Then $K \subseteq \lambda TB$ holds if and only if $[-1, 1]^2 \subseteq \lambda B$, that is $\lambda \ge \sqrt{2}$.
2. The hexagon is made of six equilateral triangles with the height $1$, so its corners have the distance $2/\sqrt{3} \approx 1.1547$ from $0$. This is less than the bound $\sqrt{2} \approx 1.4142$ of @thm:jhne-bounds for symmetric bodies.
3. With $L = TK$ the map $T$ itself gives $L \subseteq TK \subseteq 1 \cdot L$. So $d(K, TK) = 1$.
:::

::: answer chk:jhne-brascamp-lieb

1. For $n = 1$ the $a_i$ are numbers, and the sets $I$ are the single indices. Both sides equal $\sum_i s_i a_i^2$.
2. Number the vectors $e_1, -e_1, e_2, -e_2$. The sets $I$ of size $2$ that contain $1$ are $\{1, 2\}$, $\{1, 3\}$ and $\{1, 4\}$, with $c_I = 1/4$. The determinant of $(e_1, -e_1)$ is $0$, and the other two have $\det(u_I)^2 = 1$. So the sum is $0 + \frac{1}{4} + \frac{1}{4} = \frac{1}{2} = c_1$, as @eq:jhne-exponent says.
3. Here $\langle x, u_i \rangle = x_i$, so the left side is $\int \prod_i f_i(x_i) \, dx$. By @thm:fub-tonelli this equals $\prod_i \int f_i$. So we even have equality for all $f_i$.
:::

::: answer chk:jhne-ratio

1. The disc $B$ has $\mathcal{E}_B = B$, so its ratio is $1$. The rectangle is a translate of $\operatorname{diag}(1, \frac{1}{2}) [-1, 1]^2$, so its largest ellipse has the half axes $1$ and $\frac{1}{2}$, with the area $\pi/2$ (@exr:jhne-rectangle). The ratio is $2/(\pi/2) = 4/\pi \approx 1.2732$.
2. For $n = 1$ the right side is $1 \cdot 2/1 = 2$. A convex body in $\mathbb{R}$ with $\mathcal{E}_K = B = [-1, 1]$ is $[-1, 1]$ itself, of length $2$.
3. The trace of $\sum_i c_i u_i u_i^T = I$ gives $\sum_i c_i = n$. So $\sum_i d_i = \frac{n+1}{n} \cdot n = n + 1$. This is also the trace of $\sum_i d_i v_i v_i^T = I$ in $\mathbb{R}^{n+1}$.
:::

::: answer chk:jhne-algorithm

1. With $q_1 = (0, 0, 1)$, $q_2 = (1, 0, 1)$, $q_3 = (0, 1, 1)$ and $\alpha_i = 1/3$,
$$ X = \frac{1}{3} \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 3 \end{pmatrix} , \qquad c = \Big( \frac{1}{3}, \frac{1}{3} \Big) , \qquad S = \frac{1}{9} \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix} . $$
Both determinants are $1/27$. Since $S^{-1} = 3 \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, @eq:jhne-lifted gives $\rho_i = 1 + 2 = 3$ for each corner. So $\rho = 3 = n + 1$.

2. For the corners $(\pm 1, \pm 1)$ with equal weights, $c = 0$ and $S = \frac{1}{4} \sum_i p_i p_i^T = I$. So $\rho_i = 1 + |p_i|^2 = 3 = n + 1$ for all $i$, and the test $\rho \le (1 + \varepsilon)(n + 1)$ holds at once. Each square is an affine image of this one, and an affine map changes no $\rho_i$.
3. The $n + 1$ vectors $q_i$ span $\mathbb{R}^{n+1}$, so the matrix $Q$ with the columns $q_i$ is invertible. Then $X = Q \operatorname{diag}(\alpha) Q^T$ and $X^{-1} = Q^{-T} \operatorname{diag}(1/\alpha) Q^{-1}$. Since $Q^{-1} q_i = e_i$, we get $\rho_i = 1/\alpha_i$. At the start $\alpha_i = 1/(n + 1)$, so all $\rho_i = n + 1$, and the method stops at once.
:::

## Exercises

::: solution exr:jhne-rectangle
Let $T = \operatorname{diag}(a, b)$. Then the rectangle is $T[-1, 1]^2$. By the example of the cube in Section 9.3, $\mathcal{E}_{[-1, 1]^2} = B$. So @eq:jhne-affine gives $\mathcal{E}_K = TB$, which is the ellipse $x^2/a^2 + y^2/b^2 \le 1$.
:::

::: solution exr:jhne-polygon
The polygon is $P = \{ x : \langle x, u_k \rangle \le 1 \text{ for all } k \}$. It contains $B$, and each $u_k$ lies on its boundary, so the $u_k$ are contact points. Let $\omega = e^{2\pi i/m}$. Since $\omega \ne 1$ and $\omega^m = 1$, $\sum_k \omega^k = 0$, and so $\sum_k u_k = 0$.

With $\theta_k = 2\pi k/m$ we have
$$ u_k u_k^T = \frac{1}{2} \begin{pmatrix} 1 + \cos 2\theta_k & \sin 2\theta_k \\ \sin 2\theta_k & 1 - \cos 2\theta_k \end{pmatrix} . $$
For $m \ge 3$ also $\omega^2 \ne 1$, so $\sum_k \omega^{2k} = 0$, and the sums of $\cos 2\theta_k$ and of $\sin 2\theta_k$ are $0$. Hence $\sum_k u_k u_k^T = \frac{m}{2} I$, and the weights $c_k = 2/m$ give a John decomposition. By @thm:jhne-john, $\mathcal{E}_P = B$, the unit disc.
:::

::: solution exr:jhne-trace

1. The image of $\sum_i c_i u_i u_i^T = I$ lies in the span of the $u_i$, so the $u_i$ span $\mathbb{R}^n$ and $m \ge n$. If $m = n$, the $u_i$ are a basis, and $\sum_i c_i u_i = 0$ with all $c_i > 0$ is impossible. So $m \ge n + 1$.
2. Section 9.3 shows $\sum_i c_i = n$ and $c_j \le 1$ from the second identity only. For $m = n$ this forces all $c_i = 1$. Then $1 = \sum_i \langle u_j, u_i \rangle^2 = 1 + \sum_{i \ne j} \langle u_j, u_i \rangle^2$, so $\langle u_j, u_i \rangle = 0$ for $i \ne j$, and the $u_i$ are orthonormal.
3. Let $w_i = \sqrt{c_i} (u_i, 1/\sqrt{n}) \in \mathbb{R}^{n+1}$, and let $W$ be the matrix with the columns $w_1, \dots, w_{n+1}$. Then
$$ W W^T = \sum_i w_i w_i^T = \begin{pmatrix} \sum_i c_i u_i u_i^T & \sum_i c_i u_i / \sqrt{n} \\ \sum_i c_i u_i^T / \sqrt{n} & \sum_i c_i / n \end{pmatrix} = I . $$
So the square matrix $W$ is orthogonal, and also $W^T W = I$, that is $\langle w_i, w_j \rangle = \delta_{ij}$. For $i = j$ this gives $c_i (1 + 1/n) = 1$, so $c_i = n/(n + 1)$. For $i \ne j$ it gives $\sqrt{c_i c_j} (\langle u_i, u_j \rangle + 1/n) = 0$, so $\langle u_i, u_j \rangle = -1/n$.
:::

::: solution exr:jhne-hexagon
The disc has $\mathcal{E}_B = B$, so its ratio is $1$. By @exr:jhne-polygon with $m = 6$, the regular hexagon $P$ around $B$ has $\mathcal{E}_P = B$, and the weights $2/6 = 1/3$ on the six points $u_k$ give a John decomposition. The hexagon is made of six triangles with the base $2/\sqrt{3}$ and the height $1$, so its area is $6/\sqrt{3} = 2\sqrt{3}$. The ratio is $2\sqrt{3}/\pi \approx 1.1027$. Every regular hexagon is an image of $P$ under a similarity, and so it has the same ratio.
:::

::: solution exr:jhne-half-disc
The reflection $(x, y) \mapsto (-x, y)$ maps $K$ onto itself. By @exr:jhne-symmetry it maps $\mathcal{E}_K$ onto itself. So $\mathcal{E}_K$ has its center on the $y$-axis and its axes parallel to the coordinate axes. This is why we look for an ellipse $E$ of the given form.

Let $E$ be the ellipse $x^2/a^2 + (y - b)^2/b^2 \le 1$ with $a^2 = 2/3$ and $b^2 = 2/9$, and let $(x, y)$ be a boundary point of $E$. Then $0 \le y \le 2b$ and $x^2 = a^2 - 3(y - b)^2$, since $a^2/b^2 = 3$. With $3b^2 = 2/3 = a^2$ this gives
$$ x^2 + y^2 = 6by - 2y^2 = 1 - 2 \Big( y - \frac{3b}{2} \Big)^2 \le 1 , $$
because $\frac{9}{2} b^2 = 1$. So the boundary of $E$ lies in $K$, and the convex hull $E$ of its boundary lies in $K$ too. The boundary of $E$ meets the base $y = 0$ only at $(0, 0)$, and it meets the arc only where $y = 3b/2 = 1/\sqrt{2}$, that is, at $x = \pm 1/\sqrt{2}$.

Let $T(x, y) = (x/a, (y - b)/b)$. Then $TE = B$, and $B \subseteq TK$. The three points above go to $(0, -1)$ and $(\pm \frac{1}{\sqrt{2} a}, \frac{1}{2}) = (\pm \frac{\sqrt{3}}{2}, \frac{1}{2})$. They lie on the boundary of $TK$, so they are contact points of $TK$. They are unit vectors at the angles $2\pi/3$ apart, so by Section 9.1 the weights $2/3$ give a John decomposition. By @thm:jhne-john, $\mathcal{E}_{TK} = B$, and by @eq:jhne-affine, $\mathcal{E}_K = T^{-1} B = E$.

The area of $E$ is $\pi a b = \pi \sqrt{2/3} \sqrt{2}/3 = 2\pi/(3\sqrt{3})$, and the area of $K$ is $\pi/2$. So the ellipse fills the part $4/(3\sqrt{3}) \approx 0.7698$ of $K$.
:::

::: solution exr:jhne-compute-khachiyan
The function `Khachiyan` of Section 9.7 gives the following results. The bound is $8 \cdot 3 \log 5 + 64 \cdot 3/\varepsilon$ from @thm:jhne-khachiyan.

| $\varepsilon$ | steps | center | area | bound |
| --- | --- | --- | --- | --- |
| $0.1$ | $2$ | $(2.0409, 1.6651)$ | $22.4379$ | $1959$ |
| $0.01$ | $118$ | $(2.2835, 1.6317)$ | $20.7815$ | $19239$ |
| $0.001$ | $1548$ | $(2.3150, 1.6241)$ | $20.6447$ | $192039$ |

The test `TestFive` in `examples/G26/john` prints these numbers. The counts of steps lie far below the bound. For $n = 2$ the theorem says that the area is at most $(1 + 3\varepsilon/2)$ times the least area. The ellipse of the method contains the points, so its area is at least the least area. With $\varepsilon = 0.001$ the least area lies in $[20.6447/1.0015, 20.6447] = [20.6138, 20.6447]$.

At $\varepsilon = 0.001$ the weights are $0.3083$, $0.1890$, $0.1881$, $0.3093$ and $0.0053$, so the point $(0, 2)$ gets a weight near $0$. Its value $\rho_5 \approx 2.6797$ stays below $n + 1 = 3$, while the other four values are near $3$. A step adds weight only to a point with $\rho_j = \rho > n + 1$, and it multiplies the other weights by $1 - \beta$. So the weight of $(0, 2)$ only falls. By @eq:jhne-lifted, $\rho_5 < 3$ means that $(0, 2)$ lies inside the final ellipse. In fact the least ellipse around the four other points has the area $20.6310$ and contains $(0, 2)$ in its interior. A run with $\varepsilon = 10^{-6}$ takes $1{,}773{,}818$ steps and gives this area, with the weight $0.0000$ on $(0, 2)$.
:::

::: solution exr:jhne-symmetry
By @eq:jhne-affine, $T \mathcal{E}_K = \mathcal{E}_{TK} = \mathcal{E}_K$.

If $K = -K$, take $T = -I$. Then $-\mathcal{E}_K = \mathcal{E}_K$, so the center $b$ of $\mathcal{E}_K$ satisfies $b = -b = 0$.

Let $K$ be a regular $m$-gon with the center $0$, and let $R$ be the rotation by $\theta = 2\pi/m$, so $0 < \theta < \pi$ and $RK = K$. Write $\mathcal{E}_K = AB + b$. The rotation maps the ellipse onto itself, so it fixes its center: $Rb = b$. Since $R$ fixes no vector except $0$, $b = 0$. Now $AB = \{ x : x^T M x \le 1 \}$ with $M = A^{-2}$, and $RAB = AB$ gives $R M R^T = M$, because a positive definite quadratic form is fixed by the set where it is at most $1$. If $Mv = \mu v$, then $M Rv = R M v = \mu Rv$. If $M$ had two different eigenvalues, each eigenspace would be a line that $R$ maps onto itself. Then $R$ would have a real eigenvector, which is false for $0 < \theta < \pi$. So $M = \mu I$, and $\mathcal{E}_K$ is a disc.
:::

::: solution exr:jhne-square-disc
With $T = I$ we have $B \subseteq [-1, 1]^2 \subseteq \sqrt{2} B$, so $d \le \sqrt{2}$.

Now let $B \subseteq TK \subseteq \lambda B$ for $K = [-1, 1]^2$ and an invertible linear map $T$. The set $TK$ is a parallelogram with the center $0$, so $TK = \{ x : |\langle x, a_1 \rangle| \le 1, \ |\langle x, a_2 \rangle| \le 1 \}$ for the rows $a_1, a_2$ of $T^{-1}$. Since $a_j/|a_j| \in B \subseteq TK$, we get $|a_j| \le 1$. The map with the rows $a_1, a_2$ maps $TK$ onto $[-1, 1]^2$, so by @thm:det-volume
$$ \operatorname{vol}(TK) = \frac{4}{|\det(a_1, a_2)|} \ge \frac{4}{|a_1| |a_2|} \ge 4 . $$
On the other side, the corners $\pm p$ and $\pm q$ of $TK$ lie in $\lambda B$. The parallelogram has the diagonals $2p$ and $2q$, so its area is $2 |\det(p, q)| \le 2 |p| |q| \le 2\lambda^2$. Hence $4 \le 2\lambda^2$, and $\lambda \ge \sqrt{2}$. So $d = \sqrt{2}$.
:::

::: solution exr:jhne-lean-cube
On paper this is the example of the cube in Section 9.3. In Lean the vector $e_i$ is `Pi.single i 1`, and $u u^T$ is `Matrix.vecMulVec u u`. The code below runs on our test machine with Mathlib.

```lean
import Mathlib

open Matrix

theorem cube_decomposition (n : ℕ) :
    (∑ i : Fin n, (1 / 2 : ℝ) • (vecMulVec (Pi.single i 1) (Pi.single i 1) +
      vecMulVec (-(Pi.single i 1 : Fin n → ℝ)) (-(Pi.single i 1)))
        : Matrix (Fin n) (Fin n) ℝ) = 1 ∧
    (∑ i : Fin n, (1 / 2 : ℝ) • ((Pi.single i 1 : Fin n → ℝ) + -(Pi.single i 1))) = 0 := by
  constructor
  · ext j k
    simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.add_apply, vecMulVec_apply,
      Pi.neg_apply, neg_mul_neg, smul_eq_mul]
    rw [Finset.sum_eq_single j]
    · by_cases h : j = k
      · subst h; norm_num
      · simp [h, Matrix.one_apply_ne h]
    · intro b _ hb
      simp [Pi.single_apply, Ne.symm hb]
    · simp
  · simp
```
:::

::: solution exr:jhne-holder
In $\mathbb{R}$ the unit vectors are $\pm 1$. Take all $u_i = 1$. Then $\sum_i c_i u_i u_i^T = \sum_i c_i = 1$, so @thm:jhne-brascamp-lieb with $n = 1$ gives $\int \prod_i f_i^{c_i} \le \prod_i (\int f_i)^{c_i}$ for integrable $f_i \ge 0$.

For Hölder's inequality, if one of $\|g\|_p$ and $\|h\|_q$ is $0$, then $gh = 0$ almost everywhere and both sides are $0$. If not, we may assume that both are finite. Let $f_1 = |g|^p$, $f_2 = |h|^q$, $c_1 = 1/p$ and $c_2 = 1/q$. Then $f_1^{c_1} f_2^{c_2} = |gh|$, and the inequality gives $\int |gh| \le (\int |g|^p)^{1/p} (\int |h|^q)^{1/q} = \|g\|_p \|h\|_q$.
:::

::: solution exr:jhne-three-directions
Let $u_1, u_2, u_3$ be unit vectors in $\mathbb{R}^2$ at the angles $2\pi/3$ apart, with $c_i = 2/3$. By Section 9.1, $\sum_i c_i u_i u_i^T = I$ and $u_1 + u_2 + u_3 = 0$. So $\langle x, u_3 \rangle = -\langle x, u_1 \rangle - \langle x, u_2 \rangle$.

We may assume that the three norms are finite. Let $f_1 = F^{3/2}$, $f_2 = G^{3/2}$ and $f_3(r) = H(-r)^{3/2}$, so $f_i^{c_i} = f_i^{2/3}$ gives back $F$, $G$ and $H(-\,\cdot)$. By @thm:jhne-brascamp-lieb,
$$ \int_{\mathbb{R}^2} F(\langle x, u_1 \rangle) G(\langle x, u_2 \rangle) H(\langle x, u_1 \rangle + \langle x, u_2 \rangle) \, dx \le \|F\|_{3/2} \|G\|_{3/2} \|H\|_{3/2} . $$
The linear map $x \mapsto (\langle x, u_1 \rangle, \langle x, u_2 \rangle)$ has the determinant $\pm \sin(2\pi/3) = \pm \sqrt{3}/2$. By @thm:cvar-linear the left side is $\frac{2}{\sqrt{3}} \int \int F(s) G(t) H(s + t) \, ds \, dt$. This gives the inequality.

For $f_i(t) = e^{-\pi t^2}$ the theorem gives equality. Then $F = G = H = e^{-(2\pi/3) t^2}$, and these Gaussian functions give equality.
:::

::: solution exr:jhne-cross-lowner
All points of $C$ satisfy $|x| \le \sum_i |x_i| \le 1$, so $C \subseteq B$. The $2n$ unit vectors $\pm e_i$ lie in $C$, and with the weights $1/2$ they form a John decomposition, as for the cube in Section 9.3. By @prop:jhne-lowner-test, $B$ is the Löwner ellipsoid of $C$.

The cross-polytope $P$ of Section 9.3 is $\sqrt{n} C$ and has $\mathcal{E}_P = B$. By @eq:jhne-affine with $T = n^{-1/2} I$, $\mathcal{E}_C = n^{-1/2} B$.
:::

::: solution exr:jhne-few-points

1. By @thm:jhne-john there are weights $a_j, b_j \ge 0$ on the contact points $u_j$ and $-u_j$ with $\sum_j (a_j + b_j) u_j u_j^T = I$. Let $c_j = a_j + b_j$. If some $c_j = 0$, the sum has fewer than $n$ terms and rank less than $n$, which is false. So $\sum_{j=1}^n c_j u_j u_j^T = I$ with all $c_j > 0$, and part 2 of @exr:jhne-trace shows that the $u_j$ are orthonormal. By @lem:jhne-contact, $|\langle x, u_j \rangle| \le 1$ for $x \in K$ and all $j$, that is $U^T x \in [-1, 1]^n$. So $K \subseteq U[-1, 1]^n$.
2. By @exr:jhne-polygon the hexagon has the six contact points $u_k$ at the angles $k\pi/3$, so it has three pairs $\pm u_0$, $\pm u_1$, $\pm u_2$. A decomposition with two pairs uses at most two directions. As in part 1 the weights of each pair add to $c_j > 0$, so $c_j u_j u_j^T + c_l u_l u_l^T = I$, and the same argument shows $\langle u_j, u_l \rangle = 0$. But any two of $u_0, u_1, u_2$ make the angle $\pi/3$ or $2\pi/3$. So two pairs are not enough, and a decomposition needs all three.
:::

::: solution exr:jhne-polar-ellipsoids
For $|z| \le 1$ and a symmetric $A$, $\langle Az, y \rangle = \langle z, Ay \rangle$, with the largest value $|Ay|$. So $y \in (AB)^\circ$ if and only if $|Ay| \le 1$, that is $y \in A^{-1} B$.

Next we show that for a centered ellipsoid $E$, $E \subseteq K$ holds if and only if $K^\circ \subseteq E^\circ$. If $E \subseteq K$ and $y \in K^\circ$, then $\langle x, y \rangle \le 1$ for $x \in E$, so $y \in E^\circ$. Conversely, let $K^\circ \subseteq E^\circ$ and suppose that $x \in E \setminus K$. By @thm:cvxh-separation there is $y$ with $\langle x, y \rangle > h_K(y)$. Since $0$ is an interior point of $K$, $h_K(y) > 0$. Then $y' = y/h_K(y)$ lies in $K^\circ$, and $\langle x, y' \rangle > 1$, so $y' \notin E^\circ$. This is false, so $E \subseteq K$.

Let $K = -K$. If $rB \subseteq K \subseteq RB$, then $R^{-1} B \subseteq K^\circ \subseteq r^{-1} B$, and $K^\circ$ is closed and convex, so it is a convex body with $0$ in its interior. Also $K^\circ = -K^\circ$. By @cor:jhne-lowner and uniqueness, the Löwner ellipsoid of $K^\circ$ is centered, and $\mathcal{E}_K$ is centered too. Each centered ellipsoid is $AB$ with $A$ positive definite. By the two steps above, $AB \subseteq K$ if and only if $K^\circ \subseteq A^{-1} B$. The volume of $AB$ is $\kappa_n \det A$, and the volume of $A^{-1} B$ is $\kappa_n / \det A$. So $AB$ is the largest centered ellipsoid in $K$ exactly when $A^{-1} B$ is the least centered ellipsoid around $K^\circ$. Hence the Löwner ellipsoid of $K^\circ$ is $(\mathcal{E}_K)^\circ$.
:::

::: solution exr:jhne-gaussian-equality

1. The trace of $\sum_i c_i u_i u_i^T = I$ gives $\sum_i c_i = n$. By @thm:cvar-linear and @prop:cvar-gaussian, $\int_{\mathbb{R}} e^{-\lambda t^2} \, dt = \sqrt{\pi/\lambda}$, and so the right side is $(\pi/\lambda)^{n/2}$. Since $\sum_i c_i \langle x, u_i \rangle^2 = |x|^2$, the left side is $\int e^{-\lambda |x|^2} \, dx = (\pi/\lambda)^{n/2}$ too.
2. Each $f_i$ has the integral $1$, so the right side is $1$. Let $z_0 = \sum_i c_i a_i u_i$. Since $\sum_i c_i \langle x, u_i \rangle u_i = x$,
$$ \sum_i c_i (\langle x, u_i \rangle - a_i)^2 = |x|^2 - 2 \langle x, z_0 \rangle + \sum_i c_i a_i^2 = |x - z_0|^2 + D , $$
with $D = \sum_i c_i a_i^2 - |z_0|^2$. A translation does not change the integral, so the left side is $e^{-\pi D}$. The same identity at $x = z_0$ gives $D = \sum_i c_i (a_i - \langle z_0, u_i \rangle)^2 \ge 0$. So equality holds if and only if $D = 0$, that is $a_i = \langle z_0, u_i \rangle$ for all $i$. Conversely, if $a_i = \langle z, u_i \rangle$ for all $i$, then $z_0 = \sum_i c_i \langle z, u_i \rangle u_i = z$, and $D = 0$.
:::

::: solution exr:jhne-cube-section
Let $Q = [-1/2, 1/2]^n$, let $y_i = \langle y, e_i \rangle$, and let $J = \{ i : Pe_i \ne 0 \}$. For $x \in H$ we have $\langle x, e_i \rangle = \langle Px, e_i \rangle = \langle x, Pe_i \rangle$. If $i \notin J$, the condition $|\langle x + y, e_i \rangle| \le 1/2$ reads $|y_i| \le 1/2$ and does not depend on $x$. For $i \in J$ it reads $\langle x, u_i \rangle \in I_i$, for an interval $I_i$ of length $1/|Pe_i| = c_i^{-1/2}$.

Choose an orthonormal basis of $H$, so that $H$ becomes $\mathbb{R}^k$. On $H$,
$$ \sum_{i \in J} c_i u_i u_i^T = \sum_i Pe_i (Pe_i)^T = P \Big( \sum_i e_i e_i^T \Big) P = P , $$
which is the identity of $H$. A translation does not change the $k$-dimensional volume, so by @thm:jhne-brascamp-lieb in $H$ with the indicator functions $f_i$ of $I_i$,
$$ \operatorname{vol}_k\big( (H + y) \cap Q \big) \le \int_H \prod_{i \in J} f_i(\langle x, u_i \rangle)^{c_i} \, dx \le \prod_{i \in J} c_i^{-c_i/2} . $$
The trace gives $\sum_{i \in J} c_i = \operatorname{tr} P = k$. The weighted inequality of the means from the proof of @lem:jhne-determinant, with the weights $c_i/k$ and the numbers $1/c_i$, gives
$$ \prod_{i \in J} \Big( \frac{1}{c_i} \Big)^{c_i/k} \le \sum_{i \in J} \frac{c_i}{k} \cdot \frac{1}{c_i} = \frac{|J|}{k} \le \frac{n}{k} . $$
Raise this to the power $k/2$: $\prod_{i \in J} c_i^{-c_i/2} \le (n/k)^{k/2}$.
:::

::: solution exr:jhne-near-simplex
Let $u_i$ and $c_i$ be a John decomposition with contact points of $K$, given by @thm:jhne-john. Then $\sum_i c_i = 2$.

1. Suppose that an open arc of length $2a > 2\pi/3$ misses all $u_i$. After a rotation its middle point is $-e_1$. Then each $u_i = (\cos \theta_i, \sin \theta_i)$ has $|\theta_i - \pi| \ge a$, so $x_i = \cos \theta_i \ge -\cos a$. Let $q(x) = (x + \cos a)(1 - x)$, which is $\ge 0$ on $[-\cos a, 1]$. The identities give $\sum_i c_i x_i = 0$ and $\sum_i c_i x_i^2 = \langle e_1, e_1 \rangle = 1$. Hence
$$ 0 \le \sum_i c_i q(x_i) = (1 - \cos a) \sum_i c_i x_i - \sum_i c_i x_i^2 + \cos a \sum_i c_i = 2 \cos a - 1 . $$
But $a > \pi/3$ gives $\cos a < 1/2$, which is a contradiction.

2. Order the distinct points $u_1, \dots, u_m$ by their angles, and let $\varphi_1, \dots, \varphi_m > 0$ be the gaps between neighbours, with the sum $2\pi$. By part 1, each $\varphi_j \le 2\pi/3$. By @lem:jhne-contact, $K \subseteq Q = \{ x : \langle x, u_i \rangle \le 1 \text{ for all } i \}$. Since all gaps are less than $\pi$, $Q$ is the polygon whose edges touch $B$ at the $u_j$. The segments from $0$ to the $u_j$ and to the corners cut $Q$ into $m$ kites. The kite at a gap $\varphi$ consists of two right triangles with the legs $1$ and $\tan(\varphi/2)$, so its area is $\tan(\varphi/2)$. The function $\tan(\varphi/2)$ is strictly convex on $[0, \pi)$, so it lies below its chord on $[0, 2\pi/3]$: $\tan(\varphi/2) \le \frac{3\sqrt{3}}{2\pi} \varphi$, with equality only at the two ends. Hence
$$ \operatorname{vol}(K) \le \operatorname{vol}(Q) = \sum_j \tan \frac{\varphi_j}{2} \le \frac{3\sqrt{3}}{2\pi} \sum_j \varphi_j = 3\sqrt{3} . $$
If $\operatorname{vol}(K) = 3\sqrt{3}$, then all gaps equal $2\pi/3$, so $m = 3$, and $Q$ is a regular triangle around $B$, a rotation $RP$. Also $\operatorname{vol}(Q \setminus K) = 0$. If a point $x \in Q$ were not in $K$, a disc around $x$ would miss the closed set $K$ and meet the interior of $Q$ in an open set of positive area. So $K = Q = RP$. Conversely, $\operatorname{vol}(P) = 3\sqrt{3}$ by @eq:jhne-simplex-volume.

3. Suppose that the claim fails for some $\varepsilon > 0$. Then there are bodies $K_j$ with $\mathcal{E}_{K_j} = B$, $\operatorname{vol}(K_j) \to 3\sqrt{3}$, and $d_H(K_j, RP) > \varepsilon$ for all rotations $R$. By @thm:jhne-bounds, $K_j \subseteq 2B$. By @thm:cbod-blaschke a subsequence converges to a convex body $K$, and by @prop:cbod-volume, $\operatorname{vol}(K) = 3\sqrt{3}$. Each point of $B$ lies in all $K_j$, so $B \subseteq K$.

We show that $\mathcal{E}_K = B$. Suppose that an ellipsoid $E' \subseteq K$ has $\operatorname{vol}(E') > \pi$. Shrink it a little toward its center to an ellipsoid $E''$ with $\operatorname{vol}(E'') > \pi$ and $E'' + rB \subseteq E'$ for some $r > 0$. Take $j$ with $d_H(K_j, K) < r$. If a point $x \in E''$ were not in $K_j$, @thm:cvxh-separation would give a unit vector $u$ with $\langle x, u \rangle > h_{K_j}(u)$. Then $x + ru \in K$ gives $h_K(u) \ge \langle x, u \rangle + r > h_{K_j}(u) + r$. This contradicts @prop:cbod-metric. So $E'' \subseteq K_j$, which contradicts $\mathcal{E}_{K_j} = B$. Hence no ellipsoid in $K$ is larger than $B$, and by uniqueness $\mathcal{E}_K = B$.

Part 2 now gives $K = RP$ for a rotation $R$. But $d_H(K_j, RP) > \varepsilon$ for all $j$ of the subsequence, while $K_j \to K$. This is the contradiction.
:::

::: solution exr:jhne-barthe-reverse
Let $f_i$ be positive and continuous on an open interval $J_i$, $0$ outside $J_i$, with $\int f_i = 1$. Then the right side is $1$. Let $G$ and $F_i$ be as in step 1 of the proof of @thm:jhne-brascamp-lieb, and let $S_i = F_i^{-1} \circ G$. This is a $C^1$ bijection from $\mathbb{R}$ onto $J_i$ with $S_i' > 0$. Differentiating $F_i(S_i(s)) = G(s)$ gives
$$ f_i(S_i(s)) \, S_i'(s) = e^{-\pi s^2} . $$
Let $\Psi(y) = \sum_i c_i S_i(\langle y, u_i \rangle) u_i$ for $y \in \mathbb{R}^n$. Then $D\Psi(y) = \sum_i c_i S_i'(\langle y, u_i \rangle) u_i u_i^T$. As for $\Phi$ in step 1, $D\Psi(y)$ is positive definite, $\Psi$ is injective, and $\Psi$ is a $C^1$ bijection of $\mathbb{R}^n$ onto an open set with a $C^1$ inverse. Part 1 of @lem:jhne-determinant gives $\det D\Psi(y) \ge \prod_i S_i'(\langle y, u_i \rangle)^{c_i}$.

Let $h$ be the integrand on the left. The point $\Psi(y)$ has the form $\sum_i c_i \theta_i u_i$ with $\theta_i = S_i(\langle y, u_i \rangle)$, so
$$ h(\Psi(y)) \det D\Psi(y) \ge \prod_i \big( f_i(S_i(\langle y, u_i \rangle)) \, S_i'(\langle y, u_i \rangle) \big)^{c_i} = e^{-\pi \sum_i c_i \langle y, u_i \rangle^2} = e^{-\pi |y|^2} . $$
Now let $g \ge h$ be measurable. By part 2 of @thm:cvar-change-of-variables,
$$ \int_{\mathbb{R}^n} g \ge \int_{\Psi(\mathbb{R}^n)} g = \int_{\mathbb{R}^n} g(\Psi(y)) \det D\Psi(y) \, dy \ge \int_{\mathbb{R}^n} e^{-\pi |y|^2} \, dy = 1 . $$
The infimum over all such $g$ is the outer integral, so the left side is at least $1$.
:::
