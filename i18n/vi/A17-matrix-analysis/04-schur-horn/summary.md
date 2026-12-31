---
title: Tóm tắt
source: content/A17-matrix-analysis/04-schur-horn/summary.md
source_hash: "f2e2675c"
translator: agent
reviewed_by: ""
---

- Schur: đường chéo của một ma trận Hermite bị trội bởi các trị riêng của nó, vì $d = D\lambda$ với ma trận ngẫu nhiên kép $D = (|u_{ij}|^2)$. Với mọi ma trận vuông, các số $|a_{ii}|$ bị trội yếu bởi các giá trị kỳ dị.
- Horn: mỗi $d \prec \lambda$ là đường chéo của một ma trận đối xứng thực với các trị riêng $\lambda$, được dựng bằng nhiều nhất $n - 1$ phép quay trong mặt phẳng tọa độ. Vậy các đường chéo tạo thành bao lồi của các hoán vị của $\lambda$, và một phép chiếu hạng $k$ có thể có đúng các đường chéo trong $[0, 1]^n$ có tổng bằng $k$.
- Một phép giữ khối chéo giữ lại các khối chéo. Nó là trung bình của $k$ liên hợp unita, và $\lambda(\mathcal{C}(A)) \prec \lambda(A)$. Tổng quát hơn, $\lambda(A) \prec \lambda(B)$ khi và chỉ khi $A$ là một trung bình của các ma trận $UBU^*$.
- Với $f$ lồi trên một khoảng, $\sum_i f(a_{ii}) \le \operatorname{tr} f(A)$ và $A \mapsto \operatorname{tr} f(A)$ là lồi. Entropy $-\operatorname{tr} A\log A$ là lõm.
- Lidskii: $\lambda(A) - \lambda(B) \prec \lambda(A - B)$. Do đó $\lambda^\downarrow(A) + \lambda^\uparrow(B) \prec \lambda(A + B) \prec \lambda^\downarrow(A) + \lambda^\downarrow(B)$.
- Ba dạng của định lý Lidskii và vết cho mọi phổ của $A + B$ với $n = 2$ và, như Chương 10 chứng minh, với $n = 3$, nhưng không cho mọi phổ với $n = 4$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_{jk}(\theta)$ | phép quay một góc $\theta$ trong mặt phẳng của $e_j$ và $e_k$ | @sec:shor-horn |
| $\mathcal{C}(A)$ | phép giữ khối chéo của $A$: các khối chéo của nó, và $0$ ở các chỗ khác | @sec:shor-pinching |
| $f(A)$ | $U\operatorname{diag}(f(\lambda_1), \dots, f(\lambda_n))U^*$ với $A = U\operatorname{diag}(\lambda)U^*$ | @sec:shor-trace-functions |
| $H_n(I)$ | các ma trận Hermite cỡ $n \times n$ có mọi trị riêng nằm trong $I$ | @sec:shor-trace-functions |
| $S(A)$ | entropy $-\operatorname{tr} A\log A$ của một ma trận nửa xác định dương | @sec:shor-trace-functions |
