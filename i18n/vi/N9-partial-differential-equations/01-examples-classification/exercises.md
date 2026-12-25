---
title: Bài tập
source: content/N9-partial-differential-equations/01-examples-classification/exercises.md
source_hash: "f6c32e1f"
translator: agent
reviewed_by: ""
---

::: exercise exr:pcl-six-equations {level=1}
Tìm cấp của mỗi phương trình, và cho biết nó là tuyến tính, nửa tuyến tính, tựa tuyến tính hay phi tuyến hoàn toàn. Hãy chọn lớp nhỏ nhất.

1. $u_t + x u_x = u$
2. $u_{xx} + u_{yy} = \sin u$
3. $u_t + u_{xxx} = 0$
4. $(1 + u_y^2) u_{xx} - 2 u_x u_y u_{xy} + (1 + u_x^2) u_{yy} = 0$
5. $u_{xx} u_{yy} - u_{xy}^2 = 1$
6. $u_x^2 + u_y^2 = u$
:::

::: exercise exr:pcl-type-constant {level=1}
Tìm loại và các đường đặc trưng của $u_{xx} + 4u_{xy} + u_{yy} = 0$. Sau đó viết mọi nghiệm lớp $C^2$ của nó trên mặt phẳng.
:::

::: exercise exr:pcl-mixed-derivative {level=1}
Tìm mọi hàm $u \in C^2(\mathbb{R}^2)$ với $u_{xy} = 0$. Sau đó tìm nghiệm với $u(x, 0) = f(x)$ và $u(0, y) = g(y)$, trong đó $f$ và $g$ thuộc lớp $C^2$ với $f(0) = g(0)$.
:::

::: exercise exr:pcl-heat-solution {level=1}
Chứng minh rằng $u(x, t) = e^{-t} \sin x$ là nghiệm của phương trình truyền nhiệt $u_t = u_{xx}$. Với những số thực $a$ và $b$ nào thì $e^{at} \cos bx$ là nghiệm của nó?
:::

::: exercise exr:pcl-parabolic-form {level=2}
1. Tìm dạng chính tắc của $u_{xx} - 2u_{xy} + u_{yy} = u_x$, với $\eta = x$.
2. Đặt $v = e^{\eta/2 - \xi/4} w$ vào kết quả, và chứng minh rằng $w$ là nghiệm của phương trình truyền nhiệt $w_\xi = w_{\eta\eta}$.
:::

::: exercise exr:pcl-hyperbolic-form {level=2}
Tìm các đường đặc trưng và dạng chính tắc của $u_{xx} - x^2 u_{yy} = 0$ với $x > 0$. Viết các hệ số của các số hạng cấp thấp như những hàm của $\xi$ và $\eta$.
:::

::: exercise exr:pcl-invariant {level=2}
1. Chứng minh công thức $B^2 - AC = (\xi_x \eta_y - \xi_y \eta_x)^2 (b^2 - ac)$ của @prop:pcl-invariant mà không dùng ma trận: khai triển vế trái và gom các số hạng chứa $a^2$, $ab$, $ac$, $b^2$, $bc$ và $c^2$.
2. Chứng minh rằng @eq:pcl-second-order là eliptic tại một điểm khi và chỉ khi nghiệm thực duy nhất của $Q(p, q) = 0$ là $(0, 0)$. Từ đó suy ra một lần nữa rằng một phép đổi biến biến một phương trình eliptic thành một phương trình eliptic.
:::

::: exercise exr:pcl-variable-conduction {level=2}
Trong một thanh, hệ số $\lambda$ của định luật Fourier phụ thuộc vào vị trí: $\lambda = \lambda(x) > 0$ thuộc lớp $C^1$, và $\kappa > 0$ là hằng số.

1. Từ định luật cân bằng, hãy suy ra phương trình $\kappa u_t = (\lambda u_x)_x$. Loại của nó là gì?
2. Tìm nghiệm trên $[0, 1]$ không phụ thuộc vào $t$ và có $u(0) = 0$, $u(1) = 1$. Tính nó với $\lambda(x) = 1 + x$.
:::

::: exercise exr:pcl-backward-heat {level=2}
Cho $T > 0$. Xét $u_t = u_{xx}$ với $x \in \mathbb{R}$ và $0 < t < T$, trong đó nhiệt độ $u(x, T) = g(x)$ được cho tại thời điểm cuối.

