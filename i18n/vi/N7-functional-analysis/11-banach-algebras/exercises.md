---
title: "Bài tập"
source: content/N7-functional-analysis/11-banach-algebras/exercises.md
source_hash: "b6efa437"
translator: agent
reviewed_by: ""
---

::: exercise exr:gelf-inverse-l1 {level=1}
1. Chứng minh rằng $e_0 - \frac12 e_1$ khả nghịch trong $\ell^1(\mathbb{N})$, và tìm nghịch đảo của nó.
2. Chứng minh rằng $e_1 - \frac12 e_0$ khả nghịch trong $\ell^1(\mathbb{Z})$ nhưng không khả nghịch trong $\ell^1(\mathbb{N})$. Tìm nghịch đảo của nó trong $\ell^1(\mathbb{Z})$.
:::

::: exercise exr:gelf-c2 {level=1}
1. Trang bị cho $\mathbb{C}^2$ phép nhân $(a_1, a_2)(b_1, b_2) = (a_1 b_1, a_2 b_2)$ và chuẩn $\max(|a_1|, |a_2|)$. Tìm mọi đặc trưng của nó, và tìm phổ của $(a_1, a_2)$.
2. Chứng minh rằng đại số các ma trận phức cỡ $2 \times 2$ không có phiếm hàm tuyến tính nhân tính khác không nào.
:::

::: exercise exr:gelf-c-star-ck {level=1}
1. Chứng minh rằng $C(K)$ với $f^* = \overline{f}$ thỏa mãn @eq:gelf-c-star.
2. Trên $\ell^1(\mathbb{Z})$, đặt $(x^*)_n = \overline{x_{-n}}$. Chứng minh rằng đây là một phép đối hợp với $\lVert x^* \rVert_1 = \lVert x \rVert_1$, và tính $\lVert x^* x \rVert_1$ và $\lVert x \rVert_1^2$ với $x = e_0 + e_1 - e_2$.
:::

::: exercise exr:gelf-weighted {level=2}
Cho $\ell^1_\omega(\mathbb{Z})$ là không gian các dãy $x$ trên $\mathbb{Z}$ với $\lVert x \rVert_\omega = \sum_n |x_n| \, 2^{|n|} < \infty$, cùng với phép nhân @eq:gelf-convolution.

1. Chứng minh rằng $\ell^1_\omega(\mathbb{Z})$ là một đại số Banach giao hoán có đơn vị.
2. Chứng minh rằng các đặc trưng của nó là các ánh xạ $x \mapsto \sum_n x_n w^n$ với $\frac12 \le |w| \le 2$. Tìm $\sigma(e_1)$.
3. Phần tử $2 e_0 - e_1$ có khả nghịch trong $\ell^1_\omega(\mathbb{Z})$ không? Nó có khả nghịch trong $\ell^1(\mathbb{Z})$ không?
:::

::: exercise exr:gelf-bidisc {level=2}
Cho $\ell^1(\mathbb{N}^2)$ là không gian các họ $(x_{j k})_{j, k \ge 0}$ với $\sum_{j, k} |x_{j k}| < \infty$, cùng với phép nhân $(x * y)_{j k} = \sum_{p \le j, \, q \le k} x_{p q} \, y_{j - p, \, k - q}$.

1. Chứng minh rằng nó là một đại số Banach giao hoán có đơn vị.
2. Chứng minh rằng các đặc trưng của nó là các ánh xạ $x \mapsto \sum_{j, k} x_{j k} w_1^j w_2^k$ với $|w_1| \le 1$ và $|w_2| \le 1$, và rằng $\Delta(\ell^1(\mathbb{N}^2))$ đồng phôi với song đĩa đóng.
3. Cho $e_{j k}$ là họ có giá trị $1$ tại $(j, k)$ và $0$ ở mọi chỗ khác. Phần tử $e_{0 0} - \frac12 e_{1 0} - \frac12 e_{0 1}$ có khả nghịch không?
:::

