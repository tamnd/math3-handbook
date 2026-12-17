---
title: "Lời giải"
source: content/N4-ordinary-differential-equations/09-linearization/solutions.md
source_hash: "79ab2537"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lzn-equilibria
1. Các điểm cân bằng là nghiệm của $y = 0$ và $x - x^3 = 0$. Chúng là $(0, 0)$, $(1, 0)$ và $(-1, 0)$.
2. $E' = x_2 x_2' + \sin x_1 \, x_1' = x_2 (-\sin x_1) + \sin x_1 \, x_2 = 0$.
3. $I' = \beta I (S - \rho)$ với $\rho = 0.2 / 0.5 = 0.4$. Vậy $I$ tăng trong khi $S > 0.4$.
:::

::: answer chk:lzn-linearization
1. Ma trận Jacobi của $(\sin x + y, x y - y)$ là $\begin{pmatrix} \cos x & 1 \\ y & x - 1 \end{pmatrix}$, bằng $\begin{pmatrix} 1 & 1 \\ 0 & -1 \end{pmatrix}$ tại gốc tọa độ. Tuyến tính hóa là $y_1' = y_1 + y_2$, $y_2' = -y_2$, một điểm yên ngựa.
2. Tại $(0, 0)$ ma trận là $\begin{pmatrix} 0 & 1 \\ -1 & -3 \end{pmatrix}$, với $T = -3$, $D = 1$ và $T^2 - 4D = 5 > 0$. Nó là một điểm nút ổn định.
3. $A = \operatorname{diag}(-1, 1)$, nên $D\varphi_t(\mathbf{0}) = e^{tA} = \operatorname{diag}(e^{-t}, e^t)$.
:::

::: answer chk:lzn-attracting
1. Có. Ma trận Jacobi tại gốc tọa độ là $\operatorname{diag}(-1, -2)$, nên $\alpha = -1$, và định lý cho mọi tốc độ $\mu < 1$.
2. $e^{tA}(0, 1) = (4t e^{-t}, e^{-t})$, với bình phương độ dài $g(t) = (16 t^2 + 1) e^{-2t}$. Từ $g'(t) = -2 e^{-2t} (16 t^2 - 16 t + 1)$, giá trị lớn nhất với $t \ge 0$ đạt tại $t = \frac12 + \frac{\sqrt3}{4} \approx 0.933$, ở đó độ dài là $1.520$.
3. Ma trận Jacobi tại $(1, 1)$ là $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, với các trị riêng $\pm i$. Phần thực của chúng bằng $0$, không âm.
:::

::: answer chk:lzn-hartman-grobman
1. Tại $(2k\pi, 0)$ các trị riêng là $\pm i$, nên các điểm này không hyperbolic. Tại $((2k + 1)\pi, 0)$ chúng là $\pm 1$, và các điểm yên ngựa này là hyperbolic.
2. Có với cặp thứ nhất: chứng minh của @prop:lzn-one-dimension vẫn đúng với $f(x) = -x^3$, vì $T(x) = \frac{1}{2x^2} - \frac{1}{2\delta^2}$ vẫn dần tới $\infty$ khi $x \to 0$. Không với cặp thứ hai: một liên hợp biến các nghiệm dần tới điểm cân bằng thành các nghiệm dần tới điểm cân bằng, và với $x' = x$ không có nghiệm nào như vậy ngoài $0$.
3. Các trị riêng là $3$, với vectơ riêng $(1, 1)$, và $-1$, với $(1, -1)$. Vậy $E^u$ là đường thẳng qua $(1, 1)$ và $E^s$ là đường thẳng qua $(1, -1)$.
:::

::: answer chk:lzn-stable-manifold
1. Mọi nghiệm dần tới $\mathbf{0}$, nên $W^s(\mathbf{0}) = \mathbb{R}^2$. Mọi nghiệm khác $\mathbf{0}$ không bị chặn khi $t \to -\infty$, nên $W^u(\mathbf{0}) = \{ \mathbf{0} \}$.
2. Theo công thức nghiệm của @sec:lzn-hartman-grobman, đúng các nghiệm với $y_0 = -x_0^2/3$.
3. Đa tạp ổn định của $\mathbf{f}$ là đa tạp không ổn định của $-\mathbf{f}$. Theo thời gian xuôi với $\mathbf{f}$, các nghiệm gần đa tạp ổn định đi ra xa nó, nên một sai số nhỏ sẽ tăng lên. Theo thời gian xuôi với $-\mathbf{f}$, chúng tiến về phía nó, nên sai số vẫn nhỏ.
:::

