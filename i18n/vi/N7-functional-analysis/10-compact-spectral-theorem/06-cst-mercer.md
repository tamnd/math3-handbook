---
title: "Định lý Mercer"
source: content/N7-functional-analysis/10-compact-spectral-theorem/06-cst-mercer.md
source_hash: "350c240a"
translator: agent
reviewed_by: ""
---

Với $K$, chuỗi @eq:cst-kernel-expansion có dạng
$$ \min(x, y) - x y = \sum_{n=1}^{\infty} \frac{2 \sin(n \pi x) \sin(n \pi y)}{n^2 \pi^2} . $$
Trên đường chéo $y = x$, vế trái là $x (1 - x)$, có tích phân $\frac16$, còn vế phải có tích phân $\sum_n 1/(n^2 \pi^2)$. Nếu hai vế khớp nhau trên đường chéo thì ta được $\sum_n 1/n^2 = \pi^2/6$. Nhưng @eq:cst-kernel-expansion chỉ đúng trong $L^2([0, 1]^2)$, và đường chéo có độ đo $0$. @fig:cst-mercer cho thấy các tổng riêng quả thật dần tới $x (1 - x)$ ở đó, và định lý Mercer chứng minh điều này.

::: figure fig:cst-mercer {fig=n7-cst-mercer width=0.6}
Các tổng riêng $\sum_{n \le N} 2 \sin^2(n \pi x)/(n^2 \pi^2)$ trên $[0, 1]$ với $N = 1, 2, 4, 8$ (nét mảnh), nằm dưới hàm $x (1 - x)$ (nét đậm). Mỗi số hạng thêm vào đều $\ge 0$, nên các tổng riêng tăng theo $N$. Với $N = 8$, khoảng cách vào cỡ $0.016$.
:::

## Nhân dương

Trong mục này $[a, b]$ là một khoảng compact, và một nhân là một hàm liên tục trên $[a, b]^2$.

::: definition def:cst-positive-kernel (Hạch Mercer)
Một hàm liên tục $k$ trên $[a, b]^2$ được gọi là một **hạch Mercer** nếu $k(y, x) = \overline{k(x, y)}$ với mọi $x, y$, và nếu với mọi điểm $x_1, \dots, x_m \in [a, b]$ và mọi số $c_1, \dots, c_m \in \mathbb{K}$
$$ \sum_{i, j = 1}^{m} \overline{c_i} \, k(x_i, x_j) \, c_j \ge 0 . $$
:::

::: lean def:cst-positive-kernel
:::

Vậy mỗi ma trận $(k(x_i, x_j))$ là nửa xác định dương, và $k(x, x) \ge 0$. Theo @thm:cst-hilbert-schmidt-kernel trên $[a, b]$, $T_k$ compact, và tính đối xứng của $k$ làm cho nó tự liên hợp.

Điều kiện này làm cho $T_k$ dương. Với $f$ liên tục, $\langle f, T_k f \rangle$ là giới hạn của các tổng Riemann $h^2 \sum_{i, j} \overline{f(x_i)} k(x_i, x_j) f(x_j) \ge 0$ lấy trên các trung điểm $x_i$ của $m$ đoạn con có độ dài $h$. Các hàm liên tục trù mật trong $L^2[a, b]$, nên $\langle f, T_k f \rangle \ge 0$ với mỗi $f$. @exr:cst-mercer-positive chứng minh chiều ngược lại.

Các hàm riêng là liên tục. Với $f \in L^2[a, b]$, bất đẳng thức Cauchy-Schwarz cho $|T_k f(x) - T_k f(x')| \le \sup_y |k(x, y) - k(x', y)| \, \sqrt{b - a} \, \lVert f \rVert$, nên $e_n = T_k e_n / \mu_n$ có một đại diện liên tục, và ta luôn dùng đại diện đó.

