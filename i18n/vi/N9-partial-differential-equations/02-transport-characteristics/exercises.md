---
title: "Bài tập"
source: content/N9-partial-differential-equations/02-transport-characteristics/exercises.md
source_hash: "ba56c02d"
translator: agent
reviewed_by: ""
---

::: exercise exr:pfo-gauss-shift {level=1}
Giải $u_t + 3u_x = 0$ với $u(x, 0) = e^{-x^2}$. Tại thời điểm $t = 2$, cực đại nằm ở đâu và lớn bao nhiêu?
:::

::: exercise exr:pfo-growth-line {level=1}
Giải $u_x + 2u_y = u$ trên mặt phẳng với $u(x, 0) = x$. Thử lại nghiệm của bạn trong phương trình.
:::

::: exercise exr:pfo-linear-field {level=1}
Tìm các đường cong đặc trưng của $u_t + xu_x = 0$ và phác họa chúng trong mặt phẳng $(x, t)$. Giải phương trình với $u(x, 0) = g(x)$, $g \in C^1(\mathbb{R})$. Với $x$ cố định, $\lim_{t \to \infty} u(x, t)$ bằng bao nhiêu?
:::

::: exercise exr:pfo-tanh {level=1}
Cho $u_t + uu_x = 0$ với $u(x, 0) = -\tanh x$. Tìm thời điểm vỡ và vị trí nơi nghiệm bị vỡ.
:::

::: exercise exr:pfo-hyperbolas {level=2}
Xét $xu_x - yu_y = 0$ với $u(x, x) = x^2$.

1. Tìm các đường đặc trưng, và giải bài toán trong góc phần tư mở $x > 0$, $y > 0$. Chứng tỏ rằng nghiệm ở đó là duy nhất.
2. Chứng tỏ rằng $u = xy$ và $u = xy + \min(xy, 0)^2$ là hai nghiệm $C^1$ trên toàn mặt phẳng. Vì sao điều này không mâu thuẫn với phần 1?
:::

::: exercise exr:pfo-source {level=2}
Hoàn thành chứng minh của @prop:pfo-source: chứng tỏ rằng hàm @eq:pfo-source-solution thuộc lớp $C^1$ trên $\mathbb{R}^n \times [0, \infty)$ và thỏa mãn @eq:pfo-source.
:::

::: exercise exr:pfo-quasilinear-line {level=2}
Giải $uu_x + u_y = 1$ với $u(x, x) = \frac x2$. Dữ kiện là đặc trưng tại điểm nào của đường thẳng $y = x$? Tìm số $c$ lớn nhất sao cho công thức của bạn cho một nghiệm khi $y < c$.
:::

::: exercise exr:pfo-only-zero {level=2}
Cho $u$ thuộc lớp $C^1$ trên hình tròn đóng $x^2 + y^2 \le 1$ với $xu_x + yu_y = -u$. Chứng tỏ rằng $u = 0$. Những hàm nào là nghiệm của phương trình trong hình tròn bỏ đi tâm?
:::

::: exercise exr:pfo-square-integral {level=2}
Cho $b$ như trong @thm:pfo-transport với $\operatorname{div} b = 0$, và cho $u$ là nghiệm ứng với một $g \in C^1(\mathbb{R}^n)$ có giá compact. Chứng tỏ rằng $\int_{\mathbb{R}^n} u(x, t)^2 \, dx$ không phụ thuộc vào $t$. Với những hàm liên tục $h$ nào thì chứng minh của bạn áp dụng được cho $\int h(u) \, dx$?
:::

::: exercise exr:pfo-characteristic-data {level=3}
Cho $a \in \mathbb{R}^2$ với $a \ne 0$, cho $c \in \mathbb{R}$, và cho $L = \{x_0 + sa : s \in \mathbb{R}\}$. Cho trước một hàm $C^1$ $g(s)$. Xét các nghiệm $C^1$ của $a \cdot \nabla u + cu = 0$ trên $\mathbb{R}^2$ với $u(x_0 + sa) = g(s)$ với mọi $s$. Chứng tỏ rằng có vô số nghiệm như vậy nếu $g' + cg = 0$, và không có nghiệm nào trong trường hợp ngược lại.
:::

