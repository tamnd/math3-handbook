---
title: "Lời giải"
source: content/C5-data-analysis/11-kernel-methods/solutions.md
source_hash: "d3e26a34"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:krn-opening
1. $\varphi(x) = (1, 2, 5)$ và $\varphi(y) = (0, -1, 1)$, với tích trong $0 - 2 + 5 = 3$. Ngoài ra $\langle x, y \rangle = -2$ và $\lVert x \rVert^2 \lVert y \rVert^2 = 5 \cdot 1 = 5$, với tổng bằng 3.
2. Tập không điểm của $6 - x_1^2 - x_2^2$ là đường tròn bán kính $\sqrt6 \approx 2.449$ có tâm tại gốc tọa độ. Nó tách hai vành, vì $x_1^2 + x_2^2$ không quá 1.75 trên vành trong và ít nhất bằng 7.31 trên vành ngoài.
3. $\binom{13}{3} = 286$.
:::

::: answer chk:krn-kernels
1. Ma trận Gram là $\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$, có vết bằng 3 và định thức bằng 1. Cả hai trị riêng đều dương.
2. Không. Tại một điểm duy nhất $x = 0$, ma trận Gram là $k(0, 0) = -1 < 0$.
3. $\exp(-d^2 / (2 \sigma^2)) = 1/2$ cho $d = \sigma \sqrt{2 \ln 2} \approx 1.177 \, \sigma$.
:::

::: answer chk:krn-rkhs
1. $f = f_w$ với $w = (3, -4)$, nên $\lVert f \rVert_{\mathcal{H}} = 5$. Tại $x = (1, 1)$, $|f(x)| = 1 \le 5 \sqrt{k(x, x)} = 5 \sqrt2$.
2. $\lVert f \rVert_{\mathcal{H}}^2 = k(0, 0) + k(1, 1) - 2 k(0, 1) = 2 - 2 e^{-1/2} \approx 0.787$.
3. Theo @prop:krn-evaluation, $|f(x)| \le \lVert f \rVert_{\mathcal{H}} \sqrt{k(x, x)} = \lVert f \rVert_{\mathcal{H}}$ với mỗi $x$.
:::

::: answer chk:krn-representer
1. $K = (1)$, nên $\alpha = 3 / (1 + \lambda)$ và $\hat f(x_1) = 3 / (1 + \lambda)$: bằng 1.5 với $\lambda = 1$ và bằng 1 với $\lambda = 2$.
2. Khi đó $J(f)$ chỉ phụ thuộc vào $f$ qua các giá trị $f(x_i)$. Cộng vào một điểm cực tiểu một hàm $g \ne 0$ bất kỳ trực giao với $S$ thì giữ nguyên các giá trị này, vì $g(x_i) = \langle g, k(\cdot, x_i) \rangle_{\mathcal{H}} = 0$, nên ta được một điểm cực tiểu khác.
3. Mỗi $k(x, x_i)$ dần tới 0, nên hàm khớp dần tới $m = \bar y$.
:::

::: answer chk:krn-svm
1. 2, 0.5 và 0.
2. 8 vectơ hỗ trợ. Một điểm có lề lớn hơn 1 vẫn có lề lớn hơn 1 sau một dịch chuyển nhỏ, nên cùng các $(f^*, \beta^*)$ và $\lambda^*$ đó vẫn thỏa mãn điều kiện KKT.
3. Bước này làm $\lambda_r$ thay đổi một lượng $y_r t$ và $\lambda_s$ thay đổi một lượng $-y_s t$, nên $\sum_i \lambda_i y_i$ thay đổi một lượng $y_r^2 t - y_s^2 t = 0$. Điểm xuất phát $\lambda = 0$ thỏa mãn phương trình.
:::