::: exercise exr:gelf-cos-squared {level=2}
Cho $f(t) = (2 + \cos t)^{-2}$ và $r = 2 - \sqrt3$.

1. Chứng minh rằng $f \in W$ theo hai cách: bằng @thm:gelf-wiener, và bằng @eq:gelf-two-plus-cos cùng với @eq:gelf-product.
2. Chứng minh rằng các hệ số của $f$ là $c_n = (-r)^{|n|} \big( \frac{2}{3 \sqrt3} + \frac{|n|}{3} \big)$.
3. Tìm $\lVert f \rVert_W$.
:::

::: exercise exr:gelf-not-dense {level=2}
Đồng nhất $\Delta(\ell^1(\mathbb{N}))$ với $\overline{\mathbb{D}}$ theo @prop:gelf-disc. Đặt $g(w) = |w|^2$.

1. Chứng minh rằng $p(0) = \frac{1}{2 \pi} \int_0^{2 \pi} p(e^{i t}) \, dt$ với mỗi biến đổi $p = \hat{x}$ với $x \in \ell^1(\mathbb{N})$.
2. Chứng minh rằng $\lVert \hat{x} - g \rVert_\infty \ge \frac12$ với mỗi $x \in \ell^1(\mathbb{N})$. Suy ra rằng ảnh của biến đổi Gelfand không trù mật trong $C(\overline{\mathbb{D}})$.
:::

::: exercise exr:gelf-c1 {level=2}
Cho $A = C^1[0, 1]$, không gian các hàm có đạo hàm liên tục, với chuẩn $\lVert f \rVert = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$.

1. Chứng minh rằng $A$ là một đại số Banach giao hoán có đơn vị.
2. Chứng minh rằng các đặc trưng của $A$ là các phép lấy giá trị $\delta_s$ với $s \in [0, 1]$.
3. Đặt $u(x) = x$. Tìm $r(u)$ và $\lVert u \rVert$, và chứng minh rằng biến đổi Gelfand của $A$ không bảo toàn chuẩn.
:::

::: exercise exr:gelf-exponential {level=2}
Cho $A$ là một đại số Banach giao hoán có đơn vị, và đặt $e^a = \sum_{n \ge 0} a^n / n!$ với $a \in A$.

1. Chứng minh rằng chuỗi hội tụ, rằng $e^{a + b} = e^a e^b$, và rằng $e^a$ khả nghịch.
2. Chứng minh rằng $\sigma(e^a) = \{ e^z : z \in \sigma(a) \}$.
3. Cho $h$ là một phần tử tự liên hợp của một C*-đại số. Chứng minh rằng $e^{i h}$ là unita.
:::

::: exercise exr:gelf-polar {level=2}
1. Tìm $|T|$ và $U$ của @prop:gelf-square-root cho ma trận $T$ với các hàng $(0, 1)$ và $(0, 0)$.
2. Làm tương tự cho $M_g$ trên $L^2[0, 1]$, với $g \in C[0, 1]$.
3. Cho $T \in B(H)$ khả nghịch. Chứng minh rằng $T$ chuẩn tắc khi và chỉ khi $U |T| = |T| U$.
:::

::: exercise exr:gelf-real-mazur {level=3}
Cho $A$ là một đại số Banach thực giao hoán có đơn vị, định nghĩa như trong @def:gelf-banach-algebra với vô hướng thực, trong đó mỗi $a \ne 0$ đều khả nghịch. Bài tập này chứng minh rằng $A$ đẳng cấu với $\mathbb{R}$ hoặc với $\mathbb{C}$.

