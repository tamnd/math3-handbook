---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/04-singular-integrals/summary.md
source_hash: "0ca0ad62"
translator: agent
reviewed_by: ""
---

- Mỗi $f \in L^1$ bằng $g + \sum_k b_k$ ở độ cao $\alpha$: $|g| \le 2^n \alpha$, và mỗi $b_k$ có tích phân $0$ và nằm trên một hình lập phương nhị phân $Q_k$. Các hình lập phương này rời nhau, và tổng độ đo của chúng không quá $\frac1\alpha \lVert f \rVert_1$ (@thm:hcz-decomposition).
- Một toán tử có một cận trên $L^2$ và một nhân thỏa mãn điều kiện Hörmander thì có cận yếu trên $L^1$ và có các cận trên $L^p$ với $1 < p \le 2$. Nếu nhân chuyển vị cũng thỏa mãn điều kiện đó, các cận đúng với $1 < p < \infty$ (@thm:hcz-weak).
- Với một tích chập, ba điều kiện trên $K$ là đủ: độ lớn, độ trơn, và các tích phân trên các lớp vỏ bị chặn. Các tích phân bị cắt có các cận đều, và chúng hội tụ nếu các tích phân trên các lớp vỏ hội tụ (@thm:hcz-main).
- Một nhân $\Omega(x / |x|) |x|^{-n}$ cần $\int \Omega \, d\sigma = 0$. Ký hiệu của nó có một công thức (@prop:hcz-symbol). Với $\Omega \in L^1$ lẻ, cận suy ra từ đường thẳng (@thm:hcz-rotations).
- Các phép biến đổi Riesz có các ký hiệu $-i \xi_j / |\xi|$. Vậy $\lVert \partial_i \partial_j u \rVert_p \le \lVert H \rVert_p^2 \lVert \Delta u \rVert_p$ (@cor:hcz-riesz-norm). Chúng là các toán tử bị chặn trên $L^2(\mathbb{R}^n)$, giao hoán với các phép tịnh tiến và các phép co giãn, và quay theo các tọa độ dưới mọi ánh xạ trực giao. Sai khác một thừa số hằng, chúng là các toán tử duy nhất như vậy (@prop:hcz-riesz-rotation).
- Tích phân bị cắt lớn nhất bị chặn tại một điểm bởi các hàm cực đại của $Tf$ và $f$ (@thm:hcz-cotlar). Điều này cho sự hội tụ hầu khắp nơi (@cor:hcz-pointwise).
- Cận yếu và các cận trên $L^p$ đúng với các giá trị trong các không gian Hilbert hữu hạn chiều, với các hằng số không phụ thuộc vào số chiều của chúng (@thm:hcz-vector).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $b_k$, $Q_k$ | các phần xấu và các hình lập phương dừng | @sec:hcz-decomposition |
| $K(x, y)$ | nhân của một tích phân kỳ dị | @sec:hcz-weak |
| $T_\varepsilon$, $T_{\varepsilon,R}$ | các tích phân bị cắt | @sec:hcz-main |
| $S^{n-1}$ | mặt cầu đơn vị | @sec:hcz-homogeneous |
| $R_j$ | các phép biến đổi Riesz | @sec:hcz-riesz |
| $T^* f$ | tích phân bị cắt cực đại của $T$ | @sec:hcz-truncations |
