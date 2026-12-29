---
title: "Bài tập"
source: content/C17-convex-analysis/04-fenchel-rockafellar/exercises.md
source_hash: "3965807b"
translator: agent
reviewed_by: ""
---

::: exercise exr:frdl-abs-quadratic {level=1}
Cho $a \in \mathbb{R}$. Dùng @thm:frdl-fenchel-rockafellar, viết bài toán đối ngẫu của bài toán $\min_{x \in \mathbb{R}} \big( \lvert x - a \rvert + \frac12 x^2 \big)$, với $f(x) = \frac12 x^2$ và $g(x) = \lvert x - a \rvert$. Giải cả hai bài toán, và kiểm tra các hệ thức của @cor:frdl-optimality.
:::

::: exercise exr:frdl-lp-perturbation {level=1}
Cho $F(x, u) = \langle c, x \rangle$ nếu $x \ge 0$ và $A x = b + u$, và $F(x, u) = +\infty$ trong trường hợp khác, trên $\mathbb{R}^n \times \mathbb{R}^m$. Chứng minh rằng bài toán đối ngẫu $\sup_y -F^*(0, y)$ là quy hoạch tuyến tính đối ngẫu của @def:lpsx-dual.
:::

::: exercise exr:frdl-half-plane {level=1}
Cho $H = \{ z \in \mathbb{R}^2 : \langle a, z \rangle \le \beta \}$ với $a \ne 0$, và dùng chuẩn Euclid. Tính $\sigma_H$, và tìm $d(x, H)$ bằng @cor:frdl-distance. Kiểm tra kết quả với $a = (1, 1)$, $\beta = 1$ và $x = (2, 3)$.
:::

::: exercise exr:frdl-saddle-xy {level=1}
Cho $f(x, y) = x y$, trong đó người chơi $x$ cực tiểu hóa và người chơi $y$ cực đại hóa. Tìm tất cả các điểm yên ngựa trên $[-1, 1]^2$ và trên $[0, 1]^2$.
:::

::: exercise exr:frdl-toland-abs {level=1}
Tính cả hai vế của @eq:frdl-toland với $f(x) = x^2$ và $g(x) = \lvert x \rvert$, và tìm các điểm tại đó hai infimum đạt được.
:::

::: exercise exr:frdl-lasso {level=2}
Cho $A$ là một ma trận $m \times n$, $b \in \mathbb{R}^m$ và $\lambda > 0$. Lasso là bài toán $\min_x \big( \frac12 \lVert A x - b \rVert^2 + \lambda \lVert x \rVert_1 \big)$. Chứng minh rằng bài toán đối ngẫu của nó là cực đại hóa $\langle b, y \rangle - \frac12 \lVert y \rVert^2$ trên các $y$ với $\lVert A^{\mathsf T} y \rVert_\infty \le \lambda$, và rằng không có khe. Viết các điều kiện tối ưu, và chứng minh rằng $x = 0$ là một nghiệm khi và chỉ khi $\lVert A^{\mathsf T} b \rVert_\infty \le \lambda$.
:::

::: exercise exr:frdl-step-constant {level=2}
Trong bài toán @eq:frdl-opening-primal với $2m$ giá trị, cho $b$ gồm $m$ tọa độ $0$ rồi đến $m$ tọa độ $h > 0$. Chứng minh rằng nghiệm là hằng khi và chỉ khi $\lambda \ge m h / 2$. Điều này cho gì với $b = (0, 0, 3, 3)$?
:::

::: exercise exr:frdl-infinite-gap {level=2}
Cho $C = \{ (x_1, x_2, u) \in \mathbb{R}^3 : u > 0 , \ x_2 > 0 , \ u x_2 \ge 1 \}$, và cho $F(x, u) = -x_1 + \iota_C(x, u)$. Chứng minh rằng $F \in \Gamma_0(\mathbb{R}^2 \times \mathbb{R})$, rằng $p = +\infty$ và rằng $d = -\infty$. Tính hàm giá trị $v$ và $v^{**}$.
:::

::: exercise exr:frdl-measure-multiplier {level=2}
Cho $T$ là một không gian mêtric compact, $Z = C(T)$ và $K = \{ z \in Z : z \ge 0 \}$. (a) Chứng minh rằng $\operatorname{int} K$ là tập các hàm có giá trị nhỏ nhất dương. (b) Chứng minh rằng mỗi $y \in K^*$ là phép lấy tích phân theo một độ đo Borel dương hữu hạn. (c) Cho $T = [0, 1]$, và cực tiểu hóa $x \in \mathbb{R}$ với ràng buộc $t - x \le 0$ với mọi $t \in T$. Tìm một điểm Slater, $\inf_x L(x, \mu)$ và tất cả các nhân tử của @thm:frdl-lagrange.
:::

::: exercise exr:frdl-tv-compute {level=2 compute=true}
Chạy `Denoise` của `examples/C17/tvdual` trên $b = (1, 2, 1, 5, 6, 5, 1, 0)$ với dung sai $10^{-9}$, với $\lambda = \frac12$, $1$ và $2$. Ghi lại số bước và hai giá trị. Với $\lambda = 1$, từ kết quả in ra, hãy đoán các phân số đúng của $u$ và $p$, và dùng @eq:frdl-opening-relations để chứng minh rằng chúng tối ưu.
:::

::: exercise exr:frdl-least-norm {level=2}
Cho $A$ là một ma trận $m \times n$ có hạng $m$, và $b \in \mathbb{R}^m$. Viết bài toán đối ngẫu của $\min \{ \frac12 \lVert x \rVert^2 : A x = b \}$. Tìm một điểm gốc và một điểm đối ngẫu có cùng giá trị, và kết luận rằng $\bar x = A^{\mathsf T} (A A^{\mathsf T})^{-1} b$ là nghiệm. Tính nó với $A = (1 \ \ 1)$ và $b = 2$.
:::

