---
title: Bài tập
source: content/N7-functional-analysis/05-baire-at-work/exercises.md
source_hash: "55b4bd73"
translator: agent
reviewed_by: ""
---

::: exercise exr:omap-difference-norm {level=1}
Cho $T_k p = k \big( p(1/k) - p(0) \big)$ như trong @prop:omap-polynomials. Chứng minh rằng $\lVert T_k \rVert = 2k$ trên $C[0, 1]$, nhờ một hàm tuyến tính từng khúc $g$ với $g(0) = -1$ và $g = 1$ trên $[1/k, 1]$. Sau đó chứng minh rằng $\lVert T_k \rVert = 2k$ cả trên các đa thức, nhờ @thm:sw-weierstrass.
:::

::: exercise exr:omap-projection-norms {level=1}
Cho $P$ là phép chiếu của $\mathbb{R}^2$ lên trục thứ nhất dọc theo đường thẳng $y = x$. Tìm một công thức cho $P(x, y)$, và chứng minh rằng $\lVert P \rVert = \sqrt2$ với chuẩn Euclid. Sau đó tìm $\lVert P \rVert$ với các chuẩn $\lVert \cdot \rVert_\infty$ và $\lVert \cdot \rVert_1$. So sánh với @exr:hahn-projection-norm, bài tập tìm một phép chiếu có chuẩn $1$ lên mỗi đường thẳng.
:::

::: exercise exr:omap-c1-norms {level=1}
Trên $C^1[0, 1]$ đặt $\lVert f \rVert_a = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$ và $\lVert f \rVert_b = |f(0)| + \lVert f' \rVert_\infty$. Chứng minh rằng $\lVert f \rVert_b \le \lVert f \rVert_a \le 2 \lVert f \rVert_b$. Cả hai chuẩn đều đầy đủ. Kết quả nào của Mục 5.4 cho sự tương đương chỉ từ bất đẳng thức thứ nhất?
:::

::: exercise exr:omap-trapezoid {level=2}
1. Công thức hình thang tổng hợp với $n$ đoạn con có các nút $j/n$ và các trọng số $\frac{1}{2n}, \frac{1}{n}, \dots, \frac{1}{n}, \frac{1}{2n}$. Dùng @prop:omap-quadrature để chứng minh rằng nó hội tụ với mỗi $f \in C[0, 1]$.
2. Chia $[0, 1]$ thành $n$ đoạn bằng nhau, và áp dụng công thức Newton-Cotes đóng với $9$ nút trên mỗi đoạn. Chứng minh rằng các công thức tổng hợp này hội tụ với mỗi $f \in C[0, 1]$, mặc dù có một số trọng số âm.
:::

::: exercise exr:omap-derivative-closed {level=2}
Chứng minh phần 1 của @prop:omap-derivative-closed. Cho $f_n \in C^1[0, 1]$, $f_n \to f$ và $f_n' \to g$ đều. Chứng minh rằng $f \in C^1[0, 1]$ và $f' = g$, nhờ công thức $f_n(x) = f_n(0) + \int_0^x f_n'$.
:::

::: exercise exr:omap-weakly-bounded {level=2}
Chứng minh @prop:omap-weakly-bounded. Cho $J \colon X \to X^{**}$ là phép nhúng chính tắc (@def:hahn-bidual), và áp dụng @thm:baire-uniform-boundedness cho các phiếm hàm $J x$ với $x \in A$. Trong chứng minh, không gian nào phải đầy đủ? Chứng minh rằng $X$ không nhất thiết phải đầy đủ.
:::

::: exercise exr:omap-inverse-closed {level=2}
1. Cho $T \in B(X, Y)$ là đơn ánh. Chứng minh rằng $T^{-1}$, với miền xác định là ảnh của $T$, là một toán tử đóng từ $Y$ vào $X$.
2. Suy ra rằng $D F = F'$, với miền xác định $R$ của @prop:bop-volterra-range, là một toán tử đóng trên $L^2[0, 1]$, và nó không bị chặn.
:::

