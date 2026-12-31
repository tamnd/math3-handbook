---
title: "Lời giải"
source: content/N4-ordinary-differential-equations/10-lyapunov/solutions.md
source_hash: "dc785305"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lyap-stability
1. Mọi nghiệm của $x' = 0$ đều là hằng, nên $|x(t) - 0| = |\xi|$ với mọi $t$, và $\delta = \varepsilon$ thỏa mãn. Vậy $0$ ổn định. Nó không ổn định tiệm cận, vì không có nghiệm nào với $\xi \ne 0$ dần tới $0$.
2. Nghiệm là $x(t) = \xi / (1 - t\xi)$. Với $\xi > 0$ nó dần tới $\infty$ khi $t \to 1/\xi$, dù $\xi$ nhỏ đến đâu. Vậy không có $\delta$ nào thỏa mãn với $\varepsilon = 1$, và $0$ không ổn định. Với $\xi < 0$ nghiệm tồn tại với mọi $t \ge 0$ và $|x(t)| = |\xi| / (1 + t|\xi|) \to 0$.
3. Nghiệm là $(\xi_1 e^{at}, \xi_2 e^{-t})$. Nó ổn định khi $a \le 0$ và ổn định tiệm cận khi $a < 0$. Với $a = 0$ các điểm $(\xi_1, 0)$ là điểm cân bằng, nên gốc tọa độ không hút chúng.
:::

::: answer chk:lyap-functions
1. $\dot V = 2x \cdot (-x^3) = -2x^4 \le 0$, và $V$ dương trừ tại $0$. Vậy $V$ là một hàm Lyapunov trên $\mathbb{R}$, và $0$ ổn định.
2. $\dot V = 2 x_1 x_2 + 2 x_2 (-x_1) = 0$, nên $V$ là một hàm Lyapunov, và $\mathbf{0}$ ổn định. Nó không ổn định tiệm cận: $V$ không đổi dọc theo mỗi nghiệm, nên một nghiệm với $V(\boldsymbol{\xi}) > 0$ ở lại trên đường tròn của nó.
3. $\dot V = 2 x_1 (-x_1 + x_2) - 2a x_2^2 = -2 (x_1^2 - x_1 x_2 + a x_2^2)$. Dạng $x_1^2 - x_1 x_2 + a x_2^2$ không âm khi $1 - 4a \le 0$. Vậy mọi $a \ge \frac14$ đều thỏa mãn, chẳng hạn $a = 1$.
:::

::: answer chk:lyap-asymptotic
1. $\dot V = -2 x_1^2 - 2 x_2^2 + 2 x_1 x_2^2$. Tại $(2, 3)$ nó bằng $-8 - 18 + 36 = 10 > 0$, nên $V$ không ngặt trên $\mathbb{R}^2$. Với $x_1 = r\cos\theta$ và $x_2 = r\sin\theta$, $x_1 x_2^2 \le r^3 \cdot \frac{2}{3\sqrt3}$, giá trị lớn nhất của $\cos\theta \sin^2\theta$. Vậy $\dot V < 0$ khi $0 < r^2 < \frac{27}{4}$.
2. Các điểm cân bằng là $0$ và $\pm 1$. Theo đường pha, các nghiệm trong $(-1, 1)$ dần tới $0$, và các nghiệm với $|\xi| > 1$ đi xa khỏi $0$. Vậy miền hút là $(-1, 1)$.
3. Nghiệm đi qua một điểm cân bằng thứ hai $\mathbf{q}$ là hằng, nên nó không dần tới $\mathbf{p}$.
:::

::: answer chk:lyap-linear
1. Với $A$ chéo có các phần tử $a_i$, vế trái của phương trình có các phần tử $2 a_i p_{ii}$ trên đường chéo và $(a_i + a_j) p_{ij}$ ngoài đường chéo. Vậy $P = \operatorname{diag}(\frac12, \frac16)$.
2. Các trị riêng của $A$ là $a$ và $-1$. Theo @thm:lyap-equation, một nghiệm xác định dương tồn tại khi và chỉ khi $a < 0$. Với $a = 1$ phương trình hoàn toàn vô nghiệm, vì $a + (-1) = 0$ (@exr:lyap-sylvester).
3. Lấy chuyển vị phương trình: $P^{\mathsf T}$ là nghiệm của $A^{\mathsf T} P^{\mathsf T} + P^{\mathsf T} A = -Q^{\mathsf T} = -Q$. Nếu nghiệm là duy nhất, thì $P^{\mathsf T} = P$.
:::