::: answer chk:lzn-nonhyperbolic
1. Có. $V' = 2x(-y - x^3) + 2y(x - y^3) = -2(x^4 + y^4) \le -(x^2 + y^2)^2$, nên $V' \le -V^2$ và $V(t) \le V_0 / (1 + V_0 t) \to 0$. Tuyến tính hóa là một tâm, không quyết định được.
2. Tại $t = 1/(2 \varepsilon r_0^2) = \frac12$.
3. Chẳng hạn $x' = -x^3$, $y' = -y$.
:::

::: answer chk:lzn-bifurcations
1. Với $r < 0$ có hai điểm cân bằng $(\pm\sqrt{-r}, 0)$, với các ma trận Jacobi $\operatorname{diag}(\pm 2\sqrt{-r}, -1)$: $(\sqrt{-r}, 0)$ là một điểm yên ngựa và $(-\sqrt{-r}, 0)$ là một điểm nút ổn định. Với $r = 0$ có một điểm, $\mathbf{0}$, không hyperbolic. Với $r > 0$ không có điểm nào.
2. Bán kính là $\sqrt{0.25} = 0.5$ và chu kỳ là $2\pi$, vì $\theta' = 1$.
3. Điểm cân bằng vẫn hyperbolic, và theo @thm:lzn-hartman-grobman dòng ở gần nó liên hợp với một điểm tiêu ổn định tuyến tính. Một quỹ đạo tuần hoàn gần điểm cân bằng sẽ được biến thành một quỹ đạo tuần hoàn của điểm tiêu tuyến tính, mà điểm tiêu tuyến tính không có quỹ đạo nào như vậy.
:::

## Bài tập

::: solution exr:lzn-jacobians
1. Các điểm cân bằng là $(0, 0)$ và $(\pm 1, 0)$, và ma trận Jacobi là $\begin{pmatrix} 0 & 1 \\ 1 - 3x^2 & 0 \end{pmatrix}$. Tại $(0, 0)$ nó có các trị riêng $\pm 1$, một điểm yên ngựa. Tại $(\pm 1, 0)$ nó là $\begin{pmatrix} 0 & 1 \\ -2 & 0 \end{pmatrix}$, với các trị riêng $\pm i\sqrt2$, một tâm.
2. Nếu $x = 0$ thì $y = 0$. Nếu $x \ne 0$ thì $y = 2 - x$ và $y(x - 1) = 0$, điều này cho $(2, 0)$ và $(1, 1)$. Ma trận Jacobi là $\begin{pmatrix} 2 - 2x - y & -x \\ y & x - 1 \end{pmatrix}$. Tại $(0, 0)$ nó là $\operatorname{diag}(2, -1)$, một điểm yên ngựa. Tại $(2, 0)$ nó là $\begin{pmatrix} -2 & -2 \\ 0 & 1 \end{pmatrix}$, với các trị riêng $-2$ và $1$, một điểm yên ngựa. Tại $(1, 1)$ nó là $\begin{pmatrix} -1 & -1 \\ 1 & 0 \end{pmatrix}$, với các trị riêng $(-1 \pm i\sqrt3)/2$, một điểm tiêu ổn định.
3. Các điểm cân bằng có $y = x$ và $x = x^2$, nên chúng là $(0, 0)$ và $(1, 1)$. Ma trận Jacobi là $\begin{pmatrix} -2x & 1 \\ 1 & -1 \end{pmatrix}$. Tại $(0, 0)$ nó có $D = -1$ và các trị riêng $(-1 \pm \sqrt5)/2$, một điểm yên ngựa. Tại $(1, 1)$ nó có $T = -3$, $D = 1$ và các trị riêng $(-3 \pm \sqrt5)/2$, một điểm nút ổn định.
:::

::: solution exr:lzn-damped-pendulum
Ma trận Jacobi tại $(k\pi, 0)$ là $\begin{pmatrix} 0 & 1 \\ -\cos k\pi & -c \end{pmatrix}$. Với $k$ lẻ nó là $\begin{pmatrix} 0 & 1 \\ 1 & -c \end{pmatrix}$ với $D = -1$, một điểm yên ngựa với mọi $c \ge 0$, nên hyperbolic. Với $k$ chẵn nó là $\begin{pmatrix} 0 & 1 \\ -1 & -c \end{pmatrix}$ với $T = -c$, $D = 1$ và $T^2 - 4D = c^2 - 4$. Với $c = 0$ nó là một tâm, không hyperbolic. Với $0 < c < 2$ nó là một điểm tiêu ổn định, với $c = 2$ là một điểm nút suy biến ổn định với trị riêng kép $-1$, và với $c > 2$ là một điểm nút ổn định; các điểm này là hyperbolic.
:::

