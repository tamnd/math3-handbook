---
title: Bài tập
source: content/A17-matrix-analysis/05-invariant-norms/exercises.md
source_hash: "10a08dc8"
translator: agent
reviewed_by: ""
---

::: exercise exr:uinv-ky-fan-small {level=1}
Tìm các chuẩn Ky Fan $\lVert \cdot \rVert_{(1)}$ và $\lVert \cdot \rVert_{(2)}$ của
$$ A = \begin{pmatrix} 1 & 0 \\ 0 & -2 \end{pmatrix} , \qquad B = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} , \qquad C = \begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix} . $$
Với những cặp nào thì một ma trận nhiều nhất bằng ma trận kia trong mọi chuẩn bất biến unita?
:::

::: exercise exr:uinv-rank-one {level=1}
Cho $A$ có hạng $1$. Chứng minh rằng $\lVert A \rVert_\Phi = \Phi(e_1)\lVert A \rVert$ với mọi hàm cỡ đối xứng $\Phi$. Tìm $\lVert A \rVert_p$ với $A = \begin{pmatrix} 3 & 0 \\ 4 & 0 \end{pmatrix}$ và mỗi $p$.
:::

::: exercise exr:uinv-dual-operator {level=1}
Cho $B = \operatorname{diag}(a, b)$ với $a$ và $b$ phức. Tìm một ma trận $A$ với $\lVert A \rVert \le 1$ và $\operatorname{tr} A^*B = |a| + |b|$. Dùng @cor:uinv-holder để chứng minh rằng $|a| + |b|$ là giá trị lớn nhất như vậy.
:::

::: exercise exr:uinv-compound-e3 {level=1}
Tìm $C_2(E)$ với
$$ E = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix} , $$
và kiểm tra rằng $\det C_2(E) = (\det E)^2$.
:::

::: exercise exr:uinv-nearest-two {level=1}
Tìm một ma trận unita gần $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ nhất trong mọi chuẩn bất biến unita, và khoảng cách của nó đến $A$ theo chuẩn Frobenius. Với một ma trận nửa xác định dương $M \ne 0$ cỡ $2 \times 2$, bạn có thể dùng $M^{1/2} = (M + \sqrt{\det M} \, I)/\sqrt{\operatorname{tr} M + 2\sqrt{\det M}}$.
:::

::: exercise exr:uinv-unitary-hull {level=2}
Chứng minh rằng tập $\{A \in M_n : \lVert A \rVert \le 1\}$ là bao lồi của các ma trận unita. Với $A = U\operatorname{diag}(s)V^*$ và $0 \le s_i \le 1$, dùng các ma trận $U\operatorname{diag}(\varepsilon)V^*$ với $\varepsilon \in \{1, -1\}^n$ và các trọng số $\prod_i (1 + \varepsilon_is_i)/2$.
:::

::: exercise exr:uinv-ky-fan-not-schatten {level=2}
Chứng minh rằng không có hằng số $c$ và không có $p \in [1, \infty]$ nào với $\lVert A \rVert_{(2)} = c\lVert A \rVert_p$ với mọi $A \in M_3$. Sau đó chỉ ra rằng mỗi chuẩn Ky Fan trên $M_2$ là một chuẩn Schatten.
:::

::: exercise exr:uinv-trace-equality {level=2}
Chứng minh rằng dấu bằng xảy ra trong @eq:uinv-trace với $B = A^*$, và với $B = A$ khi $A$ là Hermite. Chỉ ra rằng dấu bằng không xảy ra với $B = A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.
:::

::: exercise exr:uinv-three-holder {level=2}
Cho $1 \le p, q < \infty$ và $1/r = 1/p + 1/q$. Chứng minh rằng
$$ \Big( \sum_{i = 1}^n \sigma_i(AB)^r \Big)^{1/r} \le \lVert A \rVert_p \lVert B \rVert_q \qquad (A, B \in M_n) . $$
Dùng @thm:uinv-horn-product, @prop:majz-log và @lem:uinv-holder-lists với các số mũ $p/r$ và $q/r$.
:::