::: answer chk:lyap-lasalle
1. $\dot V = 0$ ở mọi nơi, nên $E$ là toàn bộ đĩa. Mỗi đường tròn tâm $\mathbf{0}$ là một quỹ đạo, nên đĩa bất biến, và $M$ là toàn bộ đĩa. Định lý chỉ nói rằng các nghiệm ở gần đĩa, điều ta đã biết.
2. $\varphi_t(\boldsymbol{\xi}) = (\xi_1 e^{-t}, \xi_2 e^{-2t}) \to \mathbf{0}$, nên $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$.
3. $\dot V = 2 x_1 x_2 + 2 x_2 (-x_1 - x_2) = -2 x_2^2$, nên $Z$ là trục $x_1$. Trên một quỹ đạo nằm trong $Z$, $x_2 = 0$ với mọi $t$, nên $x_2' = -x_1 = 0$. Quỹ đạo duy nhất như vậy là $\{ \mathbf{0} \}$, và $\mathbf{0}$ ổn định tiệm cận.
:::

::: answer chk:lyap-gradient-hamiltonian
1. Hệ thứ nhất là hệ gradient của $V = x_1^2 + 2 x_2^2$. Hệ thứ hai thì không, vì $\partial f_1 / \partial x_2 = 1$ và $\partial f_2 / \partial x_1 = -1$. Nó là hệ Hamilton của $H = \frac12 (x_1^2 + x_2^2)$.
2. $H = \frac12 x_2^2 + \frac12 x_1^2 - \frac13 x_1^3$ cho $\partial H / \partial x_2 = x_2$ và $-\partial H / \partial x_1 = -x_1 + x_1^2$. Các điểm cân bằng là $\mathbf{0}$ và $(1, 0)$. Tại $\mathbf{0}$ ma trận Hesse là $I$, một cực tiểu ngặt, nên $\mathbf{0}$ ổn định. Tại $(1, 0)$ ma trận Hesse là $\operatorname{diag}(-1, 1)$, và với $u = x_1 - 1$, tuyến tính hóa là $u' = x_2$, $x_2' = u$, có các trị riêng $\pm 1$, nên $(1, 0)$ không ổn định.
3. Không. Tuyến tính hóa là đối của ma trận Hesse, một ma trận đối xứng, và các trị riêng của nó là thực.
:::

::: answer chk:lyap-instability
1. $\dot V = 2x \cdot x^3 = 2x^4 > 0$ với $x \ne 0$, và $V > 0$ gần $0$. Theo trường hợp đơn giản nhất của @thm:lyap-chetaev, $0$ không ổn định.
2. $\dot V = 2 x_1 \cdot x_1 - 2 x_2 \cdot (-x_2) = 2 (x_1^2 + x_2^2)$. Lấy $G = \{ \mathbf{x} \in B_1 : |x_1| > |x_2| \}$. Ở đó $V > 0$ và $\dot V > 0$, và trên biên của nó trong $B_1$, $|x_1| = |x_2|$ và $V = 0$.
3. Trong góc phần tư thứ hai và thứ tư $V = uv < 0$, nên điều kiện 2 không thỏa mãn ở đó.
:::

## Bài tập

::: solution exr:lyap-scalar
1. $\dot V = -2x^4$, ngặt trên $\mathbb{R}$. Mỗi tập $V \le c$ là đoạn compact $[-\sqrt c, \sqrt c]$, nên theo @prop:lyap-sublevel mọi nghiệm đều dần tới $0$.
2. $\dot V = -2x^2 (1 - x^2)$, ngặt trên $(-1, 1)$. Với $c < 1$ đoạn $[-\sqrt c, \sqrt c]$ nằm trong miền hút, nên $(-1, 1)$ cũng vậy.
3. $\dot V = -2x \sin x$, ngặt trên $(-\pi, \pi)$, vì $x \sin x > 0$ khi $0 < |x| < \pi$. Các đoạn $[-\sqrt c, \sqrt c]$ với $c < \pi^2$ cho thấy $(-\pi, \pi)$ nằm trong miền hút.
:::

