---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/summary.md
source_hash: "d07fc852"
translator: agent
reviewed_by: ""
---

- Các giá trị kỳ dị dịch đi không quá $\lVert E \rVert_2$ khi $A$ thay đổi một lượng $E$. Các vectơ kỳ dị dịch đi khoảng $\lVert E \rVert_2$ chia cho một khoảng cách (@prop:svdc-jordan-wielandt, @thm:svdc-perturbation, @thm:svdc-mirsky).
- Các phép phản xạ từ hai phía đưa $A$ về một ma trận hai đường chéo $B$ với $4 m n^{2} - \tfrac43 n^{3}$ flop. Tính QR trước thì rẻ hơn khi $m > \tfrac53 n$ (@thm:svdc-golub-kahan, @alg:svdc-bidiagonalize).
- Bước Golub-Reinsch là một bước QR có dịch trên $B^{\mathsf T} B$, thực hiện bằng các phép quay đuổi một bướu xuống dọc theo $B$. Với phép dịch Wilkinson, một phần tử đường chéo trên tiến về 0 với tốc độ bậc ba (@prop:svdc-implicit-shift, @alg:svdc-golub-reinsch, @fig:svdc-convergence).
- Các giá trị kỳ dị của một ma trận hai đường chéo có độ chính xác tương đối cao, và bước không dịch tính chính xác các giá trị nhỏ (@thm:svdc-demmel-kahan).
- Hạng số đếm các $\sigma_i > \tau$. Nó được xác định tốt khi khoảng trống quanh $\tau$ vượt quá độ bất định. SVD cắt cụt có các sai số $\sigma_{k + 1}$ và $(\sum_{j > k} \sigma_j^{2})^{1/2}$, và một mẫu ngẫu nhiên của miền ảnh tìm ra nó nhanh chóng (@def:svdc-numerical-rank, @prop:svdc-truncated-error, @prop:svdc-randomized).
- SVD cắt cụt và chỉnh hóa Tikhonov lọc nghiệm ngây thơ với các hệ số 0 hoặc 1 và $\sigma^{2} / (\sigma^{2} + \lambda^{2})$. Góc của đường cong L cho $\lambda$ (@thm:svdc-filter, @prop:svdc-tikhonov-stacked, @alg:svdc-tikhonov).
- Bình phương tối thiểu toàn phần lấy $x$ từ vectơ kỳ dị phải cuối cùng của $[A, b]$ khi $\sigma_n(A) > \sigma_{n + 1}([A, b])$ (@thm:svdc-tls).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J(A)$ | ma trận đối xứng với các khối 0, $A$, $A^{\mathsf T}$ và 0 | @sec:svdc-perturbation |
| $B$ | ma trận hai đường chéo trên của phép rút gọn Golub-Kahan | @sec:svdc-bidiagonal |
| $d_i$ | phần tử đường chéo $b_{ii}$ của một ma trận hai đường chéo trên $B$ | @sec:svdc-bidiagonal |
| $f_i$ | phần tử đường chéo trên $b_{i, i + 1}$ của một ma trận hai đường chéo trên $B$ | @sec:svdc-bidiagonal |
| $\mu$ | phép dịch của một bước Golub-Reinsch | @sec:svdc-golub-reinsch |
| $\operatorname{rank}_\tau(A)$ | hạng số của $A$ ứng với dung sai $\tau$ | @sec:svdc-rank |
| $A_k$ | SVD cắt cụt hạng $k$ của một ma trận $A$ | @sec:svdc-rank |
| $\varphi_i$ | hệ số lọc của thành phần kỳ dị thứ $i$ | @sec:svdc-regularization |
| $\lambda$ | tham số chỉnh hóa của chỉnh hóa Tikhonov | @sec:svdc-regularization |
| $x_\lambda$ | nghiệm Tikhonov ứng với tham số chỉnh hóa $\lambda$ | @sec:svdc-regularization |
| $x_{\mathrm{TLS}}$ | nghiệm bình phương tối thiểu toàn phần | @sec:svdc-tls |