::: exercise exr:uinv-nearest-psd {level=2}
Cho $A \in M_n$, $H = (A + A^*)/2 = \sum_i \lambda_iu_iu_i^*$ với một cơ sở riêng trực chuẩn $u_1, \dots, u_n$, và $H_+ = \sum_i \max(\lambda_i, 0)u_iu_i^*$. Chứng minh rằng $\lVert A - H_+ \rVert_F \le \lVert A - X \rVert_F$ với mọi $X$ nửa xác định dương. Trước hết chỉ ra rằng $\lVert A - X \rVert_F^2 = \lVert H - X \rVert_F^2 + \lVert (A - A^*)/2 \rVert_F^2$.
:::

::: exercise exr:uinv-frobenius-between {level=2}
Chứng minh rằng $\lVert A \rVert_F^2 \le \lVert A \rVert_1 \lVert A \rVert$ với $A \in M_n$. Khi nào dấu bằng xảy ra?
:::

::: exercise exr:uinv-pinching-norm {level=2}
Cho $\mathcal{C}(A)$ là một phép giữ khối chéo của $A \in M_n$, như ở Chương 4. Chứng minh rằng $\lVert \mathcal{C}(A) \rVert_\Phi \le \lVert A \rVert_\Phi$ với mọi hàm cỡ đối xứng $\Phi$. Suy ra rằng $\Phi(|a_{11}|, \dots, |a_{nn}|) \le \lVert A \rVert_\Phi$.
:::

::: exercise exr:uinv-lean-diagonal {level=2 lean=true}
Chứng minh trong Lean, với Mathlib, rằng $\operatorname{diag}(d)^*\operatorname{diag}(d) = \operatorname{diag}(\bar d_1 d_1, \dots, \bar d_n d_n)$ với $d \in \mathbb{C}^n$, và rằng $\bar z z = |z|^2$ với $z \in \mathbb{C}$. Sau đó giải thích bằng lời, không dùng Lean, vì sao điều này cho $\lVert \operatorname{diag}(d) \rVert_1 = |d_1| + \dots + |d_n|$.
:::

::: exercise exr:uinv-p-less-one {level=3}
Cho $0 < p \le 1$. Chứng minh rằng $\sum_i \sigma_i(A + B)^p \le \sum_i \sigma_i(A)^p + \sum_i \sigma_i(B)^p$ với $A, B \in M_n$. Làm theo các bước sau.

1. Cho $X$ nửa xác định dương, $s > 0$, và $E$ là một phép chiếu trực giao. Chứng minh rằng $\sum_i \min(\lambda_i(X), s) \le s\operatorname{rank} E + \operatorname{tr}((I - E)X)$. Dùng @thm:wmin-ky-fan.
2. Cho $P, Q$ nửa xác định dương. Áp dụng bước 1 cho $X = P + Q$, trong đó $E$ là phép chiếu lên không gian sinh bởi các vectơ riêng của $P$ và của $Q$ có trị riêng $> s$. Suy ra rằng $g_{P + Q}(s) \le g_P(s) + g_Q(s)$, trong đó $g_X(s) = \sum_i \min(\lambda_i(X), s)$.
3. Với $0 < p < 1$ và $t \ge 0$, chứng minh rằng $t^p = p(1 - p)\int_0^\infty \min(t, s)s^{p - 2}\,ds$. Suy ra rằng $\sum_i \lambda_i(P + Q)^p \le \sum_i \lambda_i(P)^p + \sum_i \lambda_i(Q)^p$.
4. Cho $A + B = WR$ là một phân tích cực. Viết $R = W^*A + W^*B$ thành tổng của hai phần Hermite, và dùng @lem:uinv-real-part và @prop:wmin-monotone.
:::

::: exercise exr:uinv-weyl-two {level=3}
Cho $\lambda_1, \lambda_2 \in \mathbb{C}$ với $|\lambda_1| \ge |\lambda_2|$, và cho $s_1 \ge s_2 \ge 0$ với $|\lambda_1| \le s_1$ và $|\lambda_1\lambda_2| = s_1s_2$. Chứng minh rằng có một $c \ge 0$ sao cho $\begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$ có các giá trị kỳ dị $s_1$ và $s_2$. Vậy các điều kiện của @thm:uinv-weyl-majorant là các điều kiện duy nhất khi $n = 2$.
:::

