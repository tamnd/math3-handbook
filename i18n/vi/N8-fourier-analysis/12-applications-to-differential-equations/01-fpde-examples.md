---
title: "Các phương trình trở thành đại số"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/01-fpde-examples.md
source_hash: "948bebb8"
translator: agent
reviewed_by: ""
---

Phép biến đổi biến $\partial_j$ thành phép nhân với $2\pi i \xi_j$ (@prop:tdis-rules). Vậy nó biến toán tử Laplace $\Delta = \partial_1^2 + \dots + \partial_n^2$ thành phép nhân với $\sum_j (2\pi i \xi_j)^2 = -4\pi^2 |\xi|^2$.

## Bốn phương trình

Cho $u(x, t)$ phụ thuộc vào $x \in \mathbb{R}^n$ và vào một thời gian $t$. Ta chỉ lấy biến đổi theo $x$, với mỗi $t$ cố định, và viết $\hat u(\xi, t)$ cho kết quả. Bảng dưới đây cho thấy bốn phương trình của chương. Trong phương trình thứ ba $n = 1$, và một biến không gian thứ hai $y > 0$ thay cho thời gian.

| Phương trình | Tại tần số $\xi$ | Thừa số của $\hat f(\xi)$ |
| --- | --- | --- |
| nhiệt, $u_t = \Delta u$ | $\hat u_t = -4\pi^2 \lvert\xi\rvert^2 \hat u$ | $e^{-4\pi^2 t \lvert\xi\rvert^2}$ |
| sóng, $u_{tt} = \Delta u$ | $\hat u_{tt} = -4\pi^2 \lvert\xi\rvert^2 \hat u$ | $\cos(2\pi t \lvert\xi\rvert)$ |
| Laplace, $u_{xx} + u_{yy} = 0$ | $\hat u_{yy} = 4\pi^2 \xi^2 \hat u$ | $e^{-2\pi y \lvert\xi\rvert}$ |
| Schrödinger, $i u_t + \Delta u = 0$ | $\hat u_t = -4\pi^2 i \lvert\xi\rvert^2 \hat u$ | $e^{-4\pi^2 i t \lvert\xi\rvert^2}$ |

Trong mỗi hàng $f$ là hàm $u$ tại $t = 0$, hoặc tại $y = 0$. Phương trình cho sóng có cấp hai theo $t$, nên nó cũng cần vận tốc ban đầu $u_t = g$ tại $t = 0$. Bảng cho thấy nghiệm với $g = 0$. Phương trình Laplace có hai nghiệm tại mỗi $\xi \ne 0$. Nghiệm kia, $e^{2\pi y |\xi|}$, tăng nhanh hơn mọi lũy thừa của $|\xi|$, và ta bỏ nó đi. @sec:fpde-half-plane nói điều kiện nào trên $u$ cho phép điều này.

::: example ex:fpde-transport (Chuyển dời thuần túy)
Cho $c \in \mathbb{R}$, và cho $u_t + c \, u_x = 0$ trên đường thẳng với $u(x, 0) = f(x)$. Tại tần số $\xi$ đây là $\hat u_t = -2\pi i c \xi \, \hat u$, nên $\hat u(\xi, t) = e^{-2\pi i c t \xi} \hat f(\xi)$. Theo quy tắc cho các phép tịnh tiến (@prop:tdis-rules) đây là biến đổi của $u(x, t) = f(x - ct)$. Đồ thị của $f$ chuyển động với tốc độ $c$ và giữ nguyên hình dạng.
:::

## Thế nào là một nghiệm

Với $f \in \mathcal{S}(\mathbb{R}^n)$ ta sẽ kiểm tra phương trình theo nghĩa cổ điển. Với dữ kiện kém trơn hơn ta để $u(t)$ là một phân bố ôn hòa với mỗi $t$. Ta gọi họ $u(t)$, với $t$ trong một khoảng $J$, là *bị chặn* nếu có $C$ và $N$ với $|u(t)(\psi)| \le C q_N(\psi)$ với mọi $t \in J$ và mọi $\psi \in \mathcal{S}(\mathbb{R}^n)$. Ở đây $q_N$ là tổng các nửa chuẩn trong @eq:tdis-qn. Đạo hàm $u'(t)$ được lấy sau khi ghép cặp: $u'(t)(\psi)$ là đạo hàm của số $u(t)(\psi)$.

::: lemma lem:fpde-product (Một quy tắc tích) {lean="none: Mathlib has no differentiable families of tempered distributions"}
Cho $v(t) \in \mathcal{S}'(\mathbb{R}^n)$, với $t \in J$, là một họ bị chặn. Cho $t \mapsto v(t)(\psi)$ liên tục trên $J$ với mỗi $\psi \in \mathcal{S}(\mathbb{R}^n)$ và khả vi tại $s \in J$, với đạo hàm $v'(s)(\psi)$. Cho $\varphi_t \in \mathcal{S}(\mathbb{R}^n)$ với $\frac{\varphi_t - \varphi_s}{t - s} \to \varphi_s'$ trong $\mathcal{S}(\mathbb{R}^n)$ khi $t \to s$. Khi đó $t \mapsto v(t)(\varphi_t)$ có đạo hàm $v'(s)(\varphi_s) + v(s)(\varphi_s')$ tại $s$.
:::

::: proof
Với $t \ne s$ ta có
$$ \frac{v(t)(\varphi_t) - v(s)(\varphi_s)}{t - s} = v(t) \Big( \frac{\varphi_t - \varphi_s}{t - s} - \varphi_s' \Big) + v(t)(\varphi_s') + \frac{v(t)(\varphi_s) - v(s)(\varphi_s)}{t - s} . $$
Số hạng thứ nhất nhiều nhất là $C q_N(\cdot)$ của một hàm dần đến $0$ trong $\mathcal{S}(\mathbb{R}^n)$. Số hạng thứ hai dần đến $v(s)(\varphi_s')$ theo tính liên tục, và số hạng thứ ba dần đến $v'(s)(\varphi_s)$.
:::

Với mỗi phương trình ta thử $\hat u(t)$ với một hàm $\varphi_t$ là nghiệm của phương trình đi ngược thời gian tại mỗi tần số. Khi đó đạo hàm bằng $0$, và dữ kiện xác định $\hat u(t)$.

::: check chk:fpde-examples
1. Tìm thừa số của $\hat f(\xi)$ cho $u_t = u_{xxx}$ trên đường thẳng. Giá trị tuyệt đối của nó là gì?
2. Những thừa số nào của bảng có giá trị tuyệt đối $1$ với mọi $\xi$? Những thừa số nào dần đến $0$ khi $|\xi| \to \infty$?
3. Lấy biến đổi theo $x$ của $u_t = \Delta u - u$, và giải nó.
:::
