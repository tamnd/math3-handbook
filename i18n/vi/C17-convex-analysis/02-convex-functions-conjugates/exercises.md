---
title: "Bài tập"
source: content/C17-convex-analysis/02-convex-functions-conjugates/exercises.md
source_hash: "17749d13"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcvf-six-functions {level=1}
Hàm nào trong các hàm sau trên $\mathbb{R}$ thuộc $\Gamma_0(\mathbb{R})$? (1) $e^x$. (2) $\lvert x \rvert^3$. (3) $\iota_{(0, 1]}$. (4) $-\log x$ với $x > 0$ và $+\infty$ với $x \le 0$. (5) $\sqrt{\lvert x \rvert}$. (6) $0$ với $x < 0$, $-\infty$ với $x \ge 0$.
:::

::: exercise exr:lcvf-three-conjugates {level=1}
Tìm hàm liên hợp của $\lvert x \rvert$, của $\max(x, 0)$ và của $\iota_{[a, b]}$ với $a \le b$.
:::

::: exercise exr:lcvf-closure-interval {level=1}
Cho $f(x) = 1 + x$ với $0 < x < 1$ và $f(x) = +\infty$ trong các trường hợp khác. Tìm $\operatorname{cl} f$ và $f^{**}$.
:::

::: exercise exr:lcvf-inf-conv-point {level=1}
Chứng minh rằng $f \mathbin{\square} \iota_{\{0\}} = f$ và $f \mathbin{\square} \iota_{\{a\}} = f(\cdot - a)$. Kiểm tra đẳng thức thứ hai bằng @thm:lcvf-inf-conv-conjugate và quy tắc 1 của @prop:lcvf-conjugate-rules.
:::

::: exercise exr:lcvf-recession-abs {level=1}
Tìm hàm lùi xa của $f(x) = \lvert x \rvert + x$ trên $\mathbb{R}$, và tìm $\operatorname{dom} f^*$. Các tập mức dưới của $f$ có bị chặn không?
:::

::: exercise exr:lcvf-least-squares {level=2}
Cho $H$ là một không gian Hilbert thực, $b \in H$ và $f(x) = \frac12 \lVert A x - b \rVert^2$. Tìm $f^*$ khi $A$ là một song ánh tuyến tính bị chặn của $H$, và khi $A = P$ là phép chiếu trực giao lên một không gian con đóng $M$.
:::

::: exercise exr:lcvf-norm-function {level=2}
Cho $X \ne \{0\}$ là một không gian định chuẩn và $\varphi \colon \mathbb{R} \to (-\infty, +\infty]$ là một hàm chẵn. Chứng minh rằng $f(x) = \varphi(\lVert x \rVert)$ có hàm liên hợp $f^*(y) = \varphi^*(\lVert y \rVert_*)$.
:::

::: exercise exr:lcvf-parallel-sum {level=2}
Cho $A$ và $B$ là các ma trận đối xứng xác định dương cỡ $n \times n$. Chứng minh rằng $\frac12 \langle A x, x \rangle \mathbin{\square} \frac12 \langle B x, x \rangle = \frac12 \langle (A^{-1} + B^{-1})^{-1} x, x \rangle$, tổng song song.
:::

::: exercise exr:lcvf-c00 {level=2}
Trên không gian $c_{00}$ của @sec:lcvf-continuity, cho $f(x) = \sum_n n \lvert x_n \rvert$. Chứng minh rằng $f$ lồi, hữu hạn và nửa liên tục dưới, và rằng nó không liên tục tại $0$. Giả thiết nào của @thm:lcvf-core không đúng?
:::

::: exercise exr:lcvf-lipschitz-x2 {level=2}
Tìm hàm lớn nhất $h \le x^2$ trên $\mathbb{R}$ với hằng số Lipschitz $L > 0$, một lần từ định nghĩa của @prop:lcvf-lipschitz-envelope và một lần qua $h^*$.
:::

::: exercise exr:lcvf-grid {level=2 compute=true}
Chạy hàm `GridError` của `examples/C17/conjugate` với $f(x) = \frac14 x^4$ trên $[-2, 2]$ cho các bước $h = 0.1$, $0.05$, $0.025$ và $0.0125$. Từ bốn sai số, ước lượng bậc $k$ trong một cận sai số $C h^k$. Sau đó chứng minh một cận $C h^2$ tại các độ dốc trong $[-1, 1]$.