::: solution exr:lyap-vdot
1. $\dot V = 2 x_1 (-x_1 + x_2) + 2 x_2 (-x_1 - x_2) = -2 (x_1^2 + x_2^2)$. Hàm này ngặt trên $\mathbb{R}^2$, và gốc tọa độ ổn định tiệm cận toàn cục.
2. $\dot V = 0$. Gốc tọa độ ổn định theo @thm:lyap-stability và không ổn định tiệm cận, vì mọi nghiệm ở lại trên đường tròn của nó.
3. $\dot V = -2 x_1^4 + 2 x_1 x_2 - 2 x_1 x_2 - 2 x_2^4 = -2 (x_1^4 + x_2^4)$. Hàm này ngặt trên $\mathbb{R}^2$, và gốc tọa độ ổn định tiệm cận toàn cục.
:::

::: solution exr:lyap-equation-practice
1. Với $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$,
$$ A^{\mathsf T} P + PA = \begin{pmatrix} -2a & a - 3b \\ a - 3b & 2b - 4c \end{pmatrix} . $$
Cho nó bằng $-I$ ta được $a = \frac12$, $b = \frac16$ và $c = \frac13$.
2. $a = \frac12 > 0$ và $\det P = \frac16 - \frac{1}{36} = \frac{5}{36} > 0$, nên $P$ xác định dương theo @thm:positive-definite-tests.
3. $\dot V = 2 \mathbf{x}^{\mathsf T} P A \mathbf{x} = \mathbf{x}^{\mathsf T} (A^{\mathsf T} P + PA) \mathbf{x} = -\lVert \mathbf{x} \rVert^2$.
:::

::: solution exr:lyap-gradient-check
1. $\partial f_1 / \partial x_2 = -1 = \partial f_2 / \partial x_1$. Trường này là $-\nabla V$ với $V = x_1^2 + x_1 x_2 + x_2^2$.
2. $\partial f_1 / \partial x_2 = 1$ và $\partial f_2 / \partial x_1 = -1$.
3. $H = x_1 x_2$, vì $\partial H / \partial x_2 = x_1$ và $-\partial H / \partial x_1 = -x_2$. Gốc tọa độ là một điểm yên ngựa của $H$, không phải một cực trị ngặt, nên mệnh đề không áp dụng được.
:::

::: solution exr:lyap-cubic-friction
1. $Z$ là trục $x_1$. Trên một quỹ đạo nằm trong $Z$, $x_2 = 0$ với mọi $t$, nên $x_2' = -x_1 = 0$. Vậy chỉ có $\{ \mathbf{0} \}$ nằm trong $Z$.
2. Mỗi đĩa $V \le c$ compact và bất biến dương theo @prop:lyap-sublevel. Tập $E$ của nó là đoạn của trục $x_1$ nằm trong đĩa, và $M = \{ \mathbf{0} \}$ như ở phần 1. Theo @thm:lyap-lasalle mọi nghiệm đều dần tới $\mathbf{0}$.
3. $\dot V = 2 x_1^3 x_2 + 2 x_2 (-x_1^3 - x_2) = -2 x_2^2$. Trên một quỹ đạo nằm trong $\{ x_2 = 0 \}$, $x_2' = -x_1^3 = 0$, nên $x_1 = 0$. Các tập $V \le c$ compact, và phần 1 và 2 vẫn đúng.
:::

::: solution exr:lyap-basin-open
1. Vì $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$, có một $T$ với $\varphi_T(\boldsymbol{\xi}) \in B_\eta$. Miền xác định của dòng là tập mở và dòng liên tục trên đó, nên có một hình cầu $B$ tâm $\boldsymbol{\xi}$ sao cho $\varphi_T(\boldsymbol{\zeta})$ được xác định và nằm trong $B_\eta$ với $\boldsymbol{\zeta} \in B$. Khi đó $\varphi_t(\boldsymbol{\zeta}) = \varphi_{t - T}(\varphi_T(\boldsymbol{\zeta})) \to \mathbf{p}$, nên $B \subseteq \mathcal{A}(\mathbf{p})$.
2. Đường đi $t \mapsto \varphi_t(\boldsymbol{\xi})$, $0 \le t \le T$, nối $\boldsymbol{\xi}$ với một điểm của $B_\eta$ bên trong miền hút, vì miền hút bất biến. Hình cầu $B_\eta$ liên thông đường. Vậy hai điểm bất kỳ của miền hút được nối bởi một đường đi nằm trong nó.
3. Các điểm cân bằng là $0$ và $\pm 1$. Theo đường pha, các nghiệm với $\xi > 0$ dần tới $1$, còn các nghiệm khác thì không. Vậy $\mathcal{A}(1) = (0, \infty)$.
:::

