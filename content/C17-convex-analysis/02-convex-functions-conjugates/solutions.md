---
title: Solutions
---

## Check yourself

::: answer chk:lcvf-opening
The computation of @eq:lcvf-opening-square with $n$ replaced by $a_n$ gives $h^*(y) = \sum_n y_n^2 / (4 a_n)$. For $a_n = 2^{-n}$ we get $h(x) \le \frac12 \lVert x \rVert^2$, so $h$ is finite everywhere, and it is continuous as a bounded quadratic form. The conjugate $h^*(y) = \sum_n 2^n y_n^2 / 4$ is finite on the subspace where $\sum_n 2^n y_n^2 < \infty$. This subspace is dense and has no interior point: the argument of @sec:lcvf-opening works with $w_n = 2^{-n/2}$. If $h^*$ were continuous at a point where it is finite, it would be bounded near that point, and its domain would contain a ball. So $h^*$ is continuous at no point where it is finite.
:::

::: answer chk:lcvf-lsc
(a) $\operatorname{cl} f(x) = x$ on $[0, 1]$ and $+\infty$ elsewhere. (b) Yes. It is convex and proper, and at $0$ it is lower semicontinuous because $g(x) \to +\infty$ as $x \to 0$. (c) No. Its sublevel sets $\{ f \le r \} = (0, 1]$ are not closed.
:::

::: answer chk:lcvf-continuity
(a) Take $x = x_0 = 0$ in the proof. Step 1 gives $f \le 1$ on $B(0, 2r)$ with $r = \frac12$. Step 2 gives $K = \max(1, \lvert 2 f(0) - 1 \rvert) = 1$. So $2K/r = 4$ is a Lipschitz constant on $B(0, \frac12)$. (b) The step with Baire. Here $E_n = n C$ is closed, and the sets $E_n$ cover $c_{00}$, but none of them contains a ball. The space $c_{00}$ is not complete, so the Baire category theorem does not apply.
:::

::: answer chk:lcvf-conjugate
(a) From $(3 x^2)^* = \frac{1}{12} y^2$, rule 1 gives the conjugate $\frac{1}{12} y^2 + y$ of $3 (x - 1)^2$. Rule 2 with $b = 2$ gives $f^*(y) = \frac{1}{12} (y - 2)^2 + y - 2$. This equals $\frac{1}{12} (y + 4)^2 - 3$, which you also get from $f(x) = 3 x^2 - 4 x + 3$ directly. (b) $\sigma_C(y) = 2y$ for $y \ge 0$ and $-y$ for $y < 0$. At $x = 0$, $\sup_y (-\sigma_C(y)) = 0 = \iota_C(0)$. At $x = 3$, the values $3y - 2y = y$ for $y > 0$ are not bounded, so $\sigma_C^*(3) = +\infty = \iota_C(3)$.
:::

::: answer chk:lcvf-infimal-convolution
(a) The function $\frac12 u^2 + \frac12 (x - u)^2$ is smallest at $u = \frac12 x$, with the value $\frac14 x^2$. Through the conjugates: $f^* + f^* = y^2$, and its conjugate is $\frac14 x^2$. The function $f \mathbin{\square} f$ is finite and convex, so it equals its biconjugate. (b) $\sigma_C(y) = \max(y, 0)$, and $\sup_{\lvert y \rvert \le 1} (3y - \max(y, 0))$ is reached at $y = 1$, with the value $2$.
:::

::: answer chk:lcvf-recession
(a) $f_\infty(u) = \lvert u \rvert + 2u$, that is, $3u$ for $u \ge 0$ and $u$ for $u < 0$. Since $f_\infty(-1) = -1 < 0$, the function is not bounded below, and it is not coercive. (b) $f_\infty(u) = +\infty$ for $u \ne 0$ and $f_\infty(0) = 0$. The conjugate $\frac14 (y_1^2 + y_2^2)$ is finite on $\mathbb{R}^2$, and $\sigma_{\mathbb{R}^2}$ is also $\iota_{\{0\}}$.
:::