1. Tìm một nghiệm $u_n$ với $g_n(x) = \frac1n \sin nx$, và độ lớn của $u_n(\cdot, 0)$ với $T = 1$ và $n = 10$.
2. Chứng minh rằng bài toán đặt không chỉnh đối với chuẩn sup của dữ kiện và của nghiệm.
3. Tìm dữ kiện $g_n$ có mọi đạo hàm dần đều tới $0$, mà vẫn cho cùng kết luận.
:::

::: exercise exr:pcl-cauchy-data {level=3}
Chứng minh @prop:pcl-cauchy-data cho một mặt cong $S = \{ \varphi = 0 \}$ với $\varphi \in C^2$ và $\nabla \varphi \ne 0$.

1. Với phần 1, đặt $z = u - w$ và gọi $H$ là ma trận các đạo hàm cấp hai của $z$ tại $P$. Chứng minh rằng $H\tau = 0$ với mỗi vectơ $\tau$ tiếp xúc với $S$ tại $P$, và rằng $H = \mu \nu \nu^{\mathsf T}$ với một số $\mu$ nào đó.
2. Với phần 2, dùng $z = \varphi^2$.
:::

::: exercise exr:pcl-light-cone {level=3}
Xét phương trình sóng $u_{tt} = c^2 \Delta u$ trong $\mathbb{R}^n \times \mathbb{R}$.

1. Cho $c = 1$. Chứng minh rằng một mặt là đặc trưng khi và chỉ khi tại mỗi điểm của nó, mặt phẳng tiếp xúc tạo với trục $t$ một góc $45$ độ. Với $c$ tổng quát thì góc này là bao nhiêu?
2. Chứng minh rằng một mặt $t = \psi(x)$ là đặc trưng khi và chỉ khi $|\nabla \psi| = \frac1c$. Tìm các nghiệm $\psi$ chỉ phụ thuộc vào $|x|$, với $x \ne 0$.
:::

::: exercise exr:pcl-shift-series {level=3}
Cho $u_0$ chỉnh hình và bị chặn với $|x| < R$ trong $\mathbb{C}$, và xét $u_t = u_x$, $u(0, x) = u_0(x)$.

1. Viết chuỗi @eq:pcl-exponential-series, rồi tìm tổng của nó và các giá trị của $t$ mà với chúng chuỗi chắc chắn hội tụ.
2. Với $u_0(x) = \frac{1}{1 - x}$, tìm mọi $t \in \mathbb{C}$ mà với chúng chuỗi hội tụ tại $x$, trong đó $|x| < 1$.
3. So sánh với số $T$ của @thm:pcl-kovalevskaya. Bước nào của chứng minh làm mất thừa số $e$, và có thể tránh sự mất này cho phương trình này như thế nào?
:::

::: exercise exr:pcl-heat-diverges {level=3}
Chứng minh @prop:pcl-heat-diverges tại mọi $x$ thực.

1. Chứng minh rằng $\frac{1}{1 + x^2} = \operatorname{Im} \frac{1}{x - i}$, và với $x + i = \rho e^{i\theta}$, $0 < \theta < \pi$, hãy suy ra rằng
$$ u_0^{(2k)}(x) = (2k)! \, \rho^{-2k - 1} \sin \big( (2k + 1) \theta \big) . $$
2. Chứng minh rằng $\sin((2k + 1)\theta)$ không dần tới $0$ khi $k \to \infty$.
3. Kết luận rằng các số hạng của @eq:pcl-heat-series không bị chặn với mỗi $t \ne 0$.
:::

::: exercise exr:pcl-ultrahyperbolic {level=3}
Xét $u_{x_1 x_1} + u_{x_2 x_2} - u_{y_1 y_1} - u_{y_2 y_2} = 0$ trong $\mathbb{R}^4$.

1. Trường hợp nào của @def:pcl-types-n áp dụng được? Tìm một mặt phẳng đặc trưng và một mặt phẳng không đặc trưng.
2. Chứng minh rằng bài toán Cauchy với dữ kiện $u$ và $u_{y_2}$ trên mặt phẳng $y_2 = 0$ đặt không chỉnh theo nghĩa của @prop:pcl-hadamard.
3. Những kết quả nào của chương này áp dụng được cho phương trình, và chương này để ngỏ câu hỏi nào về nó?
:::

