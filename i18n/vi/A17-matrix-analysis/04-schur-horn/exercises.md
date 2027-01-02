---
title: Bài tập
source: content/A17-matrix-analysis/04-schur-horn/exercises.md
source_hash: "93f5897b"
translator: agent
reviewed_by: ""
---

::: exercise exr:shor-three-three-zero {level=1}
$(3, 3, 0)$ có phải là đường chéo của một ma trận đối xứng thực với các trị riêng $4, 2, 0$ không? Nếu phải, hãy tìm một ma trận như vậy.
:::

::: exercise exr:shor-two-by-two {level=1}
Tìm mọi ma trận đối xứng thực cỡ $2 \times 2$ có đường chéo $(4, 4)$ và các trị riêng $7$ và $1$. Sau đó tìm mọi ma trận Hermite phức như vậy.
:::

::: exercise exr:shor-pinch-three {level=1}
Cho $A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$. Tìm phép giữ khối chéo $\mathcal{C}(A)$ với các khối cỡ $2$ và $1$. Viết nó thành một trung bình của hai liên hợp unita của $A$, và kiểm tra rằng $\lambda(\mathcal{C}(A)) \prec \lambda(A)$.
:::

::: exercise exr:shor-bounds-diag {level=1}
Cho $A = \operatorname{diag}(3, 1, 0)$, và cho $B$ là ma trận chéo với các phần tử $2, 1, 0$ theo một thứ tự nào đó. Tìm $\lambda(A + B)$ với mỗi thứ tự trong sáu thứ tự. So sánh sáu danh sách với hai cận của @cor:shor-lidskii-bounds.
:::

::: exercise exr:shor-hadamard {level=2}
Cho $A$ nửa xác định dương. Chứng minh bất đẳng thức Hadamard $\det A \le a_{11}a_{22} \cdots a_{nn}$. Dùng @thm:shor-schur và hàm lồi $-\log$ trên $(0, \infty)$, và xét riêng trường hợp $\det A = 0$.
:::

::: exercise exr:shor-diag-equals {level=2}
Cho $A \in H_n$. Chứng minh rằng đường chéo của $A$ là một danh sách các trị riêng của $A$ theo một thứ tự nào đó khi và chỉ khi $A$ là ma trận chéo.
:::

::: exercise exr:shor-unistochastic-three {level=2}
1. Chứng minh rằng ma trận ngẫu nhiên kép $\frac12 \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$ không phải là ngẫu nhiên unita.
2. Chứng minh rằng $\frac13 \mathbf{1}\mathbf{1}^T$ là ngẫu nhiên unita. Dùng $U = \frac{1}{\sqrt 3}(\omega^{(j - 1)(l - 1)})_{j, l}$ với $\omega = e^{2\pi i/3}$.
3. Chứng minh rằng không có ma trận trực giao thực $Q$ cỡ $3 \times 3$ nào có $q_{jl}^2 = 1/3$ với mọi $j, l$.
:::

::: exercise exr:shor-trace-exp {level=2}
Chứng minh rằng $A \mapsto \operatorname{tr} e^A$ là lồi trên $H_n$, rằng $\operatorname{tr} e^A \ge e^{a_{11}} + \dots + e^{a_{nn}}$, và rằng $\operatorname{tr} e^A \ge n e^{(\operatorname{tr} A)/n}$.
:::

::: exercise exr:shor-l1-bound {level=2}
Cho $A, B \in H_n$. Chứng minh rằng
$$ \sum_{i = 1}^n |\lambda_i(A) - \lambda_i(B)| \le \sum_{i = 1}^n \sigma_i(A - B) . $$
:::

::: exercise exr:shor-frames {level=2}
Cho $1 \le k \le n$ và $a_1, \dots, a_n \ge 0$. Chứng minh rằng có các vectơ $v_1, \dots, v_n \in \mathbb{C}^k$ với $\|v_i\| = a_i$ và $\sum_i v_iv_i^* = I_k$ khi và chỉ khi $a_i \le 1$ với mỗi $i$ và $a_1^2 + \dots + a_n^2 = k$. Dùng ma trận $V$ cỡ $k \times n$ có các cột $v_i$ và @cor:shor-projection.
:::

