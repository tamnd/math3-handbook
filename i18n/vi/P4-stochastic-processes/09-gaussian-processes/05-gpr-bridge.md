---
title: Cầu Brown và chuyển động Brown phân thứ
source: content/P4-stochastic-processes/09-gaussian-processes/05-gpr-bridge.md
source_hash: "8e550406"
translator: agent
reviewed_by: ""
---

Bây giờ ta cố định điểm cuối của chuyển động Brown, rồi cho các số gia của nó một trí nhớ.

## Chuyển động Brown khi biết điểm cuối

::: definition def:gpr-bridge (Cầu Brown)
Một **cầu Brown** là một quá trình Gauss quy tâm $(X_t)_{0 \le t \le 1}$ với hiệp phương sai $\min(s, t) - st$ và có các quỹ đạo hầu chắc chắn liên tục.
:::

::: lean def:gpr-bridge
:::

Phương sai $t(1 - t)$ của nó bằng $0$ tại cả hai đầu và lớn nhất tại $t = \frac12$. Cầu Brown lẽ ra là chuyển động Brown trên $[0, 1]$ với điều kiện $B_1 = 0$. Nhưng biến cố này có xác suất $0$, và một xác suất có điều kiện khi biết một biến cố không đáng kể đơn lẻ tự nó không có nghĩa (@prop:cexp-borel-kolmogorov). Kết quả tiếp theo làm phát biểu này chính xác theo hai cách. Các quỹ đạo là phần tử của $\mathbb{R}^{[0, 1]}$ với σ-đại số tích.

::: proposition prop:gpr-bridge (Cầu Brown như chuyển động Brown có điều kiện) {lean="none: thư viện này chỉ có hiệp phương sai trong phần 1"}
Cho $B$ là một chuyển động Brown, và $X_t = B_t - t B_1$ với $0 \le t \le 1$.

1. Quá trình $X$ là một cầu Brown, và nó độc lập với $B_1$.
2. Với $y \in \mathbb{R}$, gọi $Q_y$ là phân phối của quỹ đạo $(X_t + ty)_{0 \le t \le 1}$. Khi đó $y \mapsto Q_y$ là một phân phối có điều kiện chính quy của $(B_t)_{0 \le t \le 1}$ khi biết $B_1$. Nói riêng, $Q_0$ là phân phối của cầu Brown.
3. Với $t_1, \ldots, t_n \in [0, 1]$, phân phối có điều kiện của $(B_{t_1}, \ldots, B_{t_n})$ khi biết biến cố $|B_1| \le \varepsilon$ hội tụ yếu đến phân phối của $(X_{t_1}, \ldots, X_{t_n})$ khi $\varepsilon \to 0$.
:::

::: proof
1. Các vectơ $(X_{t_1}, \ldots, X_{t_n}, B_1)$ là ảnh tuyến tính của các vectơ Gauss, nên chúng là vectơ Gauss. Các quỹ đạo của $X$ liên tục ở những nơi các quỹ đạo của $B$ liên tục. Hơn nữa
$$ \operatorname{Cov}(X_s, X_t) = \min(s, t) - ts - st + st = \min(s, t) - st , \qquad \operatorname{Cov}(X_t, B_1) = t - t = 0 . $$
Vậy $B_1$ độc lập với mỗi vectơ $(X_{t_1}, \ldots, X_{t_n})$, và theo @thm:indep-pi-system, độc lập với quỹ đạo $X$.

2. Cho $C \subseteq \mathbb{R}^{[0, 1]}$ và $D \subseteq \mathbb{R}$ đo được, và gọi $\nu$ là phân phối của $B_1$. Ánh xạ $(x, y) \mapsto (x_t + ty)_t$ đo được, vì mỗi tọa độ của nó đo được. Vì $B_t = X_t + t B_1$, định lý Fubini cho tích của các phân phối của $X$ và $B_1$ cho
$$ \mathbb{P}(B \in C, B_1 \in D) = \int_D \mathbb{P}\big( (X_t + ty)_t \in C \big) \, \nu(dy) = \int_D Q_y(C) \, \nu(dy) . $$
Định lý đó cũng cho thấy $y \mapsto Q_y(C)$ đo được. Đây chính là @def:cexp-regular.