::: solution exr:lzn-hyperbolic
1. Ma trận Jacobi tại $\mathbf{0}$ là $\operatorname{diag}(-1, -2)$. Nó hyperbolic, và gốc tọa độ liên hợp với một điểm nút ổn định; nó hút mọi nghiệm ở gần.
2. Ma trận là $\begin{pmatrix} 0 & 1 \\ 0 & -1 \end{pmatrix}$, với các trị riêng $0$ và $-1$. Không hyperbolic.
3. Ma trận tại $(1, 1)$ là $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, với các trị riêng $\pm i$. Không hyperbolic.
4. Ma trận là $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, với $D = -1$, nên là một điểm yên ngựa với các trị riêng $(1 \pm \sqrt5)/2$. Hyperbolic: gần $\mathbf{0}$ dòng liên hợp với một điểm yên ngựa tuyến tính, và @thm:lzn-stable-manifold cho một đường cong ổn định và một đường cong không ổn định đi qua $\mathbf{0}$.
:::

::: solution exr:lzn-lotka-volterra
1. Các điểm cân bằng là $(0, 0)$ và $(c/d, a/b)$. Ma trận Jacobi là $\begin{pmatrix} a - b y & -b x \\ d y & -c + d x \end{pmatrix}$, bằng $\operatorname{diag}(a, -c)$ tại $(0, 0)$, một điểm yên ngựa, và bằng $\begin{pmatrix} 0 & -bc/d \\ ad/b & 0 \end{pmatrix}$ tại $(c/d, a/b)$.
2. Ma trận thứ hai có vết $0$ và định thức $ac > 0$, nên các trị riêng là $\pm i\sqrt{ac}$.
3. $H' = \big( d - \frac{c}{x} \big) x (a - by) + \big( b - \frac{a}{y} \big) y (-c + dx) = (dx - c)(a - by) + (by - a)(dx - c) = 0$.
:::

::: solution exr:lzn-competition-rates
1. Ma trận Jacobi là $\begin{pmatrix} 1 - 2x - ay & -ax \\ -by & 1 - bx - 2y \end{pmatrix}$. Tại $(0, 0)$ nó là ma trận đơn vị, một điểm nút không ổn định. Tại $(1, 0)$ nó là $\begin{pmatrix} -1 & -a \\ 0 & 1 - b \end{pmatrix}$, một điểm nút ổn định với $b > 1$ và một điểm yên ngựa với $b < 1$. Tại $(0, 1)$ nó là $\begin{pmatrix} 1 - a & 0 \\ -b & -1 \end{pmatrix}$, một điểm nút ổn định với $a > 1$ và một điểm yên ngựa với $a < 1$.
2. Một điểm cân bằng bên trong là nghiệm của $x + ay = 1$, $bx + y = 1$, nên $x^* = (1 - a)/(1 - ab)$ và $y^* = (1 - b)/(1 - ab)$. Cả hai đều dương đúng khi $1 - a$ và $1 - b$ cùng dấu với $1 - ab$.
3. Với $1 - x^* - a y^* = 0$ và $1 - b x^* - y^* = 0$, ma trận là $\begin{pmatrix} -x^* & -a x^* \\ -b y^* & -y^* \end{pmatrix}$, với vết $-(x^* + y^*)$ và định thức $x^* y^* (1 - ab)$.
4. Với $a = b = \frac12$, $(x^*, y^*) = (\frac23, \frac23)$ với $T = -\frac43$ và $D = \frac13$, và $T^2 - 4D = \frac49 > 0$: một điểm nút ổn định, nên hai loài có thể cùng chung sống. Với $a = b = 2$, $(x^*, y^*) = (\frac13, \frac13)$ với $D = -\frac13$: một điểm yên ngựa. Khi đó $(1, 0)$ và $(0, 1)$ là các điểm nút ổn định, và một loài bị tuyệt chủng, như trong @fig:lzn-competition.
:::