::: solution exr:lyap-exponential
1. Trên $B_\rho$, $\dot V \le 0$. Một nghiệm rời khỏi $\{ V \le c \}$ sẽ có một thời điểm đầu tiên với $V > c$ bên trong $B_\rho$, nơi $V$ không tăng. Đây là lập luận của @prop:lyap-sublevel.
2. $\dot V \le -\frac12 \lVert \mathbf{y} \rVert^2 \le -V / (2\nu)$. Vậy $\frac{d}{dt} \big( e^{t/(2\nu)} V \big) \le 0$, và cận cần tìm suy ra từ đó.
3. $\mu \lVert \mathbf{x}(t) - \mathbf{p} \rVert^2 \le V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) e^{-t/(2\nu)} \le \nu \lVert \boldsymbol{\xi} - \mathbf{p} \rVert^2 e^{-t/(2\nu)}$. Lấy căn bậc hai.
4. Các trị riêng của $P$ là $\frac{17}{8} \pm \frac{\sqrt{17}}{8}$, nên $\nu \approx 2.640$ và $1/(4\nu) \approx 0.095$. Các trị riêng của $A$ có phần thực $-\frac14$. Cận này đúng nhưng chậm, vì $Q = I$ không khớp với sự suy giảm của hệ này.
:::

::: solution exr:lyap-pendulum-level
1. Theo chứng minh của @cor:lyap-linearization với $\mathbf{p} = \mathbf{0}$, $\dot V = -\lVert \mathbf{x} \rVert^2 + 2 \mathbf{x}^{\mathsf T} P \mathbf{g}$. Phần tử thứ hai của $P\mathbf{x}$ là $\frac12 x_1 + 2 x_2$, nên $2 \mathbf{x}^{\mathsf T} P \mathbf{g} = (x_1 + 4 x_2)(x_1 - \sin x_1)$.
2. $|x_1 + 4 x_2| \le 5 \lVert \mathbf{x} \rVert$ và $|x_1 - \sin x_1| \le \lVert \mathbf{x} \rVert^3 / 6$, nên số hạng thứ hai không vượt quá $\frac56 \lVert \mathbf{x} \rVert^4$.
3. Vậy $\dot V < 0$ khi $0 < \lVert \mathbf{x} \rVert^2 < \frac65$. Trên ellipse $V \le c$, $\lVert \mathbf{x} \rVert^2 \le c / 1.6096$, nhỏ hơn $\frac65$ khi $c < 1.9315$. Ellipse này compact, và @prop:lyap-sublevel đặt nó vào miền hút.
:::

::: solution exr:lyap-circle-outside
1. $\frac{d}{dt} r^2 = 2 x_2^2 (1 - r^2) \le 0$ chừng nào $r^2 \ge 1$. Đường tròn đơn vị bất biến, nên theo tính duy nhất, một nghiệm ở bên ngoài nó không thể chạm tới nó. Vậy $r^2$ không tăng và luôn lớn hơn $1$.
2. $c = (r^2 - 1)^2 \ge 1$, và $V \le c$ nghĩa là $r^2 \le 1 + \sqrt c$, một đĩa đóng. Nó compact và bất biến dương, vì $\dot V \le 0$. $E$ là đường tròn đơn vị cùng với đoạn của trục $x_1$ nằm trong đĩa. Trên trục, chỉ gốc tọa độ là một quỹ đạo, nên $M$ là đường tròn cùng với gốc tọa độ.
3. Khoảng cách từ nghiệm tới $M$ dần tới $0$, và nghiệm luôn cách gốc tọa độ ít nhất $1$. Vậy khoảng cách từ nó tới đường tròn dần tới $0$.
:::