3. Cho $f$ bị chặn trên $\mathbb{R}^n$ với hằng số Lipschitz $L$. Nhờ tính độc lập, kỳ vọng có điều kiện của $f(X_{t_1}, \ldots, X_{t_n})$ khi biết $|B_1| \le \varepsilon$ bằng kỳ vọng của nó. Trên biến cố này, $|B_{t_i} - X_{t_i}| = t_i |B_1| \le \varepsilon$. Vậy kỳ vọng có điều kiện của $f(B_{t_1}, \ldots, B_{t_n})$ sai khác $\mathbb{E}[f(X_{t_1}, \ldots, X_{t_n})]$ không quá $L \varepsilon \sqrt{n}$. Bây giờ dùng @thm:wconv-portmanteau.
:::

Có thể thay đổi một phân phối có điều kiện chính quy tại một giá trị $y$ mà không ảnh hưởng gì đến định nghĩa của nó. Họ $Q_y$ là phiên bản phụ thuộc liên tục vào $y$, và phần 3 cho thấy tại $y = 0$ nó trùng với giới hạn của các điều kiện có xác suất dương (@fig:gpr-bridge).

::: figure fig:gpr-bridge {fig=p4-gpr-bridge width=1.0 panels=2}
Bốn quỹ đạo mô phỏng lấy từ hạt giống numpy $2$. (a) Chuyển động Brown trên $[0, 1]$. (b) Các cầu Brown $B_t - t B_1$ dựng từ cùng bốn quỹ đạo đó. Các dải là $\pm 1.96$ lần độ lệch chuẩn, tức $\sqrt{t}$ trong (a) và $\sqrt{t(1-t)}$ trong (b).
:::

## Chuyển động Brown phân thứ

Các số gia của chuyển động Brown trên các khoảng rời nhau là độc lập. Với các chuỗi số liệu như mực nước sông hay giá cả, người ta cũng muốn có các số gia giữ một hướng, hoặc có xu hướng quay lại. Một tham số duy nhất $H$ cho cả hai điều đó.