::: exercise exr:shor-lean-diagonal {level=2 lean=true}
Chứng minh trong Lean, với `Matrix.IsHermitian` của Mathlib, rằng mỗi phần tử chéo của một ma trận Hermite phức có phần ảo bằng $0$.
:::

::: exercise exr:shor-unitary-diagonal {level=3}
Chứng minh rằng $(d_1, d_2) \in \mathbb{C}^2$ là đường chéo của một ma trận unita cỡ $2 \times 2$ khi và chỉ khi $|d_1| = |d_2| \le 1$.
:::

::: exercise exr:shor-rank-one-sum {level=3}
Cho $n \ge 2$ và $\alpha \ge \beta > 0$. Cho $A, B \in H_n$ với $\lambda(A) = (\alpha, 0, \dots, 0)$ và $\lambda(B) = (\beta, 0, \dots, 0)$. Vậy mỗi ma trận $A$ và $B$ có hai trị riêng phân biệt, và trị riêng $0$ có bội $n - 1$. Chứng minh rằng các danh sách có thể có $\lambda(A + B)$ chính là các danh sách $(\gamma, \alpha + \beta - \gamma, 0, \dots, 0)$ với $\alpha \le \gamma \le \alpha + \beta$. Biểu diễn $\gamma$ theo $c = |\langle u, v \rangle|$, trong đó $A = \alpha uu^*$ và $B = \beta vv^*$ với các vectơ đơn vị $u$ và $v$.
:::

::: exercise exr:shor-equality {level=3}
Cho $A, B \in H_n$ với $\lambda(A + B) = \lambda(A) + \lambda(B)$. Chứng minh rằng có một cơ sở trực chuẩn $u_1, \dots, u_n$ với $Au_i = \lambda_i(A)u_i$ và $Bu_i = \lambda_i(B)u_i$ với mỗi $i$. Suy ra rằng $AB = BA$. Chứng minh của bạn phải cho phép các trị riêng lặp lại.
:::

::: exercise exr:shor-horn-three {level=4}
Bài tập này chứng minh định lý Horn với $n = 3$ theo từng lát cắt, dùng @lem:shor-rotation nhưng không dùng @thm:shor-horn. Cho $\lambda_1 \ge \lambda_2 \ge \lambda_3$. Cho $D$ là tập các đường chéo của các ma trận đối xứng thực có các trị riêng này. Cho $M$ là tập các danh sách $x \in \mathbb{R}^3$ với $x \prec \lambda$.

1. Chỉ ra rằng $x \in M$ khi và chỉ khi $\lambda_3 \le x_i \le \lambda_1$ với mỗi $i$ và $x_1 + x_2 + x_3 = \lambda_1 + \lambda_2 + \lambda_3$.
2. Cho $\lambda_2 \le s \le \lambda_1$. Bắt đầu với $\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$, dùng một phép quay $R_{12}(\theta)$ rồi một phép quay $R_{23}(\phi)$, và chỉ ra rằng $D$ chứa mỗi danh sách $(s, t, \lambda_1 + \lambda_2 + \lambda_3 - s - t)$ với $\lambda_3 \le t \le \lambda_1 + \lambda_2 - s$.
3. Cho $\lambda_3 \le s \le \lambda_2$. Bắt đầu với $\operatorname{diag}(\lambda_2, \lambda_1, \lambda_3)$, dùng $R_{13}(\theta)$ rồi $R_{23}(\phi)$, và chỉ ra rằng $D$ chứa mỗi danh sách như vậy với $\lambda_2 + \lambda_3 - s \le t \le \lambda_1$.
4. Chỉ ra bằng phần 1 rằng mỗi $x \in M$ nằm trong một trong các tập của phần 2 và phần 3. Kết luận bằng @thm:shor-schur rằng $D = M$, và rằng $D$ là lồi.
:::

## Cùng trao đổi

- Với @fig:shor-rotation, hãy giải thích cho một người bạn vì sao một phép quay của $\operatorname{diag}(3, 1, 0)$ không thể cho đường chéo $(4/3, 4/3, 4/3)$.
- Trong chứng minh của Li và Mathias, điều gì sai nếu ta bỏ qua phép dịch và lấy ngay phần dương của $A - B$?
- Dự án nhỏ: với `examples/A17/schurhorn`, dựng các ma trận đối xứng thực với các đường chéo ngẫu nhiên $d \prec \lambda$, đếm các phép quay, và so sánh số phép quay với $n - 1$.
