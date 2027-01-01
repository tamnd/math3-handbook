---
title: Tóm tắt
source: content/A17-matrix-analysis/01-unitary-similarity/summary.md
source_hash: "50c67e41"
translator: agent
reviewed_by: ""
---

- Hai ma trận đồng dạng unita khi $B = U^*AU$ với $U$ unita. Phép này giữ nguyên các trị riêng và cả $\operatorname{tr} A^*A = \lVert A \rVert_F^2$, nên $\operatorname{diag}(1, 2)$ và $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ đồng dạng nhưng không đồng dạng unita.
- Bất đẳng thức Schur: $\sum_i |\lambda_i|^2 \le \lVert A \rVert_F^2$, với dấu bằng khi và chỉ khi $A$ chuẩn tắc. Hiệu số là bình phương của độ lệch khỏi tính chuẩn tắc $\operatorname{dep}(A)$. Hai ma trận giao hoán có một dạng Schur chung.
- Tám phép kiểm tra tính chuẩn tắc: $A^*A = AA^*$; $\lVert Ax \rVert = \lVert A^*x \rVert$; $A^* = p(A)$; $A^* = UA$; $A + A^*$ và $A - A^*$ giao hoán; các giá trị kỳ dị là các số $|\lambda_i|$; các không gian con bất biến dưới $A$ đều bất biến dưới $A^*$; dấu bằng trong bất đẳng thức Schur.
- Định lý Specht: vết của mọi từ theo $A$ và $A^*$ quyết định tính đồng dạng unita. Với các ma trận $2 \times 2$, các số $\operatorname{tr} A$, $\operatorname{tr} A^2$ và $\operatorname{tr} A^*A$ là đủ, nhưng một ma trận $3 \times 3$ không nhất thiết đồng dạng unita với chuyển vị của nó.
- Miền giá trị số $W(A)$ compact, chứa các trị riêng, và là bao lồi của các trị riêng khi $A$ chuẩn tắc. Đường thẳng tựa của nó ứng với góc $\theta$ đến từ trị riêng lớn nhất của $H_\theta$.
- Với một ma trận $2 \times 2$, $W(A)$ là một hình elip đặc có các trị riêng là tiêu điểm và có trục nhỏ $\operatorname{dep}(A)$. Cùng với các ma trận nén lên các mặt phẳng, điều này chứng minh định lý Toeplitz-Hausdorff: $W(A)$ lồi.
- Mỗi ma trận có vết $0$ đồng dạng unita với một ma trận có đường chéo bằng không, và vì vậy nó là một hoán tử $XY - YX$ (Shoda).
- Bán kính số $w(A)$ là một chuẩn với $\tfrac12 \lVert A \rVert \le w(A) \le \lVert A \rVert$, và nó thỏa mãn bất đẳng thức lũy thừa $w(A^k) \le w(A)^k$.
- Mỗi ma trận co là khối góc của một ma trận unita có cỡ gấp đôi (Halmos), và $A, \dots, A^N$ là các khối góc của các lũy thừa của một ma trận unita (Egerváry). Điều này cho bất đẳng thức von Neumann $\lVert p(A) \rVert \le \max_{|z| \le 1} |p(z)|$.
- Mỗi ma trận co là trung bình của hai ma trận unita. Crouzeix và Palencia đã chứng minh $\lVert p(A) \rVert \le (1 + \sqrt 2) \max_{W(A)} |p|$; hằng số $2$ là khẳng định của một số công trình năm 2026, được công bố nhưng chưa phản biện.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{dep}(A)$ | độ lệch khỏi tính chuẩn tắc của $A$ | @sec:usim-schur-inequality |
| $W(A)$ | miền giá trị số của $A$ | @sec:usim-numerical-range |
| $H_\theta$ | phần Hermite $\tfrac12(e^{-i\theta}A + e^{i\theta}A^*)$ của $e^{-i\theta}A$ | @sec:usim-numerical-range |
| $w(A)$ | bán kính số của $A$ | @sec:usim-numerical-radius |
| $D_A$ | ma trận khuyết $(I - A^*A)^{1/2}$ của một ma trận co $A$ | @sec:usim-dilations |