::: solution exr:lzn-sir-threshold
1. Như trong @ex:lzn-sir, $I + S - \rho \ln S = C$ với $C = I_0 + S_0 - \rho \ln S_0$. Vì $S$ giảm và $I' = \beta I (S - \rho)$, $I$ lớn nhất tại nơi $S = \rho$, nên $I_{\max} = C - \rho + \rho \ln \rho$.
2. $S$ giảm và dương, nên nó có giới hạn $S_\infty \ge 0$. $R = 1 - S - I$ tăng và bị chặn, nên $I$ cũng có giới hạn, và $R' = \gamma I$ khả tích, nên $I(t) \to 0$. Nếu $S_\infty$ bằng $0$, thì $-\rho \ln S \to \infty$ sẽ mâu thuẫn với $I + S - \rho \ln S = C$ với $I \ge 0$. Vậy $S_\infty > 0$, và tích phân đầu cho $S_\infty - \rho \ln S_\infty = C$.
3. Ở đây $\rho = 0.4$ và $C = 1 - 0.4 \ln 0.99 = 1.00402$. Khi đó $I_{\max} = C - 0.4 + 0.4 \ln 0.4 = 0.2375$. Phương pháp Newton cho $s - 0.4 \ln s - C$ từ $s = 0.05$ cho $S_\infty = 0.1059$.
:::

::: solution exr:lzn-stable-manifold
1. $x = x_0 e^t$, và $y' = -y + x_0^2 e^{2t}$ cho $y = \big( y_0 - \frac{x_0^2}{3} \big) e^{-t} + \frac{x_0^2}{3} e^{2t}$.
2. Nghiệm dần tới $\mathbf{0}$ khi $t \to \infty$ đúng khi $x_0 = 0$: tập ổn định là trục $y$. Nó dần tới $\mathbf{0}$ khi $t \to -\infty$ đúng khi $y_0 = x_0^2/3$: tập không ổn định là parabol $y = x^2/3$. Các đường thẳng vectơ riêng của $\operatorname{diag}(1, -1)$ là các trục. Trục $y$ chính là $E^s$, và parabol tiếp xúc với trục $x$ $E^u$ tại $\mathbf{0}$.
3. Với $v = y + c x^2$, $v' = -y + x^2 + 2c x^2$, bằng $-v = -y - c x^2$ với $c = -\frac13$. Vậy $\mathbf{h}(x, y) = (x, y - x^2/3)$.
:::

::: solution exr:lzn-hopf-polar
1. $w = r^{-2}$ thỏa mãn $w' = -2 r^{-3} r' = -2\mu w + 2$, nên $w = \frac1\mu + \big( r_0^{-2} - \frac1\mu \big) e^{-2\mu t}$ và
$$ r(t)^2 = \frac{\mu}{1 + (\mu / r_0^2 - 1) e^{-2\mu t}} \to \mu . $$
2. Đường tròn $r = \sqrt{-\mu}$ là một quỹ đạo tuần hoàn. Với $r' = r(\mu + r^2)$, $r$ giảm với $r < \sqrt{-\mu}$ và tăng với $r > \sqrt{-\mu}$. Bên trong, $r \to 0$ theo @thm:foe-phase-line. Bên ngoài, $w = r^{-2}$ thỏa mãn $w' = -2\mu w - 2$, đại lượng này chạm tới $0$ trong thời gian hữu hạn, nên $r$ bùng nổ.
3. Với $\mu > 0$, $r' > 0$ với mọi $r > 0$, và mọi nghiệm khác $\mathbf{0}$ bùng nổ trong thời gian hữu hạn. Không có quỹ đạo tuần hoàn nào gần $\mathbf{0}$, và các nghiệm ở gần rời đi.
:::

::: solution exr:lzn-saddle-node
1. $y = y_0 e^{-t}$, và $x = x_0 / (1 + x_0 t)$.
2. Với $x_0 \ge 0$ nghiệm tồn tại với mọi $t \ge 0$ và dần tới $\mathbf{0}$. Với $x_0 < 0$ nó chạm tới $-\infty$ tại $t = 1/|x_0|$. Vậy tập ổn định là nửa mặt phẳng đóng $x \ge 0$, và các điểm $(x_0, 0)$ với $x_0 < 0$ nhỏ có nghiệm không bị chặn.
3. Mọi quỹ đạo tiến về trục $x$. Bên phải chúng đi tới $\mathbf{0}$, bên trái chúng đi ra xa nó. Với $r > 0$ điểm nút $(\sqrt r, 0)$ hút từ bên phải và điểm yên ngựa $(-\sqrt r, 0)$ phân tách; với $r < 0$ mọi nghiệm đi về bên trái.
:::

