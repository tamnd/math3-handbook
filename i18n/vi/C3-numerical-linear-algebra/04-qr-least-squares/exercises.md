---
title: Bài tập
source: content/C3-numerical-linear-algebra/04-qr-least-squares/exercises.md
source_hash: "774de3c8"
translator: agent
reviewed_by: ""
---

::: exercise exr:qrl-house-34 {level=1}
Dùng quy tắc chọn dấu của @sec:qrl-householder.

1. Với $x = (3, 4)$, tìm $\alpha$, vectơ $v$ với $v_1 = 1$, và $\beta$. Kiểm tra rằng $(I - \beta v v^{\mathsf T}) x = \alpha e_1$.
2. Làm tương tự với $x = (-3, 4)$.
:::

::: exercise exr:qrl-givens-34 {level=1}
1. Chứng minh rằng phép quay với $c = \tfrac35$ và $s = \tfrac45$ đưa $(3, 4)$ tới $(5, 0)$.
2. Theo dõi @alg:qrl-givens với $(a, b) = (3, 4)$ và với $(a, b) = (4, 3)$. Nhánh nào chạy trong mỗi trường hợp?
3. Tìm phép quay đưa $(3, 4)$ tới $(0, 5)$, tức là làm phần tử đầu bằng 0.
:::

::: exercise exr:qrl-cost-2n {level=1}
Cho $m = 2n$.

1. Dùng @prop:qrl-householder-cost để đếm số flop của QR Householder khi chỉ tính $R$, và khi tính $R$ cùng $n$ cột đầu của $Q$.
2. Đếm số flop của hệ phương trình chuẩn: $A^{\mathsf T} A$ (dùng tính đối xứng), $A^{\mathsf T} b$ và Cholesky. Cách nào rẻ hơn?
:::

::: exercise exr:qrl-pivot-hand {level=1}
Cho $A$ có các cột $a_1 = (1, 0, 0)$ và $a_2 = (2, 2, 1)$.

1. Chọn trụ theo cột lấy cột nào trước?
2. Tính $\lvert r_{11} \rvert$, $\lvert r_{12} \rvert$ và $\lvert r_{22} \rvert$ của $A \Pi = Q R$, bằng Gram-Schmidt trên các cột đã hoán vị.
3. Kiểm tra @eq:qrl-pivot-decreasing, và kiểm tra rằng $\lvert r_{11} r_{22} \rvert$ bằng diện tích của hình bình hành căng bởi $a_1$ và $a_2$.
:::

::: exercise exr:qrl-reflection-product {level=2}
1. Chứng minh rằng một phép phản xạ Householder $H = I - 2 v v^{\mathsf T}/(v^{\mathsf T} v)$ có trị riêng $-1$ một lần và trị riêng $1$ với bội $m - 1$. Suy ra $\det H = -1$.
2. Chứng minh rằng một tích của $k$ phép phản xạ là ma trận trực giao có định thức $(-1)^{k}$.
3. QR Householder của một ma trận vuông cấp $n$ dùng $n - 1$ hoặc $n$ phép phản xạ. Điều này cho biết gì về dấu của $\det A$ theo đường chéo của $R$?
:::

::: exercise exr:qrl-cgs-mgs-same {level=2}
Chứng minh rằng, trong số học chính xác, @alg:qrl-cgs và @alg:qrl-mgs tính ra cùng $Q$ và $R$. Dùng quy nạp theo $j$, và chứng minh rằng trong @alg:qrl-mgs, vectơ $w$ trước phép trừ $q_i$ là $a_j - \sum_{l < i} r_{lj} q_l$.
:::

::: exercise exr:qrl-augmented-nonsingular {level=2}
Cho $A \in \mathbb{R}^{m \times n}$ và $\alpha > 0$. Không dùng SVD, chứng minh rằng $K_\alpha$ của @eq:qrl-augmented khả nghịch khi và chỉ khi $A$ có hạng cột đầy đủ. Giả sử $K_\alpha (y, z) = 0$, và lấy tích vô hướng của hàng khối thứ nhất với $y$.
:::

::: exercise exr:qrl-padded-two {level=2}
Cho $A$ có các cột $a_1 = (3, 4)$ và $a_2 = (2, 1)$.

1. Chạy @alg:qrl-mgs trên $A$.
2. Chạy @alg:qrl-householder-qr trên ma trận cỡ $4 \times 2$ @eq:qrl-padded bằng tay. Kiểm tra rằng $\beta_1 = \beta_2 = 1$, rằng $v_k = (e_k, q_k)$, và rằng thừa số tam giác là $-R$.
:::

::: exercise exr:qrl-hessenberg-rq {level=2}
Cho $H$ là ma trận Hessenberg trên cấp $n$, và cho $H = Q R$ là phân tích của nó bằng các phép quay, @eq:qrl-hessenberg-qr.

