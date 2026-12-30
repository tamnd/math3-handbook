---
title: Tóm tắt
source: content/A17-matrix-analysis/02-weyl-inequalities/summary.md
source_hash: "18a19ade"
translator: agent
reviewed_by: ""
---

- Tổng của $k$ trị riêng lớn nhất là giá trị lớn nhất của $\operatorname{tr}(U^*AU)$ trên các $U$ với $U^*U = I_k$ (@thm:wmin-ky-fan), nên nó lồi trên $H_n$ (@cor:wmin-fan-sum).
- Các bất đẳng thức Weyl chặn $\lambda_{i + j - 1}(A + B)$ từ trên và chặn $\lambda_{i + j - n}(A + B)$ từ dưới bằng $\lambda_i(A) + \lambda_j(B)$, và đẳng thức cần một vectơ riêng chung (@thm:wmin-weyl).
- Nếu $A \preceq B$, thì $\lambda_k(A) \le \lambda_k(B)$ với mỗi $k$ (@prop:wmin-monotone).
- Các trị riêng của một ma trận nén lên một không gian con có số chiều $m$ thỏa $\lambda_i(A) \ge \lambda_i(V^*AV) \ge \lambda_{i + n - m}(A)$ (@thm:wmin-interlacing), và mỗi cặp dãy đan xen đều đến từ một ma trận và khối góc của nó (@thm:wmin-inverse-interlacing).
- Các trị riêng của $A$ và $A + vv^*$ đan xen, và mỗi cặp dãy như vậy đều xảy ra (@thm:wmin-rank-one).
- Nguyên lý minimax Wielandt viết một tổng bất kỳ của các trị riêng dưới dạng max-min trên các xích không gian con (@thm:wmin-wielandt).
- $\lambda_k(S^*AS) = \theta_k\lambda_k(A)$ với $\sigma_n(S)^2 \le \theta_k \le \sigma_1(S)^2$ (@thm:wmin-ostrowski).
- Các giá trị kỳ dị của $A$ đều là trị riêng của $J(A)$ (@lem:wmin-jordan-wielandt). Chúng thỏa các bất đẳng thức Weyl cho tổng và cho tích, và chúng đan xen khi xóa hàng hoặc cột (@thm:wmin-singular).
- Mỗi tập gồm $2^{n - 1} + 1$ đỉnh của hình lập phương $n$ chiều có một đỉnh có ít nhất $\sqrt{n}$ đỉnh kề trong tập (@thm:wmin-cube).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H_n$ | không gian vectơ thực gồm các ma trận Hermite $n \times n$ | @sec:wmin-opening |
| $\lambda_i(A)$ | trị riêng lớn thứ $i$ của một ma trận Hermite $A$ | @sec:wmin-opening |
| $A \preceq B$ | $B - A$ nửa xác định dương, với các ma trận Hermite $A$ và $B$ | @sec:wmin-weyl |
| $\sigma_i(A)$ | giá trị kỳ dị lớn thứ $i$ của một ma trận $A$, và bằng $0$ khi $i$ vượt quá cỡ nhỏ hơn của ma trận | @sec:wmin-congruence |
| $J(A)$ | ma trận Hermite $\begin{pmatrix} 0 & A \\ A^* & 0 \end{pmatrix}$ của một ma trận $A$ | @sec:wmin-congruence |