::: solution exr:lyap-source
1. Các trị riêng của $-A$ có phần thực âm, nên $(-A)^{\mathsf T} P + P(-A) = -I$ có một nghiệm xác định dương $P$. Đây chính là $A^{\mathsf T} P + PA = I$.
2. Với $\mathbf{f}(\mathbf{x}) = A\mathbf{y} + \mathbf{g}(\mathbf{x})$, $\dot V = \lVert \mathbf{y} \rVert^2 + 2 \mathbf{y}^{\mathsf T} P \mathbf{g} \ge \big( 1 - 2 \lVert P \rVert \omega(r) \big) \lVert \mathbf{y} \rVert^2$. Chọn $\rho$ với $\omega(\rho) < 1/(4 \lVert P \rVert)$.
3. $V(\mathbf{p}) = 0$, $V > 0$ ở những nơi khác, và $\dot V > 0$ trên $B_\rho$ trừ tại $\mathbf{p}$. Lấy $G = B_\rho$ bỏ đi $\mathbf{p}$. Điều kiện 3 đúng, vì điểm biên duy nhất của $G$ trong $B_\rho$ là $\mathbf{p}$.
4. $A = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$ có các trị riêng $\frac12 (1 \pm i\sqrt3)$, nên gốc tọa độ không ổn định.
:::

::: solution exr:lyap-compute
1. $A = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$, với các trị riêng $\frac12 (-1 \pm i\sqrt3)$, và $P = \begin{pmatrix} 3/2 & -1/2 \\ -1/2 & 1 \end{pmatrix}$.
2. `LargestLevel` cho $c \approx 2.30$. Ellipse có diện tích $\pi c / \sqrt{\det P} = \pi c / \sqrt{5/4} \approx 6.46$.
3. Khoảng $37.5\%$ số điểm lưới bị hút, tức diện tích khoảng $13.5$.
4. Các điểm bị hút lấp đầy một miền tròn trịa quanh gốc tọa độ, lớn khoảng gấp đôi ellipse. Biên của nó là một đường cong kín, chính là quỹ đạo tuần hoàn của phương trình van der Pol chạy ngược thời gian. Chương 12 nghiên cứu những quỹ đạo như vậy.
:::

::: solution exr:lyap-lean
Theo quy tắc dây chuyền, $V' = 2 x x' + 2 y y' = -2x^2 - 2y^2$. Trong Lean, `HasDerivAt.pow` và `HasDerivAt.add` cho đạo hàm, và `ring` khớp dạng biểu thức. Hàm $V$ có đạo hàm không dương, nên nó không tăng theo `antitone_of_hasDerivAt_nonpos`, và sau khi `show` phát biểu điều kiện về dấu, `nlinarith` kiểm tra điều kiện đó. Tệp đã được kiểm tra với Mathlib.

```lean
theorem lyap_deriv (x y : ℝ → ℝ) (t : ℝ)
    (hx : HasDerivAt x (-x t) t) (hy : HasDerivAt y (-y t) t) :
    HasDerivAt (fun t => x t ^ 2 + y t ^ 2) (-2 * (x t ^ 2 + y t ^ 2)) t := by
  have h := (hx.pow 2).add (hy.pow 2)
  convert h using 1
  push_cast
  ring

theorem lyap_antitone (x y : ℝ → ℝ)
    (hx : ∀ t, HasDerivAt x (-x t) t) (hy : ∀ t, HasDerivAt y (-y t) t) :
    Antitone (fun t => x t ^ 2 + y t ^ 2) := by
  apply antitone_of_hasDerivAt_nonpos (fun t => lyap_deriv x y t (hx t) (hy t))
  intro t
  show -2 * (x t ^ 2 + y t ^ 2) ≤ 0
  nlinarith [sq_nonneg (x t), sq_nonneg (y t)]
```
:::