1. Chứng minh rằng $R G_1^{\mathsf T}$ có phần tử khác 0 dưới đường chéo chỉ ở vị trí $(2, 1)$.
2. Chứng minh bằng quy nạp rằng $R Q = R G_1^{\mathsf T} \cdots G_{n - 1}^{\mathsf T}$ là ma trận Hessenberg trên.
3. Chứng minh rằng $R Q = Q^{\mathsf T} H Q$, nên $R Q$ có các trị riêng của $H$.
:::

::: exercise exr:qrl-lean-rotation {level=2 lean=true}
Chứng minh trong Lean rằng một ma trận cấp 2 với các hàng $(c, -s)$ và $(s, c)$ và $c^{2} + s^{2} = 1$ là ma trận trực giao. `Matrix.mem_orthogonalGroup_iff` biến điều kiện thuộc nhóm thành $A A^{\mathsf T} = I$, và `Matrix.mul_fin_two` viết tích ra theo từng phần tử.

```lean
import Mathlib

theorem rotation_mem_orthogonalGroup (c s : ℝ) (h : c ^ 2 + s ^ 2 = 1) :
    !![c, -s; s, c] ∈ Matrix.orthogonalGroup (Fin 2) ℝ := by
  sorry
```
:::

::: lean exr:qrl-lean-rotation
:::

::: exercise exr:qrl-wy-two {level=2}
Cho $H_1 = I - \beta_1 v_1 v_1^{\mathsf T}$ và $H_2 = I - \beta_2 v_2 v_2^{\mathsf T}$.

1. Khai triển $H_1 H_2$ và tìm $T$ với $H_1 H_2 = I - Y T Y^{\mathsf T}$ cho $Y = [v_1 \; v_2]$. So sánh với @eq:qrl-wy.
2. Với $m = 3$, $v_1 = (1, 1, 0)$ và $v_2 = (0, 1, 1)$, cùng $\beta_1 = \beta_2 = 1$, hãy tính $T$ và kiểm tra công thức trên vectơ $e_1$.
:::

::: exercise exr:qrl-rotation-error {level=3}
Cho $c$ và $s$ là các số dấu phẩy động với $c^{2} + s^{2} = 1$ chính xác, và cho $\hat{y}$ là giá trị được tính của $G x$ với $x \in \mathbb{R}^{2}$, trong đó $y_1 = c x_1 + s x_2$ và $y_2 = -s x_1 + c x_2$.

1. Dùng @eq:bks-model để chứng minh $\lvert \hat{y}_i - y_i \rvert \le \gamma_2 (\lvert c \rvert \lvert x_1 \rvert + \lvert s \rvert \lvert x_2 \rvert)$ với $i = 1, 2$.
2. Suy ra $\hat{y} = G x + f$ với $\lVert f \rVert_2 \le \sqrt{2} \gamma_2 \lVert x \rVert_2$. Đây là dạng tương tự của @lem:qrl-apply-reflection cho một phép quay.
3. Trong thực tế, $c$ và $s$ được tính và chỉ thỏa mãn $c^{2} + s^{2} = 1$ một cách xấp xỉ. Giải thích cách thay đổi lập luận.
:::

::: exercise exr:qrl-padded-q {level=3}
Cho $q \in \mathbb{R}^{m}$ có chuẩn 1, và cho $P = I - v v^{\mathsf T}$ với $v = (1, q) \in \mathbb{R}^{1 + m}$, phép phản xạ của @thm:qrl-mgs-householder với $n = 1$.

1. Chứng minh rằng $P$ là một phép phản xạ.
2. Chứng minh rằng $P e_1 = (0, -q)$ và $P (0, z) = (-q^{\mathsf T} z, z - q q^{\mathsf T} z)$.
3. Dùng phần 2, giải thích tại sao $n$ cột đầu của thừa số trực giao của ma trận được độn là $(0, -Q)$ trong số học chính xác.
:::

::: exercise exr:qrl-kappa-squared {level=3}
Bài tập này cho thấy số hạng $\kappa^{2} \tan \theta$ của @thm:qrl-ls-perturbation có thể đạt được. Cho $0 < \varepsilon < 1$ và
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & \varepsilon \\ 0 & 0 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} . $$

1. Tìm $x$, $r$, $\kappa_2(A)$ và $\tan \theta$.
2. Cho $E$ có một phần tử khác 0 duy nhất $\delta$ ở vị trí $(3, 2)$. Tìm chính xác nghiệm bình phương tối thiểu với $A + E$.
3. Chứng minh rằng $\lVert \delta x \rVert_2 / \lVert x \rVert_2 = (\lVert E \rVert_2 / \lVert A \rVert_2) \kappa^{2} \tan \theta + O(\delta^{2})$, và so sánh với @eq:qrl-ls-first-order.
:::