::: exercise exr:uinv-scalar-distance {level=3}
Cho $A \in M_n$.

1. Chứng minh rằng $\min_{\lambda \in \mathbb{C}} \lVert A - \lambda I \rVert_F$ đạt được tại $\lambda = \operatorname{tr}A/n$, và giá trị nhỏ nhất là $(\lVert A \rVert_F^2 - |\operatorname{tr} A|^2/n)^{1/2}$.
2. Với $A = \operatorname{diag}(0, 1, 3)$, tìm giá trị nhỏ nhất của $\lVert A - \lambda I \rVert$, và so sánh điểm đạt giá trị nhỏ nhất với điểm đó ở phần 1.
3. Chứng minh rằng $\lVert A - (\operatorname{tr} A/n)I \rVert_\Phi \le 2\lVert A - \lambda I \rVert_\Phi$ với mọi $\lambda \in \mathbb{C}$ và mọi hàm cỡ đối xứng $\Phi$. Trước hết chỉ ra rằng $\lVert (\operatorname{tr} X/n)I \rVert_\Phi \le \lVert X \rVert_\Phi$.
:::

::: exercise exr:uinv-weyl-converse {level=4}
Cho $\lambda \in \mathbb{C}^n$ với $|\lambda_1| \ge \dots \ge |\lambda_n|$, và cho $\sigma_1 \ge \dots \ge \sigma_n \ge 0$ với $|\lambda| \prec_{\log} \sigma$. Chứng minh rằng có một ma trận tam giác trên với đường chéo $\lambda$ và các giá trị kỳ dị $\sigma$. Dùng quy nạp theo $n$, và làm theo các bước sau với $n \ge 2$.

1. Nếu $\lambda_1 = 0$, dùng ma trận có $\sigma_1, \dots, \sigma_{n - 1}$ ở trên đường chéo. Nếu $0 < |\lambda_1| \le \sigma_n$, chứng minh rằng mọi $|\lambda_i|$ và mọi $\sigma_i$ đều bằng nhau.
2. Trong trường hợp còn lại, cho $j$ là chỉ số lớn nhất với $\sigma_j \ge |\lambda_1|$, đặt $\mu = \sigma_j\sigma_{j + 1}/|\lambda_1|$, và chỉ ra rằng $(\lambda_2, \dots, \lambda_n)$ và $\sigma' = (\sigma_1, \dots, \sigma_{j - 1}, \mu, \sigma_{j + 2}, \dots, \sigma_n)$ thỏa mãn cùng các điều kiện đó.
3. Cho $A' = U'D'V'^*$ là ma trận mà giả thiết quy nạp cho với các danh sách này, với $D' = \operatorname{diag}(\sigma')$. Lấy $M = \begin{pmatrix} \lambda_1 & y^* \\ 0 & A' \end{pmatrix}$ với $y = cV'e_j$ và một $c \ge 0$ thích hợp, và dùng @exr:uinv-weyl-two. Số $\mu$ có thể lớn hơn $|\lambda_1|$. Trước hết chỉ ra rằng các giá trị kỳ dị của $\begin{pmatrix} a & c \\ 0 & b \end{pmatrix}$ không đổi khi bạn đổi chỗ $a$ và $b$.
:::

## Cùng trao đổi

- Với @fig:uinv-lowrank, hãy giải thích cho một người bạn vì sao xấp xỉ tốt nhất hạng $1$ là duy nhất theo chuẩn Frobenius nhưng không duy nhất theo chuẩn toán tử.
- Định lý Weyl so sánh các tích của các trị riêng với các tích của các giá trị kỳ dị. Vì sao không có bất đẳng thức riêng lẻ $|\lambda_j| \le \sigma_j$ nào đúng với $j \ge 2$? Tìm một ví dụ cỡ $2 \times 2$.
- Dự án nhỏ: với `examples/A17/norms`, tính các xấp xỉ tốt nhất hạng $k$ của các ma trận ngẫu nhiên, và kiểm tra @thm:uinv-mirsky và các chuẩn Ky Fan của các sai số.
