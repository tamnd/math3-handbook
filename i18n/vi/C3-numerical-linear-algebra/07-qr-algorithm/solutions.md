---
title: Lời giải
source: content/C3-numerical-linear-algebra/07-qr-algorithm/solutions.md
source_hash: "3d2cc6b0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qra-subspace
1. Phần tử $(3, 2)$ giảm theo hệ số $0.5 / 2 = 0.25$ mỗi bước và phần tử $(2, 1)$ theo hệ số $2 / 3$.
2. $A_k = Q_k^{\mathsf T} A_{k - 1} Q_k$ với $Q_k$ trực giao, nên $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$ với $\bar Q_k = Q_1 \cdots Q_k$.
3. $2 - 2 \cos(\pi / 7) = 0.19806$ và $2 - 2 \cos(2 \pi / 7) = 0.75302$; tỉ số là $0.26303$.
:::

::: answer chk:qra-hessenberg
1. Khi đó $P_1$ là ánh xạ đồng nhất trên tọa độ 1, và nhân với nó ở bên phải không làm thay đổi cột 1 hay các số không mới của cột đó.
2. $4 n^{3} / 3 \approx 1.3 \cdot 10^{9}$ flop.
3. $h_{ij} = 0$ khi $i > j + 1$, và theo tính đối xứng $h_{ij} = h_{ji} = 0$ khi $j > i + 1$.
:::

::: answer chk:qra-step
1. $6 n^{2} = 6 \cdot 10^{6}$ flop, và $1.2 \cdot 10^{7}$ nếu tính cả $Z$.
2. Phần tử $h_{21}$ của nó bằng không; các trị riêng là 1 và 3.
3. Tại $(3, 1)$ sau $G_1$ và tại $(4, 2)$ sau $G_2$.
:::

::: answer chk:qra-shifts
1. $10^{-6}$ sau một bước và $10^{-12}$ sau hai bước.
2. Khối có các trị riêng $1 \pm \sqrt 2$, và trị riêng gần 0 hơn là $1 - \sqrt 2 = -0.414$.
3. Tỉ số 3, cho $-1, -3, -9, -27$.
:::

::: answer chk:qra-francis
1. $M e_1 = (1 + 6, 3 \cdot 5, 3 \cdot 6) = (7, 15, 18)$.
2. Tại $(5, 3)$, $(6, 3)$ và $(6, 4)$.
3. Một ma trận phân bậc có các trị riêng nhỏ ở một góc gồm các phần tử nhỏ. Một phép kiểm tra so với $\lVert H \rVert$ sẽ bỏ đi những phần tử lớn so với các phần tử lân cận, và làm hỏng các trị riêng này.
:::

::: answer chk:qra-schur
1. $1 \pm \sqrt{-2} = 1 \pm i \sqrt 2$.
2. Khối bên dưới $S$ là $Q_2^{\mathsf T} A W$, và nó bằng không khi và chỉ khi $A W$ nằm trong không gian sinh bởi $W$.
3. $C$ có các hàng $(0, 0, 6)$, $(1, 0, -11)$ và $(0, 1, 6)$. Đa thức đặc trưng của nó là $(x - 1)(x - 2)(x - 3)$.
:::

::: answer chk:qra-symmetric
1. $f(\lambda) = 1 + 0.5 / (1 - \lambda) + 0.5 / (2 - \lambda) = 0$ cho $\lambda^{2} - 4 \lambda + 3.5 = 0$, nên $\lambda = 2 \pm \sqrt{0.5}$, tức là 1.293 và 2.707. Khi đó $1 < 1.293 < 2 < 2.707 < 3$.
2. Với $m = 2$, $T_1'$ có các hàng $(a_1, b_1)$ và $(b_1, a_2 - b_2)$, $T_2'$ có các hàng $(a_3 - b_2, b_3)$ và $(b_3, a_4)$, và $v = e_2 + e_3$.
3. $4 \cdot 2^{-k} \le 10^{-12}$ đòi hỏi $k = 42$.
:::

## Bài tập