1. Cho $B$ là tập các cặp $(x, y) \in A \times A$, viết là $x + i y$, với $(x + i y)(u + i v) = (x u - y v) + i (x v + y u)$. Đặt $\lVert x + i y \rVert_1 = \sup_\theta \big( \lVert x \cos \theta - y \sin \theta \rVert + \lVert x \sin \theta + y \cos \theta \rVert \big)$. Chứng minh rằng $B$ là một đại số phức, và rằng $\lVert \cdot \rVert_1$ là một chuẩn đầy đủ với $\lVert z w \rVert_1 \le \lVert z \rVert_1 \lVert w \rVert_1$. Tìm một chuẩn tương đương trên $B$ biến nó thành một đại số Banach.
2. Cho $a \in A$, và cho $\alpha + i \beta \in \sigma_B(a)$ với $\alpha, \beta$ thực. Chứng minh rằng $a^2 - 2 \alpha a + \alpha^2 + \beta^2 = 0$.
3. Suy ra rằng $A = \mathbb{R} 1$, hoặc $A = \mathbb{R} 1 + \mathbb{R} j$ với $j^2 = -1$.
:::

::: exercise exr:gelf-isometric-transform {level=3}
Cho $A$ là một đại số Banach giao hoán có đơn vị.

1. Chứng minh rằng $\lVert \hat{a} \rVert_\infty = \lVert a \rVert$ với mỗi $a \in A$ khi và chỉ khi $\lVert a^2 \rVert = \lVert a \rVert^2$ với mỗi $a \in A$.
2. Kiểm tra rằng đại số của @exr:gelf-c1 không thỏa mãn điều kiện thứ hai.
:::

::: exercise exr:gelf-wiener-two {level=3}
Cho $f(s, t) = \sum_{m, n \in \mathbb{Z}} c_{m n} e^{i (m s + n t)}$ với $\sum_{m, n} |c_{m n}| < \infty$, và giả sử $f$ không có không điểm trên $\mathbb{R}^2$. Chứng minh rằng $1 / f$ có cùng dạng. Mô tả đại số mà bạn dùng và các đặc trưng của nó.
:::

::: exercise exr:gelf-c-star-norm {level=3}
Cho $A$ và $B$ là các C*-đại số có đơn vị, và cho $\pi \colon A \to B$ tuyến tính và nhân tính, với $\pi(1) = 1$ và $\pi(a^*) = \pi(a)^*$. Không giả thiết $\pi$ liên tục.

1. Chứng minh rằng $\sigma(\pi(a)) \subseteq \sigma(a)$ với mỗi $a \in A$.
2. Chứng minh rằng $\lVert \pi(a) \rVert \le \lVert a \rVert$.
3. Suy ra rằng một đại số có phép đối hợp có nhiều nhất một chuẩn biến nó thành một C*-đại số.
:::

::: exercise exr:gelf-gelfand1941 {level=4 source=gelfand1941}
Bài báo của Gelfand định nghĩa căn của một vành định chuẩn giao hoán. Cho $A$ là một đại số Banach giao hoán có đơn vị. Căn của nó là giao của các iđêan tối đại của nó.

1. Chứng minh rằng căn là hạt nhân của biến đổi Gelfand, và rằng nó là tập các $a$ với $\lVert a^n \rVert^{1/n} \to 0$.
2. Trên $L^1[0, 1]$, đặt $(f * g)(x) = \int_0^x f(x - y) \, g(y) \, dy$. Chứng minh rằng $f * g = g * f$, và rằng $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$.
3. Cho $f$ bị chặn, và cho $f^{* n}$ là tích của $n$ thừa số $f$. Chứng minh rằng $\lVert f^{* n} \rVert_1 \le \lVert f \rVert_\infty^n / n!$.
4. Cho $A_1 = L^1[0, 1] \times \mathbb{C}$, với $(f, \lambda)(g, \mu) = (f * g + \lambda g + \mu f, \lambda \mu)$ và $\lVert (f, \lambda) \rVert = \lVert f \rVert_1 + |\lambda|$. Chứng minh rằng $A_1$ là một đại số Banach giao hoán có đơn vị, rằng $(f, \lambda) \mapsto \lambda$ là đặc trưng duy nhất của nó, và rằng căn của nó là $L^1[0, 1] \times \{0\}$.
:::

