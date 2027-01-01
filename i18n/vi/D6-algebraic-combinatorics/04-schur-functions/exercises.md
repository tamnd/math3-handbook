---
title: "Bài tập"
source: content/D6-algebraic-combinatorics/04-schur-functions/exercises.md
source_hash: "2499b88e"
translator: agent
reviewed_by: ""
---

::: exercise exr:schf-s22-three {level=1}
Liệt kê các bảng Young có hình dạng $(2, 2)$ với các số không quá $3$, và viết $s_{22}(x_1, x_2, x_3)$ theo cơ sở đơn thức. Kiểm tra kết quả bằng định thức $h_2^2 - h_1 h_3$.
:::

::: exercise exr:schf-kostka-four {level=1}
Tính các số Kostka $K_{\lambda\mu}$ với mọi $\lambda, \mu \vdash 4$, theo thứ tự $(4), (3,1), (2,2), (2,1,1), (1^4)$. Kiểm tra rằng cột cuối cho các số $f^\lambda$ và $\sum_\lambda (f^\lambda)^2 = 24$.
:::

::: exercise exr:schf-s211-determinants {level=1}
Viết $s_{211}$ thành một định thức theo các $h_k$ và thành một định thức theo các $e_k$, rồi khai triển cả hai. Hai định thức cần có cỡ bao nhiêu?
:::

::: exercise exr:schf-s31-h2 {level=1}
Khai triển $s_{31} h_2$ theo cơ sở Schur. Kiểm tra kết quả bằng số các bảng Young chuẩn ở cả hai vế.
:::

::: exercise exr:schf-s22-ones {level=1}
Tính $s_{22}(1^4)$ theo hai cách: bằng @eq:schf-hook-content-one, và bằng định thức $h_2^2 - h_1 h_3$ tại $x_1 = \dots = x_4 = 1$.
:::

::: exercise exr:schf-one-row {level=2}
Cho $k \ge 1$. Chứng minh $s_{(k)} = h_k$ và $s_{(1^k)} = e_k$ theo ba cách: từ các bảng Young, từ @eq:schf-bialternant theo $n \ge k$ biến, và từ @thm:schf-jacobi-trudi.
:::

::: exercise exr:schf-full-column {level=2}
Cho $\lambda$ là một phân hoạch với $\ell(\lambda) = n$. Chứng minh rằng $s_\lambda(x_1, \dots, x_n) = x_1 \cdots x_n \, s_{\lambda - (1^n)}(x_1, \dots, x_n)$, trong đó $\lambda - (1^n) = (\lambda_1 - 1, \dots, \lambda_n - 1)$. Đưa ra một chứng minh bằng các bảng Young và một chứng minh bằng @eq:schf-bialternant.
:::

::: exercise exr:schf-disjoint-skew {level=2}
Cho $\mu \subseteq \lambda$, và cho $p \ge 1$ với $\lambda_{p+1} \le \mu_p$. Đặt $\lambda^\uparrow = (\lambda_1, \dots, \lambda_p)$, $\mu^\uparrow = (\mu_1, \dots, \mu_p)$, $\lambda^\downarrow = (\lambda_{p+1}, \lambda_{p+2}, \dots)$ và $\mu^\downarrow = (\mu_{p+1}, \mu_{p+2}, \dots)$. Chứng minh rằng $s_{\lambda/\mu} = s_{\lambda^\uparrow/\mu^\uparrow} \, s_{\lambda^\downarrow/\mu^\downarrow}$. Áp dụng điều này cho $(3, 1)/(1)$.
:::

::: exercise exr:schf-hooks-pieri {level=2}
Cho $a, b \ge 1$. Chứng minh rằng $h_a e_b = s_{(a, 1^b)} + s_{(a+1, 1^{b-1})}$. Suy ra $s_{(a, 1^b)} = \sum_{k=0}^{b} (-1)^k h_{a+k} e_{b-k}$.
:::

