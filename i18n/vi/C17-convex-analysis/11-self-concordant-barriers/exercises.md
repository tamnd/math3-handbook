---
title: "Bài tập"
source: content/C17-convex-analysis/11-self-concordant-barriers/exercises.md
source_hash: "6f4b1770"
translator: agent
reviewed_by: ""
---

::: exercise exr:scbr-dikin-interval {level=1}
Tìm khoảng Dikin $W(\frac14)$ của $\phi(x) = -\log x - \log(1 - x)$ trên $(0, 1)$. Kiểm tra rằng nó nằm trong $(0, 1)$, và so sánh các đầu mút của nó với $0$ và $\frac12$.
:::

::: exercise exr:scbr-decrement {level=1}
Cho $c \in \mathbb{R}$ và $\phi(x) = c x - \log x$ trên $(0, \infty)$. Chứng minh rằng $\lambda(x) = \lvert c x - 1 \rvert$. Với những $c$ nào thì $\phi$ có điểm cực tiểu? Kiểm tra @prop:scbr-minimum trong cả hai trường hợp.
:::

::: exercise exr:scbr-inverse {level=1}
Tính $\lvert \phi''' \rvert / (\phi'')^{3/2}$ với $\phi(x) = 1/x$ trên $(0, \infty)$. Hàm $\phi$ có tự tương hợp không? Có $a > 0$ nào để $a \phi$ tự tương hợp không?
:::

::: exercise exr:scbr-box {level=1}
Cho $a_i < b_i$ và $\phi(x) = -\sum_{i=1}^n \big( \log(x_i - a_i) + \log(b_i - x_i) \big)$ trên hộp $\prod_i (a_i, b_i)$.

1. Chứng minh bằng @prop:scbr-barrier-rules rằng $\phi$ là một $2n$-hàm chắn.
2. Chứng minh rằng $\phi$ là một $n$-hàm chắn, và [[barrier-parameter|tham số của hàm chắn]] này là $n$.
:::

::: exercise exr:scbr-psd-identity {level=1}
Cho $\phi(X) = -\log \det X$ trên các ma trận xác định dương trong $\mathbb{S}^2$, với tích vết. Dùng $\phi'(X) = -X^{-1}$ và $\phi''(X)[H] = X^{-1} H X^{-1}$. Với $X = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, tính $\phi'(X)$ và $\phi''(X)[X]$, và kiểm tra các đồng nhất thức của @prop:scbr-homogeneous với $\nu = 2$.
:::

::: exercise exr:scbr-sum-rule {level=2}
Chứng minh các điều sau mà không dùng @prop:ipm-self-concordant-calculus.

1. Nếu $\phi_1$ và $\phi_2$ tự tương hợp trên $Q$ thì $\phi_1 + \phi_2$ cũng vậy. Dùng $s^{3/2} + t^{3/2} \le (s + t)^{3/2}$ với $s, t \ge 0$.
2. Nếu $\phi$ tự tương hợp và $a \ge 1$ thì $a \phi$ tự tương hợp.
3. Với $0 < a < 1$, hàm $-a \log x$ không tự tương hợp.
:::

::: exercise exr:scbr-epi-log {level=2 source=nemirovski1996}
Chứng minh bằng @lem:scbr-hypograph rằng $\phi(u, t) = -\log(t + \log u) - \log u$ là một $2$-hàm chắn trên tập trên đồ thị $\{ (u, t) : u > 0 , \ t > -\log u \}$.
:::

::: exercise exr:scbr-epi-entropy {level=2 source=nemirovski1996}
Chứng minh rằng $\phi(x, t) = -\log(t - x \log x) - \log x$ là một $2$-hàm chắn trên tập trên đồ thị $\{ (x, t) : x > 0 , \ t > x \log x \}$.
:::

::: exercise exr:scbr-twice {level=2}
Mô tả hình vuông $(0, 1)^2$ bằng năm hàng $x_1 > 0$, $x_1 < 1$, $x_1 < 1$, $x_2 > 0$, $x_2 < 1$, để một hàng xuất hiện hai lần. Tìm [[analytic-centre|tâm giải tích]] của hàm chắn lôgarit của các hàng này, và tham số của nó theo @prop:scbr-barrier-rules.
:::

::: exercise exr:scbr-random-polygon {level=2 compute=true}
Với $m = 12$, cho $\theta_i = 2\pi(i + u_i)/m$ với các $u_i$ độc lập, phân phối đều trong $[0, 1)$, và cho $Q = \{ x \in \mathbb{R}^2 : \langle a_i, x \rangle < 1 \}$ với $a_i = (\cos \theta_i, \sin \theta_i)$.

1. Vì sao $Q$ bị chặn, và vì sao $0 \in Q$?
2. Viết một chương trình cho phương pháp Newton tắt dần của @sec:scbr-newton trên $\phi(x) = -\sum_i \log(1 - \langle a_i, x \rangle)$, bắt đầu từ $x_0 = 0$. In ra $\lambda(x_k)$ cho tới khi nó nhỏ hơn $10^{-10}$.
3. Kiểm tra rằng một khi $\lambda < \frac14$, mỗi bước gần như bình phương $\lambda$, như @thm:scbr-newton dự đoán.
:::

::: exercise exr:scbr-logdet-conjugate {level=2}
Chứng minh rằng [[conjugate-barrier|hàm chắn liên hợp]] của $\phi(X) = -\log \det X$ trên $\operatorname{int} \mathbb{S}^n_+$ là $\phi_*(S) = -\log \det S - n$. Kiểm tra đồng nhất thức $-\phi'(X) = X^{-1}$ và ánh xạ ngược của @thm:scbr-conjugate.
:::

::: exercise exr:scbr-geomean {level=2}
Cho $0 < \alpha < 1$ và $f(y, z) = y^\alpha z^{1 - \alpha}$ trên $U = \{ y, z > 0 \}$. Với một hướng $(b, c)$, đặt $p = b/y$ và $q = c/z$.

1. Chứng minh rằng $D^2 f[h, h] = -\alpha(1 - \alpha)(p - q)^2 f$ và $D^3 f[h, h, h] = \alpha(1 - \alpha)(p - q)^2 \big( (2 - \alpha) p + (1 + \alpha) q \big) f$.
2. Suy ra bằng @lem:scbr-hypograph rằng $-\log(y^\alpha z^{1 - \alpha} - x) - \log y - \log z$ là một $3$-hàm chắn trên $\{ (x, y, z) : y, z > 0 , \ x < y^\alpha z^{1 - \alpha} \}$, và tham số của nó là $3$.
:::

::: exercise exr:scbr-ball {level=2}
Chứng minh rằng $\phi(x) = -\log(1 - \lVert x \rVert^2)$ là một $1$-hàm chắn trên quả cầu đơn vị mở của $\mathbb{R}^n$. Tổng quát hơn, chứng minh điều này cho $-\log f$, trong đó $f$ là một hàm bậc hai lõm và miền xác định là $\{ f > 0 \}$.
:::

::: exercise exr:scbr-kernel {level=3}
Cho $\phi$ tự tương hợp trên $Q$, cho $x \in Q$, và cho $\phi''(x) v = 0$.

1. Chứng minh rằng $\phi''(y) v = 0$ với mọi $y \in Q$. Dùng @eq:scbr-three dọc theo đoạn thẳng từ $x$ tới $y$.
2. Chứng minh rằng $t \mapsto \phi(y + t v)$ là afin, và $y + t v \in Q$ với mọi $t \in \mathbb{R}$ nếu $\phi$ đóng.
3. Chứng minh bằng $\phi(x) = -\log x_1 + x_2$ trên $\{ x_1 > 0 \}$ rằng $\phi$ không nhất thiết là hằng dọc theo $v$.
:::

::: exercise exr:scbr-symmetric {level=3}
Cho $a_1, \dots, a_m$ sinh ra $\mathbb{R}^n$, $Q = \{ x : \lvert \langle a_i, x \rangle \rvert < 1 \text{ với mọi } i \}$ và $\phi(x) = -\sum_i \log(1 - \langle a_i, x \rangle^2)$.

1. Chứng minh rằng $\phi$ là một $2m$-hàm chắn có tâm giải tích là $0$.
2. Chứng minh rằng $Q \subseteq W(0, \sqrt{2m})$, và bao hàm này là chặt với khối lập phương, khi $a_i = e_i$.
3. Một tập đối xứng không phải lúc nào cũng nằm trong $W(0, \sqrt\nu)$. Cho $\psi(t) = -\log(1 - t^2) + 100 t^2$ trên $(-1, 1)$, với tham số của hàm chắn $\nu$. Chứng minh rằng $\psi'^2 < 202 \psi''$, nên $\nu < 202 = \psi''(0)$, và suy ra $(-1, 1) \not\subseteq W(0, \sqrt\nu)$.
:::

::: exercise exr:scbr-products {level=3}
Cho $K, K_1, K_2$ là các nón chính thường, và $\phi_K$ như trong @eq:scbr-laplace.

1. Chứng minh rằng $\phi_{K_1 \times K_2}(x_1, x_2) = \phi_{K_1}(x_1) + \phi_{K_2}(x_2)$.
2. Cho $A$ khả nghịch. Chứng minh rằng $(A K)^* = A^{-\mathsf T} K^*$ và $\phi_{A K}(A x) = \phi_K(x) - \log \lvert \det A \rvert$.
3. Suy ra $\phi_{\mathbb{R}^n_+}$ từ $\phi_{\mathbb{R}_+}$, và chứng minh rằng $\phi_K(A x) = \phi_K(x) - \log \lvert \det A \rvert$ mỗi khi $A K = K$.
:::

::: exercise exr:scbr-homogeneous-cone {level=3}
Một nón chính thường $K$ là *thuần nhất* nếu với mọi $x, y \in \operatorname{int} K$ có một ánh xạ tuyến tính khả nghịch $A$ với $A K = K$ và $A x = y$. Chứng minh rằng khi đó $\phi_K(x) - \frac12 \log \det \phi_K''(x)$ là hằng trên $\operatorname{int} K$. Kiểm tra điều này cho $\mathbb{R}^n_+$.
:::

::: exercise exr:scbr-lean-hessian {level=2 lean=true}
Chứng minh của @thm:scbr-dikin bắt đầu từ một sự kiện cho hàm một biến: nếu $\psi > 0$ và $\lvert \psi' \rvert \le 2 \psi^{3/2}$, thì $u = \psi^{-1/2}$ có $\lvert u' \rvert \le 1$. Hãy chứng minh các cận suy ra từ đó trong Lean.

```lean
import Mathlib

theorem scbr_hessian_compare (ψ ψ' : ℝ → ℝ) (hpos : ∀ t, 0 < ψ t)
    (hd : ∀ t, HasDerivAt ψ (ψ' t) t)
    (hb : ∀ t, |ψ' t| ≤ 2 * ψ t * Real.sqrt (ψ t)) (t : ℝ) (ht : 0 ≤ t) :
    1 / Real.sqrt (ψ t) ≤ 1 / Real.sqrt (ψ 0) + t ∧
      1 / Real.sqrt (ψ 0) - t ≤ 1 / Real.sqrt (ψ t) := by
  sorry
```
:::

## Cùng trao đổi

- Hàm chắn lôgarit của một đa diện lồi có tham số đếm số hàng, còn hàm chắn của @sec:scbr-entropic có tham số đếm số chiều. Bạn sẽ dùng hàm nào cho một đa diện lồi có một triệu hàng trong $\mathbb{R}^{10}$, và vì sao?
- Tâm giải tích phụ thuộc vào cách mô tả một tập, còn [[universal-barrier|hàm chắn phổ dụng]] chỉ phụ thuộc vào chính tập đó. Sự phụ thuộc vào cách mô tả có phải là một khuyết điểm không?
- Hằng số $2$ trong tính tự tương hợp và hằng số $2$ trong @lem:scbr-third-moment đạt được bởi cùng một hàm, $-\log x$. Đây có phải là một sự trùng hợp không?
- Một hàm chắn có ích gì nếu không ai tính được gradient của nó?