::: exercise exr:pcl-majorants {level=4 source=kovalevskaya1875}
Kovalevskaya đã chứng minh định lý của bà bằng chuỗi trội. Với các chuỗi lũy thừa, viết $\sum c_{jk} t^j x^k \ll \sum C_{jk} t^j x^k$ nếu $|c_{jk}| \le C_{jk}$ với mọi $j$ và $k$. Xét $u_t = a(x) u_x + b(x) u$, $u(0, x) = u_0(x)$ với $a$, $b$, $u_0$ chỉnh hình khi $|x| < \rho_0$, và cho $0 < \rho < \rho_0$.

1. Chứng minh rằng có một số $M$ với $a, b, u_0 \ll \frac{M}{1 - x/\rho}$.
2. Chứng minh rằng có đúng một chuỗi lũy thừa hình thức $u = \sum c_{jk} t^j x^k$ là nghiệm của bài toán. Chứng minh thêm rằng mỗi $c_{jk}$ là một đa thức với hệ số không âm theo các hệ số của $a$, $b$ và $u_0$. Suy ra $u \ll V$, nếu $V$ là nghiệm của $V_t = \frac{M}{1 - x/\rho} (V_x + V)$, $V(0, x) = \frac{M}{1 - x/\rho}$.
3. Đặt $V = e^{-x} W$ và $s = x - \frac{x^2}{2\rho} + Mt$. Tìm $V$ như một hàm tường minh của $x$ và $s$, và chứng minh rằng nó chỉnh hình gần $(0, 0)$. Kết luận rằng chuỗi của $u$ hội tụ gần $(0, 0)$.
:::

::: exercise exr:pcl-hadamard-lectures {level=4 source=hadamard1923}
Theo các bài giảng của Hadamard, bài toán @eq:pcl-hadamard-problem không có nghiệm với hầu hết dữ kiện. Đặt $D^+ = \{ (x, y) : x^2 + y^2 < r^2, \ y > 0 \}$ và $I = (-r, r)$. Cho $u$ điều hòa trong $D^+$. Giả sử các đạo hàm cấp không quá $2$ của nó mở rộng liên tục lên $D^+ \cup I$, và $u(x, 0) = 0$, $u_y(x, 0) = g(x)$ trên $I$.

1. Chứng minh rằng $h = u_y + i u_x$ là một hàm chỉnh hình của $z = x + iy$ trong $D^+$.
2. Dùng nguyên lý phản xạ (@thm:harm-schwarz-reflection) để chứng minh rằng $g$ giải tích thực trên $I$.
3. Kết luận rằng không có nghiệm với $g(x) = |x|^3$, ở cả hai phía của đường thẳng. Tại sao điều này không mâu thuẫn với sự tồn tại nghiệm cho các đa thức gần $g$?
:::

::: exercise exr:pcl-mach {level=2 compute=true}
Một dòng chảy dừng của chất khí với số Mach $M \ge 0$, khi bị nhiễu nhẹ, có một thế vị thỏa mãn $(1 - M^2) u_{xx} + u_{yy} = 0$. Dùng @alg:pcl-type trên lưới $M = 0, 0.2, \dots, 2$ để tìm loại. Ở nơi phương trình là hyperbolic, tìm các hệ số góc $\pm m$ của các đường đặc trưng và góc của chúng với trục $x$. Góc này thay đổi thế nào khi $M \to 1$ từ phía trên và khi $M \to \infty$?
:::

::: exercise exr:pcl-lean-heat {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng $u(x, t) = e^{-t} \sin x$ thỏa mãn $u_t = u_{xx}$. Phát biểu $u_t$, $u_x$ và $(u_x)_x$ bằng `HasDerivAt`.
:::

## Cùng trao đổi

- Phương trình truyền nhiệt cần một hàm tại $t = 0$, còn phương trình sóng cần hai hàm. Các mặt đặc trưng giải thích điều này như thế nào? Bạn sẽ yêu cầu dữ kiện nào cho phương trình $u_{ttt} = \Delta u$?
- Hãy tìm một bài toán trong y học hoặc địa chất đặt không chỉnh nhưng vẫn phải được giải. Người ta dùng thêm thông tin gì?
- Hãy dạy ba loại phương trình cho một người chỉ biết đường cônic và đạo hàm cấp hai. Dùng @fig:pcl-conics.
- Dự án: giải @eq:pcl-hadamard-problem bằng các bước theo $y$ trên một lưới, với $g = 0$ và một sai số $10^{-16}$ tại một điểm. Vẽ giá trị lớn nhất tại $y = 1$ theo bước $h$, và so sánh với Mục 1.8.
