---
title: Bài tập
source: content/P6-stochastic-calculus/09-local-time/exercises.md
source_hash: "f6f8f567"
translator: agent
reviewed_by: ""
---

::: exercise exr:ltim-mean-zero {level=1}
Cho $B$ là một chuyển động Brown xuất phát từ $0$. Dùng @eq:ltim-mean tại $a = 0$ để chứng tỏ $\mathbb{E} L^0_t = \sqrt{2t/\pi}$. Kiểm tra rằng đây cũng là $\mathbb{E} S_t$, như @thm:ltim-levy đòi hỏi.
:::

::: exercise exr:ltim-plus-negative {level=1}
Dùng @eq:ltim-plus tại mức $a = -0.5$ và giá trị của $\mathbb{E} L^{0.5}_1$ trong @ex:ltim-plus để tính $\mathbb{E} (B_1 + 0.5)^+$. Kiểm tra kết quả bằng cách so sánh với $\varphi(0.5) + 0.5 \, \Phi(0.5)$.
:::

::: exercise exr:ltim-support {level=1}
Cho $X$ là một semimartingale liên tục, $a \in \mathbb{R}$, $t > 0$, và $g_t = \sup\{s \le t : X_s = a\}$, với quy ước $\sup \emptyset = 0$. Chứng tỏ rằng $L^a_t = L^a_{g_t}$ hầu chắc chắn. Vậy giá trị của thời gian địa phương tại thời điểm $t$ đã đạt được ngay từ lần cuối quỹ đạo thăm $a$ trước $t$.
:::

::: exercise exr:ltim-levy-prob {level=1}
Dùng @thm:ltim-levy để tìm trung vị của $L^0_1$, xác suất $\mathbb{P}(L^0_4 > 1)$, và trung bình $\mathbb{E} L^0_4$.
:::

::: exercise exr:ltim-occupation-interval {level=2}
Cho $B$ là một chuyển động Brown xuất phát từ $0$ và $g \ge 0$ là một hàm liên tục có giá compact. Lấy trung bình trong @eq:ltim-occupation và dùng @thm:fub-fubini để chứng tỏ $\int g(a) \, \mathbb{E} L^a_t \, da = \int g(a) \int_0^t p_s(a) \, ds \, da$. Suy ra $\mathbb{E} L^a_t = \int_0^t p_s(a) \, ds$ với mọi $a$. Bạn cần tính chất nào của $a \mapsto \mathbb{E} L^a_t$, và @eq:ltim-mean cho tính chất đó ở chỗ nào?
:::

::: exercise exr:ltim-mean-closed {level=2}
Lấy đạo hàm @eq:ltim-mean theo $t$ và chứng tỏ $\partial_t \, \mathbb{E} L^a_t = p_t(a)$, khớp với @exr:ltim-occupation-interval. Sau đó chứng tỏ rằng $a \mapsto \mathbb{E} L^a_t$ lớn nhất tại $a = 0$ và có tích phân trên $\mathbb{R}$ bằng $t$.
:::

::: exercise exr:ltim-skorokhod-lipschitz {level=2}
Cho $y, y'$ là hai hàm liên tục trên $[0, \infty)$ thỏa mãn $y(0), y'(0) \ge 0$, và gọi $(z, l)$ và $(z', l')$ là các cặp của chúng theo @lem:ltim-skorokhod. Chứng tỏ rằng với mọi $t$
$$ \sup_{s \le t} \lvert l(s) - l'(s) \rvert \le \sup_{s \le t} \lvert y(s) - y'(s) \rvert , \qquad \sup_{s \le t} \lvert z(s) - z'(s) \rvert \le 2 \sup_{s \le t} \lvert y(s) - y'(s) \rvert . $$
Tìm một ví dụ trong đó cận thứ hai đạt được.
:::

::: exercise exr:ltim-reflected-start {level=2}
Cho $B$ là một chuyển động Brown xuất phát từ $x \in \mathbb{R}$. Chứng tỏ rằng $\lvert B_t \rvert = \lvert x \rvert + W_t + L^0_t$, trong đó $W = \int \operatorname{sgn}(B) \, dB$ là một chuyển động Brown xuất phát từ $0$, và rằng $\lvert B \rvert$ là một chuyển động Brown phản xạ xuất phát từ $\lvert x \rvert$ theo nghĩa của @def:ltim-reflected.
:::

::: exercise exr:ltim-abs-local-time {level=2}
Cho $B$ là một chuyển động Brown xuất phát từ $0$ và $Y = \lvert B \rvert$. Áp dụng @thm:ltim-tanaka cho semimartingale $Y$ tại mức $0$ và chứng tỏ $L^0_t(Y) = 2 L^0_t(B)$. Quy ước $\operatorname{sgn}(0) = -1$ được dùng ở đâu?
:::

::: exercise exr:ltim-square-plus {level=2}
Dùng @thm:ltim-ito-tanaka với $f(x) = (x^+)^2$ để chứng tỏ
$$ (B_t^+)^2 = 2 \int_0^t B_s^+ \, dB_s + \int_0^t \mathbf{1}\{B_s > 0\} \, ds . $$
Vì sao không có thời gian địa phương nào xuất hiện, dù $f''$ có bước nhảy tại $0$?
:::

::: exercise exr:ltim-one-sided {level=2}
Cho $B$ là một chuyển động Brown xuất phát từ $0$. Chứng tỏ rằng hầu chắc chắn, với mọi $t$,
$$ \lim_{\varepsilon \downarrow 0} \frac{1}{\varepsilon} \int_0^t \mathbf{1}\{0 \le B_s < \varepsilon\} \, ds = L^0_t . $$
:::