::: answer chk:lcvf-strong-smooth
(a) $f^*(y) = \sup_{x \ge 0} (xy - \frac12 x^2)$ is $\frac12 y^2$ for $y \ge 0$ and $0$ for $y < 0$, that is, $\frac12 (y_+)^2$. Its derivative $y_+$ has the Lipschitz constant $1$. This fits the theorem, since $f - \frac12 x^2 = \iota_{[0, \infty)}$ is convex. (b) $\nabla f(x) = (x_1, 3 x_2)$, so $L = 3$. With $d = x - y$ the left side is $d_1^2 + 3 d_2^2$, and the right side is $\frac13 (d_1^2 + 9 d_2^2) = \frac13 d_1^2 + 3 d_2^2$, which is not larger.
:::

::: answer chk:lcvf-integral
(a) $\varphi_0^* = \frac12 \lvert \eta \rvert^2$, so $(I_\varphi)^*(v) = \frac12 \lVert v \rVert^2$. This is the row $p = 2$ of the table. (b) $\varphi_0^* = \iota_{[-1, 1]}$. So $(I_\varphi)^*(v)$ is $0$ when $\lvert v \rvert \le 1$ almost everywhere, and $+\infty$ when $\lvert v \rvert > 1$ on a set of positive measure. This is the indicator of the unit ball of $L^\infty$, the dual ball for the norm of $L^1$.
:::

## Exercises

::: solution exr:lcvf-six-functions
(1), (2) and (4) are in $\Gamma_0(\mathbb{R})$. The function (3) is not lower semicontinuous at $0$, and (5) is not convex. The function (6) is lower semicontinuous, but it is not proper. It is not convex either: by @prop:lcvf-improper a lower semicontinuous convex function with the value $-\infty$ has no finite value.
:::

::: solution exr:lcvf-three-conjugates
$\lvert x \rvert^* = \iota_{[-1, 1]}$, the case $X = \mathbb{R}$ of the table. For $g(x) = \max(x, 0)$ and $0 \le y \le 1$ we have $xy - g(x) \le 0$, with equality at $x = 0$. For $y > 1$ let $x \to \infty$, and for $y < 0$ let $x \to -\infty$. So $g^* = \iota_{[0, 1]}$. Last, $\iota_{[a, b]}^*(y) = \max(ay, by)$, which is $by$ for $y \ge 0$ and $ay$ for $y < 0$.
:::

::: solution exr:lcvf-closure-interval
$\operatorname{cl} f(x) = 1 + x$ on $[0, 1]$ and $+\infty$ elsewhere, by @eq:lcvf-closure. This function is convex and in $\Gamma_0(\mathbb{R})$, and it has the affine minorant $0$. So @cor:lcvf-closed-hull gives $f^{**} = \overline{\operatorname{co}} f = \operatorname{cl} f$.
:::

::: solution exr:lcvf-inf-conv-point
In @eq:lcvf-inf-conv the term $\iota_{\{a\}}(x - u)$ is finite only for $u = x - a$, so $(f \mathbin{\square} \iota_{\{a\}})(x) = f(x - a)$. The case $a = 0$ is the first identity. For proper $f$ the theorem gives the conjugate $f^*(y) + \sigma_{\{a\}}(y) = f^*(y) + \langle a, y \rangle$, which is rule 1.
:::

::: solution exr:lcvf-recession-abs
$f(x) = 2x$ for $x \ge 0$ and $0$ for $x < 0$. So $f_\infty(u) = 2u$ for $u \ge 0$ and $0$ for $u < 0$. This is the support function of $[0, 2]$, and indeed $f^* = \iota_{[0, 2]}$. Since $f_\infty(-1) = 0$, the sublevel sets $(-\infty, r/2]$ with $r \ge 0$ are not bounded.
:::

::: solution exr:lcvf-least-squares
Let $g(z) = \frac12 \lVert z - b \rVert^2$. Since $\frac12 \lVert \cdot \rVert^2$ is its own conjugate, rule 1 gives $g^*(w) = \frac12 \lVert w \rVert^2 + \langle b, w \rangle$. For a bounded bijection $A$, rule 5 with $A^\top = A^*$ gives $f^*(y) = \frac12 \lVert (A^*)^{-1} y \rVert^2 + \langle A^{-1} b, y \rangle$.

