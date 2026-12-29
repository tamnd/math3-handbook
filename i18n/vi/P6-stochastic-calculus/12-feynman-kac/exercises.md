---
title: Bài tập
source: content/P6-stochastic-calculus/12-feynman-kac/exercises.md
source_hash: "5f64161f"
translator: agent
reviewed_by: ""
---

::: exercise exr:fkac-interval-exit {level=1}
Cho $B$ là một chuyển động Brown và $\tau$ là thời điểm thoát của nó khỏi $(-1, 1)$. Dùng @thm:fkac-dirichlet để chứng tỏ rằng $\mathbb{E}_x \tau = 1 - x^2$ với $\lvert x \rvert < 1$.
:::

::: exercise exr:fkac-hit-first {level=1}
Trong bối cảnh của @exr:fkac-interval-exit, chứng tỏ rằng $\mathbb{P}_x(B_\tau = 1) = (1 + x)/2$.
:::

::: exercise exr:fkac-gbm-generator {level=1}
Cho $dX = \mu X \, dt + \sigma X \, dB$ với $\sigma > 0$. Tính $\mathcal{L} f$ với $f(x) = x^p$, và tìm hai giá trị của $p$ để $\mathcal{L} f = 0$.
:::

::: exercise exr:fkac-ou-moments {level=1}
Cho $dX = -X \, dt + dB$ với $X_0 = 1$. Dùng công thức Itô để chứng tỏ rằng $m(t) = \mathbb{E} X_t$ và $s(t) = \mathbb{E} X_t^2$ thỏa mãn $m' = -m$ và $s' = 1 - 2s$. Giải các phương trình này, và tìm trung bình $0.3679$ và phương sai $0.4323$ tại $t = 1$.
:::

::: exercise exr:fkac-exit-laplace {level=2}
Cho $\lambda > 0$ và gọi $\tau$ là thời điểm thoát của $B$ khỏi $(-1, 1)$. Chứng tỏ rằng $\mathbb{E}_x e^{-\lambda \tau} = \cosh(\sqrt{2\lambda} \, x) / \cosh \sqrt{2 \lambda}$, và do đó $\mathbb{E}_0 e^{-\lambda \tau} = 1/\cosh \sqrt{2\lambda}$.
:::

::: exercise exr:fkac-constant-potential {level=2}
Lấy $X = x + B$ trong một chiều, $V = c$ là một hằng số, và $f(y) = \cos(k y)$. Tìm một nghiệm của @eq:fkac-fk-equation có dạng $a(t) \cos(k x)$. Sau đó tính trực tiếp trung bình @eq:fkac-fk và so sánh.
:::

::: exercise exr:fkac-quadratic-lambda {level=2}
Cho $\lambda > 0$, $\beta \ge 0$ và $\kappa = \sqrt{2\lambda}$. Lặp lại cách dự đoán nghiệm dạng Gauss trong @ex:fkac-quadratic với $f(y) = e^{-\beta y^2}$, và chứng tỏ rằng
$$ \begin{aligned} &\mathbb{E} \exp\Big( -\lambda \int_0^1 B_s^2 \, ds - \beta B_1^2 \Big) \\ &\qquad = \Big( \cosh \kappa + \frac{2\beta}{\kappa} \sinh \kappa \Big)^{-1/2} . \end{aligned} $$
Với $\beta = 0$, đây là @eq:fkac-quadratic.
:::

::: exercise exr:fkac-gibbs-1d {level=2}
Lấy $d = 1$ và $dX = -U'(X) \, dt + \sqrt 2 \, dB$ với $U$ như trong @def:fkac-langevin. Tìm mọi hàm $q \ge 0$ thuộc $C^2$ với $\mathcal{L}^* q = 0$, và chứng tỏ rằng mật độ xác suất duy nhất trong số đó là $e^{-U}/Z$.
:::

::: exercise exr:fkac-ou-fokker-planck {level=2}
Gọi $p(t, y)$ là mật độ của $N(m(t), v(t))$ với $m(t) = e^{-t} x$ và $v(t) = (1 - e^{-2t})/2$. Kiểm tra rằng $\partial_t p = \partial_y (y p) + \frac12 \partial_{yy} p$, phương trình tiến của $dX = -X \, dt + dB$.
:::

::: exercise exr:fkac-ou-feller {level=2}
Với $dX = -X \, dt + dB$, viết $P_t f(x) = \mathbb{E} f(e^{-t} x + \sqrt{v(t)} \, N)$ với $N$ chuẩn tắc và $v$ như trong @exr:fkac-ou-fokker-planck. Từ công thức này, không dùng @prop:fkac-feller, chứng tỏ rằng $P_t$ đưa $C_0$ vào $C_0$ và $\lVert P_t f - f \rVert \to 0$.
:::

