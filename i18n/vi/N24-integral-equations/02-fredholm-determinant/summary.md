---
title: "Tóm tắt"
source: content/N24-integral-equations/02-fredholm-determinant/summary.md
source_hash: "eb40ea8d"
translator: agent
reviewed_by: ""
---

- Một phương trình tích phân với một nhân suy biến có $N$ số hạng là một hệ tuyến tính $N$ ẩn, và các giá trị đặc trưng của nhân là các không điểm của $\det(I - \lambda A)$ (@prop:fdet-degenerate).
- Một nhân kỳ dị yếu cho một toán tử compact trên $C(X)$ và trên $L^2(X)$ (@thm:fdet-weak-compact). Một nghiệm trong $L^2(X)$ với dữ kiện liên tục là liên tục (@lem:fdet-regularity).
- Phương trình $u - Ku = g$ có nghiệm khi và chỉ khi $\int_X g v = 0$ với mỗi nghiệm $v$ của $v = K^{\mathsf T} v$. Các không gian nghiệm của $u = Ku$ và của $v = K^{\mathsf T} v$ có cùng một số chiều hữu hạn (@thm:fdet-alternative). Nhân chuyển vị không có liên hợp phức (@pit:fdet-transpose-adjoint).
- Một ma trận phức với $|a_{ij}| \le M$ có $|\det A| \le M^n n^{n/2}$ (@thm:fdet-hadamard-inequality). Vậy chuỗi $D(\lambda)$ hội tụ với mọi $\lambda$, và $D(\lambda)$ là giới hạn của các định thức của các ma trận $I - \lambda K_n$ (@thm:fdet-limit).
- Hàm $D$ có cấp không vượt quá 2, và không vượt quá $\frac{2}{1 + 2\alpha}$ nếu $k$ thỏa mãn một điều kiện Hölder với số mũ $\alpha$ theo một biến (@prop:fdet-order).
- Nếu $D(\lambda) \ne 0$, thì $\frac{D(x, y; \lambda)}{D(\lambda)}$ là nhân cho nghiệm (@thm:fdet-resolvent). Nếu $D(\lambda) = 0$, thì $\lambda$ là một giá trị đặc trưng (@thm:fdet-zeros).
- Nếu $I - C = (I - A)(I - B)$, thì $D_c(1) = D_a(1) D_b(1)$ (@thm:fdet-product). Cấp của không điểm $\lambda_0$ là số chiều của không gian tất cả các $u$ sao cho $(I - \lambda_0 K)^p u = 0$ với một số $p$ nào đó (@thm:fdet-multiplicity).
- Ta có $\sum_j \mu_j^n = \int_a^b k_n(x, x) \, dx$ với $n \ge 3$ và mỗi nhân liên tục, và với $n \ge 1$ nếu số mũ Hölder lớn hơn $\frac12$ (@thm:fdet-trace-formula). Một nhân liên tục có thể có $\sum_j |\mu_j| = \infty$ (@pit:fdet-trace-class).
- Định thức $\det_2(I - A)$ được định nghĩa với mọi toán tử Hilbert-Schmidt. Nó liên tục theo $A$, và bằng 0 khi và chỉ khi $I - A$ không khả nghịch (@thm:fdet-regularized). Với một nhân liên tục, $\det_2(I - \lambda K) = D(\lambda) \exp \big( \lambda \int_a^b k(x, x) \, dx \big)$.
- Với $T = AB$ trong đó $A$ và $B$ là các toán tử Hilbert-Schmidt, vết $\operatorname{tr} T$ không phụ thuộc vào cơ sở (@prop:fdet-trace). Số $\det(I + T)$ có quy tắc tích, có $\det(I + AB) = \det(I + BA)$, và có một công thức cho đạo hàm lôgarit của nó (@thm:fdet-trace-class-determinant).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K^{\mathsf T}$ | toán tử với nhân chuyển vị $k^{\mathsf T}(x, y) = k(y, x)$ | @sec:fdet-alternative |
| $k\binom{x_1, \dots, x_n}{y_1, \dots, y_n}$ | định thức của ma trận với các phần tử $k(x_i, y_j)$ | @sec:fdet-series |
| $D(\lambda)$, $D_k(\lambda)$ | định thức Fredholm của nhân $k$ | @sec:fdet-series |
| $D(x, y; \lambda)$ | định thức con thứ nhất của nhân $k$ | @sec:fdet-minor |
| $k_n(x, y)$ | nhân của toán tử $K^n$ | @sec:fdet-traces |
| $\mu_j$ | các trị riêng khác 0 của $K$, mỗi trị riêng được lặp lại theo bội của nó | @sec:fdet-traces |
| $\det_2(I - A)$ | định thức chính quy hóa của một toán tử Hilbert-Schmidt $A$ | @sec:fdet-regularized |
| $\operatorname{tr} T$ | vết của một tích $T$ của hai toán tử Hilbert-Schmidt | @sec:fdet-trace-class |
| $\det(I + T)$ | định thức $\det_2(I + T) \, e^{\operatorname{tr} T}$ của một tích $T$ như vậy | @sec:fdet-trace-class |