For $A = P$ write $x = m + z$ with $m \in M$ and $z \in M^\perp$. If $y \notin M$, then $y$ has a part $y' \ne 0$ in $M^\perp$, and $x = t y'$ gives $\langle x, y \rangle - f(x) = t \lVert y' \rVert^2 - f(0) \to \infty$. So $f^*(y) = +\infty$. Let $y \in M$. Then $\langle x, y \rangle = \langle m, y \rangle$, and $\lVert m - b \rVert^2 = \lVert m - P b \rVert^2 + \lVert b - P b \rVert^2$. The supremum of $\langle m, y \rangle - \frac12 \lVert m - P b \rVert^2$ over $m \in M$ is reached at $m = P b + y$. So $f^*(y) = \frac12 \lVert y \rVert^2 + \langle b, y \rangle - \frac12 \lVert b - P b \rVert^2$ for $y \in M$.
:::

::: solution exr:lcvf-norm-function
For $t > 0$ the supremum of $\langle x, y \rangle$ over $\lVert x \rVert = t$ is $t \lVert y \rVert_*$, as in row 3 of the table. So $f^*(y) = \sup_{t \ge 0} (t \lVert y \rVert_* - \varphi(t))$. Since $\varphi$ is even, $t s - \varphi(t) \le \lvert t \rvert \lvert s \rvert - \varphi(\lvert t \rvert)$, with equality when $t$ has the sign of $s$. So $\varphi^*(s) = \sup_{t \ge 0} (t \lvert s \rvert - \varphi(t))$, and $f^*(y) = \varphi^*(\lVert y \rVert_*)$.
:::

::: solution exr:lcvf-parallel-sum
Let $f = \frac12 \langle A \cdot, \cdot \rangle$ and $g = \frac12 \langle B \cdot, \cdot \rangle$. The table gives $f^* + g^* = \frac12 \langle (A^{-1} + B^{-1}) y, y \rangle$, and @thm:lcvf-inf-conv-conjugate says that this is $(f \mathbin{\square} g)^*$. The function $f \mathbin{\square} g$ is convex, it is $\ge 0$, and it is $\le f(x) + g(0)$, so it is finite and continuous on $\mathbb{R}^n$. By @thm:lcvf-fenchel-moreau, $f \mathbin{\square} g = (f^* + g^*)^*$. The matrix $A^{-1} + B^{-1}$ is positive definite, and the table gives the claim.
:::

::: solution exr:lcvf-c00
Each partial sum $\sum_{n \le N} n \lvert x_n \rvert$ is convex and continuous, since $\lvert x_n \rvert \le \lVert x \rVert$. The function $f$ is their supremum, so it is convex and lower semicontinuous, and it is finite on finite sequences. The points $z_k = e_k / k$ tend to $0$, and $f(z_k) = 1 \ne f(0)$. So $f$ is not continuous at $0$. All the hypotheses of @thm:lcvf-core hold except completeness.
:::

::: solution exr:lcvf-lipschitz-x2
Let $x \ge 0$. The function $u^2 + L \lvert x - u \rvert$ is smallest at $u = x$ when $x \le \frac{L}{2}$, and at $u = \frac{L}{2}$ otherwise. So $h(x) = x^2$ for $\lvert x \rvert \le \frac{L}{2}$ and $h(x) = L \lvert x \rvert - \frac{L^2}{4}$ for $\lvert x \rvert > \frac{L}{2}$. Through the conjugates, $h^* = \frac14 y^2 + \iota_{[-L, L]}$. The function $h$ is finite and convex, so $h(x) = \sup_{\lvert y \rvert \le L} (xy - \frac14 y^2)$. The best $y$ is $2x$ when $\lvert 2x \rvert \le L$ and $L \operatorname{sign} x$ otherwise, which gives the same $h$.
:::