::: answer chk:krn-kpca
1. $J \mathbf{1} = 0$, nên $K_c \mathbf{1} = J K J \mathbf{1} = 0$. Với $\mu_j > 0$, $\mathbf{1}^{\mathsf T} u_j = \mathbf{1}^{\mathsf T} K_c u_j / \mu_j = (K_c \mathbf{1})^{\mathsf T} u_j / \mu_j = 0$. Vậy các điểm số của mỗi thành phần có trung bình 0.
2. Khi đó $K = X X^{\mathsf T}$ và $K_c = X_c X_c^{\mathsf T}$, ma trận Gram của dữ liệu đã quy tâm. Theo @prop:eym-gram-trick, các điểm số này là các điểm thành phần chính của Chương 3, sai khác dấu.
3. $\operatorname{tr} K_c \approx 41.64 / 0.167 \approx 249.3$, và $(41.64 + 34.55) / 249.3 \approx 0.306$, khoảng 30.6 phần trăm.
:::

::: answer chk:krn-random-features
1. Với mọi $b_j = 0$, chứng minh của @thm:krn-random-features cho $\mathbb{E} \langle z(x), z(y) \rangle = \mathbb{E} \cos \langle w, x - y \rangle + \mathbb{E} \cos \langle w, x + y \rangle = k(x, y) + \exp(-\lVert x + y \rVert^2 / (2 \sigma^2))$. Số hạng thứ hai làm cho ước lượng bị chệch.
2. $D \ge 8 \ln(200) / 0.05^2 \approx 16\,955$.
3. Trung bình của nó là $k(x, x) = 1$. Nó bằng $1 + \frac1D \sum_j \cos(2 \langle w_j, x \rangle + 2 b_j)$, nói chung khác 1.
:::

## Lời giải

::: solution exr:krn-gram-three
Với $a = e^{-1/2} \approx 0.6065$ và $b = e^{-2} \approx 0.1353$,
$$ K = \begin{pmatrix} 1 & a & b \\ a & 1 & a \\ b & a & 1 \end{pmatrix} . $$
Các định thức con chính dẫn đầu là 1, $1 - a^2 = 1 - e^{-1} \approx 0.632$ và $\det K = 1 - 2 a^2 - b^2 + 2 a^2 b \approx 0.345$. Tất cả đều dương, nên $K$ xác định dương.
:::

::: solution exr:krn-square-features
$\langle x, y \rangle^2 = x_1^2 y_1^2 + 2 x_1 x_2 y_1 y_2 + x_2^2 y_2^2 = \langle \varphi(x), \varphi(y) \rangle$. Tiếp theo, $(\langle x, y \rangle + 1)^2 = \langle x, y \rangle^2 + 2 \langle x, y \rangle + 1$, và đây là tích trong của các đặc trưng $(1, \sqrt2 \, x_1, \sqrt2 \, x_2, x_1^2, \sqrt2 \, x_1 x_2, x_2^2)$.
:::

::: solution exr:krn-hinge-margin
Lề là $(-1)(-0.3) = 0.3 > 0$, nên điểm này được phân loại đúng. Giá trị hàm mất mát bản lề của nó là $1 - 0.3 = 0.7$. Lề của nó nhỏ hơn 1, nên $\lambda^*_i = C$.
:::

::: solution exr:krn-not-kernel
(a) $k(1, 1) = -1 < 0$. (b) $k(\pi/2, \pi/2) = \cos \pi = -1 < 0$. (c) Ma trận Gram tại 0, 0.9 và 1.8 có các hàng $(1, 1, 0)$, $(1, 1, 1)$ và $(0, 1, 1)$, vì chỉ có hai điểm 0 và 1.8 cách nhau hơn 1. Với $c = (1, -1, 1)$, $c^{\mathsf T} K c = 3 - 2 - 2 = -1 < 0$.
:::