::: exercise exr:schf-staircase {level=2}
Cho $n \ge 1$ và $\delta = (n - 1, \dots, 1, 0)$. Tìm các số nội dung và các móc của các ô ở hàng $i$ của $\delta$. Sau đó chứng minh bằng @eq:schf-hook-content-one rằng $s_\delta(1^n) = 2^{n(n-1)/2}$.
:::

::: exercise exr:schf-box-compute {level=2 compute=true}
Bằng gói `schur`, so sánh `PlanePartitions(a, b, c)` với `MacMahon(a, b, c)` với $a, b, c \le 4$. Có bao nhiêu phân hoạch phẳng nằm trong các hộp $3 \times 3 \times 3$ và $4 \times 4 \times 4$? Giải thích vì sao các hệ số của mỗi đa thức tạo thành một dãy đối xứng.
:::

::: exercise exr:schf-lean-rows {level=2}
Trong Lean với Mathlib, chứng minh rằng một ma trận số nguyên cỡ $3 \times 3$ có hai hàng bằng nhau thì có định thức $0$. Phát biểu điều này cho ma trận `!![a, b, c; a, b, c; d, e, f]`, và dùng `Matrix.det_zero_of_row_eq`.
:::

::: exercise exr:schf-content-polynomial {level=3}
Cho $\lambda$ là một phân hoạch. Chứng minh rằng có đúng một đa thức $P_\lambda \in \mathbb{Q}[t]$ với $P_\lambda(n) = s_\lambda(1^n)$ với mọi $n \ge 1$. Chỉ ra rằng nó có bậc $\lvert \lambda \rvert$, và các nghiệm của nó là các số nguyên $-\operatorname{ct}(c)$ với $c \in \lambda$. Chứng minh thêm rằng $P_\lambda(-t) = (-1)^{\lvert \lambda \rvert} P_{\lambda'}(t)$.
:::

::: exercise exr:schf-complement {level=3}
Cho $m, N \ge 1$, và cho $\nu$ là một phân hoạch nằm trong hộp có $m$ hàng độ dài $N$. Đặt $\nu^\vee = (N - \nu_m, \dots, N - \nu_1)$. Chứng minh rằng $s_{\nu^\vee}(x_1, \dots, x_m) = (x_1 \cdots x_m)^N \, s_\nu(1/x_1, \dots, 1/x_m)$.
:::

::: exercise exr:schf-jt-zero {level=3}
Cho $r \ge 1$ và $\alpha \in \mathbb{Z}^r$, và cho $J_\alpha = \det(h_{\alpha_i - i + j})_{i, j = 1}^{r}$ trong $\Lambda$. Đặt $l_i = \alpha_i + r - i$. Chứng minh rằng $J_\alpha = 0$ khi và chỉ khi có hai $l_i$ bằng nhau hoặc có một $l_i$ âm. Trong trường hợp còn lại, chỉ ra rằng $J_\alpha = \pm s_\lambda$ với một phân hoạch $\lambda$, rồi tìm $\lambda$ và dấu.
:::

::: exercise exr:schf-inverse-kernel {level=3}
Chứng minh rằng $\sum_\lambda (-1)^{\lvert \lambda \rvert} s_\lambda(x) \, s_{\lambda'}(y) = \prod_{i, j \ge 1} (1 - x_i y_j)$, nghịch đảo của nhân Cauchy. Sau đó chứng minh rằng khi có $n$ biến mỗi loại, tổng chạy trên các $\lambda$ nằm trong hộp có $n$ hàng độ dài $n$.
:::

::: exercise exr:schf-bounded-sum {level=4}
Cho $n \ge 1$ và $c \ge 0$. Chứng minh rằng trong $\mathbb{Z}[x_1, \dots, x_n]$

$$ \sum_{\lambda \subseteq (c^n)} s_\lambda(x_1, \dots, x_n) = \frac{\det \bigl( x_j^{c + 2n - i} - x_j^{i - 1} \bigr)_{i, j = 1}^{n}}{\det \bigl( x_j^{2n - i} - x_j^{i - 1} \bigr)_{i, j = 1}^{n}} , $$

trong đó $\lambda$ chạy trên các phân hoạch với $\ell(\lambda) \le n$ và $\lambda_1 \le c$.
:::