::: definition def:gpr-fbm (Chuyển động Brown phân thứ)
Cho $0 < H < 1$. Một **chuyển động Brown phân thứ** với chỉ số Hurst $H$ là một quá trình Gauss quy tâm $(X_t)_{t \ge 0}$ với hiệp phương sai
$$ K_H(s, t) = \tfrac12 \big( s^{2H} + t^{2H} - |s - t|^{2H} \big) . $$ {#eq:gpr-fbm}
:::

::: lean def:gpr-fbm
:::

::: proposition prop:gpr-fbm (Chuyển động Brown phân thứ) {lean="none: thư viện này chỉ có phần 3"}
Cho $0 < H < 1$.

1. Hàm $K_H$ là một hàm hiệp phương sai trên $[0, \infty)$, nên tồn tại một chuyển động Brown phân thứ $X$.
2. Ta có $X_0 = 0$ hầu chắc chắn, và $X_t - X_s \sim \mathcal{N}(0, |t - s|^{2H})$. Với mỗi $s \ge 0$, quá trình $(X_{s+t} - X_s)_{t \ge 0}$ có cùng các phân phối hữu hạn chiều với $X$. Quá trình $(c^{-H} X_{ct})_{t \ge 0}$ cũng vậy, với mỗi $c > 0$.
3. Với $H = \frac12$, ta có $K_H(s, t) = \min(s, t)$. Với $n \ge 1$, hiệp phương sai của các số gia $X_1 - X_0$ và $X_{n+1} - X_n$ là
$$ \tfrac12 \big( (n+1)^{2H} - 2 n^{2H} + (n-1)^{2H} \big) , $$ {#eq:gpr-fbm-increments}
đại lượng này dương khi $H > \frac12$, bằng không khi $H = \frac12$ và âm khi $H < \frac12$.
:::

::: proof
1. Với $u$ thực, một phép đổi biến cho
$$ \int_{\mathbb{R}} (1 - \cos(ux)) \, |x|^{-1-2H} \, dx = C_H |u|^{2H} , \qquad C_H = \int_{\mathbb{R}} (1 - \cos x) \, |x|^{-1-2H} \, dx . $$
Hằng số $C_H$ dương. Nó hữu hạn vì $1 - \cos x \le \min(x^2/2, 2)$, vì $|x|^{1-2H}$ khả tích gần $0$ khi $H < 1$, và vì $|x|^{-1-2H}$ khả tích xa $0$ khi $H > 0$. Phần thực của $(e^{isx} - 1)(e^{-itx} - 1)$ là
$$ \cos((s - t)x) - \cos(sx) - \cos(tx) + 1 = (1 - \cos(sx)) + (1 - \cos(tx)) - (1 - \cos((s - t)x)) . $$
Tích phân của nó với trọng $|x|^{-1-2H}$ bằng $2 C_H K_H(s, t)$. Giá trị tuyệt đối của tích không vượt quá $\min(st \, x^2, 4)$, nên tích khả tích với trọng $|x|^{-1-2H}$. Phần ảo của nó là hàm lẻ theo $x$ và có tích phân bằng $0$. Vậy với các số thực $a_j$
$$ \sum_{j, k} a_j a_k K_H(t_j, t_k) = \frac{1}{2 C_H} \int_{\mathbb{R}} \Big| \sum_j a_j (e^{i t_j x} - 1) \Big|^2 |x|^{-1-2H} \, dx \ge 0 . $$
Bây giờ dùng @thm:gpr-existence.

2. Ta có $K_H(0, 0) = 0$, và $\mathbb{E}[(X_t - X_s)^2] = s^{2H} + t^{2H} - 2 K_H(s, t) = |t - s|^{2H}$. Hai quá trình mới là quy tâm và Gauss, nên chỉ cần so sánh các hiệp phương sai. Với quá trình thứ hai, $c^{-2H} K_H(cs, ct) = K_H(s, t)$. Với quá trình thứ nhất, đặt $D_t = X_{s+t} - X_s$. Khi đó $D_t - D_u = X_{s+t} - X_{s+u}$, và
$$ \mathbb{E}[D_t D_u] = \tfrac12 \big( \mathbb{E}[D_t^2] + \mathbb{E}[D_u^2] - \mathbb{E}[(D_t - D_u)^2] \big) = \tfrac12 \big( t^{2H} + u^{2H} - |t - u|^{2H} \big) . $$

3. Khẳng định thứ nhất là $\frac12(s + t - |s - t|) = \min(s, t)$. Với khẳng định thứ hai, hiệp phương sai bằng $K_H(1, n+1) - K_H(1, n)$, chính là @eq:gpr-fbm-increments. Hàm $x \mapsto x^{2H}$ trên $[0, \infty)$ lồi ngặt khi $2H > 1$, tuyến tính khi $2H = 1$ và lõm ngặt khi $2H < 1$.
:::

Với $H = 0.8$, hiệp phương sai của hai số gia đơn vị đầu tiên là $\frac12(2^{1.6} - 2) \approx 0.516$, và với $H = 0.3$ nó bằng $-0.242$. Với $H = \frac12$, các phân phối hữu hạn chiều là các phân phối của chuyển động Brown (@fig:gpr-fbm).

::: figure fig:gpr-fbm {fig=p4-gpr-fbm width=1.0 panels=3}
Một quỹ đạo mô phỏng của chuyển động Brown phân thứ trên $[0, 1]$ với (a) $H = 0.3$, (b) $H = 0.5$, (c) $H = 0.8$, gồm $512$ bước và dùng cùng các số chuẩn, lấy từ hạt giống numpy $11$. Một giá trị $H$ nhỏ cho một quỹ đạo gồ ghề, thường xuyên quay lại, còn một giá trị $H$ lớn cho một quỹ đạo trơn hơn, giữ hướng của nó lâu hơn.
:::

Định nghĩa không nói gì về các quỹ đạo. Với mỗi $H$ có một phiên bản với quỹ đạo liên tục, điều mà ta không chứng minh. Điều này suy ra từ $\mathbb{E}[(X_t - X_s)^2] = |t - s|^{2H}$ và tiêu chuẩn của Chương 10.

::: check chk:gpr-bridge
1. Hãy tìm phân phối của $B_{1/2}$ khi biết $B_1 = 3$.
2. Cầu Brown đảo ngược $(X_{1-t})_{0 \le t \le 1}$ có phải là một cầu Brown không?
3. Với $H \ne \frac12$, chuyển động Brown phân thứ có phải là một quá trình dừng không?
:::
