---
title: Một hàm Lyapunov
source: content/C23-mathematical-biology/02-competing-species/06-lvco-lyapunov.md
source_hash: "e54f64f8"
translator: agent
reviewed_by: ""
---

Trong @thm:lvco-two-competitors với $a, b < 1$, điểm cân bằng trong hút mọi điểm xuất phát dương. Chứng minh đã dùng mặt phẳng. Với $n$ loài, ta cần một công cụ khác. Tích phân đầu $H$ của @eq:phpl-lv-integral là $d(x - x^* \ln x) + b(y - y^* \ln y)$ với $(x^*, y^*) = (c/d, a/b)$, theo ký hiệu của @def:phpl-lotka-volterra. Nó không đổi dọc theo các chu trình của vật săn mồi và con mồi của nó. Với các trọng số khác, một tổng có cùng dạng giảm dọc theo các nghiệm của nhiều hệ khác.

## Hàm số

Cho $\mathbf{x}^*$ là một điểm cân bằng trong của @eq:lvco-general, và cho $w_1, \dots, w_n > 0$ là các trọng số, với $D = \operatorname{diag}(w_1, \dots, w_n)$. Đặt
$$ V(\mathbf{x}) = \sum_{i=1}^{n} w_i \Big( x_i - x_i^* - x_i^* \ln \frac{x_i}{x_i^*} \Big) , \qquad \mathbf{x} \in \mathbb{R}^n_{>0} . $$ {#eq:lvco-volterra-function}
Hàm $s \mapsto s - a - a \ln(s/a)$ trên $(0, \infty)$ có đạo hàm $1 - a/s$, nên nó lồi và có giá trị nhỏ nhất $0$ tại $s = a$. Nó dần tới $\infty$ khi $s \to 0$ và khi $s \to \infty$. Vậy $V \ge 0$ trên $\mathbb{R}^n_{>0}$, với $V(\mathbf{x}) = 0$ chỉ tại $\mathbf{x}^*$, và với mỗi $k > 0$, tập $\{ \mathbf{x} \in \mathbb{R}^n_{>0} : V(\mathbf{x}) \le k \}$ bị chặn và giữ một khoảng cách dương tới các mặt. Nó đóng trong $\mathbb{R}^n$, nên nó là một tập con compact của $\mathbb{R}^n_{>0}$.

Dọc theo một nghiệm, $\mathbf{r} = -A\mathbf{x}^*$ cho $(\mathbf{r} + A\mathbf{x})_i = (A(\mathbf{x} - \mathbf{x}^*))_i$, và
$$ \begin{aligned} \dot V &= \sum_i w_i \Big( 1 - \frac{x_i^*}{x_i} \Big) x_i' = \sum_i w_i (x_i - x_i^*) \big( A (\mathbf{x} - \mathbf{x}^*) \big)_i \\ &= \tfrac12 (\mathbf{x} - \mathbf{x}^*)^{\mathsf T} (DA + A^{\mathsf T} D) (\mathbf{x} - \mathbf{x}^*) . \end{aligned} $$ {#eq:lvco-vdot}
Bước cuối dùng $\mathbf{u}^{\mathsf T} D A \mathbf{u} = \mathbf{u}^{\mathsf T} A^{\mathsf T} D \mathbf{u}$, vì một số bằng chuyển vị của chính nó.

::: theorem thm:lvco-global-stability (Ổn định toàn cục với các trọng số) {lean="none: Mathlib có hàm logarit và các dạng toàn phương, nhưng chưa có lý thuyết Lyapunov cho phương trình vi phân"}
Cho $\mathbf{x}^*$ là một điểm cân bằng trong của @eq:lvco-general, và cho $D = \operatorname{diag}(w_1, \dots, w_n)$ với mọi $w_i > 0$.

1. Nếu $DA + A^{\mathsf T} D$ nửa xác định âm, thì $\mathbf{x}^*$ ổn định, và nghiệm xuất phát từ mỗi $\mathbf{x}(0) \in \mathbb{R}^n_{>0}$ tồn tại với mọi $t \ge 0$ và ở lại trong một tập con compact của $\mathbb{R}^n_{>0}$. Khoảng cách từ nó tới tập con bất biến lớn nhất của $Z = \{ \mathbf{x} \in \mathbb{R}^n_{>0} : (\mathbf{x} - \mathbf{x}^*)^{\mathsf T} (DA + A^{\mathsf T}D)(\mathbf{x} - \mathbf{x}^*) = 0 \}$ dần tới $0$.
2. Nếu $DA + A^{\mathsf T} D$ xác định âm, thì $\mathbf{x}^*$ ổn định tiệm cận, và miền hút của nó là toàn bộ $\mathbb{R}^n_{>0}$.
:::

::: proof
Theo @eq:lvco-vdot, $\dot V \le 0$ trên $\mathbb{R}^n_{>0}$ trong cả hai trường hợp. $V$ thuộc lớp $C^1$ trên tập mở $\mathbb{R}^n_{>0}$, nó bằng $0$ tại $\mathbf{x}^*$, và nó dương ở mọi nơi khác. Vậy nó là một hàm Lyapunov tại $\mathbf{x}^*$ theo nghĩa của @def:lyap-function, và $\mathbf{x}^*$ ổn định theo @thm:lyap-stability. Cho $\mathbf{x}(0) \in \mathbb{R}^n_{>0}$, và lấy $k = V(\mathbf{x}(0)) + 1$. Tập $\Omega_k = \{ \mathbf{x} \in \mathbb{R}^n_{>0} : V(\mathbf{x}) \le k \}$ compact, nên theo @prop:lyap-sublevel nó bất biến dương, và nghiệm tồn tại với mọi $t \ge 0$ và ở lại trong $\Omega_k$.

1. Áp dụng @thm:lyap-lasalle cho $V$ trên $U = \mathbb{R}^n_{>0}$ và tập compact, bất biến dương $\Omega_k$. Tập các điểm của $\Omega_k$ tại đó $\dot V = 0$ nằm trong $Z$, nên khoảng cách từ $\mathbf{x}(t)$ tới tập con bất biến lớn nhất của $Z$ dần tới $0$.
2. Nếu ma trận xác định âm, thì $\dot V(\mathbf{x}) < 0$ với $\mathbf{x} \ne \mathbf{x}^*$. Theo @prop:lyap-sublevel, $\mathbf{x}^*$ ổn định tiệm cận và $\Omega_k$ nằm trong miền hút của nó. Mọi điểm của $\mathbb{R}^n_{>0}$ đều nằm trong một $\Omega_k$ nào đó.
:::

Định lý đòi hỏi các trọng số tồn tại, và nó không nói cách tìm chúng. Với một số hệ, không có trọng số nào dùng được, dù điểm cân bằng trong hút các nghiệm ở gần nó. Lấy $\mathbf{r} = (1, -1)$ và $A = \begin{pmatrix} 1 & -2 \\ 3 & -2 \end{pmatrix}$, với $\mathbf{x}^* = (1, 1)$. Ma trận Jacobi tại $\mathbf{x}^*$ là $\operatorname{diag}(\mathbf{x}^*) A = A$, với các trị riêng $-0.5 \pm 1.9365 i$, nên $\mathbf{x}^*$ ổn định tiệm cận theo @cor:lyap-linearization. Nhưng phần tử $(1, 1)$ của $DA + A^{\mathsf T}D$ là $2 w_1 > 0$ với mọi trọng số.

::: example ex:lvco-weights (Hai loài cạnh tranh với các trọng số)
Lấy hai loài cạnh tranh @eq:lvco-competition với $a, b < 1$, để $E = (x^*, y^*)$ là một điểm cân bằng trong. Ở đây
$$ A = \begin{pmatrix} -1 & -a \\ -\rho b & -\rho \end{pmatrix} , \qquad DA + A^{\mathsf T} D = \begin{pmatrix} -2 w_1 & -a w_1 - \rho b w_2 \\ -a w_1 - \rho b w_2 & -2 \rho w_2 \end{pmatrix} . $$
Đường chéo âm, nên ma trận xác định âm khi và chỉ khi định thức của nó dương: $4 \rho w_1 w_2 > (a w_1 + \rho b w_2)^2$. Thử $w_1 = \rho b$ và $w_2 = a$. Khi đó $a w_1 + \rho b w_2 = 2 \rho a b$, và điều kiện trở thành $4 \rho^2 ab > 4 \rho^2 a^2 b^2$, tức là $ab < 1$. Điều này đúng vì $a, b < 1$. Vậy $E$ hút mọi điểm xuất phát dương, theo một lập luận không cần đến mặt phẳng. @exr:lvco-best-weights tìm mọi trọng số dùng được.

Với $a = b = 0.5$ và $\rho = 1$, các trọng số $(0.5, 0.5)$, sau khi chia cho $0.5$, cho các trọng số $(1, 1)$. Với $u = x - 2/3$ và $v = y - 2/3$,
$$ \dot V = \tfrac12 \begin{pmatrix} u & v \end{pmatrix} \begin{pmatrix} -2 & -1 \\ -1 & -2 \end{pmatrix} \begin{pmatrix} u \\ v \end{pmatrix} = -(u^2 + uv + v^2) , $$
và $u^2 + uv + v^2 = (u + v/2)^2 + 3v^2/4 > 0$ với $(u, v) \ne (0, 0)$. @fig:lvco-lyapunov cho thấy các đường mức của $V$ và nghiệm của @ex:lvco-velocity, nghiệm này cắt mỗi đường mức theo hướng vào trong.
:::

::: figure fig:lvco-lyapunov {fig=c23-lvco-lyapunov width=0.6}
Các đường mức của $V(x, y) = x - x^* - x^* \ln(x/x^*) + y - y^* - y^* \ln(y/y^*)$ với $x^* = y^* = 2/3$, cho hai loài cạnh tranh với $a = b = 0.5$ và $\rho = 1$. Các đường cong này đóng và nằm cách xa các trục. Nghiệm xuất phát từ $(0.1, 0.9)$ cắt mỗi đường cong theo hướng vào trong và dần tới $E$.
:::

## Một vật săn mồi với một con mồi có sức chứa

::: corollary cor:lvco-predator-capacity (Vật săn mồi và một con mồi logistic) {lean="none: phụ thuộc vào định lý ở trên, định lý này chưa có trong Mathlib"}
Cho $K, \sigma, d > 0$, và xét
$$ x' = x \Big( 1 - \frac{x}{K} - y \Big) , \qquad y' = y (\sigma x - d) . $$ {#eq:lvco-predator-logistic}

1. Nếu $K > d/\sigma$, thì mọi nghiệm xuất phát từ góc phần tư mở đều dần tới $\mathbf{x}^* = \big( d/\sigma, \, 1 - d/(\sigma K) \big)$, và $\mathbf{x}^*$ ổn định tiệm cận.
2. Nếu $K \le d/\sigma$, thì mọi nghiệm với $x(0) > 0$ và $y(0) \ge 0$ đều dần tới $(K, 0)$.
:::

Ở đây $\sigma$ là tốc độ mà con mồi bị ăn biến thành vật săn mồi, và $d$ là tốc độ chết của vật săn mồi. Số $d/\sigma$ là mức hòa vốn của vật săn mồi: mức con mồi tại đó vật săn mồi không tăng cũng không giảm.

::: proof
1. Cho $K > d/\sigma$. Khi đó $\mathbf{x}^*$ có cả hai tọa độ dương và là một điểm cân bằng trong, với $\mathbf{r} = (1, -d)$ và $A = \begin{pmatrix} -1/K & -1 \\ \sigma & 0 \end{pmatrix}$. Lấy $D = \operatorname{diag}(\sigma, 1)$. Khi đó
$$ DA + A^{\mathsf T} D = \begin{pmatrix} -2\sigma/K & 0 \\ 0 & 0 \end{pmatrix} , \qquad \dot V = -\frac{\sigma}{K} (x - x_1^*)^2 . $$
Ma trận nửa xác định âm. Theo phần 1 của @thm:lvco-global-stability, $\mathbf{x}^*$ ổn định, và mỗi nghiệm xuất phát từ $\mathbb{R}^n_{>0}$ dần tới tập con bất biến lớn nhất của $Z = \{ x = x_1^* \}$. Trên một nghiệm ở lại trong $Z$ ta có $x' = 0$, nên $1 - x_1^*/K - y = 0$ và $y = x_2^*$. Vậy tập con bất biến lớn nhất là $\{ \mathbf{x}^* \}$, và mọi nghiệm xuất phát từ $\mathbb{R}^n_{>0}$ đều dần tới $\mathbf{x}^*$. Một điểm cân bằng ổn định hút mọi nghiệm ở gần thì ổn định tiệm cận.
2. Cho $K \le d/\sigma$. Trên $U = (0, \infty) \times \mathbb{R}$, đặt
$$ V(x, y) = \sigma \Big( x - K - K \ln \frac{x}{K} \Big) + y . $$
Dọc theo một nghiệm,
$$ \dot V = \sigma (x - K) \Big( 1 - \frac{x}{K} - y \Big) + y (\sigma x - d) = -\frac{\sigma}{K} (x - K)^2 + y (\sigma K - d) . $$
Với $y \ge 0$, cả hai số hạng đều $\le 0$. Cho $x(0) > 0$ và $y(0) \ge 0$, và gọi $\Omega$ là tập các điểm của $U$ với $y \ge 0$ và $V \le V(x(0), y(0))$. Nó compact, vì $V \to \infty$ khi $x \to 0$, khi $x \to \infty$ và khi $y \to \infty$, và nó bất biến dương, vì trục $y = 0$ bất biến và $\dot V \le 0$ trên $\Omega$. Trên $\Omega$, $\dot V = 0$ buộc $x = K$, và cả $y = 0$ khi $\sigma K < d$. Một nghiệm ở lại trên đường thẳng $x = K$ có $0 = x' = -Ky$, nên $y = 0$. Trong cả hai trường hợp, tập con bất biến lớn nhất là $\{(K, 0)\}$, và @thm:lyap-lasalle cho khẳng định cần chứng minh.
:::

Hai trường hợp gặp nhau tại $K = d/\sigma$. Khi sức chứa của con mồi tăng qua mức hòa vốn của vật săn mồi, điểm cân bằng $(K, 0)$ chuyển vai trò của nó cho $\mathbf{x}^*$, điểm này đi vào góc phần tư mở qua $(K, 0)$. Ví dụ, với $\sigma = d = 1$, số $K = 2$ cho $\mathbf{x}^* = (1, 0.5)$, và $K = 1$ cho giới hạn $(1, 0)$.

::: pitfall pit:lvco-semidefinite (Một ma trận nửa xác định là chưa đủ)
Phần 1 của @thm:lvco-global-stability cho tính ổn định, không cho sự hút. Lấy $x' = x(1 - y)$, $y' = y(x - 1)$, với $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $D = I$. Khi đó $DA + A^{\mathsf T} D = 0$, ma trận này nửa xác định âm, và $\dot V = 0$ ở mọi nơi. Mọi quỹ đạo khác $(1, 1)$ đều là một đường cong đóng, một đường mức của $V$ (@thm:phpl-lotka-volterra), nên không quỹ đạo nào dần tới $(1, 1)$. Ở đây chính $Z = \mathbb{R}^2_{>0}$ là bất biến, và nguyên lý LaSalle không cho thông tin gì.
:::

::: check chk:lvco-lyapunov
1. Tính $V$ của @eq:lvco-volterra-function tại $(1, 1)$ với $n = 2$, $\mathbf{x}^* = (2/3, 2/3)$ và các trọng số $(1, 1)$, chính xác tới bốn chữ số.
2. Với hai loài cạnh tranh có $a = 0.5$, $b = 0.8$ và $\rho = 2$, kiểm tra rằng các trọng số $w_1 = \rho b$ và $w_2 = a$ làm cho $DA + A^{\mathsf T}D$ xác định âm.
3. Trong @cor:lvco-predator-capacity với $\sigma = 2$ và $d = 1$, với những $K$ nào thì vật săn mồi sống sót?
:::
