---
title: "Các biến gamma, các vectơ Gauss và mặt cầu"
source: content/C13-monte-carlo-methods/02-generating-random-variables/07-rvgn-gamma-vectors.md
source_hash: "ea30f687"
translator: agent
reviewed_by: ""
---

Mục này xây dựng ba bộ lấy mẫu trên một bộ lấy mẫu chuẩn. Chúng cho phân phối gamma bằng một phép loại bỏ sau phép biến đổi, các vectơ Gauss bằng một ánh xạ tuyến tính, và các điểm đều trên một mặt cầu bằng một phép chuẩn hóa. Ta viết $\operatorname{Gamma}(a)$ cho phân phối gamma của @def:gamma-law với tham số hình dạng $a > 0$ và cường độ $1$. Mật độ của nó là $x^{a-1} e^{-x} / \Gamma(a)$ trên $(0, \infty)$.

## Phương pháp của Marsaglia và Tsang

Marsaglia và Tsang đề xuất một biến chuẩn, biến đổi nó bằng một lũy thừa bậc ba, và hiệu chỉnh phân phối bằng phép loại bỏ [@marsaglia2000a]. Với $a \ge 1$, đặt

$$ \begin{aligned} d &= a - \tfrac{1}{3} , \qquad c = \frac{1}{\sqrt{9 d}} , \qquad w = 1 + c z , \\ k(w) &= 3 d \log w - d w^3 + d + \tfrac{9}{2} d (w - 1)^2 . \end{aligned} $$ {#eq:rvgn-mt-k}

Vì $z = (w - 1) / c$, số hạng cuối của $k$ bằng $z^2 / 2$.

::: theorem thm:rvgn-marsaglia-tsang (Phân phối gamma theo Marsaglia và Tsang) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
1. Cho $a \ge 1$. Lặp lại các vòng: lấy $Z \sim \mathcal{N}(0, 1)$ và $U$ đều trên $(0, 1]$, độc lập, và đặt $W = 1 + c Z$. Chấp nhận khi $W > 0$ và $\log U \le k(W)$, và khi đó trả về $X = d W^3$. Khi đó $X \sim \operatorname{Gamma}(a)$. Một vòng chấp nhận với xác suất $p_a = (2\pi)^{-1/2} \int_{\{w > 0\}} e^{k(w) - z^2/2} \, dz$.
2. Cho $0 < a < 1$. Nếu $Y \sim \operatorname{Gamma}(a + 1)$ và $U$ đều trên $(0, 1]$, độc lập với $Y$, thì $Y U^{1/a} \sim \operatorname{Gamma}(a)$.
:::

::: proof
Kế hoạch: chỉ ra rằng $k \le 0$, khi đó phép kiểm tra là phép kiểm tra của một bộ lấy mẫu loại bỏ có đề xuất chuẩn. Sau đó @thm:rejection-correct cho phân phối của $Z$ được chấp nhận, và một phép đổi biến chuyển nó sang $X$. Phần 2 là một phép tính với định lý Tonelli.

Phần 1. Ta có $k(1) = 0$, và
$$ k'(w) = \frac{3d}{w} - 3 d w^2 + 9 d (w - 1) = \frac{3 d}{w} \big( 1 - 3w + 3w^2 - w^3 \big) = \frac{3 d (1 - w)^3}{w} . $$
Vậy $k$ tăng trên $(0, 1]$ và giảm trên $[1, \infty)$, và $k \le 0$. Đặt $t(z) = k(w) - z^2/2 = 3 d \log w - d w^3 + d$ khi $w > 0$, và $e^{t} = 0$ khi $w \le 0$. Cho $g$ là mật độ chuẩn, cho $f = (2\pi)^{-1/2} e^{t} / p_a$, và cho $M = 1 / p_a$. Khi đó $f / (M g) = e^{k} \le 1$, và phép kiểm tra $\log U \le k(W)$ là phép kiểm tra $U M g(Z) \le f(Z)$ của @def:rejection-sampler. Theo @thm:rejection-correct, $Z$ được chấp nhận có mật độ $f$, là hàm tỉ lệ với $w^{3d} e^{-d w^3}$ trên $\{ z > -1/c \}$.

Ánh xạ $z \mapsto x = d (1 + c z)^3$ là một song ánh trơn tăng từ $(-1/c, \infty)$ lên $(0, \infty)$. Ánh xạ ngược của nó có đạo hàm $\frac{dz}{dx} = \frac{1}{3 c} d^{-1/3} x^{-2/3}$. Với $w^{3d} = (x / d)^{d}$, mật độ của $X$ tỉ lệ với $x^{d} e^{-x} x^{-2/3} = x^{a - 1} e^{-x}$. Cả hai mật độ đều có tích phân bằng $1$, nên chúng bằng nhau, và $X \sim \operatorname{Gamma}(a)$.

Phần 2. $S = U^{1/a}$ có $\mathbb{P}(S \le s) = s^a$, nên nó có mật độ $a s^{a-1}$ trên $(0, 1]$. Với một tập Borel $B \subseteq (0, \infty)$, đặt $x = y s$ trong tích phân bên trong:
$$ \begin{aligned} \mathbb{P}(Y S \in B) &= \int_0^\infty \frac{y^a e^{-y}}{\Gamma(a + 1)} \int_0^y \mathbf{1}_B(x) \, \frac{a x^{a-1}}{y^a} \, dx \, dy \\ &= \int_B \frac{a x^{a-1}}{\Gamma(a + 1)} \int_x^\infty e^{-y} \, dy \, dx \\ &= \int_B \frac{x^{a-1} e^{-x}}{\Gamma(a)} \, dx . \end{aligned} $$
Đẳng thức thứ hai là định lý Tonelli, và đẳng thức cuối dùng $\Gamma(a + 1) = a \, \Gamma(a)$.
:::

Chứng minh của phần 1 chỉ dùng $a \ge 1$ thông qua $d > 0$. Vậy phần 1 đúng với mọi $a > 1/3$. Bài báo phát biểu phương pháp cho $a \ge 1$ và dùng phần 2 khi $a$ nhỏ hơn $1$.

::: example ex:rvgn-gamma-2 (Một vòng với a = 2)
Với $a = 2$, ta có $d = 5/3$ và $c = 1/\sqrt{15} = 0.258199$. Với SplitMix64 và hạt giống $72$, vòng đầu tiên lấy được $z = -0.798178$ và $u = 0.904202$. Khi đó $w = 0.793911$, $\log u = -0.100703$ và $k(w) = -0.002704$. Phép kiểm tra thành công, và vòng trả về $x = d w^3 = 0.833998$.
:::

Quy tắc điểm giữa với bước $10^{-5}$ cho các xác suất chấp nhận $p_a$ sau.

| $a$ | $1$ | $1.5$ | $2$ | $4$ | $8$ |
| --- | --- | --- | --- | --- | --- |
| $p_a$ | $0.951668$ | $0.973162$ | $0.981660$ | $0.992029$ | $0.996282$ |

Bài báo nêu các hiệu suất lớn hơn $0.951$, $0.981$, $0.992$ và $0.996$ tại $a = 1, 2, 4, 8$, và các giá trị của chúng tôi phù hợp với chúng. Với $a = 2$ và $10^6$ mẫu với hạt giống $71$, chúng tôi đo được $1.01884 \pm 0.00014$ vòng cho mỗi mẫu, và trung bình mẫu là $1.99957 \pm 0.00142$, so với kỳ vọng chính xác $2$.

Hàm Gamma của gamma.go cài đặt cả hai phần của định lý.

## Các vectơ Gauss

::: proposition prop:rvgn-gaussian-vector (Các vectơ Gauss bằng phân tích Cholesky) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $\Sigma$ là một ma trận đối xứng xác định dương cỡ $n \times n$, cho $L$ là thừa số Cholesky của nó, tức là $L L^\top = \Sigma$, và cho $\mu \in \mathbb{R}^n$. Nếu $Z_1, \dots, Z_n$ độc lập và có phân phối $\mathcal{N}(0, 1)$, thì $\mu + L Z \sim \mathcal{N}(\mu, \Sigma)$.
:::

::: proof
Thừa số $L$ tồn tại theo @thm:cholesky. Theo tính độc lập, hàm đặc trưng của $Z$ là $\prod_j e^{-t_j^2 / 2} = e^{-|t|^2/2}$. Vậy $Z$ là một vectơ Gauss với kỳ vọng $0$ và ma trận hiệp phương sai $I$, theo nghĩa của @def:lind-gaussian-vector. Phần 1 của @prop:lind-gaussian-linear với $A = L$ cho $\mu + L Z \sim \mathcal{N}(\mu, L L^\top) = \mathcal{N}(\mu, \Sigma)$.
:::

Chứng minh đúng cho mọi $A$ với $A A^\top = \Sigma$, kể cả khi $\Sigma$ suy biến. Phân tích Cholesky là lựa chọn rẻ, vì $L$ là ma trận tam giác. Với $\Sigma = \begin{pmatrix} 4 & 2 \\ 2 & 3 \end{pmatrix}$, ta có $L = \begin{pmatrix} 2 & 0 \\ 1 & \sqrt{2} \end{pmatrix}$, nên $X_1 = 2 Z_1$ và $X_2 = Z_1 + \sqrt{2} Z_2$.

## Các điểm đều trên mặt cầu

Cho $S^{d-1} = \{ x \in \mathbb{R}^d : |x| = 1 \}$, và cho $\mathbb{B}$ là hình cầu đơn vị đóng. Với một tập Borel $B \subseteq S^{d-1}$, nón $C(B) = \{ s \theta : 0 < s \le 1, \ \theta \in B \}$ là tập các $x \in \mathbb{B} \setminus \{0\}$ với $x / |x| \in B$, nên nó là tập Borel.

::: definition def:rvgn-uniform-sphere (Phân phối đều trên mặt cầu) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
**Phân phối đều trên mặt cầu** $S^{d-1}$ là độ đo $\sigma(B) = \lambda(C(B)) / \lambda(\mathbb{B})$ trên các tập Borel của $S^{d-1}$.
:::

Nón của các tập rời nhau thì rời nhau, nên $\sigma$ là một độ đo xác suất. Các phép quay giữ nguyên $\lambda$, nên chúng giữ nguyên $\sigma$.

::: proposition prop:rvgn-sphere (Chuẩn hóa một vectơ có các tọa độ chuẩn) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $Z = (Z_1, \dots, Z_d)$ có các tọa độ $\mathcal{N}(0, 1)$ độc lập, và đặt $R = |Z|$ và $\Theta = Z / R$. Khi đó $\Theta$ có phân phối $\sigma$, và $\Theta$ độc lập với $R$.
:::

::: proof
Kế hoạch: mật độ của $Z$ chỉ phụ thuộc vào $|x|$; ta tách độ đo Lebesgue thành một phần theo bán kính và độ đo $\sigma$; khi đó xác suất phân tích được thành tích.

Mật độ của $Z$ là $\prod_j \varphi(x_j) = q(|x|)$ với $q(s) = \varphi(0)^{d-1} \varphi(s)$. Cố định một tập Borel $B \subseteq S^{d-1}$, đặt $E_B = \{ x \ne 0 : x / |x| \in B \}$, và cho $\nu_B$ là ảnh của $\lambda$ trên $E_B$ qua $x \mapsto |x|$, như trong @def:mfn-image. Tập $E_B \cap \{ |x| \le s \}$ là $s \, C(B)$. Theo @prop:omeas-dilation,
$$ \nu_B((0, s]) = \lambda(s \, C(B)) = s^d \lambda(C(B)) = \sigma(B) \, s^d \lambda(\mathbb{B}) = \sigma(B) \, \nu_{S^{d-1}}((0, s]) . $$
Họ các khoảng $(0, s]$ đóng với phép giao, sinh ra các tập Borel của $(0, \infty)$, và $(0, n]$ có độ đo hữu hạn. Vậy @prop:salg-sigma-finite-uniqueness cho $\nu_B = \sigma(B) \, \nu_{S^{d-1}}$. Với một tập Borel $A \subseteq (0, \infty)$, phần 1 của @prop:lint-translation cho
$$ \mathbb{P}(\Theta \in B, \ R \in A) = \int_{E_B} \mathbf{1}_A(|x|) \, q(|x|) \, dx = \int_A q \, d\nu_B = \sigma(B) \int_A q \, d\nu_{S^{d-1}} = \sigma(B) \, \mathbb{P}(R \in A) . $$
Với $A = (0, \infty)$, ta được $\mathbb{P}(\Theta \in B) = \sigma(B)$, và khi đó đẳng thức trên chính là tính độc lập của $\Theta$ và $R$. Biến cố $Z = 0$ có xác suất không.
:::

::: example ex:rvgn-sphere-caps (Các chỏm cực)
Trên $S^2$, độ cao $\Theta_3$ đều trên $[-1, 1]$ (@exr:rvgn-sphere-angles), nên hai chỏm $|\Theta_3| > 0.9$ có xác suất $0.1$. Với $10^6$ điểm và hạt giống $81$, phương pháp dùng phân phối chuẩn cho $0.10004 \pm 0.00030$. Một lối tắt hấp dẫn lấy góc cực đều trên $[0, \psi]$ và kinh độ đều trên $[0, 2\psi)$. Nó đặt khối lượng xác suất $2 \arccos(0.9) / \psi = 0.28713$ lên các chỏm, và cùng lần chạy đó đo được $0.28717 \pm 0.00045$. @fig:rvgn-sphere so sánh hai phương pháp.
:::

::: figure fig:rvgn-sphere {fig=c13-rvgn-sphere width=0.8}
Các biểu đồ tần suất của độ cao $\Theta_3$ của $10^5$ điểm trên $S^2$, hạt giống $81$. Các giá trị chuẩn đến từ phương pháp Box-Muller, nên đây không phải là lần chạy của @ex:rvgn-sphere-caps. (a) Các vectơ có tọa độ chuẩn sau khi chuẩn hóa, so với mật độ phẳng $\frac{1}{2}$. (b) Góc cực và kinh độ đều, so với mật độ $1 / (\psi \sqrt{1 - t^2})$; các cực nhận quá nhiều khối lượng xác suất.
:::

::: check chk:rvgn-gamma-vectors

1. Tại sao bộ lấy mẫu gamma loại bỏ một vòng có $W \le 0$ mà không cần phép kiểm tra?
2. Hãy tìm một ma trận $A$ với $A A^\top = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, và mô tả phân phối của $A Z$.
3. Làm thế nào để có một điểm đều trong hình cầu đơn vị $\mathbb{B} \subseteq \mathbb{R}^d$ từ $\Theta$ và thêm một biến đều $U$?
:::