::: solution exr:lzn-flow-derivative
Từ $\varphi_t(x_0, y_0) = \big( x_0 e^{-t}, (y_0 + \frac{x_0^2}{3}) e^t - \frac{x_0^2}{3} e^{-2t} \big)$,
$$ D\varphi_t(x_0, y_0) = \begin{pmatrix} e^{-t} & 0 \\ \frac{2x_0}{3} (e^t - e^{-2t}) & e^t \end{pmatrix} . $$
Tại $x_0 = 0$ nó là $\operatorname{diag}(e^{-t}, e^t) = e^{tA}$. Tại $(1, 0)$ nghiệm có $x(t) = e^{-t}$, và $D\mathbf{f}(\varphi_t(1, 0)) = \begin{pmatrix} -1 & 0 \\ 2e^{-t} & 1 \end{pmatrix}$. Các phần tử đường chéo của $X$ là nghiệm của $X_{11}' = -X_{11}$ và $X_{22}' = X_{22}$. Phần tử $c(t) = \frac23 (e^t - e^{-2t})$ phải là nghiệm của $c' = 2e^{-t} X_{11} + c = 2e^{-2t} + c$: thật vậy $c' = \frac23 e^t + \frac43 e^{-2t} = 2e^{-2t} + c$, và $c(0) = 0$.
:::

::: solution exr:lzn-compute
1. Ma trận Jacobi là $\begin{pmatrix} 0 & 1 \\ 1 & -0.1 \end{pmatrix}$, với các trị riêng $\lambda_{u,s} = (-0.1 \pm \sqrt{4.01})/2$, tức là $\lambda_u = 0.951249$ và $\lambda_s = -1.051249$. Các vectơ riêng $(1, \lambda)$ sau khi chuẩn hóa là $\mathbf{v}_u = (0.72455, 0.68923)$ và $\mathbf{v}_s = (0.68923, -0.72455)$.
2. Với $\varepsilon = 10^{-6}$ và $h = 0.001$, nhánh đạt giá trị lớn nhất đầu tiên $x = 1.3688$, ở đó $H = -0.0592$, rồi quay lại tới giá trị nhỏ nhất $x = 0.4730$, và xoắn ốc vào điểm hút $(1, 0)$. Giá trị của $H$ giảm dọc theo nhánh, vì $H' = -0.1 y^2$.
3. Nhánh cắt $y = 0$ tại $x = -1.4631$, rồi tại $x = 1.5784$, rồi tại $x = -1.7007$. Theo thời gian ngược nó xoắn ốc ra ngoài quanh cả hai điểm hút.
4. Với $\delta = 0$ nhánh được tính quay trở lại điểm yên ngựa, và giá trị lớn nhất của $x$ trên nhánh khớp với $\sqrt2 = 1.41421$. Các kiểm thử của gói kiểm tra điều này trong phạm vi $10^{-4}$, và $H = 0$ dọc theo nhánh trong phạm vi $10^{-9}$.
:::

::: solution exr:lzn-lean
Định lý thứ nhất dựng đạo hàm từ các mảnh: `hasFDerivAt_snd` cho thành phần thứ nhất, và quy tắc dây chuyền `HasDerivAt.comp_hasFDerivAt` với `Real.hasDerivAt_sin` và `hasFDerivAt_fst` cho thành phần thứ hai, ở đó $\cos 0 = 1$ khử thừa số. `HasFDerivAt.prodMk` ghép hai thành phần lại với nhau. Định lý thứ hai tính `fderiv` bằng `HasFDerivAt.fderiv` và `simp`. Tệp đã được kiểm tra với Mathlib.

```lean
open ContinuousLinearMap

/-- The pendulum field (x1, x2) ↦ (x2, -sin x1) has at the origin the derivative
(y1, y2) ↦ (y2, -y1), the linear field with matrix [[0, 1], [-1, 0]]. -/
theorem pendulum_hasFDerivAt :
    HasFDerivAt (fun p : ℝ × ℝ => (p.2, -Real.sin p.1))
      ((snd ℝ ℝ ℝ).prod (-(fst ℝ ℝ ℝ))) ((0 : ℝ), (0 : ℝ)) := by
  have h1 : HasFDerivAt (fun p : ℝ × ℝ => Real.sin p.1)
      (Real.cos ((0 : ℝ), (0 : ℝ)).1 • fst ℝ ℝ ℝ) ((0 : ℝ), (0 : ℝ)) :=
    (Real.hasDerivAt_sin _).comp_hasFDerivAt _ hasFDerivAt_fst
  simp only [Real.cos_zero, one_smul] at h1
  exact HasFDerivAt.prodMk hasFDerivAt_snd h1.neg

theorem pendulum_jacobian (y : ℝ × ℝ) :
    fderiv ℝ (fun p : ℝ × ℝ => (p.2, -Real.sin p.1)) ((0 : ℝ), (0 : ℝ)) y = (y.2, -y.1) := by
  rw [pendulum_hasFDerivAt.fderiv]
  simp
```
:::

