---
title: Tóm tắt
source: content/A1-linear-algebra/13-svd/summary.md
source_hash: "a7d4d04e"
translator: agent
reviewed_by: ""
---

- Mọi ma trận thực cỡ $m \times n$ đều biến mặt cầu đơn vị thành một ellipsoid, có thể bị dẹt. Độ dài các bán trục của nó là các giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots$, căn bậc hai của các trị riêng của $A^{\mathsf T}A$ (@prop:ellipse).
- Phân tích giá trị kỳ dị $A = U\Sigma V^{\mathsf T}$ tồn tại với mọi ma trận, với $U$ và $V$ trực giao (@thm:svd). Các cột của $V$ là các vectơ riêng của $A^{\mathsf T}A$, và $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$. Mọi ánh xạ đều là hợp của một phép quay hoặc phép đối xứng, một phép kéo giãn dọc theo các trục, và một phép quay hoặc phép đối xứng khác.
- Hạng là số giá trị kỳ dị dương, và các cột của $U$ và $V$ là các cơ sở trực chuẩn của bốn không gian con, được ghép cặp bởi $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ (@thm:svd-rank).
- $A$ là tổng của $r$ mảnh hạng một, $\sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T}$. Giữ lại $k$ mảnh đầu tiên cho xấp xỉ hạng $k$ tốt nhất theo chuẩn phổ và chuẩn Frobenius (@thm:eckart-young).
- Chuẩn phổ là $\sigma_1$, chuẩn Frobenius là $\sqrt{\sigma_1^2 + \dots + \sigma_p^2}$, và $|\det A| = \sigma_1\cdots\sigma_n$ với $A$ vuông (@thm:norm-sigma).
- Số điều kiện $\kappa(A) = \sigma_1/\sigma_n$ chặn mức tăng của một sai số tương đối ở $\mathbf{b}$ trong nghiệm của $A\mathbf{x} = \mathbf{b}$. Với `float64`, bạn mất khoảng $\log_{10}\kappa$ trong 16 chữ số. Việc lập $A^{\mathsf T}A$ bình phương $\kappa$.
- Giả nghịch đảo $A^{+} = V\Sigma^{+}U^{\mathsf T}$ nghịch đảo các giá trị kỳ dị dương. $A^{+}\mathbf{b}$ là nghiệm bình phương tối thiểu ngắn nhất của $A\mathbf{x} = \mathbf{b}$ (@thm:pseudoinverse).
- Các chương trình tốt không bao giờ lập $A^{\mathsf T}A$. Phương pháp Jacobi một phía quay các cột của $A$ cho đến khi chúng trực giao, và tìm các giá trị kỳ dị nhỏ với độ chính xác tương đối đầy đủ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\sigma_i$ | giá trị kỳ dị thứ $i$ của một ma trận, theo thứ tự giảm dần | @sec:circle-to-ellipse |
| $\Sigma$ | ma trận các giá trị kỳ dị trong SVD | @sec:decomposition |
| $\lVert A \rVert$ | chuẩn phổ của một ma trận, giá trị kỳ dị lớn nhất của nó | @sec:norms |
| $\lVert A \rVert_F$ | chuẩn Frobenius của một ma trận, căn bậc hai của tổng bình phương các phần tử | @sec:norms |
| $\kappa(A)$ | số điều kiện của một ma trận khả nghịch, tỉ số giữa giá trị kỳ dị lớn nhất và nhỏ nhất | @sec:norms |
| $A^{+}$ | giả nghịch đảo của một ma trận | @sec:pseudoinverse |