::: exercise exr:ltim-drift {level=2}
Cho $\mu \in \mathbb{R}$ và $X_t = B_t + \mu t$, trong đó $B$ là một chuyển động Brown xuất phát từ $0$. Chứng tỏ
$$ \mathbb{E} L^0_t(X) = \int_0^t \frac{1}{\sqrt{2 \pi s}} \, e^{-\mu^2 s / 2} \, ds . $$
Để có tính liên tục theo $a$, dùng @eq:ltim-tanaka cho $X$ và hội tụ bị trội.
:::

::: exercise exr:ltim-joint-law {level=3}
Từ @eq:ctm-joint-density, tìm mật độ của $(S_1, S_1 - B_1)$. Từ đó suy ra, theo @thm:ltim-levy, mật độ của $(L^0_1, \lvert B_1 \rvert)$, và chứng tỏ rằng $L^0_1 + \lvert B_1 \rvert$ có mật độ $2 r^2 \varphi(r)$ với $r > 0$. Đó là phân phối của độ dài của một vectơ chuẩn tắc trong $\mathbb{R}^3$.
:::

::: exercise exr:ltim-moment-bound {level=3}
Cho $B$ là một chuyển động Brown xuất phát từ một điểm bất kỳ, $a < b$, $T > 0$ và $m \ge 1$. Chứng tỏ
$$ \mathbb{E} \Big( \int_0^T \mathbf{1}_{(a, b]}(B_s) \, ds \Big)^m \le m! \, (b - a)^m \Big( \frac{2T}{\pi} \Big)^{m/2} . $$
Viết lũy thừa bậc $m$ thành $m!$ nhân với một tích phân trên miền $s_1 < \dots < s_m$, và dùng tính Markov tại $s_{m-1}, \dots, s_1$. Suy ra rằng các mômen của $L^\varepsilon_T$ trong @eq:ltim-band bị chặn đều theo $\varepsilon$.
:::

::: exercise exr:ltim-filtration {level=3}
Cho $(X, B)$ là một nghiệm của phương trình Tanaka. Chứng tỏ $\lvert X_t \rvert = B_t + \max_{s \le t} (-B_s)$ với mọi $t$, hầu chắc chắn, và suy ra rằng các bộ lọc đầy đủ hóa của $B$ và của $\lvert X \rvert$ bằng nhau. Sau đó chứng tỏ rằng $\mathbb{P}(X_t > 0 \mid \mathcal{F}^B_t) = \frac12$ hầu chắc chắn với $t > 0$.
:::

::: exercise exr:ltim-exp-law {level=4}
Cho $B$ là một chuyển động Brown xuất phát từ $0$, $0 \le a < 1$ và $\lambda > 0$. Chứng tỏ rằng
$$ Y_t = \big( 1 + 2 \lambda (B_t - a)^+ \big) \, e^{-\lambda L^a_t} $$
thỏa mãn $dY_t = 2 \lambda e^{-\lambda L^a_t} \mathbf{1}\{B_t > a\} \, dB_t$. Dừng tại $T_1$ và suy ra $\mathbb{E} e^{-\lambda L^a_{T_1}} = 1 / (1 + 2 \lambda (1 - a))$. Điều này chứng minh phần 2 của @thm:ltim-ray-knight.
:::

::: exercise exr:ltim-compute {level=2 compute=true}
Dùng bộ sinh của `examples/P6/localtime` và hạt giống $91$ để sinh $1000$ quỹ đạo Brown trên $[0, 1]$ với $2^{16}$ bước. Với mỗi quỹ đạo, tính các ước lượng bằng dải của @eq:ltim-band tại $0$ với $\varepsilon = 0.1$, $0.03$, $0.01$ và tổng của @alg:ltim-tanaka. So sánh mỗi trung bình với giá trị chính xác $\frac{1}{2\varepsilon} \int_0^1 \mathbb{P}(\lvert B_s \rvert < \varepsilon) \, ds$ của nó và với $\sqrt{2/\pi}$. Những ước lượng nào cho phép phân biệt độ chệch của chúng với nhiễu?
:::

::: exercise exr:ltim-lean {level=2 lean=true}
Với một dãy số thực $y_0, y_1, \ldots$, đặt $l_0 = \max(0, -y_0)$ và $l_{k+1} = \max(l_k, -y_{k+1})$, là số hạng đẩy của @alg:ltim-skorokhod. Chứng minh trong Lean với Mathlib rằng $l$ tăng, rằng $y_k + l_k \ge 0$, rằng $l_0 = 0$ khi $y_0 \ge 0$, và rằng $l_{k+1} > l_k$ kéo theo $y_{k+1} + l_{k+1} = 0$.
:::

## Cùng trao đổi

- Thời gian địa phương là mật độ của độ đo lưu trú, nhưng theo @thm:ltim-levy, $L^0_t$ cũng là một cực đại tích lũy. Cách nhìn nào trong hai cách này giải thích rõ hơn vì sao $L^0$ là hằng số trên những đoạn dài?
- Công thức Tanaka thêm một số hạng mà công thức Itô không thấy. Các điểm gãy còn xuất hiện ở đâu nữa: trong khoản chi trả của quyền chọn, trong các hàng đợi phản xạ hay trong các giá trị tuyệt đối của thống kê?
- Chuyển động dẫn động của phương trình Tanaka biết $\lvert X \rvert$ nhưng không biết dấu của $X$. Bạn có nghĩ ra được một mô hình trong đó dấu bị giấu đi này là quan trọng không?
- Dự án: dùng `RayKnight` của `examples/P6/localtime`, ước lượng tương quan của $v_j$ và $v_k$ cho hai mức $j < k$, và so sánh nó với tương quan của $\lvert W_{1 - j/n} \rvert^2$ và $\lvert W_{1 - k/n} \rvert^2$ của một chuyển động Brown phẳng $W$.