::: solution exr:lyap-basin-exact
1. $u' = -x_1' / x_1^2 = (x_1 - x_1^2 x_2) / x_1^2 = u - x_2$, và $x_2 = \xi_2 e^{-t}$. Hàm $C e^t + \frac12 \xi_2 e^{-t}$ là nghiệm của phương trình tuyến tính này, và $u(0) = 1/\xi_1$ xác định $C$.
2. Cho $\xi_1 \xi_2 < 2$. Khi đó $C = (2 - \xi_1 \xi_2) / (2 \xi_1) \ne 0$. Một không điểm của $u$ cần $e^{2t} = -\xi_2 / (2C) = \xi_1 \xi_2 / (\xi_1 \xi_2 - 2)$. Với $0 \le \xi_1 \xi_2 < 2$ vế phải không dương, và với $\xi_1 \xi_2 < 0$ nó nằm trong $(0, 1)$, cho $t < 0$. Vậy $u$ không có không điểm với $t \ge 0$, và $|u| \ge |C| e^t - \frac12 |\xi_2| \to \infty$. Do đó $x_1 = 1/u \to 0$. Với $\xi_1 = 0$, $x_1 = 0$ với mọi $t$.
3. Bây giờ $C$ và $\xi_1$ trái dấu, và $\frac12 \xi_2$ cùng dấu với $\xi_1$. Vậy $u$ có một không điểm tại nơi $e^{2t} = -\xi_2 / (2C) = \xi_1 \xi_2 / (\xi_1 \xi_2 - 2)$, và $x_1 = 1/u$ dần tới $\pm\infty$ ở đó.
4. $C = 0$, nên $x_1 = \xi_1 e^t$ và $x_2 = \xi_2 e^{-t}$, với $x_1 x_2 = 2$ với mọi $t$. Mỗi nhánh của hyperbol là một quỹ đạo, trên đó $x_1 \to \pm\infty$.
5. Các phần 2 đến 4 cho $\mathcal{A}(\mathbf{0}) = \{ x_1 x_2 < 2 \}$. Trên $\Omega_{c^*}$, $x_1^2 + x_2^2 \le c^*$, nên $|x_1 x_2| \le \frac12 c^* = 8/(3\sqrt3) \approx 1.54 < 2$.
:::

::: solution exr:lyap-sylvester
1. Với $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$, $L(P) = \begin{pmatrix} -2b & a - c \\ a - c & 2b \end{pmatrix}$. Ma trận này bằng $0$ khi và chỉ khi $b = 0$ và $a = c$. Nó bằng $-I$ chỉ khi $-2b = -1$ và $2b = -1$, điều không thể xảy ra.
2. $A^{\mathsf T} \mathbf{u} \mathbf{w}^{\mathsf T} = \lambda \mathbf{u} \mathbf{w}^{\mathsf T}$, và $\mathbf{u} \mathbf{w}^{\mathsf T} A = \mathbf{u} (A^{\mathsf T} \mathbf{w})^{\mathsf T} = \mu \mathbf{u} \mathbf{w}^{\mathsf T}$.
3. $A^{\mathsf T}$ có cùng các trị riêng với $A$. Nếu $\lambda + \mu = 0$, thì ma trận khác không $\mathbf{u} \mathbf{w}^{\mathsf T}$ nằm trong hạt nhân của $L$, mở rộng lên các ma trận phức. Phần thực và phần ảo của nó là các ma trận thực nằm trong hạt nhân, và một trong hai khác $0$.
4. Nếu $A$ chéo hóa được thì $A^{\mathsf T}$ cũng vậy, với một cơ sở gồm các vectơ riêng $\mathbf{u}_1, \dots, \mathbf{u}_n$. $n^2$ ma trận $\mathbf{u}_i \mathbf{u}_j^{\mathsf T}$ tạo thành một cơ sở của các ma trận phức cỡ $n \times n$, và theo phần 2 chúng là các vectơ riêng của $L$ với các trị riêng $\lambda_i + \lambda_j$. Khi không có tổng nào bằng $0$, $L$ khả nghịch trên các ma trận phức, và do đó khả nghịch trên các ma trận thực.
:::

