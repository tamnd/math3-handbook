---
title: Công thức Itô
source: content/P6-stochastic-calculus/03-ito-formula/03-itof-formula.md
source_hash: "532da2fd"
translator: agent
reviewed_by: ""
---

Quy tắc tích xử lý $x^2$, $x^3$ và mọi đa thức, mỗi lần một nhân tử. Một hàm thuộc $C^2$ là giới hạn của các đa thức, cùng với các đạo hàm cấp một và cấp hai của nó, trên mỗi tập compact, và công thức chuyển được qua giới hạn. Trước hết là phép xấp xỉ. Ta viết $\lvert x \rvert$ cho chuẩn Euclid, và $\operatorname{dist}(x, F)$ cho khoảng cách từ một điểm $x$ tới một tập đóng $F$.

::: lemma lem:itof-approx (Đa thức xấp xỉ cùng với hai cấp đạo hàm)
Cho $U \subseteq \mathbb{R}^m$ là một tập mở, $f \in C^2(U)$, $K \subset U$ là một tập compact và $\varepsilon > 0$. Khi đó có một đa thức $p$ của $m$ biến với $\lvert p - f \rvert < \varepsilon$, $\lvert \partial_i p - \partial_i f \rvert < \varepsilon$ và $\lvert \partial_{ij} p - \partial_{ij} f \rvert < \varepsilon$ trên $K$ với mọi $i$ và $j$. Điều này cũng đúng trên $U = \mathbb{R} \times V$, với $V \subseteq \mathbb{R}^d$ mở, đối với $f \in C^{1,2}(\mathbb{R} \times V)$ và các đạo hàm $\partial_t f$, $\partial_i f$ và $\partial_{ij} f$, trong đó $\partial_i$ tác động lên $d$ biến cuối.
:::

::: proof
Trước hết là một hàm cắt. Hàm $\psi(u) = 6u^5 - 15u^4 + 10u^3$ trên $[0, 1]$, với $\psi = 0$ khi $u < 0$ và $\psi = 1$ khi $u > 1$, thuộc $C^2(\mathbb{R})$, vì $\psi'$ và $\psi''$ triệt tiêu tại $0$ và tại $1$. Với một hình lập phương $Q$ có tâm $c$ và nửa cạnh $r$, đặt $\chi_Q(x) = \prod_i \psi(2 - \lvert x_i - c_i \rvert / r)$. Hàm này thuộc $C^2$, bằng $1$ trên $Q$, và triệt tiêu ở ngoài hình lập phương $2Q$ có cùng tâm và nửa cạnh $2r$. Phủ $K$ bằng hữu hạn hình lập phương mở $Q_1, \dots, Q_N$ với $2\overline{Q}_l \subset U$, và đặt $\chi = 1 - \prod_l (1 - \chi_{Q_l})$. Khi đó $g = \chi f$, lấy bằng $0$ ở ngoài $U$, thuộc $C^2(\mathbb{R}^m)$ và có giá compact, và $g = f$ trên một lân cận của $K$. Thay $g$ bằng $g_c(x) = g(cx)$ với $c \ge 1$ lớn đến mức $g_c$ triệt tiêu ở ngoài $[-\frac12, \frac12]^m$ và $K/c \subset [-\frac14, \frac14]^m$. Nếu một đa thức $p$ xấp xỉ $g_c$ cùng với các đạo hàm đến cấp $2$ với sai số không quá $\varepsilon$ trên $K/c$, thì $p(x/c)$ xấp xỉ $g$ với sai số không quá $\varepsilon$ trên $K$. Thật vậy, một đạo hàm cấp $k$ của $p(x/c) - g(x)$ bằng $c^{-k}$ lần đạo hàm tương ứng của $p - g_c$ tại $x/c$. Và $p(x/c)$ là một đa thức. Vậy ta có thể giả sử $g$ triệt tiêu ở ngoài $[-\frac12, \frac12]^m$ và $K \subset [-\frac14, \frac14]^m$.

Cho $Q_n(s) = c_n (1 - s^2)^n$ là nhân Landau của @eq:sw-landau, ở đây xem như một đa thức trên toàn bộ $\mathbb{R}$, và $L_n(z) = \prod_{i=1}^m Q_n(z_i)$. Khi đó
$$ p_n(x) = \int_{\mathbb{R}^m} g(y) \, L_n(x - y) \, dy $$
là một đa thức theo $x$: khai triển $L_n(x - y)$ theo các lũy thừa của các $x_i$. Lấy đạo hàm dưới dấu tích phân rồi lấy tích phân từng phần theo $y$; các số hạng biên triệt tiêu vì $g$ có giá compact. Ta được $\partial^\alpha p_n(x) = \int \partial^\alpha g(y) \, L_n(x - y) \, dy$ với mỗi đạo hàm $\partial^\alpha$ có cấp không quá $2$ mà $g$ có.