::: exercise exr:qrl-augmented-scaling {level=3}
Cho $A$ có các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_n > 0$, và cho $\kappa = \sigma_1 / \sigma_n$.

1. Với $m > n$, dùng @prop:qrl-augmented để chứng minh rằng trị riêng có độ lớn nhỏ nhất của $K_\alpha$ là $\min(\alpha, \lvert \lambda_n^{-} \rvert)$, và trị riêng có độ lớn lớn nhất là $\lambda_1^{+}$.
2. Với $\alpha = \sigma_n / \sqrt{2}$, chứng minh rằng $\kappa_2(K_\alpha) = \tfrac12 + \sqrt{\tfrac14 + 2 \kappa^{2}} \le 1 + \sqrt{2} \kappa$.
3. Với $\sigma_1 = 1$ và $\alpha = 1$, chứng minh rằng $\kappa_2(K_1) \ge 1.618 \kappa^{2}$. Vậy $K_1$ có điều kiện tệ như $A^{\mathsf T} A$.
:::

::: exercise exr:qrl-kahan-singular {level=4 source=kahan1966}
Cho $K = K_n(\theta) = D U$ như trong chứng minh của @prop:qrl-kahan.

1. Chứng minh rằng phần tử $(i, j)$ của $U^{-1}$ là $c (1 + c)^{j - i - 1}$ với $j > i$.
2. Chặn mọi phần tử của $K^{-1}$ bởi $(1 + c)^{n - 1} s^{1 - n}$, và suy ra $\sigma_n(K) \ge s^{n - 1} / (n (1 + c)^{n - 1})$.
3. Cùng với @prop:qrl-kahan, chứng minh rằng $c (1 + c)^{n - 2} \le \lvert r_{nn} \rvert / \sigma_n \le n (1 + c)^{n - 1}$. Tính giá trị hai vế với $n = 50$ và $\theta = 1.2$, và so sánh với giá trị $2.0 \cdot 10^{6}$ của `TestKahan`.
:::

::: exercise exr:qrl-lauchli {level=4 source=lauchli1961}
Ma trận Läuchli cấp 3 là
$$ A = \begin{bmatrix} 1 & 1 & 1 \\ \varepsilon & 0 & 0 \\ 0 & \varepsilon & 0 \\ 0 & 0 & \varepsilon \end{bmatrix} . $$

1. Tính $A^{\mathsf T} A$ và các trị riêng của nó, và chứng minh rằng $\kappa_2(A) = \sqrt{3 + \varepsilon^{2}}/\varepsilon$.
2. Cho $\varepsilon^{2} < u$, sao cho $\operatorname{fl}(1 + \varepsilon^{2}) = 1$. Chứng minh rằng $A^{\mathsf T} A$ được tính là suy biến, nên hệ phương trình chuẩn thất bại.
3. Chạy Gram-Schmidt cổ điển và cải biên trên $A$ bằng tay. Chỉ làm tròn $\operatorname{fl}(1 + \varepsilon^{2}) = 1$, và coi mọi phép toán khác là chính xác. Chứng minh rằng phương pháp cổ điển cho $\hat{q}_2^{\mathsf T} \hat{q}_3 = \tfrac12$ và phương pháp cải biên cho $\hat{q}_2^{\mathsf T} \hat{q}_3 = 0$. Tính $\hat{q}_1^{\mathsf T} \hat{q}_2$ cho cả hai.
:::

::: exercise exr:qrl-orthogonality-compute {level=3 compute=true}
Lặp lại thí nghiệm của @fig:qrl-orthogonality.

1. Với $\kappa = 10, 10^{2}, \dots, 10^{14}$, dựng một ma trận cỡ $60 \times 12$ $A = U \Sigma V^{\mathsf T}$ với $\kappa_2(A) = \kappa$, và tính $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2$ cho @alg:qrl-cgs, @alg:qrl-mgs, @alg:qrl-cgs2 và QR Householder.
2. Khớp các độ dốc của phương pháp cổ điển và phương pháp cải biên trên thang lũy thừa của mười, và so sánh với 2 và 1.
:::

## Cùng trao đổi

- Gram-Schmidt cổ điển mất tính trực giao theo $u \kappa^{2}$, vậy mà các bộ giải Krylov vẫn dùng nó, chạy hai lần. Khi nào một phương pháp rẻ hơn hoặc song song hơn đáng với số phép tính gấp đôi?
- Số hạng $\kappa^{2} \tan \theta$ thuộc về bài toán, không thuộc về phương pháp. Nếu dữ liệu không khớp, việc tính nghiệm bình phương tối thiểu tới độ chính xác đầy đủ có nghĩa gì?