::: solution exr:krn-closure-tensor
$\sum_{r, s} u_r(x) v_s(x) u_r(y) v_s(y) = \sum_r u_r(x) u_r(y) \sum_s v_s(x) v_s(y) = k_1(x, y) k_2(x, y)$, nên phần 1 của @prop:krn-closure áp dụng được. Một ma trận nửa xác định dương $M = \sum_l \mu_l v_l v_l^{\mathsf T}$ là ma trận Gram của các vectơ $a_i = (\sqrt{\mu_l} \, v_{li})_l$, như trong chứng minh của @thm:krn-svm-dual. Với các hạch tổng quát, cố định các điểm $x_1, \dots, x_n$. Khi đó $K_1$ và $K_2$ là các ma trận Gram của các vectơ trong $\mathbb{R}^n$, và phần đầu, áp dụng cho $u(x_i) = a_i$ và $v(x_i) = b_i$ trên tập gồm $n$ điểm đó, cho thấy $K_1 \circ K_2$ là một ma trận Gram.
:::

::: solution exr:krn-gaussian-second
Theo @eq:krn-cos-normal, $k(x_i, x_l) = \mathbb{E} \cos \langle w, x_i - x_l \rangle = \mathbb{E} [\cos \langle w, x_i \rangle \cos \langle w, x_l \rangle + \sin \langle w, x_i \rangle \sin \langle w, x_l \rangle]$. Nhân với $c_i c_l$ rồi lấy tổng. Kỳ vọng của một tổng hai bình phương không nhỏ hơn 0, và $k$ đối xứng.
:::

::: solution exr:krn-ridge-linear
$(X^{\mathsf T} X + \lambda I) X^{\mathsf T} = X^{\mathsf T} X X^{\mathsf T} + \lambda X^{\mathsf T} = X^{\mathsf T} (X X^{\mathsf T} + \lambda I)$. Cả hai ma trận chứa $\lambda I$ đều xác định dương nên khả nghịch. Nhân bên trái với $(X^{\mathsf T} X + \lambda I)^{-1}$ và bên phải với $(X X^{\mathsf T} + \lambda I)^{-1}$. Áp dụng đẳng thức này cho $y$ rồi lấy tích trong với $x$. Với $n = 10^4$ và $p = 10$, dạng thứ hai rẻ hơn. Nó lập $X^{\mathsf T} X$ trong khoảng $n p^2 = 10^6$ phép tính và giải một hệ cỡ 10, trong khi dạng thứ nhất phân tích một ma trận cỡ $10^4$ trong khoảng $3 \cdot 10^{11}$ phép tính.
:::

::: solution exr:krn-centring
Theo @prop:krn-centring, $(K_c)_{ii} = \lVert \tilde\varphi_i \rVert^2$. Từ các phần tử $K_{il} - r_i - r_l + r$, ta có $\operatorname{tr} K_c = \sum_i K_{ii} - 2 n r + n r = \sum_i K_{ii} - n r$. Với hạch Gauss, $K_{ii} = 1$, nên $\operatorname{tr} K_c = n (1 - r)$. Khi $\sigma \to \infty$, mọi phần tử của $K$ dần tới 1, nên $r \to 1$ và $\operatorname{tr} K_c \to 0$: mọi đặc trưng dồn lại với nhau.
:::

::: solution exr:krn-schur-strict
Giả sử $c^{\mathsf T} (A \circ B) c = 0$. Trong chứng minh của @thm:krn-schur, mỗi số hạng $\mu_l (c \circ v_l)^{\mathsf T} A (c \circ v_l)$ không nhỏ hơn 0, nên mỗi số hạng bằng 0. Vì $A$ xác định dương, $c \circ v_l = 0$ với mỗi $l$ có $\mu_l > 0$. Khi đó $B_{ii} c_i^2 = \sum_l \mu_l v_{li}^2 c_i^2 = 0$, và $B_{ii} > 0$ cho $c_i = 0$. Về ví dụ, lấy $A = I$ và $B$ là ma trận đường chéo với các phần tử 1 và 0. Khi đó $A \circ B = B$ suy biến.
:::