::: solution exr:qra-unshifted-2x2
Cột đầu $(2, 1)$ cho $Q$ với các hàng $(2, -1)$ và $(1, 2)$ chia cho $\sqrt 5$, và $R$ với các hàng $(\sqrt 5, 4 / \sqrt 5)$ và $(0, 3 / \sqrt 5)$. Khi đó $R Q$ có các hàng $(2.8, 0.6)$ và $(0.6, 1.2)$. Phần tử giảm theo hệ số 0.6, không phải theo $\lambda_2 / \lambda_1 = 1/3$. Phần tử đó bằng $(\lambda_1 - \lambda_2) \sin\theta \cos\theta$, và $\tan\theta$ giảm theo hệ số $1/3$, từ 1 xuống $1/3$. Hệ số này dần tới $1/3$ khi $\theta \to 0$.
:::

::: solution exr:qra-hessenberg-cost
Bước 1 có $m = 3$: $4 \cdot 3 \cdot 4 = 48$ flop từ bên trái và 48 từ bên phải. Bước 2 có $m = 2$: $4 \cdot 2 \cdot 3 = 24$ và $4 \cdot 2 \cdot 4 = 32$. Tổng 152 (chỉ cập nhật $H$; không tích lũy $Q$) nhỏ hơn $10 \cdot 64 / 3 \approx 213$, vì các số hạng bậc thấp có ảnh hưởng khi $n$ nhỏ.
:::

::: solution exr:qra-block-complex
$(a - \lambda)^{2} = b c$, nên $\lambda = a \pm i \sqrt{-b c}$.
:::

::: solution exr:qra-tridiagonal-kept
$H' = Q^{\mathsf T} T Q$ đối xứng, và là Hessenberg theo @prop:qra-step-cost. Một ma trận Hessenberg đối xứng là ma trận ba đường chéo.
:::

::: solution exr:qra-rayleigh-fails
Về mệnh đề, xem chứng minh của nó. Nếu $H$ có các hàng $(0, b)$ và $(b, 0)$ với $b \ne 0$, dịch chuyển bằng 0, và $H = (H / \lvert b \rvert) \cdot \lvert b \rvert I$ là một phân tích QR, vì $H^{2} = b^{2} I$. Khi đó $R Q = H$.
:::

::: solution exr:qra-first-column
$H e_1$ có hai phần tử khác không, và $H (H e_1)$ có ba, vì $H$ dời các phần tử khác không xuống nhiều nhất một vị trí. Điều này cho @eq:qra-first-column. Với $\sigma_2 = \bar\sigma_1$ ta có $s = 2 \operatorname{Re} \sigma_1$ và $t = \lvert \sigma_1 \rvert^{2}$, cả hai đều là số thực.
:::

::: solution exr:qra-interlace
Đa thức đặc trưng là $g(\lambda) = (d_1 + \rho z_1^{2} - \lambda)(d_2 + \rho z_2^{2} - \lambda) - \rho^{2} z_1^{2} z_2^{2}$. Khi đó $g(d_1) = \rho z_1^{2} (d_2 - d_1) > 0$ và $g(d_2) = \rho z_2^{2} (d_1 - d_2) < 0$, trong khi $g \to +\infty$ ở cả hai đầu. Vậy một nghiệm nằm trong $(d_1, d_2)$ và một nghiệm nằm trên $d_2$. Khi $\rho < 0$ các dấu đổi ngược, và $\lambda_1 < d_1 < \lambda_2 < d_2$.
:::

::: solution exr:qra-cuppen-cost
Xem chứng minh của @prop:qra-cuppen-cost. Với $r^{2}$ cho mỗi lần ghép, mức $j$ tốn $2^{j} (n / 2^{j})^{2} = n^{2} / 2^{j}$, và tổng nhỏ hơn $2 n^{2}$.
:::

::: solution exr:qra-exact-shift
Trong @eq:qra-step mỗi $r_{kk}$ với $k < n$ có độ lớn ít nhất là $\lvert h_{k + 1, k} \rvert > 0$. Vì $H - \lambda I$ suy biến, $r_{nn} = 0$, nên hàng cuối của $R Q$ bằng không và hàng cuối của $H'$ là $\lambda e_n^{\mathsf T}$.
:::

::: solution exr:qra-cyclic
Khối cuối có các hàng $(0, 0)$ và $(1, 0)$, nên $s = t = 0$ và $M = H^{2}$. Đây là một ma trận hoán vị, nên $M = M \cdot I$ là một phân tích QR. Vì $M$ giao hoán với $H$, $M^{\mathsf T} H M = H$. Kết quả không rút gọn, nên theo @thm:qra-implicit-q bước Francis cho $D H D$.
:::

