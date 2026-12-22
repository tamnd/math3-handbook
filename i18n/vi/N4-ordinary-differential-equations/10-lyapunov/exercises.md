---
title: "Bài tập"
source: content/N4-ordinary-differential-equations/10-lyapunov/exercises.md
source_hash: "23ba5cf1"
translator: agent
reviewed_by: ""
---

::: exercise exr:lyap-scalar {level=1}
Với mỗi phương trình, tính $\dot V$ với $V = x^2$. Tìm một khoảng chứa $0$ mà trên đó $V$ là một hàm Lyapunov ngặt, và cho biết @thm:lyap-asymptotic và @prop:lyap-sublevel cho ta điều gì.

1. $x' = -x^3$.
2. $x' = -x + x^3$.
3. $x' = -\sin x$.
:::

::: exercise exr:lyap-vdot {level=1}
Tính $\dot V$ với $V = x_1^2 + x_2^2$ dọc theo mỗi trường, và xác định các định lý của Mục 10.2 và 10.3 nói gì về gốc tọa độ.

1. $x_1' = -x_1 + x_2$, $x_2' = -x_1 - x_2$.
2. $x_1' = x_2$, $x_2' = -x_1$.
3. $x_1' = -x_1^3 + x_2$, $x_2' = -x_1 - x_2^3$.
:::

::: exercise exr:lyap-equation-practice {level=1}
Cho $A = \begin{pmatrix} -1 & 1 \\ 0 & -2 \end{pmatrix}$.

1. Giải $A^{\mathsf T} P + PA = -I$ tìm $P$ đối xứng bằng cách so sánh các phần tử.
2. Kiểm tra rằng $P$ xác định dương.
3. Tính $\dot V$ với $V = \mathbf{x}^{\mathsf T} P \mathbf{x}$ dọc theo $\mathbf{x}' = A\mathbf{x}$, và kiểm tra rằng nó bằng $-\lVert \mathbf{x} \rVert^2$.
:::

::: exercise exr:lyap-gradient-check {level=1}
Một trường $(f_1, f_2)$ thuộc lớp $C^1$ trên $\mathbb{R}^2$ là một trường gradient khi và chỉ khi $\partial f_1 / \partial x_2 = \partial f_2 / \partial x_1$.

1. Chứng tỏ rằng $x_1' = -2 x_1 - x_2$, $x_2' = -x_1 - 2 x_2$ là một hệ gradient, và tìm $V$.
2. Chứng tỏ rằng $x_1' = -x_1 + x_2$, $x_2' = -x_1 - x_2$ không phải là một hệ gradient.
3. Tìm một hàm Hamilton $H$ cho điểm yên ngựa $x_1' = x_1$, $x_2' = -x_2$. Vì sao @prop:lyap-hamiltonian không làm cho gốc tọa độ ổn định?
:::

::: exercise exr:lyap-cubic-friction {level=2}
Xét $x_1' = x_2$, $x_2' = -x_1 - x_2^3$ từ @ex:lyap-center-cubic, với $V = x_1^2 + x_2^2$ và $\dot V = -2 x_2^4$.

1. Dùng @cor:lyap-lasalle-asymptotic để chứng tỏ $\mathbf{0}$ ổn định tiệm cận.
2. Dùng @thm:lyap-lasalle với các đĩa $V \le c$ để chứng tỏ mọi nghiệm đều dần tới $\mathbf{0}$.
3. Làm tương tự với $x_1' = x_2$, $x_2' = -x_1^3 - x_2$ và $V = \frac12 x_1^4 + x_2^2$.
:::

::: exercise exr:lyap-basin-open {level=2}
Cho $\mathbf{p}$ ổn định tiệm cận, với mọi nghiệm xuất phát từ $B_\eta$ dần tới $\mathbf{p}$.

1. Cho $\boldsymbol{\xi} \in \mathcal{A}(\mathbf{p})$. Chứng tỏ rằng $\varphi_T(\boldsymbol{\xi}) \in B_\eta$ với một $T \ge 0$ nào đó, và dùng @prop:dep-flow-continuous để chứng tỏ rằng có một hình cầu tâm $\boldsymbol{\xi}$ nằm trong $\mathcal{A}(\mathbf{p})$.
2. Chứng tỏ rằng $\mathcal{A}(\mathbf{p})$ liên thông đường.
3. Chứng tỏ rằng $\mathcal{A}(\mathbf{p})$ không phải là toàn bộ $\mathbb{R}$ với $x' = x - x^3$ và $\mathbf{p} = 1$, và tìm nó.
:::