::: exercise exr:pfo-cube-root {level=3}
Cho $u_t + uu_x = 0$ với $g \in C^3(\mathbb{R})$ bị chặn, và cho $T = -1/\min g'$ hữu hạn và dương. Giả sử $g'(\xi) = -\frac1T$ chỉ tại các điểm cô lập, $\xi_0$ là một trong các điểm đó, và $g'''(\xi_0) > 0$. Đặt $x^* = \xi_0 + Tg(\xi_0)$.

1. Chứng tỏ rằng $\Phi_T'(\xi_0) = \Phi_T''(\xi_0) = 0$ và $\Phi_T'''(\xi_0) = Tg'''(\xi_0)$, và $\Phi_T$ là một song ánh của $\mathbb{R}$. Vậy $u(x, T) = g(\Phi_T^{-1}(x))$ được xác định.
2. Chứng tỏ rằng, khi $x \to x^*$,
$$ u(x, T) - g(\xi_0) = -\frac1T \Big( \frac{6 (x - x^*)}{T g'''(\xi_0)} \Big)^{1/3} (1 + o(1)) . $$
3. Tính điều này cho $g(x) = \frac{1}{1 + x^2}$, và tính theo cùng cách biên dạng của $g(x) = \sin x$ gần $x = \pi$.
:::

::: exercise exr:pfo-two-transports {level=3}
Cho $c > 0$, và cho $u \in C^2(\mathbb{R} \times [0, \infty))$ thỏa mãn $u_{tt} = c^2 u_{xx}$ với $u(x, 0) = g(x)$ và $u_t(x, 0) = h(x)$, trong đó $g \in C^2(\mathbb{R})$ và $h \in C^1(\mathbb{R})$.

1. Chứng tỏ rằng $v = u_t + cu_x$ thỏa mãn một phương trình vận chuyển, và tìm $v$.
2. Giải $u_t + cu_x = v$ bằng @prop:pfo-source, và chứng tỏ rằng
$$ u(x, t) = \frac{g(x + ct) + g(x - ct)}{2} + \frac{1}{2c} \int_{x - ct}^{x + ct} h(y) \, dy . $$
:::

::: exercise exr:pfo-population {level=3}
Chứng minh phần 3 và 4 của @prop:pfo-population. Với phần 4, đặt $v = u - c_1 e^{r_0 t}w_0(a)$, chứng tỏ rằng $D(t) = v(0, t)$ thỏa mãn $D(t) \ge \int_0^t \beta(a) S(a) D(t - a) \, da$, rồi ước lượng $\max(-D, 0)$.
:::

::: exercise exr:pfo-spread {level=3}
Cho $0 < \lambda < 1$, và cho $U_j^k$ được tính bằng lược đồ ngược gió từ $U_j^0 = 1$ khi $j \le 0$ và $U_j^0 = 0$ khi $j > 0$. Đặt $w_m = \binom km \lambda^m (1 - \lambda)^{k-m}$, cho $N = k\lambda$ là một số nguyên, và đặt $\sigma^2 = k\lambda(1 - \lambda)$.

1. Chứng tỏ rằng $U_j^k = \sum_{m \ge j} w_m$, và $\sum_m w_m e^{(m - N)s} = \big( \lambda e^{(1 - \lambda)s} + (1 - \lambda)e^{-\lambda s} \big)^k$ với $s \in \mathbb{R}$. Suy ra $\sum_m (m - N)^2 w_m = \sigma^2$ và $\sum_m (m - N)^4 w_m \le 3\sigma^4 + \sigma^2$.
2. Cho $u_j = 1$ khi $j \le N$ và $u_j = 0$ khi $j > N$ là các giá trị chính xác. Chứng tỏ rằng $h \sum_j |U_j^k - u_j| = h \sum_m |m - N| w_m$.
3. Chứng tỏ rằng sai số này không vượt quá $\sqrt{(1 - \lambda)bt_k h}$, và ít nhất bằng một nửa số đó nếu $\sigma \ge 1$.
:::

::: exercise exr:pfo-lagrange1779 {level=4 source=lagrange1779}
Lagrange giải phương trình $Pu_x + Qu_y = R$ nhờ hai tích phân, trong đó $P, Q, R$ là các hàm lớp $C^1$ của $(x, y, u)$ với $(P, Q) \ne (0, 0)$. Đó là các hàm $\varphi, \psi$ lớp $C^1$ của $(x, y, z)$ với
$$ P\varphi_x + Q\varphi_y + R\varphi_z = 0 , \qquad P\psi_x + Q\psi_y + R\psi_z = 0 . $$