::: solution exr:lcvf-grid
The errors are $3.375 \times 10^{-3}$, $8.796 \times 10^{-4}$, $2.270 \times 10^{-4}$ and $5.540 \times 10^{-5}$. Each halving of $h$ divides the error by $3.84$, $3.87$ and $4.10$, close to $4$, so $k = 2$. For the bound, let $\lvert s \rvert \le 1$. The maximizer of $sx - f(x)$ is $x^* = \operatorname{sign}(s) \lvert s \rvert^{1/3}$, and $\lvert x^* \rvert \le 1$. The grid has a point $x_i$ with $\lvert x_i - x^* \rvert \le \frac{h}{2}$. The discrete conjugate $g$ satisfies
$$ 0 \le f^*(s) - g(s) \le f(x_i) - f(x^*) - f'(x^*) (x_i - x^*) \le \frac12 \max f'' \cdot \frac{h^2}{4} , $$
with the maximum of $f''(\xi) = 3 \xi^2$ over $\lvert \xi \rvert \le 1 + \frac{h}{2}$. So the error is at most $\frac38 (1 + \frac{h}{2})^2 h^2$. Here $f'(x^*) = s$ was used.
:::

::: solution exr:lcvf-max-eigenvalue
For a unit vector $v$ the matrix $v v^\top$ lies in $C$, and $\langle X, v v^\top \rangle = v^\top X v$. Each $Y \in C$ is $\sum_i \mu_i v_i v_i^\top$ with orthonormal $v_i$, $\mu_i \ge 0$ and $\sum_i \mu_i = 1$, so $\langle X, Y \rangle = \sum_i \mu_i v_i^\top X v_i \le \lambda_{\max}(X)$. With the Rayleigh quotient, $\lambda_{\max} = \sigma_C$. The set $C$ is nonempty, closed and convex, so the first row of the table gives $\lambda_{\max}^* = \sigma_C^* = \iota_C$.
:::

::: solution exr:lcvf-composition
The function $h$ is convex, since its strict epigraph is the image of $\operatorname{epi}_s g^*$ under the linear map $(w, s) \mapsto (A^\top w, s)$. Its conjugate is
$$ h^*(x) = \sup_{w \in W} \big( \langle x, A^\top w \rangle - g^*(w) \big) = \sup_{w \in W} \big( \langle A x, w \rangle - g^*(w) \big) = g(A x) , $$
by @thm:lcvf-fenchel-moreau. So $h(y) \ge \langle x_0, y \rangle - g(A x_0)$, a continuous affine minorant. By @cor:lcvf-closed-hull, $(g \circ A)^* = h^{**} = \overline{\operatorname{co}} \, h$. Since $h$ is convex, this is $\operatorname{cl} h$, as in the proof of @cor:lcvf-sum-conjugate.

For an example let $X = Y = \mathbb{R}$, $Z = W = \mathbb{R}^2$, $A x = (x, 0)$ and $A^\top w = w_1$. Let $E = \{ w : w_1 > 0 , \ w_1 w_2 \ge 1 \}$, closed and convex, and $g = \sigma_E$. Then $g^* = \iota_E$, and $h$ is $0$ on $(0, \infty)$ and $+\infty$ on $(-\infty, 0]$. It is not lower semicontinuous at $0$. Here $g(A x) = \sup_{w \in E} x w_1$ is $0$ for $x \le 0$ and $+\infty$ for $x > 0$. So $(g \circ A)^* = \iota_{[0, \infty)} = \operatorname{cl} h$.
:::

::: solution exr:lcvf-line-coercive
$f(x + t u) = f(x) + 2 t \sum_n x_n u_n / n^2 + t^2 \sum_n u_n^2 / n^2$, and the last coefficient is positive for $u \ne 0$. So $f(x + t u) \to \infty$. But $f(n e_n) = 1$ and $\lVert n e_n \rVert = n$, so the sublevel set $\{ f \le 1 \}$ is not bounded. With $a_n = 1/n^2$ in @chk:lcvf-opening, $f^*(y) = \sum_n n^2 y_n^2 / 4$. The direction $d_n = 1/n$ lies in $\ell^2$, and $f^*(t d) = +\infty$ for every $t \ne 0$.
:::

