---
title: Hệ số thay đổi theo thời gian
source: content/C24-control-theory/02-controllability/06-ctrb-time-varying.md
source_hash: "9983a08a"
translator: agent
reviewed_by: ""
---

Xét hệ vô hướng $x' = t u$ trên $[0, 1]$. Tại $t = 0$ điều khiển không có tác dụng, vì hệ số của nó bằng không. Một khoảnh khắc sau nó có tác dụng, và $\int_0^1 s^2 \, ds = 1/3 > 0$ chỉ ra, như dưới đây, rằng mọi phép di chuyển đều thực hiện được. Một tiêu chuẩn chỉ tại một thời điểm $0$ phải xét các đạo hàm của hệ số. Mục này cho tiêu chuẩn ma trận Gram với các hệ số thay đổi theo thời gian, một tiêu chuẩn bằng đạo hàm tại một thời điểm, và cách dùng cả hai cho các hệ phi tuyến.

## Ma trận Gram trên một khoảng

Cho $t_0 < t_1$, và cho $A(t)$ và $B(t)$ là các ma trận thực cỡ $n \times n$ và $n \times m$ có các phần tử bị chặn và đo được trên $[t_0, t_1]$. Xét
$$ x' = A(t) x + B(t) u , \qquad U = \mathbb{R}^m . $$ {#eq:ctrb-tv-system}
Với mỗi $u$ chấp nhận được, dữ liệu khả tích, nên theo @prop:fbck-linear có đúng một nghiệm với $x(t_0) = x^0$, và với [[principal-matrix-solution|ma trận nghiệm chính]] $\Phi$,
$$ x(t_1) = \Phi(t_1, t_0) x^0 + \int_{t_0}^{t_1} \Phi(t_1, s) B(s) u(s) \, ds . $$
Hệ điều khiển được trên $[t_0, t_1]$ nếu với hai trạng thái bất kỳ $x^0$ và $x^1$, có một điều khiển chấp nhận được đưa $x(t_0) = x^0$ tới $x(t_1) = x^1$.