::: exercise exr:lyap-exponential {level=2}
Trong bối cảnh của @cor:lyap-linearization, cho $0 < \mu \le \nu$ là trị riêng nhỏ nhất và lớn nhất của $P$, sao cho $\mu \lVert \mathbf{y} \rVert^2 \le V \le \nu \lVert \mathbf{y} \rVert^2$.

1. Chọn $c > 0$ với $\{ V \le c \} \subseteq B_\rho$. Chứng tỏ rằng một nghiệm xuất phát trong $\{ V \le c \}$ ở lại trong đó.
2. Dùng $\dot V \le -\frac12 \lVert \mathbf{y} \rVert^2$ để chứng tỏ $V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) e^{-t / (2\nu)}$.
3. Suy ra $\lVert \mathbf{x}(t) - \mathbf{p} \rVert \le \sqrt{\nu / \mu} \, \lVert \boldsymbol{\xi} - \mathbf{p} \rVert \, e^{-t / (4\nu)}$.
4. Tính tốc độ $1/(4\nu)$ cho con lắc của @ex:lyap-pendulum-quadratic, và so sánh nó với phần thực của các trị riêng.
:::

::: exercise exr:lyap-pendulum-level {level=2}
Chứng minh một phần của phép tính trong @ex:lyap-pendulum-quadratic. Viết $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{g}(\mathbf{x})$ với $\mathbf{g}(\mathbf{x}) = (0, x_1 - \sin x_1)$.

1. Chứng tỏ $\dot V = -\lVert \mathbf{x} \rVert^2 + (x_1 + 4 x_2)(x_1 - \sin x_1)$.
2. Dùng $|x_1 - \sin x_1| \le |x_1|^3 / 6$ để chứng tỏ $\dot V \le -\lVert \mathbf{x} \rVert^2 \big( 1 - \frac56 \lVert \mathbf{x} \rVert^2 \big)$.
3. Trị riêng nhỏ hơn của $P$ xấp xỉ $1.6096$. Chứng tỏ rằng mỗi ellipse $V \le c$ với $c < 1.93$ nằm trong miền hút của $\mathbf{0}$.
:::

::: exercise exr:lyap-circle-outside {level=2}
Hoàn thành @ex:lyap-lasalle-circle cho một điểm $\boldsymbol{\xi}$ với $r^2 = \xi_1^2 + \xi_2^2 \ge 2$.

1. Chứng tỏ rằng $r^2$ không tăng dọc theo nghiệm và luôn ít nhất bằng $1$.
2. Cho $c = V(\boldsymbol{\xi})$. Chứng tỏ rằng $\Omega = \{ V \le c \}$ là một đĩa đóng, và tìm $E$ và $M$ cho nó.
3. Kết luận rằng nghiệm dần tới đường tròn đơn vị.
:::

::: exercise exr:lyap-source {level=2}
Cho $\mathbf{p}$ là một điểm cân bằng, và giả sử mọi trị riêng của $A = D\mathbf{f}(\mathbf{p})$ có phần thực dương.

1. Áp dụng @thm:lyap-equation cho $-A$ để tìm một $P$ xác định dương với $A^{\mathsf T} P + PA = I$.
2. Như trong chứng minh @cor:lyap-linearization, chứng tỏ rằng $V = (\mathbf{x} - \mathbf{p})^{\mathsf T} P (\mathbf{x} - \mathbf{p})$ có $\dot V \ge \frac12 \lVert \mathbf{x} - \mathbf{p} \rVert^2$ trên một hình cầu tâm $\mathbf{p}$.
3. Kết luận bằng @thm:lyap-chetaev rằng $\mathbf{p}$ không ổn định.
4. Áp dụng điều này cho gốc tọa độ của phương trình van der Pol $x_1' = x_2$, $x_2' = -x_1 + (1 - x_1^2) x_2$.
:::

::: exercise exr:lyap-compute {level=2 compute=true}
Hệ van der Pol đảo ngược là $x_1' = -x_2$, $x_2' = x_1 + (x_1^2 - 1) x_2$. Dùng gói Go `lyapunov` hoặc chương trình của riêng bạn.