::: solution exr:lzn-quadratic-form
1. Theo @lem:lzn-adapted với $\varepsilon = -\alpha/2$ và sự tương đương của các chuẩn, $|e^{tA}| \le C e^{\alpha t / 2}$, và điều tương tự đúng với $e^{tA^\mathsf{T}} = (e^{tA})^\mathsf{T}$. Vậy hàm dưới dấu tích phân bị chặn bởi $C^2 e^{\alpha t}$, và tích phân hội tụ. $P$ đối xứng, và $\mathbf{y}^\mathsf{T} P \mathbf{y} = \int_0^\infty |e^{tA}\mathbf{y}|^2 \, dt > 0$ với $\mathbf{y} \ne \mathbf{0}$. Cuối cùng
$$ A^\mathsf{T} P + P A = \int_0^\infty \frac{d}{dt} \big( e^{tA^\mathsf{T}} e^{tA} \big) dt = \Big[ e^{tA^\mathsf{T}} e^{tA} \Big]_0^\infty = -I . $$
2. $\frac{d}{dt} V = \mathbf{y}^\mathsf{T}(A^\mathsf{T} P + PA)\mathbf{y} + 2 \mathbf{y}^\mathsf{T} P \mathbf{r}(\mathbf{y}) \le -|\mathbf{y}|^2 + 2 \lVert P \rVert \, |\mathbf{y}| \, |\mathbf{r}(\mathbf{y})|$, đại lượng này nhiều nhất là $-\frac12 |\mathbf{y}|^2$ ở nơi có $|\mathbf{r}(\mathbf{y})| \le |\mathbf{y}| / (4 \lVert P \rVert)$. Với $p_1 |\mathbf{y}|^2 \le V \le p_2 |\mathbf{y}|^2$, trong đó $p_1, p_2 > 0$ là các trị riêng nhỏ nhất và lớn nhất của $P$, điều này cho $V' \le -V/(2p_2)$, nên $V(t) \le e^{-t/(2p_2)} V(0)$ trong khi nghiệm còn nằm trong miền đó. Lập luận về lần rời đi đầu tiên của @thm:lzn-attracting áp dụng cho một tập mức của $V$ nằm trong miền đó và cho định lý với $\mu = 1/(4 p_2)$ và $C = \sqrt{p_2/p_1}$.
3. Với $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$, $A^\mathsf{T} P + PA = \begin{pmatrix} -2a & 4a - 2b \\ 4a - 2b & 8b - 2c \end{pmatrix} = -I$ cho $a = \frac12$, $b = 1$, $c = \frac92$. Định thức của nó là $\frac54 > 0$.
:::

::: solution exr:lzn-unstable-not-stable
Cho $E_+$ là tổng các không gian riêng suy rộng của các trị riêng có phần thực dương và $E_-$ là tổng các không gian riêng suy rộng của các trị riêng còn lại, đó là các không gian con thực bất biến dưới $A$ với $\mathbb{R}^n = E_+ \oplus E_-$ (@thm:jor-decomposition). Cho $\beta > 0$ là phần thực dương nhỏ nhất. Theo @lem:lzn-adapted, áp dụng cho $-A$ trên $E_+$ và cho $A$ trên $E_-$, có các tích trong với $(A\mathbf{u}, \mathbf{u})_* \ge \frac34 \beta |\mathbf{u}|_*^2$ trên $E_+$ và $(A\mathbf{v}, \mathbf{v})_* \le \frac14 \beta |\mathbf{v}|_*^2$ trên $E_-$. Dùng $|\mathbf{u} + \mathbf{v}|_*^2 = |\mathbf{u}|_*^2 + |\mathbf{v}|_*^2$ trên $\mathbb{R}^n$. Viết $\mathbf{y} = \mathbf{x} - \mathbf{p} = \mathbf{u} + \mathbf{v}$ và chọn $\delta$ sao cho các thành phần của $\mathbf{r}(\mathbf{y})$ có $|\cdot|_* \le \frac{\beta}{8} |\mathbf{y}|_*$ với $|\mathbf{y}|_* \le \delta$. Với $V = |\mathbf{u}|_*^2 - |\mathbf{v}|_*^2$,
$$ V' \ge \tfrac32 \beta |\mathbf{u}|_*^2 - \tfrac12 \beta |\mathbf{v}|_*^2 - \tfrac{\beta}{2} |\mathbf{y}|_*^2 = \beta |\mathbf{u}|_*^2 - \beta |\mathbf{v}|_*^2 = \beta V $$
trong khi $|\mathbf{y}|_* \le \delta$. Lấy một điểm xuất phát $\mathbf{y}_0 \in E_+$, nhỏ tùy ý. Khi đó $V > 0$ lúc xuất phát, và $V(t) \ge e^{\beta t} V(0)$ chừng nào $|\mathbf{y}|_* \le \delta$. Vì ở đó $V \le |\mathbf{y}|_*^2 \le \delta^2$, nghiệm phải rời tập $|\mathbf{y}|_* \le \delta$.
:::