Một nhân có dạng $k(x, y) = \int_0^1 \overline{g_x(t)} g_y(t) \, dt$, trong đó $x \mapsto g_x$ là ánh xạ liên tục từ $[a, b]$ vào $L^2[0, 1]$, là một hạch Mercer, vì tổng trong định nghĩa bằng $\lVert \sum_j c_j g_{x_j} \rVert^2$. Cả hai nhân của mục này đều có dạng đó:
$$ \min(x, y) = \int_0^1 \mathbb{1}_{[0, x]} \mathbb{1}_{[0, y]} \, dt , \qquad \min(x, y) - x y = \int_0^1 \big( \mathbb{1}_{[0, x]} - x \big) \big( \mathbb{1}_{[0, y]} - y \big) \, dt . $$ {#eq:cst-gram-kernels}

## Định lý Mercer

::: theorem thm:cst-mercer (Định lý Mercer) {lean="none: Mathlib has no theorem of Mercer and no expansion of a continuous kernel in eigenfunctions"}
Cho $k$ là một hạch Mercer trên $[a, b]^2$, và cho $\mu_n$ và $e_n$ là các trị riêng và các hàm riêng liên tục của $T_k$, như trong @thm:cst-spectral. Khi đó
$$ k(x, y) = \sum_n \mu_n \, e_n(x) \, \overline{e_n(y)} , $$ {#eq:cst-mercer}
và chuỗi hội tụ tuyệt đối và đều trên $[a, b]^2$. Nói riêng,
$$ \sum_n \mu_n = \int_a^b k(x, x) \, dx . $$ {#eq:cst-trace}
:::

Đây là **định lý Mercer**, và @exr:cst-mercer-proof đưa ra chứng minh bằng định lý Dini (@prop:nsp-dini).

Với một ma trận, tổng các trị riêng và tổng các phần tử đường chéo đều bằng [[trace|vết]].

::: proposition prop:cst-basel (Tổng của $1/n^2$)
$$ \sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
Nhân $\min(x, y) - x y$ của $K$ là một hạch Mercer theo @eq:cst-gram-kernels. Các trị riêng của nó là $1/(n^2 \pi^2)$, và $k(x, x) = x (1 - x)$. Theo @eq:cst-trace, $\sum_n 1/(n^2 \pi^2) = \int_0^1 x (1 - x) \, dx = \frac16$.
:::

::: lean prop:cst-basel
:::

## Nhân $\min(x, y)$

Nhân $\min(x, y)$ là hiệp phương sai của chuyển động Brown. @fig:cst-min-kernel vẽ nó như một hàm của $x$, cùng với các hàm riêng đầu tiên của nó.

::: figure fig:cst-min-kernel {fig=n7-cst-min-kernel width=0.95}
Trái: nhân $\min(x, y)$ như một hàm của $x \in [0, 1]$ với $y = 0.25, 0.5, 0.75, 1$. Phải: các hàm riêng $\sqrt2 \sin((n - \frac12) \pi x)$ với $n = 1, 2, 3$.
:::

::: proposition prop:cst-min-kernel (Nhân $\min(x, y)$) {lean="none: Mathlib does not have the complete system of sines with half-integer frequencies on an interval"}
Toán tử tích phân trên $L^2[0, 1]$ với nhân $\min(x, y)$ là $V V^*$. Các trị riêng của nó là $1/((n - \frac12)^2 \pi^2)$, $n \ge 1$, với các hàm riêng $\sqrt2 \sin((n - \frac12) \pi x)$, và
$$ \min(x, y) = \sum_{n=1}^{\infty} \frac{2 \sin((n - \frac12) \pi x) \sin((n - \frac12) \pi y)}{(n - \frac12)^2 \pi^2} $$
đều trên $[0, 1]^2$. Vết của nó bằng $\frac12$.
:::

::: proof
Theo định lý Fubini, $V V^* f(x) = \int_0^x \int_t^1 f(y) \, dy \, dt = \int_0^1 \min(x, y) f(y) \, dy$, vì với $y$ cố định, biến $t$ chạy trên $[0, \min(x, y)]$. Áp dụng @thm:cst-schmidt cho $V$, với các hàm riêng $e_n = \sqrt2 \cos((n - \frac12) \pi x)$ của $V^* V$ và $s_n = 1/((n - \frac12) \pi)$ từ @prop:cst-volterra-norm. Khi đó $\tilde e_n = V e_n / s_n = \sqrt2 \sin((n - \frac12) \pi x)$. Lấy liên hợp hai vế của @eq:cst-schmidt ta được $V^* y = \sum_n s_n \langle \tilde e_n, y \rangle e_n$, nên
$$ V V^* y = \sum_n s_n^2 \, \langle \tilde e_n, y \rangle \, \tilde e_n . $$
Đây là khai triển @eq:cst-expansion của $V V^*$, và các $\tilde e_n$ là các hàm riêng của nó với các trị riêng $s_n^2$. Nhân $\min(x, y)$ là một hạch Mercer theo @eq:cst-gram-kernels, nên @thm:cst-mercer cho khai triển đều, và @eq:cst-trace cho vết $\int_0^1 x \, dx = \frac12$.
:::

Các trị riêng của $V^* V$ và $V V^*$ trùng nhau, nhưng các hàm riêng của chúng khác nhau: các hàm cosin cho $V^* V$, các hàm sin cho $V V^*$.

## Toán tử lớp vết

::: definition def:cst-trace-class (Toán tử lớp vết)
Một toán tử compact $T \colon H_1 \to H_2$ giữa các không gian Hilbert được gọi là một **toán tử lớp vết** nếu $\sum_n s_n(T) < \infty$. Nếu $T \in B(H)$ dương và thuộc lớp vết thì vết của nó là $\operatorname{tr} T = \sum_n \mu_n$.
:::

::: lean def:cst-trace-class
:::

Giữa các không gian khả li, một toán tử lớp vết là một toán tử Hilbert-Schmidt, vì $\sum_n s_n^2 \le s_1 \sum_n s_n$. Theo @thm:cst-mercer, mỗi hạch Mercer cho một toán tử lớp vết có vết bằng tích phân trên đường chéo, chẳng hạn $\operatorname{tr} K = \frac16$.

::: check chk:cst-mercer
1. Nhân $k(x, y) = x - y$ có phải là một hạch Mercer trên $[0, 1]^2$ không? Còn $k(x, y) = x y$ thì sao?
2. Dùng @eq:cst-trace để tìm vết của toán tử tích phân với nhân $e^{x + y}$ trên $[0, 1]^2$, và tìm trị riêng khác không duy nhất của nó.
3. $V$ có phải là một toán tử lớp vết không?
:::
