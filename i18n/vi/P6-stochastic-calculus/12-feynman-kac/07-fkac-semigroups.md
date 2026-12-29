---
title: Nửa nhóm Feller và phương trình tiến
source: content/P6-stochastic-calculus/12-feynman-kac/07-fkac-semigroups.md
source_hash: "dbbb4bf5"
translator: agent
reviewed_by: ""
---

Một không gian tốt cho các toán tử $P_t$ là $C_0 = C_0(\mathbb{R}^d)$, không gian các hàm liên tục dần tới $0$ ở vô cực, với chuẩn $\lVert f \rVert = \sup \lvert f \rvert$. Đó là một không gian Banach gồm các hàm liên tục đều.

::: definition def:fkac-feller-semigroup (Nửa nhóm Feller)
Một **nửa nhóm Feller** (Feller semigroup) là một họ $(P_t)_{t \ge 0}$ các toán tử tuyến tính từ $C_0$ vào $C_0$ sao cho:

1. $P_0 f = f$ và $P_{t + s} f = P_t P_s f$ với mọi $s, t \ge 0$;
2. nếu $0 \le f \le 1$ thì $0 \le P_t f \le 1$;
3. $\lVert P_t f - f \rVert \to 0$ khi $t \downarrow 0$, với mỗi $f \in C_0$.

Toán tử sinh của nó là $A f = \lim_{t \downarrow 0} (P_t f - f)/t$, một giới hạn trong $C_0$, trên miền xác định $D(A)$ gồm các $f$ mà giới hạn này tồn tại.
:::

Phần 2, áp dụng cho phần dương và phần âm của $f$, cho $\lVert P_t f \rVert \le \lVert f \rVert$.

::: proposition prop:fkac-feller (Quá trình khuếch tán cho nửa nhóm Feller)
Cho $X$ là một khuếch tán Itô. Khi đó $P_t f(x) = \mathbb{E}_x f(X_t)$ là một nửa nhóm Feller.
:::

