---
title: Bài tập
source: content/A17-matrix-analysis/02-weyl-inequalities/exercises.md
source_hash: "c2d6feae"
translator: agent
reviewed_by: ""
---

::: exercise exr:wmin-weyl-two {level=1}
Cho $A, B \in H_2$ với $\lambda(A) = (3, 1)$ và $\lambda(B) = (2, -2)$. Hãy viết ra sáu bất đẳng thức của @thm:wmin-weyl, tìm khoảng chứa mỗi trị riêng của $A + B$, và tìm các ma trận chéo đạt cả hai đầu mút.
:::

::: exercise exr:wmin-three-corners {level=1}
Cho $A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix}$, với các trị riêng $2 + \sqrt{2}$, $2$ và $2 - \sqrt{2}$. Hãy tìm các trị riêng của ba ma trận con chính $2 \times 2$ của nó, và kiểm tra @eq:wmin-interlacing cho mỗi ma trận.
:::

::: exercise exr:wmin-ky-fan-two {level=1}
Cho $A = \begin{pmatrix} 3 & 1 & 0 \\ 1 & 3 & 0 \\ 0 & 0 & 1 \end{pmatrix}$. Hãy tìm $\lambda_1(A) + \lambda_2(A)$ và một ma trận $U$ cỡ $3 \times 2$ gồm các vectơ riêng đạt giá trị đó trong @eq:wmin-ky-fan. Chỉ ra rằng $U = (e_1, e_2)$ cũng đạt giá trị đó, và giải thích vì sao.
:::

::: exercise exr:wmin-delete-column {level=1}
Hãy tìm các giá trị kỳ dị của $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ và của ma trận $B$ còn lại khi xóa cột cuối. Hãy kiểm tra phần 3 của @thm:wmin-singular.
:::

::: exercise exr:wmin-trace-unitary {level=1 lean=true}
Cho $A$ là một ma trận phức $n \times n$ và $U$ là một ma trận unita $n \times n$. Chứng minh rằng $\operatorname{tr}(U^*AU) = \operatorname{tr} A$. Sau đó chứng minh điều này trong Lean với Mathlib. Ở đó `Matrix.unitaryGroup (Fin n) ℂ` là nhóm các ma trận unita, và `star U` là ma trận chuyển vị liên hợp của `U`.

```lean
theorem trace_conj_unitary {n : ℕ} (A U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) :
    (star U * A * U).trace = A.trace := by
  sorry
```
:::

::: exercise exr:wmin-weyl-equality-top {level=2}
Cho $A, B \in H_n$. Chứng minh rằng $\lambda_1(A + B) = \lambda_1(A) + \lambda_1(B)$ khi và chỉ khi $A$ và $B$ có một vectơ riêng đơn vị chung ứng với các trị riêng lớn nhất của chúng. Hãy cho một cặp như vậy trong $H_3$ không giao hoán, và chỉ ra rằng $H_2$ không có cặp nào như vậy.
:::

::: exercise exr:wmin-smallest-sum {level=2}
Chứng minh rằng $\lambda_{n - k + 1}(A) + \dots + \lambda_n(A)$ là giá trị nhỏ nhất của $\operatorname{tr}(U^*AU)$ trên các ma trận $U$ cỡ $n \times k$ với $U^*U = I_k$, và rằng tổng này là một hàm lõm trên $H_n$.
:::

::: exercise exr:wmin-lambda2-not-convex {level=2}
Chỉ ra rằng $\lambda_1$ là một hàm lồi trên $H_3$. Sau đó hãy tìm các ma trận cho thấy $\lambda_2$ không lồi và cũng không lõm trên $H_3$.
:::

::: exercise exr:wmin-independent-set {level=2}
Một đồ thị có $n$ đỉnh có một tập gồm $a$ đỉnh mà giữa chúng không có cạnh nào. Chứng minh rằng ma trận kề của đồ thị có ít nhất $a$ trị riêng $\ge 0$ và ít nhất $a$ trị riêng $\le 0$, tính cả bội.
:::