1. Giải phương trình Lyapunov của tuyến tính hóa tại $\mathbf{0}$ với $Q = I$.
2. Tìm mức $c$ lớn nhất sao cho $\dot V < 0$ trên các ellipse $V = c'$ với $0 < c' < c$, và tính diện tích của ellipse $V \le c$.
3. Ước lượng miền hút của $\mathbf{0}$ bằng @alg:lyap-basin trên một lưới $121 \times 121$ điểm trong $[-3, 3]^2$, và ước lượng diện tích của nó.
4. Vẽ các điểm của lưới bị hút. Biên của miền hút trông như thế nào?
:::

::: exercise exr:lyap-lean {level=2 lean=true}
Cho $x, y \colon \mathbb{R} \to \mathbb{R}$ là nghiệm của $x' = -x$, $y' = -y$, cho dưới dạng `HasDerivAt x (-x t) t` và `HasDerivAt y (-y t) t` với mọi `t`. Hãy chứng minh trong Lean rằng $V(t) = x(t)^2 + y(t)^2$ có đạo hàm $-2 V(t)$, và rằng $V$ là hàm không tăng.
:::

::: lean exr:lyap-lean
:::

::: exercise exr:lyap-basin-exact {level=3}
Xét hệ @eq:lyap-basin-system, $x_1' = -x_1 + x_1^2 x_2$, $x_2' = -x_2$, từ @ex:lyap-basin.

1. Cho $\xi_1 \ne 0$. Chứng tỏ rằng $u = 1/x_1$ là nghiệm của $u' = u - \xi_2 e^{-t}$ chừng nào $x_1 \ne 0$, và rằng $u(t) = C e^t + \frac12 \xi_2 e^{-t}$ với $C = 1/\xi_1 - \frac12 \xi_2$.
2. Chứng tỏ rằng $x_1(t) \to 0$ khi $\xi_1 \xi_2 < 2$.
3. Cho $\xi_1 \xi_2 > 2$. Chứng tỏ rằng $x_1$ bùng nổ tại thời điểm $\frac12 \ln \frac{\xi_1 \xi_2}{\xi_1 \xi_2 - 2}$.
4. Cho $\xi_1 \xi_2 = 2$. Tìm nghiệm, và chứng tỏ rằng hyperbol $x_1 x_2 = 2$ gồm hai quỹ đạo.
5. Kết luận rằng $\mathcal{A}(\mathbf{0}) = \{ x_1 x_2 < 2 \}$, và kiểm tra rằng miền $\Omega_{c^*}$ của @ex:lyap-basin nằm trong đó.
:::

::: exercise exr:lyap-sylvester {level=3}
Cho $L(P) = A^{\mathsf T} P + PA$ trên các ma trận cỡ $n \times n$.

1. Với $A = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, tính $L(P)$ với $P$ đối xứng. Chứng tỏ rằng $L(P) = 0$ đúng với các bội của $I$ và chỉ với chúng, và rằng $L(P) = -I$ vô nghiệm.
2. Cho $A^{\mathsf T} \mathbf{u} = \lambda \mathbf{u}$ và $A^{\mathsf T} \mathbf{w} = \mu \mathbf{w}$, với các vectơ phức $\mathbf{u}, \mathbf{w} \ne \mathbf{0}$. Chứng tỏ rằng $L(\mathbf{u} \mathbf{w}^{\mathsf T}) = (\lambda + \mu) \mathbf{u} \mathbf{w}^{\mathsf T}$.
3. Suy ra rằng $L$ không khả nghịch khi $A$ có hai trị riêng có tổng bằng $0$, chẳng hạn $\pm i\omega$ hoặc $\pm 1$.
4. Cho $A$ chéo hóa được. Chứng tỏ rằng các trị riêng của $L$ là các tổng $\lambda_i + \lambda_j$ của các trị riêng của $A$, và rằng $L$ khả nghịch khi không có tổng nào như vậy bằng $0$.
:::

::: exercise exr:lyap-cubic-blowup {level=3}
Xét $x_1' = -x_2 + x_1^3$, $x_2' = x_1 + x_2^3$ từ @ex:lyap-cubic-unstable, với $V = x_1^2 + x_2^2$ và $V(\boldsymbol{\xi}) = v_0 > 0$.

