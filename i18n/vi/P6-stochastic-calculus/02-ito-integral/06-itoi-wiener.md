---
title: Tích phân Wiener
source: content/P6-stochastic-calculus/02-ito-integral/06-itoi-wiener.md
source_hash: "835d7b43"
translator: agent
reviewed_by: ""
---

Khi hàm dưới dấu tích phân là một hàm tất định, tích phân là một biến Gauss. Các tích phân này có trước tích phân của Itô: Paley, Wiener và Zygmund định nghĩa $\int f \, dB$ với $f$ tất định vào năm 1933.

Cho $f \in L^2([0, \infty))$ là một hàm Borel. Nó đo được lũy tiến, và $\int_0^t f^2 \, ds < \infty$, nên $f \cdot B$ được định nghĩa theo Mục 2.5. Móc $\int_0^t f(s)^2 \, ds$ của nó bị chặn bởi $\lVert f \rVert_2^2$, nên $f \cdot B \in \mathbb{H}^2$ (@prop:qvs-h2-bracket), và **tích phân Wiener** $\int_0^\infty f \, dB = (f \cdot B)_\infty$ có mômen bậc hai $\lVert f \rVert_2^2$.

::: proposition prop:itoi-wiener-gaussian (Các tích phân Wiener có phân phối Gauss)
Với $f_1, \dots, f_m \in L^2([0, \infty))$, vectơ $(\int f_1 \, dB, \dots, \int f_m \, dB)$ là một vectơ Gauss có trung bình $0$ và các hiệp phương sai
$$ \operatorname{Cov}\Bigl( \int_0^\infty f_i \, dB, \int_0^\infty f_j \, dB \Bigr) = \int_0^\infty f_i(s) f_j(s) \, ds . $$ {#eq:itoi-wiener-covariance}
Vậy $f \mapsto \int f \, dB$ là một phép đẳng cự tuyến tính từ $L^2([0, \infty))$ lên một không gian con đóng của $L^2(\mathbb{P})$ gồm các biến Gauss. Quá trình $\int_0^t f \, dB$ là một quá trình Gauss và có các số gia độc lập.
:::

::: proof
Với các hàm bậc thang $f_i = \sum_k c_{ik} \mathbf{1}_{(t_k, t_{k+1}]}$ trên một phân hoạch chung, $\int f_i \, dB = \sum_k c_{ik} \Delta_k$ theo @cor:itoi-isometry, và các số gia $\Delta_k$ độc lập và có phân phối Gauss (@prop:brown-increments). Vậy đó là một vectơ Gauss, và hiệp phương sai của nó là @eq:itoi-wiener-covariance.

Các hàm bậc thang trù mật trong $L^2([0, \infty))$ (@thm:lsp-dense). Lấy các hàm bậc thang $f_i^n \to f_i$ trong $L^2$. Theo phép đẳng cự, $Y_i^n = \int f_i^n \, dB \to Y_i = \int f_i \, dB$ trong $L^2(\mathbb{P})$, và các hiệp phương sai hội tụ tới @eq:itoi-wiener-covariance. Với $u \in \mathbb{R}^m$, $|e^{ix} - e^{iy}| \le |x - y|$ cho
$$ \mathbb{E} e^{i \sum_i u_i Y_i} = \lim_n \mathbb{E} e^{i \sum_i u_i Y_i^n} = \lim_n e^{-\frac12 \sum_{i, j} u_i u_j \int f_i^n f_j^n} = e^{-\frac12 \sum_{i, j} u_i u_j \int f_i f_j} , $$
và @prop:chf-vector-uniqueness, phần 1, cho thấy đó là một vectơ Gauss. Ảnh của phép đẳng cự đầy đủ, do đó đóng. Với các khoảng rời nhau $(s_1, t_1], \dots, (s_r, t_r]$, các số gia của $\int_0^t f \, dB$ là tích phân của các hàm $f \mathbf{1}_{(s_i, t_i]}$, vốn trực giao trong $L^2$. Vậy các số gia lập thành một vectơ Gauss có ma trận hiệp phương sai là ma trận đường chéo. Hàm đặc trưng của nó là tích các hàm đặc trưng của các tọa độ, và @prop:chf-vector-uniqueness, phần 2, cho thấy các số gia độc lập.
:::

Cho $(h_n)$ là một cơ sở trực chuẩn của $L^2([0, 1])$. Theo @prop:itoi-wiener-gaussian, các biến $Z_n = \int_0^1 h_n \, dB$ độc lập và có phân phối $N(0, 1)$. Theo @thm:hilb-parseval, $\mathbf{1}_{[0, t]} = \sum_n \bigl( \int_0^t h_n \bigr) h_n$ trong $L^2$, và phép đẳng cự cho
$$ B_t = \int_0^1 \mathbf{1}_{[0, t]} \, dB = \sum_n \Bigl( \int_0^t h_n(s) \, ds \Bigr) Z_n \quad \text{trong } L^2(\mathbb{P}). $$ {#eq:itoi-haar-series}
Với cơ sở $1$, $\sqrt2 \cos(k \pi s)$ ($k \ge 1$), đây là chuỗi Wiener @eq:bmc-wiener-series của P4, Chương 10, đọc theo chiều ngược lại. Ở đó các $Z_n$ được cho trước và chuỗi dựng nên $B$, còn ở đây $B$ được cho trước và các hệ số của nó là các tích phân Wiener. Với hệ Haar $1$, $\psi_{j,k}$ của @prop:hilb-haar-complete, các hàm $\int_0^t \psi_{j,k}$ có đồ thị hình lều, và chuỗi là cách dựng bằng trung điểm của Lévy (@thm:brown-levy-construction) trong P3. Các số hạng với $j < n$ sinh ra không gian $V_n$ các hàm bậc thang, nên tổng riêng của chúng là đường gấp khúc đi qua các giá trị của $B$ tại các điểm $m 2^{-n}$ (@fig:itoi-wiener).

::: figure fig:itoi-wiener {fig=p6-itoi-wiener width=0.95}
(a) Các hàm Haar $\psi_{0,0}$, $\psi_{1,0}$ và $\psi_{1,1}$. (b) Một quỹ đạo Brown và các tổng riêng của @eq:itoi-haar-series theo $1$ và các $\psi_{j,k}$ có $j < n$ với $n = 1$, $3$ và $6$, tức là các đường gấp khúc đi qua quỹ đạo tại $2$, $8$ và $64$ bước bằng nhau.
:::

::: example ex:itoi-wiener-pair (Hai tích phân có phương sai $1/3$)
Theo @prop:itoi-wiener-gaussian, $\int_0^1 s \, dB_s$ có phân phối $N(0, 1/3)$. Theo @exr:itoi-parts, $\int_0^1 B_s \, ds = B_1 - \int_0^1 s \, dB_s = \int_0^1 (1 - s) \, dB_s$, nên nó cũng có phân phối $N(0, 1/3)$, và @eq:itoi-wiener-covariance cho hiệp phương sai $\int_0^1 s(1 - s) \, ds = 1/6$. Các phép kiểm thử của `examples/P6/itointegral` xác nhận ba giá trị này từ $20000$ quỹ đạo.
:::

Bước tính trong @exr:itoi-parts dùng được cho mọi hàm liên tục $f$ có biến phân hữu hạn trên $[0, t]$. Phép lấy tổng từng phần cho
$$ \sum_{k=0}^{n-1} f(t_k) \Delta_k = f(t) B_t - \sum_{k=0}^{n-1} B(t_{k+1}) \bigl( f(t_{k+1}) - f(t_k) \bigr) . $$
Vế trái dần tới $\int_0^t f \, dB$ theo xác suất, nhờ @prop:itoi-riemann, và tổng cuối dần tới tích phân Stieltjes $\int_0^t B \, df$ với mọi quỹ đạo, theo @thm:bv-rs-exists. Vậy
$$ \int_0^t f \, dB = f(t) B_t - \int_0^t B_s \, df(s) $$ {#eq:itoi-pwz}
hầu chắc chắn. Vế phải được định nghĩa trên từng quỹ đạo, và đây là cách Paley, Wiener và Zygmund định nghĩa tích phân lần đầu tiên. Với $f$ thuộc $C^1$, $df(s) = f'(s) \, ds$. Công thức này cần $f$ có biến phân hữu hạn. Với $f = B$, Mục 2.1 đã cho thấy các tổng cho $\int_0^t B \, dB$ có những giới hạn khác nhau khi lấy các điểm khác nhau trong các đoạn, nên $\int B \, dB$ không phải là một tích phân Stieltjes.

::: example ex:itoi-ou (Quá trình Ornstein-Uhlenbeck)
Với $x \in \mathbb{R}$, đặt
$$ X_t = e^{-t} x + \int_0^t e^{-(t - s)} \, dB_s = e^{-t} x + e^{-t} \int_0^t e^s \, dB_s . $$ {#eq:itoi-ou}
Theo @prop:itoi-wiener-gaussian, $X$ là một quá trình Gauss có trung bình $e^{-t} x$. Với $s \le t$,
$$ \operatorname{Cov}(X_s, X_t) = e^{-s-t} \int_0^s e^{2r} \, dr = \frac{e^{-|t - s|} (1 - e^{-2 \min(s, t)})}{2} . $$ {#eq:itoi-ou-covariance}
Xuất phát từ $x = 1$, trung bình tại $t = 1$ là $e^{-1} = 0.3679$ và phương sai là $(1 - e^{-2})/2 = 0.4323$ (@fig:itoi-ou). Bây giờ cho $X_0$ có phân phối $N(0, 1/2)$ và độc lập với $B$, rồi thay $x$ bằng $X_0$. Khi đó $X$ là một quá trình Gauss có trung bình $0$ và hiệp phương sai $e^{-s-t}/2 + e^{-|t - s|}(1 - e^{-2s})/2 = e^{-|t - s|}/2$ với $s \le t$. Đây là quá trình Ornstein-Uhlenbeck dừng của @def:gpr-ou với $\lambda = 1$ và $\sigma^2 = 1/2$. Chương 5 cho thấy $X$ là nghiệm của $dX_t = -X_t \, dt + dB_t$.
:::

::: figure fig:itoi-ou {fig=p6-itoi-ou width=0.95}
Năm quỹ đạo của quá trình Ornstein-Uhlenbeck xuất phát từ $x = 1$ trên $[0, 3]$, với trung bình $e^{-t}$ và dải hai độ lệch chuẩn $\pm 2 ((1 - e^{-2t})/2)^{1/2}$ quanh nó.
:::

Công thức @eq:itoi-ou cho một bộ lấy mẫu chính xác. Trên một bước có độ dài $h$, $X_{t+h} = e^{-h} X_t + \int_t^{t+h} e^{-(t+h-s)} \, dB_s$, và số hạng cuối có phân phối $N(0, (1 - e^{-2h})/2)$ và độc lập với $\mathcal{F}_t$. Hàm `OUPath` của `examples/P6/itointegral` dùng bước này, nên các mẫu của nó có đúng phân phối với mọi độ dài bước.

::: example ex:itoi-bridge (Một cầu dựng theo chiều thời gian)
Với $0 \le t < 1$, đặt
$$ X_t = (1 - t) \int_0^t \frac{dB_s}{1 - s} . $$
Với mỗi $t < 1$, hàm dưới dấu tích phân $\mathbf{1}_{[0, t]}(s)/(1 - s)$ thuộc $L^2([0, \infty))$, nên theo @prop:itoi-wiener-gaussian, $X$ là một quá trình Gauss quy tâm. Với $T < T' < 1$, các tích phân trên $[0, T]$ và trên $[0, T']$ trùng nhau trên $[0, T]$ theo @prop:itoi-stopping, nên chúng xác định một quá trình liên tục trên $[0, 1)$, và các quỹ đạo của $X$ liên tục ở đó. Với $s \le t < 1$, @eq:itoi-wiener-covariance cho
$$ \operatorname{Cov}(X_s, X_t) = (1 - s)(1 - t) \int_0^s \frac{dr}{(1 - r)^2} = (1 - s)(1 - t) \frac{s}{1 - s} = \min(s, t) - st , $$
là hiệp phương sai của cầu Brown trong @def:gpr-bridge. Phương sai $t(1 - t)$ dần tới $0$ khi $t \to 1$. Chương 5 cho thấy $X_t \to 0$ hầu chắc chắn, nên $X$ cùng với $X_1 = 0$ là một cầu Brown, và $X$ là nghiệm của phương trình $dX_t = -X_t/(1 - t) \, dt + dB_t$. Cầu $B_t - t B_1$ của P4 dùng giá trị cuối $B_1$, còn $X_t$ chỉ dùng quỹ đạo cho đến thời điểm $t$, nên $X$ thích nghi.
:::

::: check chk:itoi-wiener
1. Tìm phân phối của $\int_0^2 (1 + s) \, dB_s$.
2. $B_1$ và $\int_0^1 (1 - 2s) \, dB_s$ có độc lập không?
:::