::: solution exr:lyap-cubic-blowup
1. $(x_1^2 + x_2^2)^2 = x_1^4 + x_2^4 + 2 x_1^2 x_2^2$, và $0 \le 2 x_1^2 x_2^2 \le x_1^4 + x_2^4$. Vậy $\frac12 V^2 \le x_1^4 + x_2^4 \le V^2$, và $\dot V = 2(x_1^4 + x_2^4)$ nằm giữa $V^2$ và $2V^2$.
2. $V > 0$ dọc theo nghiệm, và $\frac{d}{dt} \frac1V = -\dot V / V^2 \le -1$. Vậy $\frac{1}{V(t)} \le \frac{1}{v_0} - t$, không dương khi $t \ge 1/v_0$.
3. $\frac{d}{dt} \frac1V \ge -2$, nên $\frac{1}{V(t)} \ge \frac{1}{v_0} - 2t$, và $V(t) \le v_0 / (1 - 2 v_0 t)$ bị chặn trên mỗi đoạn $[0, t_1]$ với $t_1 < 1/(2v_0)$. Theo @thm:exu-blowup nghiệm tồn tại ở đó.
4. Đầu mút phải $T$ của khoảng cực đại nằm trong $[1/(2v_0), 1/v_0]$. Theo @thm:exu-blowup nghiệm rời khỏi mọi tập compact khi $t \to T$, và vì $V$ tăng, $V \to \infty$.
:::

::: solution exr:lyap-krasovskii
1. $\mathbf{f}(\mathbf{x}) = \int_0^1 D\mathbf{f}(s\mathbf{x}) \mathbf{x} \, ds$ vì $\mathbf{f}(\mathbf{0}) = \mathbf{0}$. Với mỗi ma trận $B$, $\mathbf{x}^{\mathsf T} B \mathbf{x} = \frac12 \mathbf{x}^{\mathsf T} (B + B^{\mathsf T}) \mathbf{x}$, và giả thiết cho $\mathbf{x}^{\mathsf T} D\mathbf{f}(s\mathbf{x}) \mathbf{x} \le -\frac12 \lVert \mathbf{x} \rVert^2$. Theo bất đẳng thức Cauchy-Schwarz, $\lVert \mathbf{x} \rVert \lVert \mathbf{f}(\mathbf{x}) \rVert \ge \frac12 \lVert \mathbf{x} \rVert^2$.
2. $\nabla V = 2 D\mathbf{f}^{\mathsf T} \mathbf{f}$, nên $\dot V = 2 \mathbf{f}^{\mathsf T} D\mathbf{f} \, \mathbf{f} = \mathbf{f}^{\mathsf T} (D\mathbf{f} + D\mathbf{f}^{\mathsf T}) \mathbf{f} \le -\lVert \mathbf{f} \rVert^2$.
3. Theo phần 1, $V(\mathbf{x}) \ge \frac14 \lVert \mathbf{x} \rVert^2$, nên $V$ dương trừ tại $\mathbf{0}$, và $\{ V \le c \}$ đóng và nằm trong hình cầu bán kính $2\sqrt c$. Theo phần 2, $\dot V < 0$ trừ tại $\mathbf{0}$. Vậy mọi $\Omega_c$ đều nằm trong miền hút, và hợp của chúng là $\mathbb{R}^n$.
4. $D\mathbf{f} + D\mathbf{f}^{\mathsf T} + I = \begin{pmatrix} -3 - 6 x_1^2 & 2 \\ 2 & -3 - 6 x_2^2 \end{pmatrix}$ có vết âm và định thức $(3 + 6x_1^2)(3 + 6x_2^2) - 4 \ge 5$, nên nó xác định âm.
:::