::: exercise exr:gelf-gelfandnaimark1943 {level=4 source=gelfandnaimark1943}
Gelfand và Naimark đã chứng minh, dưới các giả thiết bổ sung như giả thiết được đặt ra dưới đây, rằng một C*-đại số là một đại số con đóng của một $B(H)$ nào đó, đóng đối với phép lấy toán tử liên hợp. Cho $A$ là một C*-đại số có đơn vị, và giả sử $\sigma(a^* a) \subseteq [0, \infty)$ với mỗi $a \in A$. Điều này đúng trong mỗi C*-đại số, nhưng chứng minh dài hơn. Một trạng thái của $A$ là một ánh xạ tuyến tính $\omega \colon A \to \mathbb{C}$ với $\omega(1) = 1 = \lVert \omega \rVert$.

1. Cho $\omega$ là một trạng thái. Chứng minh rằng $\omega(h)$ thực với $h = h^*$, và rằng $\omega(a^* a) \ge 0$. Với khẳng định thứ hai, lấy $p = a^* a$ với $\lVert p \rVert \le 1$, và tìm $\lVert 1 - p \rVert$.
2. Chứng minh rằng $\langle a, b \rangle = \omega(a^* b)$ là một dạng nửa xác định dương trên $A$, và rằng $N = \{ a : \omega(a^* a) = 0 \}$ là một không gian con với $b a \in N$ khi $a \in N$ và $b \in A$.
3. Chứng minh rằng $\omega(b^* a^* a b) \le \lVert a \rVert^2 \omega(b^* b)$. Hãy dùng căn bậc hai $c$ của $\lVert a \rVert^2 - a^* a$ trong C*-đại số giao hoán sinh bởi $1$ và $a^* a$.
4. Cho $H_\omega$ là bổ sung đầy đủ của $A / N$ với tích trong này. Chứng minh rằng $\pi_\omega(a) [b] = [a b]$ mở rộng thành một toán tử trong $B(H_\omega)$ với $\lVert \pi_\omega(a) \rVert \le \lVert a \rVert$, rằng $\pi_\omega(a^*) = \pi_\omega(a)^*$, và rằng $\langle [1], \pi_\omega(a) [1] \rangle = \omega(a)$.
5. Với $a \in A$, tìm một trạng thái với $\omega(a^* a) = \lVert a \rVert^2$. Suy ra rằng tổng trực tiếp của các $\pi_\omega$ trên mọi trạng thái bảo toàn chuẩn.
:::

::: exercise exr:gelf-fft-aliasing {level=2 compute=true}
Dùng @alg:gelf-inverse cho $f = a + \cos t$ với $a > 1$.

1. Tìm các hệ số của $1/f$, như trong Mục 11.1.
2. Với $a = 2$, lập bảng sai số của $d_0$ với $N = 4$, $8$, $16$ và $32$, và so sánh nó với công thức sai số của Mục 11.4.
3. Với $a = 1.01$, tìm lũy thừa nhỏ nhất của hai $N$ sao cho sai số của $d_0$ nhỏ hơn $10^{-12}$, và giải thích vì sao nó lớn hơn nhiều so với trường hợp $a = 2$.
:::

::: exercise exr:gelf-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `A` là một đại số Banach phức và `a : A`. Chứng minh công thức Gelfand của @prop:gelf-radius ở dạng `(‖a ^ n‖₊ : ℝ≥0∞) ^ (1 / n : ℝ)` dần tới `spectralRadius ℂ a`. Hãy dùng `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`. Sau đó chứng minh rằng `spectralRadius ℂ a` nhiều nhất bằng `‖a ^ (n + 1)‖₊ ^ (1 / (n + 1))` khi `‖1‖ = 1`.
:::

::: lean exr:gelf-lean
:::