::: exercise exr:wmin-singular-perturb {level=2}
Cho $A$ và $B$ là các ma trận phức $m \times n$. Chứng minh rằng $|\sigma_i(A) - \sigma_i(B)| \le \lVert A - B \rVert$ với mỗi $i$.
:::

::: exercise exr:wmin-rank-r {level=2}
Cho $A, B \in H_n$, và cho $B$ có hạng $r$. Chứng minh rằng $\lambda_{i + r}(A) \le \lambda_i(A + B)$ với $1 \le i \le n - r$, và rằng $\lambda_{i + r}(A + B) \le \lambda_i(A)$.
:::

::: exercise exr:wmin-inertia-sum {level=2}
Với $A \in H_n$, cho $\pi(A)$ là số trị riêng dương. Chứng minh rằng $\pi(A + B) \le \pi(A) + \pi(B)$, và tìm $A, B \in H_2$ với $\pi(A + B) < \pi(A) + \pi(B)$.
:::

::: exercise exr:wmin-secular-data {level=3}
Hãy tìm một vectơ thực $v$ sao cho $\operatorname{diag}(3, 1, 0) + vv^*$ có các trị riêng $4$, $2$ và $1/2$. Hãy so tổng các số $v_i^2$ với các vết.
:::

::: exercise exr:wmin-det-max {level=3}
Cho $A$ xác định dương và $1 \le k \le n$. Chứng minh rằng $\lambda_1(A) \cdots \lambda_k(A)$ là giá trị lớn nhất của $\det(U^*AU)$ trên các ma trận $U$ cỡ $n \times k$ với $U^*U = I_k$.
:::

::: exercise exr:wmin-ostrowski-tight {level=3}
Cho $A = \operatorname{diag}(1, 0)$, $s_1 \ge s_2 > 0$, và $S = R\operatorname{diag}(s_1, s_2)$, trong đó $R$ là phép quay một góc $\phi$. Chỉ ra rằng $\sigma_i(S) = s_i$, tìm $\theta_1$ của @thm:wmin-ostrowski như một hàm của $\phi$, và chỉ ra rằng nó nhận mọi giá trị trong $[s_2^2, s_1^2]$.
:::

::: exercise exr:wmin-converse-compression {level=4 source=fanpall1957}
Cho $\lambda_1 \ge \dots \ge \lambda_n$ và $\mu_1 \ge \dots \ge \mu_m$ thỏa $\lambda_i \ge \mu_i \ge \lambda_{i + n - m}$ với $i = 1, \dots, m$. Chứng minh rằng có một ma trận đối xứng thực có các trị riêng $\lambda_i$ mà khối góc trên trái $m \times m$ của nó có các trị riêng $\mu_i$.

1. Đặt $\nu_i = \max(\mu_i, \lambda_{i + 1})$ với $i \le m$ và $\nu_i = \lambda_{i + 1}$ với $m < i \le n - 1$. Chỉ ra rằng $\nu$ đan xen với $\lambda$ như trong @thm:wmin-inverse-interlacing, và rằng $\nu_i \ge \mu_i \ge \nu_{i + n - 1 - m}$.
2. Hai ma trận đối xứng thực có cùng các trị riêng thì có dạng $W^{\mathsf T}CW$ và $C$ với một ma trận trực giao $W$. Hãy dùng điều này, @thm:wmin-inverse-interlacing và quy nạp theo $n - m$ để hoàn thành chứng minh.
:::

## Cùng trao đổi

- Với ví dụ mở đầu, hãy giải thích cho một người bạn vì sao các trị riêng của $A$ và $B$ không xác định được các trị riêng của $A + B$, và các bất đẳng thức Weyl cho ta điều gì thay vào đó.
- Với một ma trận nén, các bất đẳng thức đan xen là câu trả lời đầy đủ, còn với một tổng, câu trả lời đầy đủ là danh sách dài hơn của Horn trong Chương 10. Hãy thảo luận xem điều gì làm cho trường hợp ma trận nén dễ hơn.
- Dự án nhỏ: chạy `examples/A17/interlace` trên các ma trận ngẫu nhiên cỡ $6$, và xem các cận Weyl gần các trị riêng đến mức nào.