1. Chứng tỏ $V^2 \le 2(x_1^4 + x_2^4) \le 2V^2$, sao cho $V^2 \le \dot V \le 2 V^2$ dọc theo các nghiệm.
2. Chứng tỏ rằng $\frac{d}{dt} \frac{1}{V} \le -1$, và suy ra rằng nghiệm không thể tồn tại với $t \ge 1/v_0$.
3. Chứng tỏ theo cách tương tự rằng nó tồn tại với $0 \le t < 1/(2 v_0)$.
4. Kết luận bằng @thm:exu-blowup rằng $\lVert \mathbf{x}(t) \rVert \to \infty$ tại một thời điểm giữa $1/(2 v_0)$ và $1/v_0$.
:::

::: exercise exr:lyap-krasovskii {level=3}
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên $\mathbb{R}^n$ với $\mathbf{f}(\mathbf{0}) = \mathbf{0}$, và giả sử $D\mathbf{f}(\mathbf{x}) + D\mathbf{f}(\mathbf{x})^{\mathsf T} + I$ nửa xác định âm với mọi $\mathbf{x}$.

1. Chứng tỏ $\mathbf{x}^{\mathsf T} \mathbf{f}(\mathbf{x}) = \int_0^1 \mathbf{x}^{\mathsf T} D\mathbf{f}(s\mathbf{x}) \mathbf{x} \, ds \le -\frac12 \lVert \mathbf{x} \rVert^2$, và suy ra $\lVert \mathbf{f}(\mathbf{x}) \rVert \ge \frac12 \lVert \mathbf{x} \rVert$.
2. Cho $V = \lVert \mathbf{f} \rVert^2$. Chứng tỏ rằng $\dot V = \mathbf{f}^{\mathsf T} \big( D\mathbf{f} + D\mathbf{f}^{\mathsf T} \big) \mathbf{f} \le -V$.
3. Dùng @prop:lyap-sublevel để chứng tỏ $\mathbf{0}$ ổn định tiệm cận toàn cục.
4. Kiểm tra điều kiện với $x_1' = -2 x_1 + x_2 - x_1^3$, $x_2' = x_1 - 2 x_2 - x_2^3$.
:::

::: exercise exr:lyap-lyapunov-paper {level=4 source=lyapunov1992}
Luận án của Lyapunov [@lyapunov1992] có hai phương pháp. Phương pháp thứ hai dùng các hàm $V$ của các độ lệch $x_1, \dots, x_n$ so với một chuyển động.

1. Tìm định nghĩa của ông về một chuyển động ổn định, và so sánh nó với @def:lyap-stable. Cái gì đóng vai trò của $\mathbf{p}$, và “chuyển động bị nhiễu” của ông là gì?
2. Tìm định lý của ông về tính ổn định với một hàm $V$ có đạo hàm mang dấu ngược lại hoặc triệt tiêu, và định lý của ông về tính ổn định tiệm cận. So sánh các giả thiết của chúng với @thm:lyap-stability và @thm:lyap-asymptotic.
3. Tìm định lý đầu tiên của ông về tính không ổn định, và so sánh nó với trường hợp đơn giản nhất của @thm:lyap-chetaev.
4. Tìm kết quả của ông về các hệ tuyến tính với hệ số hằng và một dạng toàn phương $V$. So sánh nó với @thm:lyap-equation.
:::

::: exercise exr:lyap-lasalle-paper {level=4 source=lasalle1960}
LaSalle [@lasalle1960] chứng minh rằng một nghiệm bị chặn mà dọc theo nó $V$ không tăng thì dần tới tập bất biến lớn nhất nằm trong tập nơi $\dot V = 0$.

1. Tìm định lý này, và viết các giả thiết của nó theo ký hiệu của @thm:lyap-lasalle.
2. Cho nghiệm đi qua $\boldsymbol{\xi}$ ở lại, với $t \ge 0$, trong một tập compact $K \subseteq U$ mà trên đó $\dot V \le 0$. Chứng tỏ rằng bao đóng $\Omega$ của $\{ \varphi_t(\boldsymbol{\xi}) : t \ge 0 \}$ là compact và bất biến dương, và suy ra kết luận của LaSalle từ @thm:lyap-lasalle.
3. Giải thích cách ông dùng định lý để ước lượng một miền hút, và so sánh với @prop:lyap-sublevel.
4. Xét $x_1' = x_2$, $x_2' = -x_1 + x_1^3 - x_2$ với $E = \frac12 x_2^2 + \frac12 x_1^2 - \frac14 x_1^4$. Chứng tỏ rằng mọi nghiệm với $|x_1| < 1$ và $E < \frac14$ đều dần tới $\mathbf{0}$.
:::
