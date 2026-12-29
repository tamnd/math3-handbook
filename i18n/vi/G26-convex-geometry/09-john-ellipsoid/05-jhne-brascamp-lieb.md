---
title: "Một bất đẳng thức cho nhiều phép chiếu"
source: content/G26-convex-geometry/09-john-ellipsoid/05-jhne-brascamp-lieb.md
source_hash: "e22a0aa0"
translator: agent
reviewed_by: ""
---

## Một bất đẳng thức cho định thức

Trong mục này $u_1, \dots, u_m$ là các vectơ đơn vị và $c_1, \dots, c_m > 0$ với $\sum_i c_i u_i u_i^T = I$. Ta không cần $\sum_i c_i u_i = 0$. Với một tập $I = \{ i_1 < \dots < i_n \}$ gồm $n$ chỉ số, đặt $c_I = \prod_{i \in I} c_i$, và gọi $\det(u_I)$ là định thức của ma trận có các cột $u_{i_1}, \dots, u_{i_n}$. Tương tự, $s_I = \prod_{i \in I} s_i$ và $t_I = \prod_{i \in I} t_i$.

::: lemma lem:jhne-determinant (Hai bất đẳng thức cho các trọng số) {lean="none: Mathlib có Matrix.det và Real.geom_mean_le_arith_mean_weighted, và không có công thức Cauchy-Binet ở dạng này"}
Cho $t_1, \dots, t_m$ là các số thực.

1. Nếu mọi $t_i > 0$, thì $\det\big( \sum_i c_i t_i u_i u_i^T \big) \ge \prod_i t_i^{c_i}$.
2. $\big| \sum_i c_i t_i u_i \big|^2 \le \sum_i c_i t_i^2$.
:::