::: exercise exr:frdl-von-neumann {level=2}
Cho $M$ là một ma trận $m \times n$, và cho $\Delta_m$ và $\Delta_n$ là các tập vectơ xác suất. Từ @thm:frdl-sion, suy ra rằng $\min_{x \in \Delta_m} \max_{y \in \Delta_n} x^{\mathsf T} M y = \max_{y \in \Delta_n} \min_{x \in \Delta_m} x^{\mathsf T} M y$, và rằng có một điểm yên ngựa.
:::

::: exercise exr:frdl-two-constraints {level=2}
Cực tiểu hóa $x^2$ trên $x \in \mathbb{R}$ với các ràng buộc $1 - x \le 0$ và $x - 3 \le 0$. Làm nhiễu các ràng buộc thành $1 - x \le u_1$ và $x - 3 \le u_2$. Tính hàm giá trị $v(u_1, u_2)$ và miền hữu hiệu của nó, tìm $\partial v(0)$, và so sánh với các nhân tử của @thm:frdl-lagrange.
:::

::: exercise exr:frdl-two-subspaces {level=3}
Cho $M$ và $N$ là các không gian con đóng của một không gian Hilbert $H$, với $f = \iota_M$ và $g = \iota_N$. Đồng nhất $H^*$ với $H$. (a) Chứng minh rằng $(f + g)^* = f^* \mathbin{\square} g^*$ khi và chỉ khi $M^\perp + N^\perp$ đóng. (b) Dùng @thm:frdl-attouch-brezis, chứng minh rằng điều này đúng khi $M + N$ đóng. (c) Điều này nói gì về các không gian con trong ví dụ $\ell^2$ của @sec:frdl-qualification?
:::

::: exercise exr:frdl-open-mapping {level=3}
Từ @thm:frdl-robinson-ursescu, suy ra định lý ánh xạ mở: một ánh xạ tuyến tính bị chặn $T$ từ một không gian Banach $X$ lên một không gian Banach $Y$ biến các tập mở thành các tập mở.
:::

::: exercise exr:frdl-kantorovich-distance {level=3}
Cho $(S, d)$ là một không gian mêtric compact, và lấy $T = S$ và $c = d$ trong @thm:frdl-kantorovich. Chứng minh rằng
$$ \min_{\pi \in \Pi(\mu, \nu)} \int d \, d\pi = \sup \Big\{ \int \varphi \, d\mu - \int \varphi \, d\nu : \lvert \varphi(s) - \varphi(t) \rvert \le d(s, t) \Big\} . $$
Kiểm tra điều này trên ví dụ ba điểm của @sec:frdl-applications.
:::

::: exercise exr:frdl-sion-semicontinuity {level=3 source=sion1958}
Trên $X = Y = [0, 1]$, cho $f(x, y) = 0$ nếu $x = 0$ và $y < \frac12$, hoặc nếu $x = 1$ và $y \ge \frac12$. Cho $f(x, y) = 1$ tại mọi điểm khác. Chứng minh rằng $f$ thỏa mãn mọi giả thiết của @thm:frdl-sion trừ một tính nửa liên tục, và rằng $\min_x \sup_y f \ne \sup_y \min_x f$. Ví dụ này có trong bài báo của Sion [@sion1958].
:::

::: exercise exr:frdl-fan {level=4 source=fan1953}
Cho $X$ là một không gian tôpô compact và $Y$ là một tập bất kỳ. Cho $f \colon X \times Y \to \mathbb{R}$, với $f(\cdot, y)$ nửa liên tục dưới với mỗi $y$. Giả sử $f$ là một hàm kiểu lồi theo $x$: với $x_1, x_2 \in X$ và $0 \le t \le 1$, có một $x_0$ với $f(x_0, y) \le t f(x_1, y) + (1 - t) f(x_2, y)$ với mọi $y$. Giả sử $f$ là một hàm kiểu lõm theo $y$ với cùng ý nghĩa đó, với $\ge$. Chứng minh rằng $\min_x \sup_y f = \sup_y \min_x f$. Đây là Định lý 2 của Fan [@fan1953], ở đó $X$ là không gian Hausdorff.
:::

::: exercise exr:frdl-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `U` là một không gian tích trong thực và `F : X → U → EReal`. Chứng minh đối ngẫu yếu cho hàm nhiễu:
```lean
theorem weak_duality (F : X → U → EReal) :
    (⨆ y : U, -(⨆ x, ⨆ u, ((⟪u, y⟫_ℝ : ℝ) : EReal) - F x u)) ≤ ⨅ x, F x 0
```
:::

## Cùng trao đổi

- Bài toán đối ngẫu của bài toán ở đầu chương có thể vẽ như một đường gấp khúc giữa hai vách. Hãy tìm một hình vẽ cho bài toán đối ngẫu của vận tải và cho bài toán đối ngẫu của thanh.
- Định lý Robinson-Ursescu và định lý Attouch-Brezis dùng tính đầy đủ. Chính xác là ở đâu, và điều gì hỏng trong một không gian định chuẩn không đầy đủ?
- Định lý Sion không cần tính Hausdorff và không cần tính lồi địa phương. Các ứng dụng của chương này dùng những giả thiết nào?
- Công thức Toland đúng với mọi $f$. Nó là một lý thuyết đối ngẫu, hay chỉ là một đồng nhất thức? Hãy thảo luận xem nó đem lại gì cho các thuật toán.