1. Cho $G \in C^1(\mathbb{R}^2)$ và $W(x, y, z) = G(\varphi, \psi)$. Cho $u$ là một hàm $C^1$ với $W(x, y, u(x, y)) = 0$ và $W_z \ne 0$ tại các điểm này. Chứng tỏ rằng $u$ là nghiệm của phương trình.
2. Cho $u$ là một nghiệm $C^1$. Chứng tỏ rằng các hàm $\varphi(x, y, u(x, y))$ và $\psi(x, y, u(x, y))$ của $(x, y)$ có định thức Jacobi bằng $0$. Vậy không hàm nào biến thiên độc lập với hàm kia.
3. Giải $xu_x + yu_y = 2xy$ với $x > 0$ bằng các tích phân $\varphi = \frac yx$ và $\psi = z - xy$. Chứng tỏ rằng bạn đã tìm được mọi nghiệm $C^1$ ở đó.
:::

::: exercise exr:pfo-courant1928 {level=4 source=courant1928}
Xét $u_t + bu_x = 0$ với $b > 0$ và các lược đồ có dạng
$$ U_j^{k+1} = \alpha U_{j-1}^k + \beta U_j^k + \gamma U_{j+1}^k , \qquad U_j^0 = g(jh) , $$
trong đó $\alpha, \beta, \gamma$ chỉ phụ thuộc vào $\lambda = \frac{b\tau}{h}$, và $\lambda$ cố định trong khi $h \to 0$.

1. Cho $\lambda > 1$. Với mỗi lược đồ như vậy và mỗi $t > 0$, tìm một $g \in C^\infty(\mathbb{R})$ có giá compact và một dãy $h_i \to 0$ sao cho các giá trị tính được tại $(0, t)$ không hội tụ về $u(0, t)$.
2. Cho $0 < \lambda \le 1$. Chứng tỏ rằng lược đồ trung tâm không có chặn $\sup_j |U_j^k| \le C \sup_j |U_j^0|$ với một số $C$ không phụ thuộc vào $k$ và vào dữ kiện. Vậy điều kiện $\lambda \le 1$ không cho tính ổn định.
3. Cho $0 < \lambda \le 1$, và cho $g$ bị chặn và liên tục đều. Chứng tỏ rằng lược đồ ngược gió hội tụ đều: $\sup_j |U_j^k - u(jh, t_k)| \to 0$ khi $h \to 0$, đều theo $t_k \le t_{\max}$.
:::

::: exercise exr:pfo-order {level=2 compute=true}
Lập trình lược đồ ngược gió với $b = 1$ trên một khoảng chứa biên dạng di chuyển. Với $\lambda = 0.8$ và $\lambda = 0.5$ và $h = \frac{1}{20}, \frac{1}{40}, \dots, \frac{1}{320}$, hãy tính sai số lớn nhất tại $t = 1$ với $g(x) = e^{-4x^2}$. Tính thêm $h \sum_j |U_j - u_j|$ cho bậc thang $g = 1$ khi $x \le 0$, $g = 0$ khi $x > 0$. Mỗi sai số giảm theo thừa số nào khi $h$ giảm một nửa? So sánh với @thm:pfo-upwind và @exr:pfo-spread.
:::

::: exercise exr:pfo-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean với Mathlib: nếu $g \colon \mathbb{R} \to \mathbb{R}$ khả vi và $u(x, t) = g(x - bt)$ thì $u_t + bu_x = 0$ tại mọi điểm.
:::

## Cùng trao đổi

- Hãy giảng cho một bạn cùng lớp vì sao $g(x - bt)$ di chuyển sang phải khi $b > 0$, không dùng công thức của $g$. Sau đó để bạn ấy giải thích vì sao nghiệm của $u_t + uu_x = 0$ đổi hình dạng dù mọi giá trị đều không đổi.
- Một bản tin giao thông nói rằng đuôi của một vụ kẹt xe lùi về phía sau trong khi mọi xe đều đi về phía trước. Phương trình nào của chương này có thể mô tả điều đó? Dấu của $a(u)$ phải như thế nào?
- Tỉ sai phân trung tâm xấp xỉ $u_x$ tốt hơn tỉ sai phân một phía, nhưng lược đồ dựng từ nó lại thất bại. Bạn sẽ giải thích thế nào cho một kỹ sư rằng ngoài độ chính xác còn cần gì nữa?
- Dự án: viết định luật cân bằng cho dòng xe với mật độ $\rho$ và tốc độ $v(\rho) = 1 - \rho$ trên một con đường dài. Chọn một mật độ ban đầu trơn tăng lên tới một vùng đông xe. Dự đoán thời điểm vỡ bằng @thm:pfo-breaking, vẽ các đường đặc trưng, rồi so sánh với kết quả tính bằng một lược đồ ngược gió chọn phía theo dấu của tốc độ $a(\rho)$.