::: exercise exr:fkac-arcsine-transform {level=2}
Cho $A$ có mật độ arcsin $1/(\pi \sqrt{a (1 - a)})$ trên $(0, 1)$, và đặt $A_t = t A$. Chứng tỏ rằng $\int_0^\infty e^{-\alpha t} \, \mathbb{E} e^{-\lambda A_t} \, dt = 1/\sqrt{\alpha (\alpha + \lambda)}$ với $\alpha, \lambda > 0$. Đây là chiều ngược lại của bước đi từ @prop:fkac-kac-transform đến @thm:fkac-arcsine.
:::

::: exercise exr:fkac-ou-reversal {level=2}
Cho $dX = -X \, dt + \sqrt 2 \, dB$ với $X_0$ có phân phối $N(0, 1)$ và độc lập với $B$. Dùng @thm:fkac-time-reversal để chứng tỏ rằng $Y_s = X_{T - s}$ là nghiệm của cùng phương trình đó với một chuyển động Brown khác. Kiểm tra đáp án bằng hiệp phương sai $\mathbb{E} X_s X_t$.
:::

::: exercise exr:fkac-source {level=3}
Lấy $X = x + B$ trong một chiều, $V = r > 0$, $f = 0$ và $g(y) = y^2$. Dùng @cor:fkac-source để tìm $v(t, x)$, và kiểm tra rằng nó là nghiệm của $\partial_t v = \frac12 \partial_{xx} v - r v + x^2$ với $v(0, \cdot) = 0$. Giới hạn khi $t \to \infty$ là gì?
:::

::: exercise exr:fkac-drift-exit {level=3}
Cho $X_t = x + B_t + \mu t$ với $\mu \neq 0$, và gọi $\tau$ là thời điểm thoát của nó khỏi $(0, a)$. Tìm $\mathbb{E}_x \tau$, và chứng tỏ rằng nó dần tới $x(a - x)$ khi $\mu \to 0$.
:::

::: exercise exr:fkac-poisson-kernel {level=3}
Cho $B$ là một chuyển động Brown phẳng xuất phát từ $x = (r \cos \theta, r \sin \theta)$ với $r < 1$, và $\tau$ là thời điểm thoát của nó khỏi hình tròn đơn vị. Chứng tỏ rằng $B_\tau = (\cos \Theta, \sin \Theta)$, trong đó $\Theta$ có mật độ $\frac{1}{2\pi} (1 - r^2)/(1 - 2r \cos(t - \theta) + r^2)$ trên $[0, 2\pi)$. Dùng các đa thức điều hòa $\operatorname{Re} z^n$ và $\operatorname{Im} z^n$ cùng với @cor:sw-trigonometric.
:::

::: exercise exr:fkac-reversal-score {level=4}
Trong @ex:fkac-reversal, kiểm tra công thức của hàm điểm theo $x$ và các giả thiết của @thm:fkac-time-reversal. Chứng tỏ rằng phân phối của $Y_s$ dần tới phân phối có khối lượng $\frac12$ tại $-1$ và tại $1$ khi $s \uparrow T$. Với $y > 0$ cố định, tìm giới hạn của $v \cdot \partial_y \log p_t(y)$ khi $t \downarrow 0$, và giải thích độ trôi đảo ngược kéo các hạt về hai điểm đó như thế nào.
:::

::: exercise exr:fkac-compute {level=2 compute=true}
Dùng `FeynmanKacMC` và `Implicit` của `examples/P6/feynmankac`, tính $u(1, 0)$ với $\partial_t u = \frac12 u_{xx} - x^2 u$, $u(0) = 1$. Dùng hạt giống $122$ và $10000$ quỹ đạo với $250$, $1000$ và $4000$ bước, và lược đồ ẩn với $500$, $2000$ và $8000$ bước thời gian. So sánh mỗi giá trị với $(\cosh \sqrt 2)^{-1/2} = 0.6776$. Những sai số nào là độ chệch và những sai số nào là nhiễu?
:::

::: exercise exr:fkac-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng với $t > 0$, hạch $p(t, x) = (2\pi t)^{-1/2} \exp(-x^2/(2t))$ thỏa mãn $\partial_t p = \frac12 \partial_{xx} p$.
:::

## Cùng trao đổi

- Cách đọc theo cơ chế giết biến một thế thành một tốc độ chết. Những phương trình nào khác của vật lý hay tài chính có thể đọc một cách tự nhiên như một trung bình trên các quỹ đạo có thể chết?
- Kac giải một phương trình để tìm phân phối của một phiếm hàm của quỹ đạo. Định lý Girsanov của Chương 7 tìm ra $(\cosh 1)^{-1/2}$ bằng một phép đổi độ đo. Bạn sẽ dùng phương pháp nào cho $\int_0^1 \lvert B_s \rvert \, ds$?
- Bài toán Dirichlet không giải được tại các điểm không chính quy, nhưng trung bình trên các quỹ đạo thì luôn xác định. Trung bình có phải là một lời giải tốt hơn phương trình không?
- Dự án: với `Reverse` của `examples/P6/feynmankac`, thay hàm điểm chính xác theo $x$ bằng hàm điểm theo $x$ của một phân phối Gauss có cùng trung bình và phương sai với $p_t$. Các hạt đạt tới phân phối nào?