::: solution exr:lzn-sinks-conjugate
1. $B = -I + 4J$ với $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, và $-I$ giao hoán với $J$. Vậy $e^{tB} = e^{-t} e^{4tJ} = e^{-t} R(4t)$.
2. $|\mathbf{h}(\mathbf{y})| = |\mathbf{y}|$, nên $\mathbf{h}$ liên tục tại $\mathbf{0}$, và nó liên tục ở những chỗ khác. Nghịch đảo của nó là $\mathbf{z} \mapsto R(4 \ln |\mathbf{z}|)\mathbf{z}$, cũng liên tục. Và $\mathbf{h}(e^{-t}\mathbf{y}) = R(-4\ln|\mathbf{y}| + 4t) e^{-t} \mathbf{y} = e^{-t} R(4t) \mathbf{h}(\mathbf{y})$.
3. Nếu $\mathbf{h}$ khả vi tại $\mathbf{0}$, thì $\mathbf{h}(s\mathbf{e}_1)/s$ sẽ hội tụ khi $s \to 0^+$. Nhưng $\mathbf{h}(s\mathbf{e}_1)/s = R(-4 \ln s)\mathbf{e}_1$ quay quanh đường tròn đơn vị vô số lần.
:::

::: solution exr:lzn-unstable-manifold
1. $y = y_0 e^t$ và $x = \big( x_0 - \frac{y_0^2}{3} \big) e^{-t} + \frac{y_0^2}{3} e^{2t}$. Khi $t \to -\infty$ nghiệm dần tới $\mathbf{0}$ đúng khi $x_0 = y_0^2/3$: tập không ổn định là $x = y^2/3$. Khi $t \to \infty$ nó dần tới $\mathbf{0}$ đúng khi $y_0 = 0$: tập ổn định là trục $x$.
2. Đảo ngược thời gian cho $x' = x - y^2$, $y' = -y$, và các tên mới $X = y$, $Y = x$ cho $X' = -X$, $Y' = Y - X^2$. Đây là @eq:lzn-planar-saddle với $\lambda = \mu = 1$, $g = 0$ và $h = -X^2$. Hàm $h$ không Lipschitz toàn cục, nên mệnh đề cần phép cắt $h \circ \boldsymbol{\pi}$ trên một hình vuông $|\mathbf{z}| \le r$ với $4r \le \frac14$, ở đó hằng số Lipschitz của $h$ là $2r$. Công thức cho $\psi$ cho $\psi(\xi) = \int_0^\infty e^{-s} \xi^2 e^{-2s} \, ds = \xi^2/3$.
3. $\mathbf{h}(x, y) = (x - y^2/3, y)$: với $u = x - y^2/3$, $u' = -x + y^2 - \frac23 y^2 = -u$.
:::