::: solution exr:lyap-lyapunov-paper
1. Lyapunov nghiên cứu một chuyển động cho trước của một hệ cơ học và các chuyển động bị nhiễu xuất phát gần nó. Các biến $x_1, \dots, x_n$ là độ lệch của một chuyển động bị nhiễu so với chuyển động cho trước, nên chuyển động cho trước là $\mathbf{x} = \mathbf{0}$, tức $\mathbf{p}$ của ta. Chuyển động là ổn định nếu với mọi cận cho các độ lệch đều có các cận cho độ lệch ban đầu giữ chúng trong cận đó tại mọi thời điểm về sau, đó chính là @def:lyap-stable.
2. Các hàm $V$ của ông là xác định dấu, đó là điều kiện 1 của @def:lyap-function. Định lý ổn định đòi hỏi đạo hàm dọc theo các phương trình của chuyển động bị nhiễu có dấu ngược lại hoặc triệt tiêu, đó là điều kiện 2. Với ổn định tiệm cận, ông đòi hỏi đạo hàm xác định dấu và mang dấu ngược lại, như với một hàm Lyapunov ngặt. Ông cho phép các phương trình có hệ số phụ thuộc thời gian, nên ông còn đòi hỏi các cận cho $V$ đúng với mọi thời điểm.
3. Định lý của ông đòi hỏi một hàm $V$ có đạo hàm xác định dấu và nhận các giá trị cùng dấu với đạo hàm tại những điểm gần $\mathbf{0}$ tùy ý. Đây là trường hợp đơn giản nhất nêu sau @thm:lyap-chetaev, với $G$ là tập nơi $V$ mang dấu này.
4. Xét một hệ tuyến tính với hệ số hằng mà các nghiệm đặc trưng có phần thực âm. Ông chứng tỏ rằng với mỗi dạng toàn phương cho trước $W$ có một dạng toàn phương $V$ có đạo hàm là $W$, và $V$ xác định dấu khi $W$ xác định dấu. Với $W = -\mathbf{x}^{\mathsf T} Q \mathbf{x}$ và $V = \mathbf{x}^{\mathsf T} P \mathbf{x}$, đây là bước từ 1 suy ra 2 trong @thm:lyap-equation.
:::

::: solution exr:lyap-lasalle-paper
1. Theo ký hiệu của ta: $V$ thuộc lớp $C^1$, một nghiệm $\varphi_t(\boldsymbol{\xi})$ bị chặn với $t \ge 0$, và $V$ không tăng dọc theo nó, vì $\dot V \le 0$ trên một miền chứa nó. Kết luận là nghiệm dần tới tập bất biến lớn nhất trong $\{ \dot V = 0 \}$.
2. $\Omega$ đóng và nằm trong $K$, nên nó compact. Cho $\mathbf{q} = \lim \varphi_{s_k}(\boldsymbol{\xi})$ là một điểm của $\Omega$, và cho $t \ge 0$ thuộc $J(\mathbf{q})$. Theo @prop:dep-flow-continuous và @thm:exu-flow, $\varphi_t(\mathbf{q}) = \lim \varphi_{t + s_k}(\boldsymbol{\xi}) \in \Omega$. Vậy nghiệm đi qua $\mathbf{q}$ ở lại trong $K$, nó tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup, và $\Omega$ bất biến dương. Vì $\dot V \le 0$ trên $\Omega \subseteq K$, ta áp dụng được @thm:lyap-lasalle. Tập $M$ của định lý nằm trong tập con bất biến lớn nhất của $\{ \mathbf{x} \in K : \dot V(\mathbf{x}) = 0 \}$, nên nghiệm dần tới tập đó.
3. Lấy một miền bị chặn $\{ V < \ell \}$ mà trên đó $\dot V \le 0$, bao quanh một điểm cân bằng nơi $V$ đạt cực tiểu. Các nghiệm xuất phát trong miền này ở lại trong đó, nên chúng bị chặn, và nếu tập bất biến lớn nhất trong $\{ \dot V = 0 \}$ là điểm cân bằng, chúng dần tới điểm đó. Vậy miền này nằm trong miền hút. Đây là @prop:lyap-sublevel mà không cần dấu ngặt của $\dot V$.
4. $\dot E = x_2 (-x_1 + x_1^3 - x_2) + (x_1 - x_1^3) x_2 = -x_2^2 \le 0$. Với $c < \frac14$, cho $\Omega = \{ |x_1| < 1, E \le c \}$. Tại những nơi có $|x_1| = 1$, $E \ge \frac14$, nên $\Omega$ đóng và bị chặn, và một nghiệm trong $\Omega$ không thể tới các đường thẳng $|x_1| = 1$. Trên một quỹ đạo nằm trong $\{ x_2 = 0 \}$ bên trong $\Omega$, $x_2' = -x_1 + x_1^3 = 0$, nên $x_1 = 0$. Do đó $M = \{ \mathbf{0} \}$, và mọi nghiệm xuất phát trong $\Omega$ dần tới $\mathbf{0}$. Mỗi điểm với $|x_1| < 1$ và $E < \frac14$ nằm trong một tập như vậy.
:::