::: solution exr:krn-min-kernel
Hàm $k(\cdot, x)$ bằng $t$ trên $[0, x]$ và bằng $x$ trên $[x, 1]$. Nó liên tục và tuyến tính từng khúc với giá trị 0 tại 0, và hệ số góc của nó là 1 trên $(0, x)$ và 0 trên $(x, 1)$. Các tổng hữu hạn giữ nguyên các tính chất này. Khi đó $\int_0^1 k(\cdot, x)' k(\cdot, y)' \, dt$ là độ dài của $[0, \min(x, y)]$, tức là $k(x, y) = \langle k(\cdot, x), k(\cdot, y) \rangle_0$. Cả hai vế đều song tuyến tính, nên chúng bằng nhau trên $\mathcal{H}_0$. Ở dạng này, tính chất tái sinh trở thành $\int_0^x f'(t) \, dt = f(x) - f(0) = f(x)$. Bổ sung đầy đủ là không gian các hàm $f(x) = \int_0^x g(t) \, dt$ với $\int_0^1 g^2$ hữu hạn.
:::

::: solution exr:krn-representer-offset
Với $\beta$ cố định, bài toán là hồi quy ridge hạch với các giá trị biến đáp ứng $u = y - \beta \mathbf{1}$, nên @prop:krn-ridge cho $\alpha = A^{-1} u$. Phần dư là $u - K A^{-1} u = \lambda A^{-1} u$, vì $I - K A^{-1} = (A - K) A^{-1}$. Hàm mục tiêu trở thành
$$ \lambda^2 u^{\mathsf T} A^{-2} u + \lambda u^{\mathsf T} A^{-1} K A^{-1} u = \lambda u^{\mathsf T} A^{-1} (\lambda I + K) A^{-1} u = \lambda u^{\mathsf T} A^{-1} u . $$
Đây là một hàm bậc hai lồi theo $\beta$, nhỏ nhất tại nơi $\mathbf{1}^{\mathsf T} A^{-1} (y - \beta \mathbf{1}) = 0$. Nói chung $\beta \ne \bar y$. Hai giá trị này bằng nhau khi $\mathbf{1}$ là một vectơ riêng của $K$, và trong giới hạn $\lambda \to \infty$.
:::

::: solution exr:krn-svm-dual-direct
Với các nhân tử $\lambda_i, \eta_i \ge 0$, hàm Lagrange là
$$ \frac12 \lVert f \rVert_{\mathcal{H}}^2 + C \sum_i \xi_i - \sum_i \lambda_i \big(y_i (f(x_i) + \beta) - 1 + \xi_i\big) - \sum_i \eta_i \xi_i . $$
Đặt $h = \sum_i \lambda_i y_i k(\cdot, x_i)$. Theo tính chất tái sinh, $\sum_i \lambda_i y_i f(x_i) = \langle f, h \rangle_{\mathcal{H}}$, nên các số hạng chứa $f$ là $\frac12 \lVert f - h \rVert^2 - \frac12 \lVert h \rVert^2$, nhỏ nhất tại $f = h$. Các số hạng chứa $\beta$ là $-\beta \sum_i \lambda_i y_i$, chỉ bị chặn dưới khi $\sum_i \lambda_i y_i = 0$. Các số hạng chứa $\xi_i$ là $(C - \lambda_i - \eta_i) \xi_i$, chỉ bị chặn dưới khi $\lambda_i + \eta_i = C$, và điều này cùng với $\eta_i \ge 0$ cho $\lambda_i \le C$. Khi đó hàm đối ngẫu là $\sum_i \lambda_i - \frac12 \lVert h \rVert^2$, và $\lVert h \rVert^2 = \sum_{i, l} \lambda_i \lambda_l y_i y_l K_{il}$ theo @eq:krn-finite. Đối ngẫu mạnh suy ra từ điều kiện Slater, như trong chứng minh của @thm:krn-svm-dual.
:::