::: solution exr:lzn-hartman-paper
1. Bổ đề đòi hỏi $A$ khả nghịch và không có trị riêng nào có môđun $1$, và $\mathbf{F}$ bị chặn, liên tục và Lipschitz với một hằng số nhỏ. Nếu $\lambda$ là một trị riêng của $A$, thì $e^\lambda$ là một trị riêng của $e^A$ (@thm:jor-decomposition đưa $A$ về các khối tam giác), với $|e^\lambda| = e^{\operatorname{Re} \lambda} \ne 1$ khi $\operatorname{Re}\lambda \ne 0$.
2. Thay $\mathbf{r}$ bằng $\mathbf{r} \circ \boldsymbol{\pi}$ với phép chiếu xuyên tâm lên một quả cầu nhỏ. Trường mới là Lipschitz toàn cục với một hằng số gần với hằng số của $A$, và ánh xạ thời gian $1$ của nó là $e^A \mathbf{x} + \mathbf{F}(\mathbf{x})$, trong đó $\mathbf{F}(\mathbf{x}) = \int_0^1 e^{(1 - s)A} \mathbf{r}(\boldsymbol{\pi}(\varphi_s(\mathbf{x}))) \, ds$ theo biến thiên hằng số. $\mathbf{F}$ bị chặn, và hằng số Lipschitz của nó nhỏ khi quả cầu nhỏ, theo @thm:cmap-dependence.
3. $\mathbf{H}(\varphi_t(\mathbf{x})) = \int_0^1 e^{-sA} \mathbf{h}(\varphi_{s + t}(\mathbf{x})) \, ds = e^{tA} \int_t^{t + 1} \mathbf{g}(u) \, du$ với $\mathbf{g}(u) = e^{-uA} \mathbf{h}(\varphi_u(\mathbf{x}))$. Vì $\mathbf{h}(\varphi_{u + 1}(\mathbf{x})) = e^A \mathbf{h}(\varphi_u(\mathbf{x}))$, $\mathbf{g}$ có chu kỳ $1$, và tích phân trên $[t, t + 1]$ bằng tích phân trên $[0, 1]$, chính là $\mathbf{H}(\mathbf{x})$. Nếu $\mathbf{h} = I + \mathbf{u}$ với một $\mathbf{u}$ bị chặn, thì $\mathbf{H} = I + \mathbf{U}$ với $\mathbf{U}(\mathbf{x}) = \int_0^1 e^{-sA} \big( \varphi_s(\mathbf{x}) - e^{sA}\mathbf{x} + \mathbf{u}(\varphi_s(\mathbf{x})) \big) ds$, hàm này bị chặn vì $\varphi_s(\mathbf{x}) - e^{sA}\mathbf{x}$ bị chặn với $0 \le s \le 1$ theo biến thiên hằng số. $\mathbf{H}$ cũng liên hợp các ánh xạ thời gian $1$, nên $\mathbf{H} = \mathbf{h}$ theo tính duy nhất.
4. Không. Một liên hợp $\mathbf{h}$ khả vi tại $\mathbf{0}$ với đạo hàm khả nghịch $M$ sẽ cho $M e^{-t} = e^{tB} M$ sau khi lấy đạo hàm $\mathbf{h}(e^{-t}\mathbf{y}) = e^{tB}\mathbf{h}(\mathbf{y})$ tại $\mathbf{y} = \mathbf{0}$. Khi đó $e^{tB} = e^{-t} I$, điều này sai. Vậy các trị riêng của tuyến tính hóa là các bất biến của liên hợp trơn, và chỉ liên hợp tô pô mới có thể đồng nhất một điểm nút với một điểm tiêu.
:::

::: solution exr:lzn-kermack-paper
1. Với các tốc độ không đổi, các phương trình của họ là $\frac{dx}{dt} = -\kappa x y$, $\frac{dy}{dt} = \kappa x y - l y$ và $\frac{dz}{dt} = l y$. Đây là @eq:lzn-sir cho số người thay vì tỉ lệ, với $\beta = \kappa$ nhân với dân số và $\gamma = l$. Mật độ ngưỡng là $l / \kappa$, tương ứng với $\rho = \gamma/\beta$.
2. Với $I_0 \to 0$ phương trình là $S_\infty - \rho \ln S_\infty = S_0 - \rho \ln S_0$. Viết $S = \rho(1 + u)$. Khi đó $S - \rho \ln S = \rho \big( 1 + u - \ln(1 + u) \big) - \rho \ln \rho = \rho \big( 1 + \frac{u^2}{2} - \frac{u^3}{3} + \dots \big) - \rho\ln\rho$. Tới bậc hai, biểu thức này chẵn theo $u$, nên $u_\infty \approx -u_0$, tức là $S_\infty \approx \rho - n$ với $S_0 = \rho + n$ với $n$ nhỏ.
3. $\int_0^\infty 890 \operatorname{sech}^2(0.2 t - 3.4) \, dt = \frac{890}{0.2} \big[ \tanh(0.2t - 3.4) \big]_0^\infty = 4450 (1 + \tanh 3.4) \approx 8890$.
:::