::: exercise exr:omap-c0-multipliers {level=2}
1. Cho $a$ là một dãy thực sao cho $\sum_n a_n x_n$ hội tụ với mỗi $x \in c_0$. Chứng minh rằng $a \in \ell^1$. Dùng các phiếm hàm $f_N(x) = \sum_{n \le N} a_n x_n$ và @thm:omap-banach-steinhaus.
2. Cho $\sum_n a_n x_n$ hội tụ với mỗi $x \in \ell^1$. Chứng minh rằng $a \in \ell^\infty$.
:::

::: exercise exr:omap-hamel-graph {level=2}
Cho $X$ là một không gian Banach vô hạn chiều, và cho $f$ là phiếm hàm không bị chặn của @exr:bop-unbounded-functional. Chứng minh rằng đồ thị của $f$ không đóng trong $X \times \mathbb{R}$. Chứng minh rằng nó trù mật, vì nó là hạt nhân của một phiếm hàm tuyến tính trên $X \times \mathbb{R}$.
:::

::: exercise exr:omap-bilinear-c00 {level=2}
Trên $c_{00}$ với chuẩn sup, đặt $b(x, y) = \sum_k k x_k y_k$. Chứng minh rằng $b$ bị chặn theo từng biến, và nó không liên tục tại $(0, 0)$. Giả thiết nào của @prop:omap-bilinear không thỏa mãn?
:::

::: exercise exr:omap-partial-sums {level=2}
Đặt $E_n x = (x_1, \dots, x_n, 0, 0, \ldots)$.

1. Chứng minh rằng $E_n \to I$ mạnh trên $\ell^2$, và $\lVert E_n - I \rVert = 1$ với mỗi $n$.
2. $E_n x \to x$ có đúng với mỗi $x$ thuộc $c_0$ không? Thuộc $\ell^\infty$ thì sao?
:::

::: exercise exr:omap-l1-incomplete {level=2}
Dùng @prop:omap-equivalent-norms để chứng minh rằng $C[0, 1]$ với chuẩn $\lVert f \rVert_1 = \int_0^1 |f|$ không đầy đủ. Sau đó tìm một dãy Cauchy tường minh theo $\lVert \cdot \rVert_1$ không có giới hạn trong $C[0, 1]$.
:::

::: exercise exr:omap-lebesgue-compute {level=2 compute=true}
Dùng @alg:omap-lebesgue.

1. Kiểm tra rằng $L_1 = \frac13 + \frac{2 \sqrt3}{\pi}$, trước hết bằng tay rồi bằng chương trình.
2. Tính $L_n$ với $n = 10, 100, 1000$, và các hiệu $L_n - \frac{4}{\pi^2} \log n$. Ước lượng giới hạn của chúng.
3. Bạn cần bao nhiêu bước $m$ trên mỗi khúc để có sáu chữ số đúng của $L_{1000}$?
:::