Cho $h$ là một trong các hàm liên tục $\partial^\alpha g$ này, tất cả đều triệt tiêu ở ngoài $[-\frac12, \frac12]^m$. Với $x \in [-\frac14, \frac14]^m$, đặt $z = x - y$. Khi đó $h(x - z) = 0$ trừ khi $z \in [-1, 1]^m$, nơi $L_n \ge 0$ và $\int_{[-1, 1]^m} L_n = 1$ theo @lem:sw-landau-kernel (1). Vậy
$$ \lvert \partial^\alpha p_n(x) - h(x) \rvert \le \int_{[-1, 1]^m} \lvert h(x - z) - h(x) \rvert \, L_n(z) \, dz . $$
Cho $\eta > 0$, chọn $\delta \in (0, 1)$ sao cho $\lvert h(u) - h(v) \rvert < \eta$ mỗi khi mọi tọa độ của $u - v$ có giá trị tuyệt đối nhỏ hơn $\delta$; điều này làm được vì $h$ liên tục đều. Trên phần mà mọi $\lvert z_i \rvert < \delta$, hàm dưới dấu tích phân không vượt quá $\eta L_n(z)$. Trên phần còn lại, có một $\lvert z_i \rvert \ge \delta$, và @lem:sw-landau-kernel (3) cho $Q_n(z_i)$ không vượt quá $\sqrt n \, (1 - \delta^2)^n$, nên phần này đóng góp không quá $2 \lVert h \rVert_\infty \cdot m \cdot 2 \sqrt n \, (1 - \delta^2)^n$, một đại lượng dần tới $0$. Do đó $\partial^\alpha p_n \to \partial^\alpha g$ đều trên $[-\frac14, \frac14]^m \supseteq K$, và trên tập compact này $\partial^\alpha g = \partial^\alpha f$. Trong trường hợp $C^{1,2}$, lập luận đó vẫn dùng được, chỉ với các đạo hàm $\partial_t$, $\partial_i$ và $\partial_{ij}$.
:::