::: solution exr:qra-implicit-q-proof
Xem chứng minh của định lý. Với ví dụ, lấy $Q = I$ và $V = [e_1, e_3, e_2]$. Cả hai cho các ma trận đường chéo, $\operatorname{diag}(1, 1, 2)$ và $\operatorname{diag}(1, 2, 1)$, có cùng cột đầu $e_1$. Định lý không áp dụng được, vì các kết quả là rút gọn.
:::

::: solution exr:qra-rayleigh-quadratic-proof
Xem chứng minh của định lý. Với dịch chuyển $s = h_{nn} + \eta$, hàng cuối trở thành $(\dots, h_{n, n - 1}, -\eta)$, và cùng phép tính đó cho $\lvert h'_{n, n - 1} \rvert \le \varepsilon (\varepsilon \lvert y \rvert + \lvert x \eta \rvert) / x^{2}$. Trị riêng của khối cuối gần $d = h_{nn}$ là $d + b c / (d - a) + O(\varepsilon^{2})$, nên $\eta = O(\varepsilon)$. Điều này cho $O(\varepsilon^{2})$, và $O(\varepsilon^{3})$ khi $b = c = \varepsilon$.
:::

::: solution exr:qra-real-schur-proof
Xem chứng minh của định lý. Ở mỗi giai đoạn của phép quy nạp, hãy chọn trị riêng hoặc cặp trị riêng sẽ được tách ra tiếp theo. Nó rơi vào khối đầu, nên có thể đạt được mọi thứ tự.
:::

::: solution exr:qra-secular-proof
Xem chứng minh của định lý. Về công thức, $\det (D + \rho z z^{\mathsf T} - \lambda I) = \prod_i (d_i - \lambda) + \rho \sum_j z_j^{2} \prod_{i \ne j} (d_i - \lambda)$, và nó bằng $\prod_i (\lambda_i - \lambda)$. Đặt $\lambda = d_j$.
:::

::: solution exr:qra-francis-kublanovskaya
Francis bắt đầu từ thuật toán LR của Rutishauser và thay các thừa số tam giác bằng các thừa số trực giao để có tính ổn định [@francis1961]. Bài báo thứ hai đưa ra dịch chuyển kép ẩn và thuật toán thực dụng [@francis1962]. Kublanovskaya đề xuất cùng phép phân tích đó một cách độc lập và nghiên cứu sự hội tụ của nó cho các trị riêng có môđun khác nhau [@kublanovskaya1962].
:::

::: solution exr:qra-wilkinson-global
Wilkinson theo dõi một đại lượng được xây dựng từ hai phần tử ngoài đường chéo cuối cùng, và chứng minh rằng nó giảm ở mỗi bước và dần tới không [@wilkinson1968]. Dịch chuyển Rayleigh có các điểm bất động như ma trận của @prop:qra-rayleigh-fails, nên không lập luận nào như vậy có thể áp dụng cho nó.
:::

::: solution exr:qra-laplacian
Chương trình cho các sai số $2.2 \cdot 10^{-14}$ với `Francis` sau 137 bước dịch chuyển kép, $1.0 \cdot 10^{-14}$ với `SymmetricQR` sau 210 bước, và $6.7 \cdot 10^{-16}$ với `DivideConquer`.
:::

::: solution exr:qra-lean-trace
Đưa $Q$ lên đầu bằng `Matrix.trace_mul_comm`, và dùng $Q Q^{\mathsf T} = I$, điều này suy ra từ $Q^{\mathsf T} Q = I$ với ma trận vuông.

```lean
import Mathlib

open Matrix

theorem qra_trace {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix n n ℝ) (Q : Matrix.orthogonalGroup n ℝ) :
    ((Q : Matrix n n ℝ)ᵀ * A * Q).trace = A.trace := by
  have h : (Q : Matrix n n ℝ) * (Q : Matrix n n ℝ)ᵀ = 1 := by
    have h' : (Q : Matrix n n ℝ)ᵀ * (Q : Matrix n n ℝ) = 1 := by
      simpa [Matrix.star_eq_conjTranspose] using (Matrix.mem_orthogonalGroup_iff' n ℝ).1 Q.2
    exact mul_eq_one_comm.1 h'
  rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc, h, Matrix.one_mul]
```
:::