Gợi ý: so sánh điểm cực đại $x^*$ của $sx - f(x)$ với điểm lưới gần nhất, và dùng $f'(x^*) = s$.
:::

::: exercise exr:lcvf-max-eigenvalue {level=2}
Lấy không gian các ma trận đối xứng cỡ $n \times n$ với $\langle X, Y \rangle = \operatorname{tr}(X Y)$. Chứng minh rằng trị riêng lớn nhất $\lambda_{\max}$ có hàm liên hợp $\iota_C$, trong đó $C$ là tập các ma trận nửa xác định dương $Y$ với $\operatorname{tr} Y = 1$.
:::

::: exercise exr:lcvf-composition {level=3}
Cho $(X, Y)$ và $(Z, W)$ là các cặp đối ngẫu, và cho $A \colon X \to Z$ và $A^\top \colon W \to Y$ tuyến tính với $\langle A x, w \rangle = \langle x, A^\top w \rangle$. Cho $g \in \Gamma_0(Z)$ với $A x_0 \in \operatorname{dom} g$ với một $x_0$ nào đó. Chứng minh rằng $(g \circ A)^* = \operatorname{cl} h$ với $h(y) = \inf \{ g^*(w) : A^\top w = y \}$. Tìm một ví dụ mà trong đó $h$ không nửa liên tục dưới.

Gợi ý: trước hết hãy tính $h^*$. Với ví dụ, cho $g$ là hàm tựa của một tập lồi đóng trong mặt phẳng mà hình chiếu của nó lên một trục không đóng.
:::

::: exercise exr:lcvf-line-coercive {level=3}
Cho $f(x) = \sum_n x_n^2 / n^2$ trên $\ell^2$. Chứng minh rằng $f(x + t u) \to \infty$ khi $\lvert t \rvert \to \infty$ với mọi $x$ và mọi $u \ne 0$, và rằng $f$ không bức. Tìm một hướng rời khỏi $\operatorname{dom} f^*$ ngay lập tức.
:::

::: exercise exr:lcvf-weak-lsc-integral {level=3}
Cho $\mu$ là một độ đo hữu hạn và $\varphi_0 \in \Gamma_0(\mathbb{R})$. Chứng minh rằng $I_\varphi$ nửa liên tục dưới yếu trên $L^1(\mu)$. Sau đó chứng minh rằng $u \mapsto -\int_0^1 u^2 \, d\omega$ liên tục trên $L^2(0, 1)$ và không nửa liên tục dưới yếu.
:::

::: exercise exr:lcvf-both-strong {level=3}
Cho $H \ne \{0\}$ là một không gian Hilbert thực, cho $f \in \Gamma_0(H)$ là $\mu$-lồi mạnh, và cho $f^*$ là $\nu$-lồi mạnh. Chứng minh rằng $\mu \nu \le 1$. Chứng minh rằng $\mu \nu = 1$ chỉ xảy ra với $f(x) = \frac{\mu}{2} \lVert x \rVert^2 + \langle b, x \rangle + c$.
:::

::: exercise exr:lcvf-self-conjugate {level=3}
Cho $H$ là một không gian Hilbert thực và $f \colon H \to \overline{\mathbb{R}}$ với $f^* = f$. Chứng minh rằng $f = \frac12 \lVert \cdot \rVert^2$.
:::

::: exercise exr:lcvf-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` là một không gian tích trong thực, và định nghĩa hàm liên hợp của `f : E → EReal` bằng `conj f y = ⨆ x, ((⟪x, y⟫_ℝ : ℝ) : EReal) - f x`. Chứng minh `conj (conj f) ≤ f`, tính chất 5 của @sec:lcvf-conjugate.
:::

## Cùng trao đổi

- Hàm mở đầu và hàm liên hợp của nó mang cùng một thông tin. Những tính chất nào của một hàm dễ thấy hơn trên hàm liên hợp, và những tính chất nào dễ thấy hơn trên chính hàm đó?
- Tìm bước dùng tính đầy đủ trong @thm:lcvf-core, và bước dùng tính phản xạ trong @cor:lcvf-minimizer. Điều gì không còn đúng trên $c_{00}$ và trên $c_0$?
- Hàm liên hợp rời rạc là chính xác với dữ liệu lấy mẫu và là xấp xỉ với hàm ban đầu. Bàn xem khi nào một lưới các độ dốc nên mịn hơn lưới các điểm.