::: theorem thm:itof-ito (Công thức Itô)
Cho $U \subseteq \mathbb{R}^d$ là một tập mở, $f \in C^2(U)$, và cho $X = (X^1, \dots, X^d)$ gồm các semimartingale liên tục sao cho mọi quỹ đạo của $X$ luôn ở trong $U$. Khi đó, hầu chắc chắn, với mọi $t \ge 0$,
$$ f(X_t) = f(X_0) + \sum_{i=1}^d \int_0^t \partial_i f(X_s) \, dX^i_s + \frac12 \sum_{i, j = 1}^d \int_0^t \partial_{ij} f(X_s) \, d\langle X^i, X^j \rangle_s . $$ {#eq:itof-ito}
Nói riêng, $f(X)$ là một semimartingale liên tục, với phần martingale $\sum_i \int \partial_i f(X) \, dM^i$, trong đó $M^i$ là phần martingale của $X^i$.
:::

::: proof
Các tích phân cuối là các tích phân Stieltjes trên từng quỹ đạo theo các quá trình $\langle X^i, X^j \rangle$ có biến phân hữu hạn. Gọi $\mathcal{A}$ là tập các $f \in C^2(\mathbb{R}^d)$ sao cho @eq:itof-ito đúng với mọi $X$. Đó là một không gian vectơ, và nó chứa các hằng số và các tọa độ $x_i$; với các tọa độ này, @eq:itof-ito trở thành $X^i_t = X^i_0 + \int_0^t dX^i$.

*Bước 1: $\mathcal{A}$ đóng đối với phép nhân.* Cho $f, g \in \mathcal{A}$, và đặt $F = f(X)$ và $G = g(X)$. Theo @eq:itof-ito, $F$ và $G$ là các semimartingale với các phần martingale $\sum_i \int \partial_i f(X) \, dM^i$ và $\sum_j \int \partial_j g(X) \, dM^j$, nên theo @prop:itoi-stopping (2) dưới dạng địa phương,
$$ \langle F, G \rangle_t = \sum_{i, j} \int_0^t \partial_i f(X_s) \, \partial_j g(X_s) \, d\langle X^i, X^j \rangle_s . $$
Theo tính kết hợp của tích phân (@eq:itoi-associativity, áp dụng cho cả hai phần của @def:itoi-semimartingale-integral), $\int F \, dG = \sum_j \int f \partial_j g(X) \, dX^j + \frac12 \sum_{i, j} \int f \partial_{ij} g(X) \, d\langle X^i, X^j \rangle$, và tương tự khi đổi chỗ $f$ và $g$. Thay các biểu thức này vào @thm:itof-product cho $FG$. Vì $\partial_i (fg) = f \partial_i g + g \partial_i f$ và
$$ \partial_{ij}(fg) = f \partial_{ij} g + g \partial_{ij} f + \partial_i f \, \partial_j g + \partial_j f \, \partial_i g , $$
và vì $\langle X^i, X^j \rangle$ đối xứng theo $i$ và $j$, biến phân bậc hai chéo $\langle F, G \rangle$ đúng bằng một nửa tổng của hai số hạng cuối lấy tích phân theo $d\langle X^i, X^j \rangle$. Vậy $fg \in \mathcal{A}$, và bằng quy nạp theo bậc, mọi đa thức đều thuộc $\mathcal{A}$.

*Bước 2: giới hạn.* Đặt $K_k = \{ x : \lvert x \rvert \le k, \ \operatorname{dist}(x, U^c) \ge 1/k \}$; đây là các tập con compact của $U$, và mọi tập con compact của $U$ nằm trong một tập như vậy. Theo @lem:itof-approx, chọn các đa thức $p_k$ sao cho $p_k$, $\partial_i p_k$ và $\partial_{ij} p_k$ lần lượt cách $f$, $\partial_i f$ và $\partial_{ij} f$ không quá $1/k$ trên $K_k$. Khi đó cả ba hội tụ đều trên mỗi $K_m$, nên các số $\varphi(m) = \sup_k \sup_{K_m} \sum_{i, j} (\lvert \partial_i p_k \rvert + \lvert \partial_{ij} p_k \rvert)$ hữu hạn và tăng theo $m$. Mở rộng $\varphi$ ra $[1, \infty)$ bằng $\varphi(r) = \varphi(\lceil r \rceil)$, và đặt $\bar\varphi(r) = \int_r^{r + 1} \varphi(u) \, du$, một hàm tăng liên tục với $\bar\varphi \ge \varphi$.

Cố định $t$. Trên $[0, t]$, mỗi quỹ đạo của $X$ là một tập con compact của $U$, nên nó nằm trong một $K_m$ nào đó, và sự hội tụ $p_k(X_s) \to f(X_s)$ là đều theo $s \le t$, và với các đạo hàm cũng vậy. Đặt $\lambda_s = 1 + \sup_{r \le s} \max(\lvert X_r \rvert, 1/\operatorname{dist}(X_r, U^c))$, một quá trình thích nghi liên tục (với $1/\operatorname{dist} = 0$ nếu $U = \mathbb{R}^d$), do đó $X_r \in K_{\lceil \lambda_s \rceil}$ với $r \le s$. Khi đó $\lvert \partial_i p_k(X_s) \rvert \le \bar\varphi(\lambda_s)$ với mọi $k$, một cận thích nghi liên tục. Theo Bước 1,
$$ p_k(X_t) = p_k(X_0) + \sum_i \int_0^t \partial_i p_k(X_s) \, dX^i_s + \frac12 \sum_{i, j} \int_0^t \partial_{ij} p_k(X_s) \, d\langle X^i, X^j \rangle_s . $$
Khi $k \to \infty$, vế trái dần tới $f(X_t)$. Các tích phân ngẫu nhiên dần tới $\int_0^t \partial_i f(X) \, dX^i$ theo xác suất, nhờ @thm:itoi-dominated. Các tích phân Stieltjes hội tụ với mọi quỹ đạo, vì các hàm dưới dấu tích phân hội tụ đều trên $[0, t]$ và $\langle X^i, X^j \rangle$ có biến phân hữu hạn ở đó. Vậy @eq:itof-ito đúng hầu chắc chắn với mỗi $t$, và nhờ tính liên tục, đúng đồng thời với mọi $t$. Phần martingale đọc được từ @def:itoi-semimartingale-integral.
:::

Trong một chiều, với $U = \mathbb{R}$, công thức là
$$ f(X_t) = f(X_0) + \int_0^t f'(X_s) \, dX_s + \frac12 \int_0^t f''(X_s) \, d\langle X \rangle_s , $$
và với $X = B$, nó là @eq:itof-one. Cả hai đều là **công thức Itô**, còn gọi là bổ đề Itô. Viết bằng vi phân, $df(X) = \sum_i \partial_i f(X) \, dX^i + \frac12 \sum_{i, j} \partial_{ij} f(X) \, dX^i \, dX^j$: khai triển đến cấp hai rồi tính tích của các vi phân bằng các quy tắc $dX^i \, dX^j = d\langle X^i, X^j \rangle$, $dA \, dX = 0$ với $A$ có biến phân hữu hạn, và $dt \, dt = 0$. Với một chuyển động Brown trong $\mathbb{R}^d$, các thành phần có $\langle B^i \rangle_t = t$ và $\langle B^i, B^j \rangle = 0$ với $i \ne j$ (@ex:qvs-correlated), từ đó có bảng của @fig:itof-table:
$$ dB^i \, dB^j = \delta_{ij} \, dt , \qquad dB^i \, dt = 0 , \qquad dt \, dt = 0 , $$
và công thức
$$ f(B_t) = f(B_0) + \int_0^t \nabla f(B_s) \cdot dB_s + \frac12 \int_0^t \Delta f(B_s) \, ds , $$ {#eq:itof-brownian}
trong đó $\int \nabla f(B) \cdot dB = \sum_i \int \partial_i f(B) \, dB^i$.

::: figure fig:itof-table {fig=p6-itof-table width=0.62}
Các tích của các số gia qua một bước có độ dài $h$. $\Delta B^i \, \Delta B^i$ có cấp $h$, và tổng của chúng bằng thời gian đã trôi qua. Tích $\Delta B^i \, \Delta B^j$ với $i \ne j$ có cấp $h$ nhưng có trung bình $0$, và tổng của chúng dần tới $0$. Tích $\Delta B \, h$ có cấp $h^{3/2}$ và $h^2$ có cấp $h^2$, nên các tổng của chúng triệt tiêu ở giới hạn.
:::

::: example ex:itof-powers (Các lũy thừa và bình phương khoảng cách)
1. Với $f(x) = x^n$ và $n \ge 2$,
$$ B_t^n = B_0^n + n \int_0^t B_s^{n - 1} \, dB_s + \frac{n(n - 1)}{2} \int_0^t B_s^{n - 2} \, ds . $$ {#eq:itof-powers}
Với $n = 2$, đây là @eq:itoi-square. Với $n = 3$, $B_t^3 - 3 \int_0^t B_s \, ds = 3 \int_0^t B_s^2 \, dB_s$ là một martingale địa phương.
2. Với $B$ trong $\mathbb{R}^d$ và $f(x) = \lvert x \rvert^2$, $\partial_i f = 2x_i$ và $\Delta f = 2d$, nên
$$ \lvert B_t \rvert^2 = \lvert B_0 \rvert^2 + 2 \sum_i \int_0^t B^i_s \, dB^i_s + d \, t . $$
Bình phương khoảng cách tăng trung bình $d$ trong mỗi đơn vị thời gian, bằng tổng của $d$ phương sai.
:::

Công thức này cũng cho các biến phân bậc hai chéo. Vì phần martingale của $f(X)$ là $\sum_i \int \partial_i f(X) \, dM^i$, @prop:itoi-stopping (2) cho, với mọi semimartingale liên tục $Y$,
$$ \langle f(X), Y \rangle_t = \sum_i \int_0^t \partial_i f(X_s) \, d\langle X^i, Y \rangle_s . $$ {#eq:itof-covariation}
Điều này thực hiện lời hứa của Mục 2.7 về tích phân Stratonovich. Cho $f \in C^3(\mathbb{R})$ và cho $Y$ là một semimartingale liên tục. Theo @thm:itof-ito, $f'(Y)$ là một semimartingale, và theo @eq:itof-covariation, $\langle f'(Y), Y \rangle = \int f''(Y) \, d\langle Y \rangle$. Khi đó @eq:itoi-stratonovich và công thức Itô của $f$ dẫn tới
$$ \int_0^t f'(Y_s) \circ dY_s = \int_0^t f'(Y_s) \, dY_s + \frac12 \int_0^t f''(Y_s) \, d\langle Y \rangle_s = f(Y_t) - f(Y_0) . $$ {#eq:itof-stratonovich-chain}
Tích phân Stratonovich tuân theo quy tắc dây chuyền của phép tính vi tích phân thông thường. Với $Y = B$ và $f = F \in C^3$, điều này cho thấy giới hạn $F(B_t) - F(0)$ của các tích phân $\int_0^t F'(B^n) \, dB^n$ dọc theo các đường gấp khúc $B^n$ của Mục 2.7 chính là $\int_0^t F'(B) \circ dB$. Tương tự, $\langle \sigma(X), B \rangle = \int \sigma'(X) \, d\langle X, B \rangle$ với $\sigma \in C^2$, và đó chính là phép chuyển của Mục 2.7 từ dạng Stratonovich sang dạng Itô.

::: check chk:itof-formula
1. Tính $d \cos(B_t)$, và tìm quá trình có biến phân hữu hạn làm cho $\cos(B_t) + \frac12 \int_0^t \cos(B_s) \, ds$ là một martingale địa phương.
2. Với $B$ trong $\mathbb{R}^2$, tính $d(B^1_t B^2_t)$ bằng @thm:itof-ito với $f(x) = x_1 x_2$, và so sánh với @thm:itof-product.
:::