::: solution exr:krn-aronszajn
Đặt $P = \mathcal{H}_1 \times \mathcal{H}_2$ với $\langle (f_1, f_2), (g_1, g_2) \rangle = \langle f_1, g_1 \rangle + \langle f_2, g_2 \rangle$. Không gian này đầy đủ. Đặt $T(f_1, f_2) = f_1 + f_2$ và $e_x = (k_1(\cdot, x), k_2(\cdot, x))$. Theo tính chất tái sinh, $\langle u, e_x \rangle = (T u)(x)$, nên không gian null $N$ của $T$ là tập các $u$ trực giao với mọi $e_x$, và $N$ đóng. Gọi $M$ là tập các $u$ trực giao với $N$. Nó đóng nên đầy đủ, và lập luận bằng đẳng thức hình bình hành trong chứng minh của @thm:krn-moore-aronszajn tách mỗi $u$ thành $u_M + u_N$ với $u_M \in M$ và $u_N \in N$. Khi đó $T u = T u_M$, $T$ là đơn ánh trên $M$, và $\lVert u_M \rVert \le \lVert u \rVert$ theo định lý Pythagoras. Vậy chuẩn $\lVert T u \rVert = \lVert u_M \rVert$ là giá trị nhỏ nhất trong khẳng định, và $T$ ánh xạ $M$ lên $\mathcal{H} = T(P)$ và bảo toàn tích trong. Do đó $\mathcal{H}$ đầy đủ. Mỗi $e_x$ nằm trong $M$, và $T e_x = k_1(\cdot, x) + k_2(\cdot, x)$. Với $f = T u$, $\langle f, T e_x \rangle_{\mathcal{H}} = \langle u_M, e_x \rangle = \langle u, e_x \rangle = f(x)$. Vậy $\mathcal{H}$ có hạch tái sinh $k_1 + k_2$, và theo tính duy nhất trong @thm:krn-moore-aronszajn, nó là $\mathcal{H}_{k_1 + k_2}$.
:::

::: solution exr:krn-rahimi
$\langle \tilde z(x), \tilde z(y) \rangle = \frac1D \sum_j \cos \langle w_j, x - y \rangle$, theo $\cos a \cos b + \sin a \sin b = \cos(a - b)$. Các số hạng độc lập, nhận giá trị trong $[-1, 1]$ và có trung bình $k(x, y)$ theo @eq:krn-cos-normal. @thm:hoeffding với $b - a = 2$ cho $2 \exp(-2 D \varepsilon^2 / 4) = 2 \exp(-D \varepsilon^2 / 2)$. Với $2D$ tọa độ, ánh xạ $z$ của @def:krn-random-features có cận $2 \exp(-2 D \varepsilon^2 / 8) = 2 \exp(-D \varepsilon^2 / 4)$, nên $\tilde z$ có cận tốt hơn.
:::

::: hint exr:krn-tumour-cv
Chia 400 khối u thành 5 phần một lần, với một hạt giống cố định. Chuẩn hóa mỗi phần bằng các trung bình và độ lệch chuẩn của bốn phần còn lại. Báo cáo số lỗi kiểm tra của cặp được chọn, không phải số lỗi kiểm tra nhỏ nhất trên lưới. Dùng độ rộng đã chọn cho các đặc trưng ngẫu nhiên.
:::

::: hint exr:krn-cars-width
Khớp các độ lệch so với trung bình của 294 chiếc xe rồi cộng trung bình trở lại. Sai số kiểm tra có một cực tiểu rộng. Với $\lambda$ nhỏ và độ rộng lớn, $K + \lambda I$ gần suy biến, nên hãy kiểm tra nhân tử Cholesky.
:::

::: hint exr:krn-smo-steps
Hàm mục tiêu đối ngẫu là $\frac12 \sum_i \lambda_i (1 + G_i)$, nên mỗi bước tốn $O(n)$. Vẽ $\log_{10} \delta$ theo bước.
:::

::: solution exr:krn-lean-gram
Ma trận này là ma trận Gram của các vectơ $\varphi(x_i)$, nên kết quả của Mathlib áp dụng được cho ánh xạ hợp $\varphi \circ x$.

```lean
import Mathlib.Analysis.InnerProductSpace.GramMatrix

open Matrix
open scoped InnerProductSpace

theorem krn_feature_gram {X E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (φ : X → E) {n : ℕ} (x : Fin n → X) :
    (Matrix.of fun i j => ⟪φ (x i), φ (x j)⟫_ℝ).PosSemidef :=
  Matrix.posSemidef_gram ℝ (φ ∘ x)
```
:::