::: proof
Trước hết ta chứng minh công thức Cauchy-Binet: với các vectơ $a_1, \dots, a_m \in \mathbb{R}^n$ và các số $s_i$,
$$ \det\Big( \sum_{i=1}^m s_i a_i a_i^T \Big) = \sum_{|I| = n} s_I \det(a_I)^2 . $$ {#eq:jhne-cauchy-binet}
Gọi $a_{kj}$ là tọa độ thứ $j$ của $a_k$. Cột thứ $j$ của ma trận ở vế trái là $\sum_k s_k a_{kj} a_k$. Định thức tuyến tính theo mỗi cột, nên nó là tổng, trên mọi dãy $(k_1, \dots, k_n)$, của $\prod_j s_{k_j} a_{k_j j}$ nhân với $\det(a_{k_1}, \dots, a_{k_n})$. Một dãy có chỉ số lặp lại cho $0$. Các dãy không có lặp lại là các cách sắp thứ tự $k_j = l_{\sigma(j)}$ của các tập $I = \{ l_1 < \dots < l_n \}$, với $\sigma$ là một hoán vị, và khi đó $\det(a_{k_1}, \dots, a_{k_n}) = \operatorname{sgn}(\sigma) \det(a_I)$. Số $a_{l_r j}$ đứng ở hàng $j$ và cột $r$ của ma trận $a_I$. Vậy $\sum_\sigma \operatorname{sgn}(\sigma) \prod_j a_{l_{\sigma(j)} j} = \det(a_I)$ theo @thm:det-formula, và các dãy ứng với tập $I$ cho $s_I \det(a_I)^2$. Điều này chứng minh @eq:jhne-cauchy-binet.

Đặt $w_I = c_I \det(u_I)^2 \ge 0$. Theo @eq:jhne-cauchy-binet với $s_i = c_i$, ta có $\sum_I w_I = \det I = 1$. Cố định $i$ và đặt $s_i = 0$ cùng $s_k = c_k$ khi $k \ne i$. Khi đó @eq:jhne-cauchy-binet cho $\sum_{I \not\ni i} w_I = \det(I - c_i u_i u_i^T) = 1 - c_i$, vì ma trận này có trị riêng $1 - c_i$ trên $u_i$ và trị riêng $1$ trên các vectơ trực giao với $u_i$. Do đó
$$ \sum_{I \ni i} w_I = c_i . $$ {#eq:jhne-exponent}
Bây giờ đặt $s_i = c_i t_i$. Khi đó $\det(\sum_i c_i t_i u_i u_i^T) = \sum_I w_I t_I$. Với các trọng số $w_I \ge 0$ có tổng bằng $1$ và các số $y_I > 0$, bất đẳng thức có trọng số giữa trung bình cộng và trung bình nhân nói rằng $\sum_I w_I y_I \ge \prod_I y_I^{w_I} = G$. Thật vậy, $\log x \le x - 1$ với $x > 0$, và dấu bằng chỉ xảy ra tại $x = 1$, nên
$$ 0 = \sum_I w_I \log \frac{y_I}{G} \le \sum_I w_I \Big( \frac{y_I}{G} - 1 \Big) = \frac{1}{G} \sum_I w_I y_I - 1 , $$
và dấu bằng chỉ xảy ra khi $y_I = G$ với mọi $I$ có $w_I > 0$. Với $y_I = t_I$ và @eq:jhne-exponent, ta có $\prod_I t_I^{w_I} = \prod_i t_i^{\sum_{I \ni i} w_I} = \prod_i t_i^{c_i}$. Điều này chứng minh phần 1.

Để chứng minh phần 2, đặt $z = \sum_i c_i t_i u_i$. Theo bất đẳng thức Cauchy-Schwarz với các trọng số $c_i$,
$$ |z|^2 = \sum_i c_i t_i \langle z, u_i \rangle \le \Big( \sum_i c_i t_i^2 \Big)^{1/2} \Big( \sum_i c_i \langle z, u_i \rangle^2 \Big)^{1/2} = \Big( \sum_i c_i t_i^2 \Big)^{1/2} |z| . $$
:::

## Bất đẳng thức

Với một hàm đo được Lebesgue $f$ trên $\mathbb{R}$ và một vectơ đơn vị $u$, hàm $x \mapsto f(\langle x, u \rangle)$ không đổi trên các siêu phẳng trực giao với $u$. Gọi $g$ là một hàm Borel với $f = g$ ngoài một tập có độ đo không $Z$ (@prop:mfn-borel-version). Khi đó $x \mapsto g(\langle x, u \rangle)$ là hàm Borel. Bổ đề tiếp theo chứng tỏ rằng tập các $x$ với $\langle x, u \rangle \in Z$ có độ đo không. Vậy $x \mapsto f(\langle x, u \rangle)$ cũng đo được, và các tích phân dưới đây không phụ thuộc vào phiên bản.

::: lemma lem:jhne-slab (Các dải có độ đo không) {lean="none: một bổ đề nhỏ về độ đo Lebesgue mà chỉ chứng minh này dùng"}
Cho $Z \subseteq \mathbb{R}$ là một tập có độ đo không và cho $u$ là một vectơ đơn vị. Khi đó $\{ x \in \mathbb{R}^n : \langle x, u \rangle \in Z \}$ là một tập có độ đo không.
:::

::: proof
Trước hết cho $u = e_1$. Cho $\varepsilon > 0$ và $N \ge 1$. Theo @thm:omeas-regularity, có một tập mở $U \supseteq Z$ với $m(U) < \varepsilon$, và $U$ là hợp của các khoảng mở rời nhau có tổng độ dài $m(U)$. Các hộp $I \times [-N, N]^{n-1}$, với $I$ là một trong các khoảng này, phủ tập $Z_N = \{ x : x_1 \in Z, \ |x_j| \le N \text{ với } j \ge 2 \}$, và tổng thể tích của chúng nhỏ hơn $\varepsilon (2N)^{n-1}$. Vậy $Z_N$ có độ đo không, và hợp $Z \times \mathbb{R}^{n-1}$ của các tập $Z_N$ có độ đo không. Với $u$ tùy ý, gọi $R$ là một ma trận trực giao với $Re_1 = u$. Vì $\langle Ry, u \rangle = \langle y, R^T u \rangle = y_1$, tập của ta là $R(Z \times \mathbb{R}^{n-1})$, và nó có độ đo không theo @prop:cvar-rotation.
:::

::: theorem thm:jhne-brascamp-lieb (Bất đẳng thức Brascamp-Lieb hình học) {lean="none: Mathlib có ENNReal.lintegral_mul_le_Lp_mul_Lq, trường hợp của bất đẳng thức Hölder, và không có bất đẳng thức này"}
Cho $u_1, \dots, u_m \in \mathbb{R}^n$ là các vectơ đơn vị và $c_1, \dots, c_m > 0$ với $\sum_i c_i u_i u_i^T = I$. Khi đó với mọi hàm khả tích $f_i : \mathbb{R} \to [0, \infty)$,
$$ \int_{\mathbb{R}^n} \prod_{i=1}^m f_i(\langle x, u_i \rangle)^{c_i} \, dx \le \prod_{i=1}^m \Big( \int_{\mathbb{R}} f_i \Big)^{c_i} . $$ {#eq:jhne-bl}
:::

Bất đẳng thức @eq:jhne-bl là **bất đẳng thức Brascamp-Lieb hình học**. Với $f_i(t) = e^{-\pi t^2}$, cả hai vế bằng $1$.

Kế hoạch của chứng minh:

1. Với các $f_i$ dương và liên tục trên một khoảng mở, bằng $0$ ở ngoài khoảng đó, và có $\int f_i = 1$, một ánh xạ $\Phi$ chuyển vế trái thành tích phân của một hàm Gauss.
2. Với các $f_i$ tổng quát, các hàm như ở bước 1 xấp xỉ $f_i$ từ phía trên, và định lý hội tụ đơn điệu kết thúc chứng minh.

::: proof
*Trường hợp Gauss.* Vì $\sum_i c_i \langle x, u_i \rangle^2 = |x|^2$, vế trái là $\int e^{-\pi |x|^2} \, dx = \pi^{-n/2} \int e^{-|y|^2} \, dy = 1$ (@thm:cvar-linear, @prop:cvar-gaussian). Phép tính tương tự với $n = 1$ cho $\int e^{-\pi t^2} \, dt = 1$, nên vế phải bằng $1$.

*Bước 1.* Đặt $G(s) = \int_{-\infty}^s e^{-\pi r^2} \, dr$, một song ánh lớp $C^1$ tăng ngặt từ $\mathbb{R}$ lên $(0, 1)$ với $G'(s) = e^{-\pi s^2}$. Cho mỗi $f_i$ dương và liên tục trên một khoảng mở $J_i$, bằng $0$ ngoài $J_i$, và có $\int f_i = 1$. Khi đó $F_i(t) = \int_{-\infty}^t f_i$ là một song ánh lớp $C^1$ tăng ngặt từ $J_i$ lên $(0, 1)$ với $F_i' = f_i$. Vậy $T_i = G^{-1} \circ F_i$ là một song ánh lớp $C^1$ từ $J_i$ lên $\mathbb{R}$ với $T_i' > 0$, và lấy đạo hàm hai vế của $G(T_i(t)) = F_i(t)$, ta được
$$ f_i(t) = T_i'(t) \, e^{-\pi T_i(t)^2} \qquad (t \in J_i) . $$ {#eq:jhne-transport}
@fig:jhne-transport cho thấy một ánh xạ như vậy. Tập $\Omega = \{ x : \langle x, u_i \rangle \in J_i \text{ với mọi } i \}$ mở và lồi, và vế trái của @eq:jhne-bl bằng $0$ ngoài $\Omega$. Với $x \in \Omega$, đặt
$$ \Phi(x) = \sum_i c_i T_i(\langle x, u_i \rangle) u_i , \qquad D\Phi(x) = \sum_i c_i T_i'(\langle x, u_i \rangle) u_i u_i^T . $$
Với $y \ne 0$, ta có $\langle D\Phi(x) y, y \rangle = \sum_i c_i T_i'(\langle x, u_i \rangle) \langle y, u_i \rangle^2 > 0$, vì $\sum_i c_i \langle y, u_i \rangle^2 = |y|^2 > 0$. Vậy $D\Phi(x)$ xác định dương. Ánh xạ $\Phi$ là đơn ánh: với $x \ne y$ trong $\Omega$, đặt $z = y - x$ và $g(s) = \langle \Phi(x + sz), z \rangle$ trên $[0, 1]$. Khi đó $g'(s) = \langle D\Phi(x + sz) z, z \rangle > 0$, nên $\langle \Phi(y) - \Phi(x), z \rangle = g(1) - g(0) > 0$. Tại mỗi điểm của $\Omega$, @thm:inverse-function cho một tập mở chứa điểm đó mà $\Phi$ biến lên một tập mở, với ánh xạ ngược lớp $C^1$. Vậy $V = \Phi(\Omega)$ mở, và vì $\Phi$ là đơn ánh, $\Phi$ là một vi phôi lớp $C^1$ từ $\Omega$ lên $V$. Phần 2 của @thm:cvar-change-of-variables cho
$$ \int_\Omega e^{-\pi |\Phi(x)|^2} \det D\Phi(x) \, dx = \int_V e^{-\pi |y|^2} \, dy \le 1 . $$
Theo @lem:jhne-determinant với $t_i = T_i'(\langle x, u_i \rangle)$ và với $t_i = T_i(\langle x, u_i \rangle)$, hàm dưới dấu tích phân ở vế trái ít nhất là
$$ \prod_i e^{-\pi c_i T_i(\langle x, u_i \rangle)^2} \prod_i T_i'(\langle x, u_i \rangle)^{c_i} = \prod_i f_i(\langle x, u_i \rangle)^{c_i} , $$
theo @eq:jhne-transport. Vậy vế trái của @eq:jhne-bl không quá $1$, tức là không quá vế phải.

*Bước 2.* Cả hai vế của @eq:jhne-bl được nhân với $\prod_i \lambda_i^{c_i}$ khi mỗi $f_i$ được nhân với $\lambda_i > 0$. Nếu $\int f_j = 0$ với một $j$ nào đó, thì $f_j = 0$ ngoài một tập có độ đo không $Z$, và hàm dưới dấu tích phân ở vế trái bằng $0$ ngoài tập có độ đo không của @lem:jhne-slab, nên vế trái bằng $0$. Vậy ta có thể giả thiết $\int f_i = 1$ với mọi $i$, và, theo @prop:mfn-borel-version và @lem:jhne-slab, giả thiết mỗi $f_i$ là một hàm Borel.

Cố định $i$ và viết $f = f_i$. Theo @thm:mfn-simple-approx, có các hàm đơn giản $0 \le \varphi_1 \le \varphi_2 \le \dots$ có giới hạn $f$. Mỗi hiệu $\varphi_k - \varphi_{k-1}$ là một tổng các số hạng $t \mathbf{1}_E$ với $t > 0$, nên $f = \sum_{k \ge 1} t_k \mathbf{1}_{E_k}$ với $t_k > 0$ và các tập đo được $E_k$, và $\sum_k t_k m(E_k) = 1$ (@prop:mct-series). Cho $\varepsilon > 0$. Theo @thm:omeas-regularity, có các tập mở $U_k \supseteq E_k$ với $t_k m(U_k \setminus E_k) < 2^{-k} \varepsilon$. Với một tập mở $U \ne \mathbb{R}$ và $N \ge 1$, đặt $\psi_{U, N}(t) = \min\{ 1, N \operatorname{dist}(t, \mathbb{R} \setminus U) \}$, và đặt $\psi_{\mathbb{R}, N} = 1$. Các hàm này liên tục, và chúng tăng theo $N$ đến $\mathbf{1}_U$. Đặt
$$ h_N = \sum_{k=1}^N t_k \psi_{U_k, N} + \varepsilon e^{-\pi t^2} . $$
Khi đó $h_N$ dương và liên tục trên $J = \mathbb{R}$, nó tăng theo $N$, và giới hạn của nó là $g + \varepsilon e^{-\pi t^2} \ge f$ với $g = \sum_k t_k \mathbf{1}_{U_k}$. Ngoài ra $\int h_N \le \int g + \varepsilon \le 1 + 2\varepsilon$.

Làm như vậy với mỗi $i$. Bước 1, áp dụng cho $h_{i, N} / \int h_{i, N}$, cho
$$ \int_{\mathbb{R}^n} \prod_i h_{i, N}(\langle x, u_i \rangle)^{c_i} \, dx \le \prod_i \Big( \int h_{i, N} \Big)^{c_i} \le (1 + 2\varepsilon)^{\sum_i c_i} = (1 + 2\varepsilon)^n . $$
Các hàm dưới dấu tích phân tăng theo $N$, và giới hạn của chúng ít nhất là $\prod_i f_i(\langle x, u_i \rangle)^{c_i}$. Theo @thm:mct-monotone, vế trái của @eq:jhne-bl không quá $(1 + 2\varepsilon)^n$. Cho $\varepsilon \to 0$.
:::

::: figure fig:jhne-transport {fig=g26-jhne-transport width=0.85}
Ánh xạ $T$ của bước 1 cho $f(t) = e^{-t}$ trên $J = (0, \infty)$. Trên: mật độ $f$. Dưới: mật độ Gauss $e^{-\pi s^2}$. Điểm $t$ đi đến điểm $T(t)$ có cùng diện tích ở bên trái nó; hình vẽ cho thấy điều này với $t = 0.5$ và $t = 1.5$.
:::

Với $n = 1$ và mọi $u_i = 1$, điều kiện trở thành $\sum_i c_i = 1$, và định lý là bất đẳng thức Hölder (@exr:jhne-holder). Trong mặt phẳng, ba vectơ đơn vị $u_i$ cách nhau các góc $2\pi/3$ với $c_i = 2/3$ thỏa điều kiện, như trong Mục 9.1. Với $f_i = e^{-\pi t^2}$, dấu bằng xảy ra trong định lý, nên hằng số $1$ trong @eq:jhne-bl là tốt nhất. @exr:jhne-three-directions biến trường hợp này thành một bất đẳng thức tốt nhất cho tích chập.

::: check chk:jhne-brascamp-lieb

1. Kiểm tra @eq:jhne-cauchy-binet với $n = 1$.
2. Tính $\sum_{I \ni 1} w_I$ cho phân tích của hình lập phương với $n = 2$: $u = \pm e_1, \pm e_2$, mọi $c_i = 1/2$.
3. Vì sao, với một cơ sở trực chuẩn $u_i = e_i$ và $c_i = 1$, @thm:jhne-brascamp-lieb suy ra từ định lý Tonelli?
:::
