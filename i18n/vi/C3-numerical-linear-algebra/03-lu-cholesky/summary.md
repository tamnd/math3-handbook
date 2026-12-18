---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/03-lu-cholesky/summary.md
source_hash: "f0249bb5"
translator: agent
reviewed_by: ""
---

- Chọn trụ một phần trên ma trận $W_n$ cho hệ số tăng trưởng $\rho_n = 2^{n - 1}$ mặc dù $\kappa_\infty(W_n) = n$, và với $n = 60$, nghiệm tính được trong độ chính xác kép có sáu phần tử sai (@thm:luc-wilkinson-matrix, @fig:luc-wilkinson-solve). Những ma trận như vậy hiếm gặp trong thực tế.
- LU là một dãy các phép cập nhật hạng một (@eq:luc-outer). Một thuật toán khối làm phần lớn số flop của nó trong các tích ma trận của các khối, là các phép toán BLAS cấp 3, và di chuyển $O(1/n)$ số trên mỗi flop thay vì $O(1)$ (@def:luc-blocked, @eq:luc-blocked, @def:luc-blas, @prop:luc-blas-ratio).
- Chọn trụ toàn phần có cận $f(n)$ của @eq:luc-complete-bound, chọn trụ kiểu quân xe có $\rho_n \le 1.5 \, n^{\frac{3}{4} \ln n}$, và chọn trụ một phần có $2^{n - 1}$ (@def:luc-rook, @prop:luc-growth-order). Trên các ma trận ngẫu nhiên, sự tăng trưởng nhỏ hơn nhiều, và nó xếp các chiến lược theo thứ tự một phần, kiểu quân xe, toàn phần (@fig:luc-growth-random).
- Phần bù Schur $S = A_{22} - A_{21} A_{11}^{-1} A_{12}$ là khối đang xử lý sau $k$ bước khử. Nó cho $\det A = \det A_{11} \det S$, và nó giữ tính xác định dương và tính chéo trội ngặt (@def:luc-schur-complement, @prop:luc-schur-det, @thm:luc-schur-spd, @prop:luc-dominance-kept).
- Một ma trận đối xứng không xác định có phân tích $P A P^{\mathsf T} = L D L^{\mathsf T}$ với các khối cấp 1 và 2 trong $D$. Chọn trụ Bunch-Kaufman chọn chúng với hằng số $\alpha = (1 + \sqrt{17})/8$, tìm kiếm nhiều nhất hai cột ở mỗi bước, và có $\rho_n \le 2.57^{n - 1}$ (@def:luc-ldlt, @def:luc-bunch-kaufman, @eq:luc-alpha, @thm:luc-bunch-kaufman-growth).
- Một bộ ước lượng số điều kiện cho một cận dưới của $\lVert A^{-1} \rVert$ trong $O(n^{2})$ phép toán khi $A$ đã được phân tích. Phương pháp của Hager leo lên một hàm lồi trên quả cầu đơn vị của chuẩn 1 và thường cho giá trị chính xác (@def:luc-condition-estimator, @alg:luc-hager, @thm:luc-hager).
- Tinh chỉnh lặp với các nhân tử LU trong độ chính xác $u_f$ và các phần dư trong độ chính xác $u$ hội tụ khi $u_f \kappa(A)$ nhỏ hơn 1 nhiều. Nó đạt độ chính xác của một phép giải ổn định ngược trong độ chính xác $u$ (@alg:luc-mixed-refinement, @thm:luc-mixed-refinement, @fig:luc-refinement).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W_n$ | ma trận cấp $n$ có 1 trên đường chéo và ở cột cuối, $-1$ dưới đường chéo và 0 ở các chỗ khác | @sec:luc-opening |
| $b$ | cỡ khối của một thuật toán khối | @sec:luc-lu |
| $f(n)$ | cận của Wilkinson cho hệ số tăng trưởng của chọn trụ toàn phần | @sec:luc-pivoting |
| $S$ | phần bù Schur $A_{22} - A_{21} A_{11}^{-1} A_{12}$ của khối $A_{11}$ | @sec:luc-schur |
| $\alpha$ | hằng số $(1 + \sqrt{17})/8 \approx 0.6404$ của chọn trụ Bunch-Kaufman | @sec:luc-symmetric |
| $\lambda$, $\sigma$ | các phần tử ngoài đường chéo lớn nhất trong cột $k$ và trong cột $r$ của khối đang xử lý, trong chọn trụ Bunch-Kaufman | @sec:luc-symmetric |
| $\gamma$ | ước lượng của $\lVert B \rVert_1$ trong phương pháp của Hager | @sec:luc-estimate |
| $u_f$ | đơn vị làm tròn của độ chính xác dùng để tính các nhân tử | @sec:luc-refinement |
