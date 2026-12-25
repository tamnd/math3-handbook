---
title: "Bài tập"
source: content/C4-optimization/02-convex-functions/exercises.md
source_hash: "05acdb22"
translator: agent
reviewed_by: ""
---

::: exercise exr:cvxf-normal-cone {level=1}
Cho $C$ là một tập lồi đóng khác rỗng và $x \in C$.

1. Chứng minh rằng $\partial \iota_C(x) = \{ g : \langle g, y - x \rangle \le 0 \text{ với mọi } y \in C \}$, và tập này là một nón lồi đóng.
2. Tìm $\partial \iota_C(x)$ với hình vuông $C = [0, 1]^2$ tại $x = (\frac12, \frac12)$, tại $x = (1, \frac12)$ và tại $x = (1, 1)$.
3. Tìm $\partial \iota_C(x)$ với hình tròn đơn vị tại một điểm $x$ với $\lVert x \rVert = 1$.
:::

::: exercise exr:cvxf-quasiconvex-line {level=2}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ liên tục. Chứng minh rằng $f$ tựa lồi khi và chỉ khi $f$ không tăng, $f$ không giảm, hoặc có một điểm $c$ sao cho $f$ không tăng trên $(-\infty, c]$ và không giảm trên $[c, \infty)$.
:::

::: exercise exr:cvxf-monotone-convex {level=2}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi với $\langle \nabla f(x) - \nabla f(y), x - y \rangle \ge 0$ với mọi $x, y$. Chứng minh rằng $f$ lồi. Thu hẹp $f$ lên một đường thẳng, $\varphi(t) = f(x + t(y - x))$, chứng minh rằng $\varphi'$ không giảm, và nhắc lại từ N1 rằng một hàm khả vi một biến có đạo hàm không giảm là lồi.
:::

::: exercise exr:cvxf-logistic {level=2}
Với một vectơ $a \in \mathbb{R}^n$, $a \ne 0$, và một nhãn $b \in \{ -1, 1 \}$, cho $\ell(x) = \log(1 + e^{-b \langle a, x \rangle})$ là hàm mất mát logistic của một mẫu.

1. Chứng minh rằng $\nabla^2 \ell(x) = \sigma(u) \sigma(-u) \, a a^{\mathsf T}$ với $u = b \langle a, x \rangle$ và $\sigma(u) = 1 / (1 + e^{-u})$.
2. Chứng minh rằng $\ell$ lồi và L-trơn với $L = \frac14 \lVert a \rVert^2$, và $L$ này là hằng số tốt nhất.
3. Chứng minh rằng $\ell$ không lồi mạnh. Các hằng số $\mu$ và $L$ của $\ell(x) + \frac{\lambda}{2} \lVert x \rVert^2$ là gì?
:::

::: exercise exr:cvxf-self-conjugate {level=2}
Cho $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ chính thường với $f^* = f$. Chứng minh rằng $f(x) = \frac12 \lVert x \rVert^2$. Trước hết dùng @eq:cvxf-fenchel-young với $y = x$. Sau đó chứng minh rằng $g \le h$ kéo theo $h^* \le g^*$.
:::

::: exercise exr:cvxf-norm-conjugate {level=2}
Cho $\lVert \cdot \rVert$ là một chuẩn trên $\mathbb{R}^n$ với chuẩn đối ngẫu $\lVert y \rVert_* = \sup_{\lVert x \rVert \le 1} \langle y, x \rangle$.

1. Chứng minh rằng liên hợp của $\lVert \cdot \rVert$ bằng $0$ khi $\lVert y \rVert_* \le 1$ và bằng $+\infty$ trong trường hợp còn lại.
2. Chứng minh rằng chuẩn đối ngẫu của $\lVert \cdot \rVert_1$ là $\lVert \cdot \rVert_\infty$, và chuẩn Euclid là chuẩn đối ngẫu của chính nó.
3. Tìm liên hợp của $\frac12 \lVert x \rVert_1^2$.
:::

::: exercise exr:cvxf-subdifferential-sum {level=2}
Cho $f_1, f_2$ lồi và hữu hạn trên $\mathbb{R}^n$. Chứng minh các bao hàm $\partial f_1(x) + \partial f_2(x) \subseteq \partial (f_1 + f_2)(x)$, $A^{\mathsf T} \partial \phi(Ax + b) \subseteq \partial h(x)$ với $h(x) = \phi(Ax + b)$ và $\phi$ như trong quy tắc 4, và, khi $f_1(x) = f_2(x)$, bao hàm thức: bao lồi của $\partial f_1(x) \cup \partial f_2(x)$ nằm trong $\partial \max(f_1, f_2)(x)$.
:::

::: exercise exr:cvxf-linear-fractional {level=2}
Cho $P = \{ x : Gx \le h \}$ là một tập đa diện bị chặn với $c^{\mathsf T} x + d > 0$ trên $P$. Xét bài toán cực tiểu hóa $(a^{\mathsf T} x + b) / (c^{\mathsf T} x + d)$ trên $P$. Đặt $s = 1 / (c^{\mathsf T} x + d)$ và $z = s x$. Chứng minh rằng bài toán tương đương với bài toán quy hoạch tuyến tính
$$ \text{cực tiểu hóa } a^{\mathsf T} z + b s \quad \text{với ràng buộc } Gz \le h s , \ c^{\mathsf T} z + d s = 1 , \ s \ge 0 . $$
:::