::: solution exr:lcvf-weak-lsc-integral
This is (H1) with $m = 1$ and $p = 1$. Part 2 of @thm:lcvf-integral-conjugate gives $I_\varphi \in \Gamma_0(L^1)$, and @prop:lcvf-weak-lsc makes it weakly lower semicontinuous. For the second claim, $u \mapsto -\lVert u \rVert^2$ is continuous on $L^2(0, 1)$. The functions $u_k(\omega) = \sqrt2 \sin(2 \pi k \omega)$ are orthonormal, so $u_k \to 0$ weakly by Bessel's inequality. Yet $-\lVert u_k \rVert^2 = -1$ for all $k$, which is below the value $0$ at the limit.
:::

::: solution exr:lcvf-both-strong
By @thm:lcvf-strong-smooth for $f^*$, the function $f = f^{**}$ is Fréchet differentiable with the Lipschitz constant $\frac{1}{\nu}$ for $\nabla f$. The convex function $g = f - \frac{\mu}{2} \lVert \cdot \rVert^2$ has $g(w) \ge g(y) + \langle \nabla g(y), w - y \rangle$. Expanding gives
$$ f(w) \ge f(y) + \langle \nabla f(y), w - y \rangle + \frac{\mu}{2} \lVert w - y \rVert^2 . $$
The descent lemma, from the converse part of the proof of @thm:lcvf-strong-smooth, gives the same with $\le$ and $\frac{1}{2\nu}$ in place of $\frac{\mu}{2}$. So $\mu \le \frac{1}{\nu}$, using some $w \ne y$. If $\mu \nu = 1$, both bounds are equal. With $y = 0$ we get $f(w) = f(0) + \langle \nabla f(0), w \rangle + \frac{\mu}{2} \lVert w \rVert^2$. Conversely, this $f$ has $f^*(y) = \frac{1}{2\mu} \lVert y - b \rVert^2 - c$, which is $\frac{1}{\mu}$-strongly convex.
:::

::: solution exr:lcvf-self-conjugate
If $f \equiv +\infty$, then $f^* \equiv -\infty \ne f$. If $f(x_0) = -\infty$ for some $x_0$, then $f^* \equiv +\infty \ne f$ by fact 2. So $f$ is proper. Then the Fenchel-Young inequality with $y = x$ gives $2 f(x) = f(x) + f^*(x) \ge \lVert x \rVert^2$. So $f \ge q = \frac12 \lVert \cdot \rVert^2$. Fact 4 gives $f = f^* \le q^* = q$. So $f = q$.
:::

::: solution exr:lcvf-lean
The proof follows fact 5. For each $y$ the term $\langle x, y \rangle - f(x)$ is at most $f^*(y)$, and we move $f^*(y)$ and $f(x)$ across the inequality. In `EReal` this step needs care with the values $\pm\infty$, so a lemma treats it case by case.

```lean
import Mathlib

open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

noncomputable def conj (f : E → EReal) (y : E) : EReal :=
  ⨆ x, ((⟪x, y⟫_ℝ : ℝ) : EReal) - f x

lemma sub_le_of_sub_le (a : ℝ) (b c : EReal) (h : (a : EReal) - b ≤ c) :
    (a : EReal) - c ≤ b := by
  induction b using EReal.rec with
  | bot =>
    have hc : c = ⊤ := by simpa using h
    simp [hc]
  | top => exact le_top
  | coe b =>
    induction c using EReal.rec with
    | bot =>
      exfalso
      rw [← EReal.coe_sub] at h
      exact EReal.coe_ne_bot _ (le_bot_iff.mp h)
    | top => simp
    | coe c =>
      have h' : a - b ≤ c := by
        have : ((a - b : ℝ) : EReal) ≤ (c : EReal) := by simpa [← EReal.coe_sub] using h
        exact_mod_cast this
      have : a - c ≤ b := by linarith
      rw [← EReal.coe_sub]
      exact_mod_cast this

theorem conj_conj_le (f : E → EReal) : conj (conj f) ≤ f := by
  intro x
  refine iSup_le fun y => ?_
  have h : ((⟪x, y⟫_ℝ : ℝ) : EReal) - f x ≤ conj f y :=
    le_iSup (fun z => ((⟪z, y⟫_ℝ : ℝ) : EReal) - f z) x
  rw [real_inner_comm]
  exact sub_le_of_sub_le _ _ _ h
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
