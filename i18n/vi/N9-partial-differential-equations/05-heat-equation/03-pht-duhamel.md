---
title: "Các nguồn"
source: content/N9-partial-differential-equations/05-heat-equation/03-pht-duhamel.md
source_hash: "1015b30f"
translator: agent
reviewed_by: ""
---

## Một nguồn là nhiều giá trị ban đầu

Bây giờ nhiệt được sinh ra bên trong vật, với tốc độ $f(x, t)$. Ta tìm nghiệm của
$$ u_t = \Delta u + f \ \text{ với } t > 0 , \qquad u(x, 0) = 0 . $$ {#eq:pht-source}
Trong khoảng thời gian ngắn từ $s$ đến $s + ds$, nguồn thêm nhiệt độ $f(y, s) \, ds$ tại điểm $y$. Lượng này lan ra như thể nó là một giá trị ban đầu tại thời điểm $s$. Ta cộng lại theo mọi $y$ và $s$:
$$ u(x, t) = \int_0^t \int_{\mathbb{R}^n} K_{t-s}(x - y) f(y, s) \, dy \, ds . $$ {#eq:pht-duhamel}

::: definition def:pht-duhamel (Nguyên lý Duhamel) {lean="none: an informal description of a method, not a definition to state"}
**Nguyên lý Duhamel** áp dụng cho một phương trình tiến hóa tuyến tính có nguồn $f$ và giá trị ban đầu $0$. Nguyên lý nói rằng nghiệm là tích phân theo $s$ của các nghiệm không có nguồn, xuất phát tại thời điểm $s$ với dữ kiện $f(\cdot, s)$.
:::

Với các hệ phương trình vi phân thường tuyến tính, đây là phương pháp biến thiên hằng số (@thm:lsys-variation-constants). @fig:pht-duhamel minh họa nguyên lý này với bốn giá trị ban đầu.

::: figure fig:pht-duhamel {fig=n9-pht-duhamel width=0.8}
Nguồn $f(x, s) = e^{-x^2}$ với $0 \le s \le 2$, và nhiệt độ tại $t = 2$. Nguồn được thay bằng bốn giá trị ban đầu với dữ kiện $\frac12 e^{-x^2}$ tại các thời điểm $s = \frac14, \frac34, \frac54, \frac74$. Các đường mảnh là tổng của một, hai, ba và bốn giá trị ban đầu đầu tiên. Đường đậm là nhiệt độ chính xác @eq:pht-duhamel. Tại $x = 0$, bốn giá trị ban đầu cho $0.984$, còn giá trị chính xác bằng $1$.
:::

::: example ex:pht-duhamel (Hai nguồn)
Cho $n = 1$. Với $f(x, t) = \cos x$, giá trị ban đầu $\cos x$ tại thời điểm $s$ đã trở thành $e^{-(t - s)} \cos x$. Vậy $u(x, t) = \int_0^t e^{-(t-s)} \, ds \, \cos x = (1 - e^{-t}) \cos x$.

Với $f(x, t) = e^{-x^2}$, @eq:pht-gaussian-solution cho $u(0, t) = \int_0^t \frac{dr}{\sqrt{1 + 4r}} = \frac12 \big( \sqrt{1 + 4t} - 1 \big)$ với $r = t - s$. Tại $t = 2$, giá trị này bằng $1$. Nhiệt độ tại $0$ tăng không bị chặn, như $\sqrt t$.
:::

## Chứng minh

Ta có $\int |\partial_t K_r(z)| \, dz = \frac{c}{r}$ với một hằng số $c > 0$, và $\frac1r$ không khả tích gần $r = 0$. Vậy ta không được lấy đạo hàm @eq:pht-duhamel hai lần dưới dấu tích phân, và ta đặt một đạo hàm lên $f$. Các đạo hàm cấp một của nhân khả tích đến tận $r = 0$:
$$ \int_{\mathbb{R}^n} |\partial_{z_i} K_r(z)| \, dz = \frac{1}{2r} \int_{\mathbb{R}^n} |z_i| K_r(z) \, dz = \frac{1}{\sqrt{\pi r}} . $$ {#eq:pht-kernel-gradient}
Thật vậy, sau khi lấy tích phân theo các biến còn lại, tích phân cuối bằng $2 \int_0^\infty \frac{z}{\sqrt{4\pi r}} e^{-z^2/(4r)} \, dz = \frac{4r}{\sqrt{4\pi r}}$.

::: theorem thm:pht-duhamel (Công thức Duhamel) {lean="none: Mathlib has no Duhamel formula and no differentiation of the parameter integral of a heat convolution"}
Cho $f$ liên tục và bị chặn trên $\mathbb{R}^n \times [0, \infty)$, với các đạo hàm riêng $f_{x_1}, \dots, f_{x_n}$ liên tục và bị chặn trên tập đó. Cho $u$ xác định bởi @eq:pht-duhamel khi $t > 0$, và cho $u(x, 0) = 0$.

1. Hàm $u$ liên tục trên $\mathbb{R}^n \times [0, \infty)$, và $|u(x, t)| \le t \sup |f|$.
2. Các đạo hàm $u_t$, $u_{x_i}$ và $u_{x_i x_j}$ tồn tại và liên tục trên $\mathbb{R}^n \times (0, \infty)$.
3. Ta có $u_t = \Delta u + f$ trên $\mathbb{R}^n \times (0, \infty)$.
:::

::: proof
Cho $|f| \le F$ và $|f_{x_i}| \le F_1$ với mọi $i$. Kế hoạch như sau. Các bước 1 đến 3 chặn $u$ và xử lý các đạo hàm của nó theo $x$, với một đạo hàm đặt lên nhân và một đạo hàm đặt lên $f$. Bước 4 cắt bỏ khoảng thời gian ngắn $\varepsilon$ ở cuối, tính đạo hàm theo $t$, rồi cho $\varepsilon \to 0$.

Bước 1. Với $0 \le s < t$, đặt
$$ h(x, t, s) = \int_{\mathbb{R}^n} K_{t-s}(x - y) f(y, s) \, dy = \int_{\mathbb{R}^n} K_{t-s}(z) f(x - z, s) \, dz . $$ {#eq:pht-one-start}
Đây là nghiệm xuất phát tại thời điểm $s$ với dữ kiện $f(\cdot, s)$. Theo phần 4 của @thm:pht-cauchy, $|h| \le F$. Vậy $u(x, t) = \int_0^t h(x, t, s) \, ds$ thỏa mãn $|u| \le tF$, và điều này cũng cho thấy $u$ liên tục tại các điểm có $t = 0$.

Bước 2. Trong dạng thứ hai của $h$, ta được lấy đạo hàm dưới dấu tích phân, vì $|f_{x_i}| \le F_1$ và $K_{t-s}$ khả tích. Vậy
$$ h_{x_i}(x, t, s) = \int_{\mathbb{R}^n} K_{t-s}(x - y) f_{x_i}(y, s) \, dy , \qquad |h_{x_i}| \le F_1 . $$
Đây lại có dạng của @thm:pht-cauchy, với dữ kiện liên tục bị chặn $f_{x_i}(\cdot, s)$. Do đó
$$ h_{x_i x_j}(x, t, s) = \int_{\mathbb{R}^n} \partial_{x_j} K_{t-s}(x - y) \, f_{x_i}(y, s) \, dy , \qquad |h_{x_i x_j}| \le \frac{F_1}{\sqrt{\pi(t - s)}} $$ {#eq:pht-second-derivative}
theo @eq:pht-kernel-gradient. Cả hai chặn đều khả tích trên $0 < s < t$ và không phụ thuộc vào $x$. Theo @thm:mct-parameter-derivative, dùng hai lần, ta có $u_{x_i} = \int_0^t h_{x_i} \, ds$ và $u_{x_i x_j} = \int_0^t h_{x_i x_j} \, ds$.

Bước 3. Đặt $r = t - s$ và $z = x - y$. Khi đó
$$ u_{x_i x_j}(x, t) = \int_0^\infty \int_{\mathbb{R}^n} \mathbf{1}_{\{r < t\}} \, \partial_{z_j} K_r(z) \, f_{x_i}(x - z, t - r) \, dz \, dr . $$
Cho $t \le T$. Hàm dưới dấu tích phân không vượt quá $F_1 \, |\partial_{z_j} K_r(z)|$ khi $r < T$ và bằng $0$ khi $r \ge T$. Hàm chặn này khả tích, vì tích phân của nó bằng $F_1 \int_0^T \frac{dr}{\sqrt{\pi r}} = 2F_1 \sqrt{T/\pi}$. Với $(r, z)$ cố định và $r \ne t_0$, hàm dưới dấu tích phân liên tục theo $(x, t)$ tại $(x_0, t_0)$. Vậy $u_{x_i x_j}$ liên tục theo @thm:mct-parameter-continuity. Cùng lập luận đó, với $K_r$ thay cho $\partial_{z_j} K_r$, cho tính liên tục của $u$ và $u_{x_i}$.

Bước 4. Cố định $0 < t_0 < T$, cho $0 < \varepsilon < t_0$, và với $t_0 \le t \le T$ đặt $u_\varepsilon(x, t) = \int_0^{t - \varepsilon} h(x, t, s) \, ds$. Ở đây $t - s \ge \varepsilon$, nên nhân không có điểm kỳ dị. Theo @thm:pht-cauchy, $h_t = \Delta h$, với toán tử Laplace theo $x$. Các hàm $h$ và $h_t$ liên tục theo $(t, s)$ khi $s \le t - \varepsilon$, theo định lý hội tụ bị trội với chặn @eq:pht-envelope. Vậy ta được lấy đạo hàm dưới dấu tích phân, và quy tắc dây chuyền, cho cận trên và cho hàm dưới dấu tích phân, cho
$$ \partial_t u_\varepsilon(x, t) = h(x, t, t - \varepsilon) + \int_0^{t - \varepsilon} \Delta h(x, t, s) \, ds . $$ {#eq:pht-cut-derivative}

Cho $\varepsilon \to 0$, với $x$ cố định. Theo @eq:pht-second-derivative, tích phân sai khác $\int_0^t \Delta h \, ds = \Delta u(x, t)$ không quá $nF_1 \int_0^\varepsilon \frac{dr}{\sqrt{\pi r}} = 2nF_1 \sqrt{\varepsilon/\pi}$. Số hạng đầu bằng $\int_{\mathbb{R}^n} K_\varepsilon(z) f(x - z, t - \varepsilon) \, dz$. Nó dần tới $f(x, t)$ đều theo $t_0 \le t \le T$. Để thấy điều này, hãy dùng tính liên tục đều của $f$ trên một tập compact khi $|z| \le \delta$, và chặn $2F \int_{|z| > \delta} K_\varepsilon \, dz$ cho phần còn lại, như trong @eq:pht-near-far.

Vậy $\partial_t u_\varepsilon \to \Delta u + f$ đều trên $[t_0, T]$, và $|u_\varepsilon - u| \le \varepsilon F$. Theo @thm:uniform-limit-derivative, $u_t$ tồn tại và bằng $\Delta u + f$. Hàm này liên tục theo Bước 3.
:::

Nếu $f$ chỉ liên tục thì $u$ có thể không có đạo hàm cấp hai. Khi đó công thức được dùng làm định nghĩa của nghiệm theo một nghĩa yếu hơn.

Cho $g$ như trong @thm:pht-cauchy và liên tục, cho $0 < T < T_a$, và cho $f$ như trong @thm:pht-duhamel. Theo tính tuyến tính, với $t \le T$, tổng của @eq:pht-solution và @eq:pht-duhamel giải $u_t = \Delta u + f$ với $u(x, 0) = g(x)$.

::: check chk:pht-duhamel
1. Giải $u_t = u_{xx} + e^{-t} \cos x$ với $u(x, 0) = 0$.
2. Chứng minh đã dùng giả thiết $f_{x_i}$ bị chặn ở đâu?
3. Nguồn $f(x, t) = 1$ cho $u = t$. Trong trường hợp này, những số hạng nào của @eq:pht-cut-derivative khác $0$?
:::