::: exercise exr:cvxf-legendre-compute {level=2 compute=true}
Dùng `Conjugate` của gói `examples/C4/convfn`.

1. Lấy mẫu $f(x) = \frac13 \lvert x \rvert^3$ trên lưới $-3, -2.99, \dots, 3$ và tính liên hợp của nó tại các độ dốc $-4, -3.99, \dots, 4$. So sánh nó với $\frac23 \lvert y \rvert^{3/2}$. Sai số lớn nhất ở đâu, và vì sao?
2. Tính song liên hợp của các mẫu của $\cos x$ trên $[0, 4\pi]$, và vẽ nó cùng với $\cos x$. Hai hàm trùng nhau trên những khoảng nào?
:::

::: exercise exr:cvxf-lean-convex {level=2 lean=true}
Mathlib viết `ConvexOn ℝ s f` cho một hàm `f` lồi trên tập `s`. Hãy chứng minh rằng $x^2 + \lvert x \rvert$ lồi trên $\mathbb{R}$. Dùng `Even.convexOn_pow` cho $x^2$, `convexOn_univ_norm` cho $\lVert x \rVert = \lvert x \rvert$, và `ConvexOn.add` cho tổng.

```lean
import Mathlib

theorem convexOn_sq_add_norm :
    ConvexOn ℝ Set.univ (fun x : ℝ => x ^ 2 + ‖x‖) := by
  sorry
```
:::

::: lean exr:cvxf-lean-convex
:::

::: exercise exr:cvxf-first-order-proof {level=3}
Chứng minh phần 2 của @thm:cvxf-first-order. Cho $f$ khả vi trên một tập lồi mở $C$.

1. Cho bất đẳng thức @eq:cvxf-first-order là ngặt với $x \ne y$. Cho $x \ne y$, $0 < t < 1$ và $z = (1 - t) x + t y$. Áp dụng bất đẳng thức ngặt tại $z$ cho các điểm $x$ và $y$, rồi cộng hai kết quả với các trọng số $1 - t$ và $t$. Kết luận rằng $f$ lồi ngặt.
2. Cho $f$ lồi ngặt và $x \ne y$. Áp dụng phần 1 của định lý tại $x$ cho trung điểm $m$ của $x$ và $y$, và so sánh với $f(m) < \frac12 f(x) + \frac12 f(y)$.
3. Hàm $x^4$ lồi ngặt với $f''(0) = 0$. Kiểm tra phần 2 cho nó tại $x = 0$, và nói vì sao phép thử bằng ma trận Hesse của @prop:cvxf-hessian-test không có chiều ngược lại cho tính lồi ngặt.
:::

::: exercise exr:cvxf-continuity-proof {level=3}
Chứng minh @thm:cvxf-continuity theo ba bước nêu sau nó. Ở bước 1, chọn $\delta$ sao cho các đỉnh $x \pm \delta e_i$ nằm trong phần trong của $\operatorname{dom} f$. Sau đó dùng đa diện chéo với các đỉnh này, đa diện chứa quả cầu $B(x, \delta / \sqrt{n})$, cùng tính chất rằng mỗi điểm của nó là một tổ hợp lồi của các đỉnh. Ở bước 3, với $y, z \in B(x, r)$ và $y \ne z$, đặt $w = z + r (z - y) / \lVert z - y \rVert$, và viết $z$ thành một tổ hợp lồi của $y$ và $w$.
:::

::: exercise exr:cvxf-cocoercive-proof {level=3}
Chứng minh @prop:cvxf-cocoercive theo ý tưởng nêu sau nó.

1. Chứng minh rằng $g(z) = f(z) - \langle \nabla f(x), z \rangle$ lồi và L-trơn và có cực tiểu tại $z = x$.
2. Áp dụng @eq:cvxf-sufficient-decrease cho $g$ tại $y$ để được $f(x) \le f(y) - \langle \nabla f(x), y - x \rangle - \frac{1}{2L} \lVert \nabla f(y) - \nabla f(x) \rVert^2$.
3. Đổi chỗ $x$ và $y$ rồi cộng lại.
:::

::: exercise exr:cvxf-fenchel-history {level=4 source=fenchel1949}
Bài báo năm 1949 của Fenchel định nghĩa liên hợp của một hàm lồi như trong @def:cvxf-conjugate. Trước đó, cơ học dùng phép biến đổi Legendre: với một hàm $f$ thuộc lớp $C^2$ trên $\mathbb{R}$ với $f'' > 0$ và $f'$ là toàn ánh lên $\mathbb{R}$, phép biến đổi là $g(y) = x y - f(x)$, trong đó $f'(x) = y$.

1. Chứng minh rằng $g = f^*$, rằng $g' = (f')^{-1}$, và rằng phép biến đổi Legendre của $g$ là $f$.
2. Cho $L(v) = \frac12 m v^2$ là hàm Lagrange của một hạt tự do có khối lượng $m$. Tìm phép biến đổi Legendre $H(p)$ của nó, tức năng lượng theo động lượng $p$.
:::