::: proposition prop:ctrb-interval (Ma trận Gram trên một khoảng) {lean="none: chưa có kế hoạch gắn với Lean"}
Hệ @eq:ctrb-tv-system điều khiển được trên $[t_0, t_1]$ khi và chỉ khi ma trận
$$ W(t_0, t_1) = \int_{t_0}^{t_1} \Phi(t_1, s) B(s) B(s)^{\mathsf T} \Phi(t_1, s)^{\mathsf T} \, ds $$ {#eq:ctrb-tv-gramian}
khả nghịch. Khi đó $u(s) = B(s)^{\mathsf T} \Phi(t_1, s)^{\mathsf T} W(t_0, t_1)^{-1} d$ với $d = x^1 - \Phi(t_1, t_0) x^0$ đưa $x^0$ tới $x^1$.
:::

::: proof
Hàm $\Phi$ liên tục, nên hàm dưới dấu tích phân bị chặn và đo được, và $W = W(t_0, t_1)$ tồn tại. Như trong @eq:ctrb-gramian-form, $v^{\mathsf T} W v = \int_{t_0}^{t_1} |B(s)^{\mathsf T} \Phi(t_1, s)^{\mathsf T} v|^2 \, ds$. Viết $Lu = \int_{t_0}^{t_1} \Phi(t_1, s) B(s) u(s) \, ds$.

Nếu $W$ khả nghịch, thì điều khiển trong phát biểu bị chặn và đo được, do đó chấp nhận được, và $Lu = W W^{-1} d = d$. Vậy nó đưa $x^0$ tới $x^1$.

Nếu $W$ không khả nghịch, lấy $w \ne 0$ với $Ww = 0$. Khi đó $w^{\mathsf T} W w = 0$, nên $w^{\mathsf T} \Phi(t_1, s) B(s) = 0$ với hầu hết mọi $s$, và $w^{\mathsf T} Lu = 0$ với mọi $u$. Từ $x^0 = 0$, mỗi điểm tới được đều trực giao với $w$, nên không tới được điểm $w$.
:::

Với $A$ và $B$ hằng trên $[0, T]$, ta có $\Phi(T, s) = e^{A(T - s)}$, và phép đổi biến $r = T - s$ cho $W(0, T) = W_T$. Mệnh đề này chứa @thm:ctrb-kalman (b), với một $T$.

## Một tiêu chuẩn bằng đạo hàm

Ma trận Gram cần $\Phi$, mà ta hiếm khi biết dưới dạng tường minh. Với dữ liệu trơn, có một tiêu chuẩn tại một thời điểm. Cho $A$ và $B$ thuộc lớp $C^\infty$ trên một khoảng mở $J$ chứa $[t_0, t_1]$, và định nghĩa
$$ B_0 = B , \qquad B_{i+1} = A B_i - B_i' \qquad (i \ge 0) . $$ {#eq:ctrb-silverman-matrices}
Với $A$ và $B$ hằng, định nghĩa này cho $B_i = A^i B$, tức là các khối của $\mathcal{C}(A, B)$.

Kế hoạch chứng minh. Các đạo hàm của $s \mapsto \Phi(t_1, s) B(s)$, sai khác một dấu, là $\Phi(t_1, s) B_i(s)$. Nếu hệ không điều khiển được, thì một vectơ hàng $w \ne 0$ triệt tiêu $\Phi(t_1, s) B(s)$ trên cả khoảng, nên nó triệt tiêu mọi đạo hàm tại $\bar t$. Về chiều ngược lại, một vectơ triệt tiêu mọi $B_i(\bar t)$ cho một hàm giải tích có mọi đạo hàm bằng không tại $\bar t$, và một hàm như vậy bằng không trên $J$.

::: theorem thm:ctrb-silverman (Tính điều khiển được từ các đạo hàm tại một thời điểm) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $A$ và $B$ thuộc lớp $C^\infty$ trên một khoảng mở $J \supseteq [t_0, t_1]$.

1. Nếu $\operatorname{rank} [B_0(\bar t), B_1(\bar t), \dots, B_k(\bar t)] = n$ với một $\bar t \in [t_0, t_1]$ và một $k$ nào đó, thì @eq:ctrb-tv-system điều khiển được trên $[t_0, t_1]$.
2. Cho các phần tử của $A$ và $B$ là giải tích thực trên $J$, và cho hệ điều khiển được trên $[t_0, t_1]$. Khi đó với mọi $\bar t \in J$, có một $k$ với $\operatorname{rank} [B_0(\bar t), \dots, B_k(\bar t)] = n$.
:::

::: proof
Bước 1, các đạo hàm. Theo @prop:fbck-linear, $s \mapsto \Phi(t_1, s) = \Phi(s, t_1)^{-1}$ liên tục. Ở đây $\Phi(\cdot, t_1)$ có đạo hàm liên tục $A \Phi$, nên nó thuộc lớp $C^1$, và nghịch đảo của nó cũng vậy. Khi đó quy tắc $\partial_s \Phi(t_1, s) = -\Phi(t_1, s) A(s)$ của @prop:fbck-linear đúng với mọi $s$, vì cả hai vế đều liên tục. Bằng quy nạp, $\Phi(t_1, \cdot)$ thuộc lớp $C^\infty$ trên $J$, và
$$ \frac{d}{ds} \big[ \Phi(t_1, s) B_i(s) \big] = -\Phi(t_1, s) A(s) B_i(s) + \Phi(t_1, s) B_i'(s) = -\Phi(t_1, s) B_{i+1}(s) . $$
Vậy $g_w(s) = w^{\mathsf T} \Phi(t_1, s) B(s)$ có các đạo hàm $g_w^{(i)}(s) = (-1)^i w^{\mathsf T} \Phi(t_1, s) B_i(s)$ với mọi vectơ hàng $w^{\mathsf T}$.

Bước 2, phần 1. Giả sử hệ không điều khiển được. Chứng minh của @prop:ctrb-interval cho một $w \ne 0$ với $g_w = 0$ hầu khắp nơi trên $[t_0, t_1]$, do đó khắp nơi trên đoạn này, vì $g_w$ liên tục. Khi đó mọi đạo hàm của $g_w$ bằng không trên $(t_0, t_1)$, và do tính liên tục, bằng không trên $[t_0, t_1]$. Tại $\bar t$, điều này nói rằng $z^{\mathsf T} = w^{\mathsf T} \Phi(t_1, \bar t)$ thỏa $z^{\mathsf T} B_i(\bar t) = 0$ với mọi $i$. Vì $\Phi(t_1, \bar t)$ khả nghịch, $z \ne 0$, và hạng tại $\bar t$ nhỏ hơn $n$ với mọi $k$.

Bước 3, phần 2. Giả sử tại $\bar t \in J$, hạng nhỏ hơn $n$ với mọi $k$. Các bao tuyến tính của các cột của $B_0(\bar t), \dots, B_k(\bar t)$ lớn dần theo $k$, nên chúng dừng lại ở một không gian con thực sự, và có một $z \ne 0$ trực giao với tất cả chúng. Đặt $w^{\mathsf T} = z^{\mathsf T} \Phi(\bar t, t_1)$. Khi đó $w^{\mathsf T} \Phi(t_1, \bar t) = z^{\mathsf T}$, và theo Bước 1, mọi đạo hàm của $g = g_w$ bằng không tại $\bar t$. Ma trận chuyển vị $\Psi(s) = \Phi(t_1, s)^{\mathsf T}$ là nghiệm của $\Psi' = -A(s)^{\mathsf T} \Psi$. Tại mỗi $c \in J$, các phần tử của $A$ là các chuỗi lũy thừa theo $s - c$ hội tụ với $|s - c| < R_c$, trong đó ta chọn $R_c > 0$ đủ nhỏ để $(c - R_c, c + R_c) \subseteq J$. Theo @thm:frob-analytic, sau phép tịnh tiến $t = s - c$, các phần tử của $\Psi$ là các chuỗi lũy thừa hội tụ trên $(c - R_c, c + R_c)$. Vậy $g$, được tạo từ các tổng và tích của những chuỗi như vậy, là một [[analytic-function|hàm giải tích]] trên $J$. Cho $Z$ là tập các $s \in J$ tại đó mọi đạo hàm của $g$ bằng không. Tập này chứa $\bar t$, và nó đóng trong $J$, vì mỗi $g^{(i)}$ liên tục. Nó mở: tại $s \in Z$, chuỗi lũy thừa của $g$ quanh $s$ có các hệ số $g^{(i)}(s)/i! = 0$ theo @cor:ps-smooth, nên $g = 0$ gần $s$. Vì $J$ là một khoảng, $Z = J$. Vậy $g = 0$ trên $[t_0, t_1]$, $w^{\mathsf T} W(t_0, t_1) w = 0$ với $w \ne 0$, và theo @prop:ctrb-interval hệ không điều khiển được.
:::

::: example ex:ctrb-t-u (Hệ x' = t u)
Ở đây $n = m = 1$, $A = 0$ và $B(t) = t$. Khi đó $B_0(t) = t$ và $B_1(t) = -B_0'(t) = -1$. Tại $\bar t = 0$ ma trận đầu tiên bằng không, nhưng $[B_0(0), B_1(0)] = [0, -1]$ có hạng $1$. Vậy hệ điều khiển được trên $[0, 1]$, trên $[-1, 1]$, và trên mọi khoảng chứa $0$. Tính trực tiếp, $\Phi = 1$ và $W(0, 1) = \int_0^1 s^2 \, ds = 1/3$, $W(-1, 1) = 2/3$.
:::

Phần 2 cần dữ liệu giải tích. Một hàm $b$ thuộc lớp $C^\infty$, bằng không với $t \le 0$ và dương với $t > 0$, cho hệ $x' = b(t) u$, điều khiển được trên $[-1, 1]$, trong khi mọi $B_i(0)$ đều bằng không. Phần bài tập thực hiện điều này.

## Hệ phi tuyến gần một nghiệm

Cho $X \subseteq \mathbb{R}^n$ mở và $f : X \times \mathbb{R}^m \to \mathbb{R}^n$ thuộc lớp $C^1$. Cho $\bar u$ chấp nhận được trên $[0, T]$ và $\bar x$ là nghiệm của $x' = f(x, \bar u)$ trên $[0, T]$. Hệ tuyến tính hóa dọc theo $(\bar x, \bar u)$ là @eq:ctrb-tv-system với
$$ A(t) = D_x f(\bar x(t), \bar u(t)) , \qquad B(t) = D_u f(\bar x(t), \bar u(t)) . $$
Các phần tử này bị chặn và đo được: $D f$ liên tục, và $(\bar x(t), \bar u(t))$ nằm trong một tập compact với hầu hết mọi $t$.

::: corollary cor:ctrb-local (Tính điều khiển được địa phương dọc theo một nghiệm) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $U = \mathbb{R}^m$, và cho hệ tuyến tính hóa dọc theo $(\bar x, \bar u)$ điều khiển được trên $[0, T]$. Khi đó với mọi $\varepsilon > 0$, các điểm cuối $x(T)$ của những nghiệm tồn tại trên $[0, T]$, xuất phát từ $x(0) = \bar x(0)$ với các điều khiển $u$ có $\lVert u - \bar u \rVert_\infty < \varepsilon$, lấp đầy một lân cận của $\bar x(T)$. Điều tương tự đúng khi $U \ne \mathbb{R}^m$ chứa hình cầu mở bán kính $\rho > 0$ tâm $\bar u(t)$ với hầu hết mọi $t$, với mọi $\varepsilon \le \rho$.
:::

::: proof
Cho $M = W(0, T)$ là ma trận Gram @eq:ctrb-tv-gramian của hệ tuyến tính hóa. Nó khả nghịch theo @prop:ctrb-interval. Đặt $v_i(s) = B(s)^{\mathsf T} \Phi(T, s)^{\mathsf T} M^{-1} e_i$ với $i = 1, \dots, n$. Đây là các hàm đo được và bị chặn, nên chúng nằm trong $L^\infty(0, T; \mathbb{R}^m)$. Theo @thm:fbck-variational, tập $\Omega$ các cặp có nghiệm tồn tại trên $[0, T]$ là mở trong $\mathbb{R}^n \times L^\infty$, và ánh xạ điểm cuối $E_T$ thuộc lớp $C^1$ trên $\Omega$. Ánh xạ $G(c) = (\bar x(0), \bar u + \sum_i c_i v_i)$ từ $\mathbb{R}^n$ vào $\mathbb{R}^n \times L^\infty$ là afin và liên tục, với $G(0) \in \Omega$. Vậy
$$ O = \Big\{ c \in G^{-1}(\Omega) : \Big\lVert \sum_i c_i v_i \Big\rVert_\infty < \varepsilon \Big\} $$
mở trong $\mathbb{R}^n$ và chứa $0$. Ánh xạ $F = E_T \circ G$ thuộc lớp $C^1$ trên $O$ theo quy tắc dây chuyền. Theo @eq:fbck-endpoint-derivative,
$$ DF(0) e_i = DE_T(\bar x(0), \bar u)(0, v_i) = \int_0^T \Phi(T, s) B(s) B(s)^{\mathsf T} \Phi(T, s)^{\mathsf T} M^{-1} e_i \, ds = e_i , $$
nên $DF(0) = I$. Bây giờ @thm:inverse-function áp dụng được cho $F$ trên tập mở $O$ tại $0$: có các tập mở $V \ni 0$ trong $O$ và $W \ni F(0) = \bar x(T)$ với $F(V) = W$. Mỗi điểm của $W$ là điểm cuối ứng với một điều khiển $\bar u + \sum_i c_i v_i$ với $c \in O$, và điều khiển này cách $\bar u$ một khoảng nhỏ hơn $\varepsilon$.

Nếu $U$ chứa các hình cầu bán kính $\rho$ và $\varepsilon \le \rho$, thì các điều khiển này nhận giá trị trong $U$ hầu khắp nơi, và cùng chứng minh đó áp dụng được.
:::

Tại một điểm cân bằng, với $f(\bar x, \bar u) = 0$ và $\bar x$ và $\bar u$ hằng, các ma trận $A$ và $B$ là hằng, và giả thiết là điều kiện hạng Kalman. Khi đó theo @thm:ctrb-kalman, giả thiết đúng trên mọi khoảng $[0, T]$. Vậy với mọi $T > 0$, dù ngắn tới đâu, các trạng thái tới được từ $\bar x$ tại thời điểm $T$ lấp đầy một lân cận của $\bar x$. Chương 11 dùng hệ quả này dọc theo một đường cong không hằng.

::: example ex:ctrb-swinging-pendulum (Một con lắc đang dao động)
Con lắc $x_1' = x_2$, $x_2' = -\sin x_1 + u$ có hệ tuyến tính hóa dọc theo mỗi nghiệm $(\bar x, \bar u)$ là
$$ A(t) = \begin{bmatrix} 0 & 1 \\ -\cos \bar x_1(t) & 0 \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix} . $$
Ở đây $B_0 = (0, 1)^{\mathsf T}$ và $B_1 = A B_0 - B_0' = (1, 0)^{\mathsf T}$ tại mọi thời điểm, dù $\bar x$ là gì. Với $\bar u = 0$, nghiệm tồn tại với mọi $t$, vì $|x'| \le |x| + 1$. Nghiệm này thuộc lớp $C^\infty$, vì phương trình cho mỗi đạo hàm qua các đạo hàm cấp thấp hơn, nên $A$ thuộc lớp $C^\infty$ và phần 1 của @thm:ctrb-silverman áp dụng được. Vậy hệ tuyến tính hóa điều khiển được trên mọi khoảng, và @cor:ctrb-local nói rằng những thay đổi nhỏ của điều khiển đưa điểm cuối của mỗi lần dao động tới mọi điểm gần nó. @fig:ctrb-tube cho thấy điều này với lần dao động từ $(1, 0)$.
:::

::: figure fig:ctrb-tube {fig=c24-ctrb-tube width=0.8}
Con lắc $x_1' = x_2$, $x_2' = -\sin x_1 + u$ xuất phát từ $(1, 0)$ trên $[0, 2]$. (a) Lần dao động $\bar x$ với $u = 0$ và bốn lần dao động với các điều khiển gần đó $u = \sum_i c_i v_i$, $|c| = 0.1$. (b) Gần $\bar x(2)$, các điểm cuối của những lần dao động với mọi $c$ có $|c| = 0.05$ và $|c| = 0.1$. Chúng là các đường cong khép kín quanh $\bar x(2)$, nên các điểm cuối lấp đầy một lân cận.
:::

::: check chk:ctrb-time-varying
1. Tính $B_0$, $B_1$ và $B_2$ với $A = 0$ và $B(t) = (1, t)^{\mathsf T}$, và xác định tính điều khiển được trên $[0, 1]$.
2. Vì sao @thm:ctrb-silverman không cho thông tin gì với $x' = t^2 u$ tại $\bar t = 0$ với $k = 1$? Giá trị $k$ nào dùng được?
3. Trong @cor:ctrb-local với $U = [-1, 1]$ và $\bar u = 0$, những $\varepsilon$ nào được phép?
:::