::: exercise exr:omap-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` và `F` là các không gian Banach thực, và cho `T : E →L[ℝ] F` là toàn ánh. Chứng minh `IsOpenMap T`, như trong @thm:omap-open-mapping. Sau đó cho `T` thêm là đơn ánh, và dựng `S : F →L[ℝ] E` với `T (S y) = y` với mọi `y`, như trong @thm:omap-bounded-inverse.
:::

::: lean exr:omap-lean
:::

::: exercise exr:omap-open-from-inverse {level=3}
Giả sử có phần 1 của @thm:omap-bounded-inverse, và suy ra @thm:omap-open-mapping. Cho $T \in B(X, Y)$ là toàn ánh, và gọi $M$ là hạt nhân của nó.

1. Chứng minh rằng $\tilde T [x] = T x$ là một song ánh bị chặn từ $X/M$ lên $Y$, và $X/M$ là một không gian Banach (@thm:bsp-quotient-banach).
2. Chứng minh rằng ánh xạ thương $\pi$ ánh xạ hình cầu đơn vị mở của $X$ lên hình cầu đơn vị mở của $X/M$. Suy ra rằng $\pi$ là một ánh xạ mở.
3. Chứng minh rằng $T = \tilde T \pi$ là một ánh xạ mở.
:::

::: exercise exr:omap-hellinger-ubp {level=3}
Chứng minh @thm:omap-hellinger-toeplitz bằng @thm:baire-uniform-boundedness thay cho định lý đồ thị đóng. Với $\lVert x \rVert \le 1$, đặt $f_x(y) = \langle T x, y \rangle$. Chứng minh rằng $|f_x(y)| \le \lVert T y \rVert$, và tìm $\lVert f_x \rVert$.
:::

::: exercise exr:omap-fourier-injective {level=3}
Cho $f \in L^1[-\pi, \pi]$ có mọi hệ số Fourier bằng $0$, và đặt $G(x) = \int_{-\pi}^x f$.

1. Chứng minh rằng $G$ liên tục tuyệt đối với $G(-\pi) = G(\pi) = 0$. Tích phân từng phần để chứng minh rằng các hệ số $a_k$ và $b_k$ của $G$ bằng $0$ với $k \ge 1$.
2. Đặt $c = a_0 / 2$ với hệ số $a_0$ của $G$. Chứng minh rằng $G - c$ trực giao với mỗi $e^{i n x}$, và suy ra từ @thm:hilb-trig-complete rằng $G = c$. Chứng minh rằng $c = 0$.
3. Suy ra rằng $f = 0$ hầu khắp nơi.
:::

::: exercise exr:omap-quotient-isometric {level=3}
Trong chứng minh của @prop:omap-quotient-ell1, chứng minh rằng $\lVert \tilde T [a] \rVert = \lVert [a] \rVert$ với mỗi $a \in \ell^1$.

1. Chứng minh rằng bao đóng của $T(t B_{\ell^1})$ chứa $t B_X$ với mỗi $t > 0$.
2. Cho $\lVert y \rVert < 1$ và $\eta > 0$. Làm theo bước 2 của chứng minh của @thm:omap-open-mapping với các bán kính $1, \eta, \eta/2, \ldots$ để tìm $b$ với $T b = y$ và $\lVert b \rVert_1 < 1 + 2 \eta$.
3. Suy ra $\lVert [a] \rVert \le \lVert T a \rVert$, và hoàn tất chứng minh.
:::

::: exercise exr:omap-condensation-1927 {level=4 source=banachsteinhaus1927}
Banach và Steinhaus gọi điều này là sự ngưng tụ các điểm kỳ dị.

1. Cho $X$ là một không gian Banach. Với mỗi $m \ge 1$, cho $Y_m$ là một không gian định chuẩn, và cho $T_{m, n} \in B(X, Y_m)$ với $\sup_n \lVert T_{m, n} \rVert = \infty$. Chứng minh rằng các $x$ với $\sup_n \lVert T_{m, n} x \rVert = \infty$ với mọi $m$ tạo thành một tập phần dư của $X$.
2. Chứng minh rằng có $f \in C_{2\pi}$ mà chuỗi Fourier của nó có các tổng riêng không bị chặn tại mỗi bội hữu tỉ của $\pi$ trong $[-\pi, \pi]$.
:::

::: exercise exr:omap-polya-1933 {level=4 source=polya1933}
Pólya đã chứng minh @prop:omap-quadrature năm 1933, cùng với hai sự kiện sau.

1. Các nút của công thức Gauss với $n$ nút trên $[0, 1]$ là các không điểm $x_1, \dots, x_n$ của một đa thức bậc $n$ trực giao với mọi đa thức bậc thấp hơn. Các trọng số của nó là $w_j = \int_0^1 \ell_j$ với các đa thức Lagrange $\ell_j$. Công thức này chính xác với các đa thức bậc nhỏ hơn $2n$. Chứng minh rằng $w_j = \int_0^1 \ell_j^2 > 0$, và suy ra rằng các công thức Gauss hội tụ với mỗi $f \in C[0, 1]$.
2. Cho các công thức $Q_n$ có trọng số dương và hội tụ với mỗi $f \in C[0, 1]$. Chứng minh rằng $Q_n f \to \int_0^1 f$ với mỗi hàm $f$ khả tích Riemann. Với $\varepsilon > 0$, tìm các hàm liên tục $g \le f \le h$ với $\int_0^1 (h - g) < \varepsilon$.
:::