::: proof
*Bước 1: cận.* Theo @prop:ssde-feller, $P_t f$ bị chặn và liên tục với $f \in C_0$, và phần 2 của @def:fkac-feller-semigroup là rõ ràng. Gọi $K$ là hằng số của @eq:ssde-lipschitz và đặt $g(y) = (1 + \lvert y \rvert^2)^{-1}$. Khi đó $\nabla g = -2 g^2 y$ và $\partial_{ij} g = -2 g^2 \delta_{ij} + 8 g^3 y_i y_j$, nên
$$ \mathcal{L} g = -2 g^2 \, b \cdot y - g^2 \operatorname{tr} a + 4 g^3 \, y^T a y . $$
Vì $\lvert b(y) \rvert \lvert y \rvert \le 2K (1 + \lvert y \rvert^2)$, $\operatorname{tr} a = \lvert \sigma \rvert^2 \le 2K^2 (1 + \lvert y \rvert^2)$ và $y^T a y \le \lvert \sigma \rvert^2 \lvert y \rvert^2$, ta được $\lvert \mathcal{L} g \rvert \le C g$ với $C = 4K + 10K^2$, và $\lvert \sigma^T \nabla g \rvert \le 4K$. Theo công thức Itô (@thm:itof-ito), $g(X_t) - g(x) - \int_0^t \mathcal{L} g(X_s) \, ds$ là tích phân của một quá trình bị chặn theo $B$, một martingale có trung bình $0$ (@thm:itoi-integral). Vậy $\phi(t) = \mathbb{E}_x g(X_t)$ thỏa mãn $\phi(t) \le g(x) + C \int_0^t \phi(s) \, ds$, và bổ đề Grönwall (@lem:ssde-gronwall) cho $\phi(t) \le e^{Ct} g(x)$. Vì $\lvert X_t \rvert < R$ có nghĩa là $g(X_t) > (1 + R^2)^{-1}$, bất đẳng thức Markov cho
$$ \mathbb{P}_x(\lvert X_t \rvert < R) \le \frac{(1 + R^2) e^{Ct}}{1 + \lvert x \rvert^2} . $$ {#eq:fkac-tail}

*Bước 2: $P_t$ đưa $C_0$ vào $C_0$.* Lấy $f \in C_0$, $\varepsilon > 0$, và $R$ sao cho $\lvert f \rvert \le \varepsilon$ ở ngoài hình cầu bán kính $R$. Khi đó $\lvert P_t f(x) \rvert \le \varepsilon + \lVert f \rVert \, \mathbb{P}_x(\lvert X_t \rvert < R)$, và theo @eq:fkac-tail, vế phải không vượt quá $2 \varepsilon$ khi $\lvert x \rvert$ lớn.

*Bước 3: luật nửa nhóm.* Ta có $P_0 f = f$, và $P_{t + s} = P_t P_s$ suy ra từ @thm:ssde-markov, như Mục 5.5 đã chỉ ra.

*Bước 4: tính liên tục mạnh.* Lấy $f$, $\varepsilon$ và $R$ như trong Bước 2, và $t \le 1$. Theo @eq:fkac-tail, có một $R' \ge R$ với $\mathbb{P}_x(\lvert X_t \rvert < R) \le \varepsilon$ khi $\lvert x \rvert \ge R'$, và với các $x$ này, $\lvert P_t f(x) - f(x) \rvert \le (2 + \lVert f \rVert) \varepsilon$. Lấy $\delta$ sao cho $\lvert f(y) - f(z) \rvert \le \varepsilon$ khi $\lvert y - z \rvert < \delta$. Với $\lvert x \rvert < R'$, phần 3 của @prop:ssde-moments với $p = 2$ cho $\mathbb{E}_x \lvert X_t - x \rvert^2 \le C' (1 + R'^2) \, t$, và bất đẳng thức Chebyshev cho
$$ \begin{aligned} &\lvert P_t f(x) - f(x) \rvert \\ &\quad \le \varepsilon + 2 \lVert f \rVert \mathbb{P}_x(\lvert X_t - x \rvert \ge \delta) \\ &\quad \le \varepsilon + 2 \lVert f \rVert \, C' (1 + R'^2) \, t / \delta^2 , \end{aligned} $$
với hằng số $C'$ của mệnh đề đó khi $T = 1$. Vậy $\limsup_{t \downarrow 0} \lVert P_t f - f \rVert \le (2 + \lVert f \rVert) \varepsilon$.
:::

::: proposition prop:fkac-generator-agrees (Toán tử sinh trên các hàm trơn)
Gọi $A$ là toán tử sinh của nửa nhóm của một khuếch tán Itô. Mọi hàm $f \in C^2_c(\mathbb{R}^d)$ đều thuộc $D(A)$, và $A f = \mathcal{L} f$.
:::

::: proof
Ở đây $\mathcal{L} f$ liên tục với giá compact, nên nó thuộc $C_0$. Theo @eq:fkac-backward-derivative, ta có
$$ \begin{aligned} &\frac{P_t f(x) - f(x)}{t} - \mathcal{L} f(x) \\ &\qquad = \frac1t \int_0^t \big( P_s \mathcal{L} f(x) - \mathcal{L} f(x) \big) \, ds . \end{aligned} $$
Giá trị tuyệt đối không vượt quá $\sup_{s \le t} \lVert P_s \mathcal{L} f - \mathcal{L} f \rVert$, và đại lượng này dần tới $0$ theo phần 3 của @def:fkac-feller-semigroup.
:::

Toán tử sinh $A$ của một nửa nhóm Feller thỏa mãn nguyên lý cực đại dương (positive maximum principle): nếu $f \in D(A)$ có giá trị lớn nhất $f(x) \ge 0$ tại $x$ thì $P_t f(x) \le \lVert f^+ \rVert = f(x)$, nên $A f(x) \le 0$.

Những toán tử nào là toán tử sinh? Định lý Hille-Yosida ở đây chỉ phát biểu mà không chứng minh [@ethierkurtz1986, Chapter 1]. Một toán tử tuyến tính $A$ trên một không gian Banach $E$ sinh ra một nửa nhóm liên tục mạnh gồm các toán tử có chuẩn không vượt quá $1$ khi và chỉ khi:

1. $D(A)$ trù mật trong $E$;
2. $A$ đóng;
3. với mọi $\lambda > 0$, $\lambda - A$ là một song ánh từ $D(A)$ lên $E$, và $\lVert (\lambda - A)^{-1} g \rVert \le \lVert g \rVert / \lambda$ với mọi $g \in E$.

Khi đó nửa nhóm được xác định bởi $A$. Trên $C_0$, nguyên lý cực đại dương có thể thay cho cận của chuẩn trong điều kiện 3, và khi đó nửa nhóm là dương [@ethierkurtz1986, Chapter 4]. Lý thuyết này thuộc về quyển dự kiến N22 Phương trình tiến hóa. Bài toán martingale của các Mục 6.4 và 6.7 đòi hỏi cùng toán tử sinh đó trên cùng các hàm $C^2_c$.

Nửa nhóm làm các hàm chuyển động. Đối ngẫu của nó làm các phân phối chuyển động.

::: definition def:fkac-transition-density (Mật độ chuyển tiếp)
Một khuếch tán Itô có **mật độ chuyển tiếp** (transition density) $p$ nếu $p : (0, \infty) \times \mathbb{R}^d \times \mathbb{R}^d \to [0, \infty)$ là hàm Borel và $\mathbb{P}_x(X_t \in E) = \int_E p(t, x, y) \, dy$ với mọi $t > 0$, mọi $x$ và mọi tập Borel $E$.
:::

Toán tử liên hợp (adjoint) của $\mathcal{L}$ là toán tử
$$ \begin{aligned} \mathcal{L}^* q &= -\sum_i \partial_i (b_i q) \\ &\quad + \frac12 \sum_{i, j} \partial_{ij} (a_{ij} q) . \end{aligned} $$ {#eq:fkac-adjoint}
Nếu $b \in C^1$, $a \in C^2$, $q \in C^2$ và $f \in C^2_c$ thì tích phân từng phần cho $\int \mathcal{L} f \, q \, dy = \int f \, \mathcal{L}^* q \, dy$, không có số hạng biên.

::: theorem thm:fkac-forward (Phương trình tiến của Fokker và Planck)
Cho $X$ là một khuếch tán Itô với $b \in C^1$ và $a \in C^2$, và có mật độ chuyển tiếp $p$. Cố định $x$, và giả sử $(t, y) \mapsto p(t, x, y)$ thuộc $C^{1,2}((0, \infty) \times \mathbb{R}^d)$. Khi đó
$$ \partial_t p(t, x, y) = \mathcal{L}^*_y \, p(t, x, y) , \qquad t > 0 , $$ {#eq:fkac-forward}
trong đó $\mathcal{L}^*_y$ tác động lên biến $y$.
:::

::: proof
Viết $p(t, y)$ thay cho $p(t, x, y)$, và lấy $f \in C^\infty_c$. Với $0 < s < t$, @eq:fkac-backward-derivative và định nghĩa của $p$ cho
$$ \begin{aligned} &\int f(y) \big( p(t, y) - p(s, y) \big) \, dy \\ &\qquad = \int_s^t \int \mathcal{L} f(y) \, p(r, y) \, dy \, dr \\ &\qquad = \int_s^t \int f(y) \, \mathcal{L}^* p(r, y) \, dy \, dr , \end{aligned} $$
nhờ phép tích phân từng phần. Vì $\partial_t p$ và $\mathcal{L}^* p$ bị chặn trên $[s/2, 2t] \times \operatorname{supp} f$, phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative) cho $\int f \, h(t, \cdot) \, dy = 0$ với $h = \partial_t p - \mathcal{L}^* p$. Nếu $h(t, y_0) \ne 0$ thì một hàm bướu $f \ge 0$ ở gần $y_0$ với $f(y_0) > 0$ làm cho tích phân này khác không, vì $h(t, \cdot)$ liên tục. Vậy $h = 0$.
:::

Trong P4, Chương 6, các xác suất chuyển của một xích với các tốc độ $q$ là nghiệm của $\frac{d}{dt} u_t(x, y) = \sum_z u_t(x, z) \, q(z, y)$ (@eq:ctq-forward, @prop:ctq-forward). Tổng tác động lên điểm cuối $y$, như $\mathcal{L}^*_y$ ở đây.

::: example ex:fkac-ou-density (Mật độ của quá trình Ornstein-Uhlenbeck)
Cho $dX = -X \, dt + dB$ với $X_0 = 1$. Theo @prop:ssde-ou, $X_t$ có phân phối chuẩn với trung bình $e^{-t}$ và phương sai $(1 - e^{-2t})/2$, tức là $0.3679$ và $0.4323$ tại $t = 1$. Ở đây $\mathcal{L}^* q = (y q)' + \frac12 q''$, và @exr:fkac-ou-fokker-planck kiểm tra @eq:fkac-forward. Khi $t \to \infty$, mật độ dần tới mật độ của $N(0, \frac12)$, một bội của $e^{-y^2}$, và hàm này là nghiệm của $\mathcal{L}^* q = 0$. Với hạt giống $124$, $10000$ quỹ đạo Euler có $1000$ bước cho trung bình $0.3778$, với sai số chuẩn $0.0066$, và phương sai $0.4308$ (@fig:fkac-forward).
:::

::: figure fig:fkac-forward {fig=p6-fkac-forward width=0.75}
Mật độ của quá trình Ornstein-Uhlenbeck $dX = -X \, dt + dB$ xuất phát từ $1$ tại $t = 0.1$, $0.5$, $1$ và $3$. Đỉnh dời từ gần $1$ về phía $0$, và đường cong rộng dần ra về phía mật độ của $N(0, \frac12)$. Biểu đồ tần suất màu xám cho thấy $10000$ giá trị mô phỏng của @ex:fkac-ou-density tại $t = 1$.
:::

::: check chk:fkac-semigroups
1. Cho $X = x + B$ trong một chiều và $f(y) = \cos(y^2)$, một hàm liên tục bị chặn không thuộc $C_0$. Chứng minh rằng $\lVert P_t f - f \rVert$ không dần tới $0$ khi $t \downarrow 0$.
2. Tìm $\mathcal{L}^*$ cho chuyển động Brown hình học $dX = \mu X \, dt + \sigma X \, dB$.
:::
