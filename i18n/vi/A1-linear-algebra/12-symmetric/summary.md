---
title: Tóm tắt
source: content/A1-linear-algebra/12-symmetric/summary.md
source_hash: "720afefa"
translator: agent
reviewed_by: ""
---

- Một ma trận đối xứng thực có các trị riêng thực, và các vectơ riêng ứng với các trị riêng khác nhau thì trực giao (@thm:symmetric-real-eigenvalues). Cả hai tính chất đều có được nhờ chuyển $A$ từ bên này sang bên kia của tích vô hướng.
- Định lý phổ: mọi ma trận đối xứng thực đều có dạng $A = Q\Lambda Q^{\mathsf T}$, với $Q$ là ma trận trực giao gồm các vectơ riêng và $\Lambda$ là ma trận đường chéo thực gồm các trị riêng, kể cả khi có trị riêng lặp lại (@thm:spectral-real). Ngược lại, mọi tích như vậy đều đối xứng.
- Cùng khẳng định đó dưới dạng tổng: $A = \lambda_1\mathbf{q}_1\mathbf{q}_1^{\mathsf T} + \dots + \lambda_n\mathbf{q}_n\mathbf{q}_n^{\mathsf T}$, một tổ hợp của các phép chiếu lên những đường thẳng vuông góc với nhau. Các hàm của $A$ tác động lên các trị riêng: $A^k$, $A^{-1}$ và $\sqrt A$ có cùng ma trận $Q$.
- Một dạng toàn phương $\mathbf{x}^{\mathsf T}A\mathbf{x}$ trở thành $\lambda_1y_1^2 + \dots + \lambda_ny_n^2$ trong các tọa độ $\mathbf{y} = Q^{\mathsf T}\mathbf{x}$ theo các trục chính. Trong mặt phẳng, dấu của hai trị riêng quyết định $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$ là một elip, một hypebol hay một cặp đường thẳng.
- Một ma trận đối xứng là xác định dương khi năng lượng $\mathbf{x}^{\mathsf T}A\mathbf{x}$ của nó dương với mọi $\mathbf{x} \neq \mathbf{0}$. Năm tiêu chuẩn sau tương đương: năng lượng dương, trị riêng dương, $A = R^{\mathsf T}R$ với các cột của $R$ độc lập tuyến tính, các định thức con chính góc dương, và các phần tử trụ dương (@thm:positive-definite-tests). Với ma trận nửa xác định, các định thức con chính góc là không đủ.
- Một ma trận xác định dương có đúng một phân tích Cholesky $A = LL^{\mathsf T}$ (@thm:cholesky). Thuật toán tốn khoảng $\tfrac13 n^3$ phép toán, bằng một nửa phân tích $LU$, không cần đổi chỗ hàng, và là cách kiểm tra tính xác định dương rẻ nhất.
- Thương Rayleigh $R(\mathbf{x})$ nằm giữa trị riêng nhỏ nhất và trị riêng lớn nhất, và đạt các giá trị đó tại các vectơ riêng (@thm:rayleigh). Sai số $\varepsilon$ ở vectơ cho sai số cỡ $\varepsilon^2$ ở giá trị ước lượng.
- Phương pháp Jacobi đưa ma trận về dạng đường chéo bằng các phép quay phẳng. Mỗi phép quay làm tổng bình phương các phần tử ngoài đường chéo giảm $2a_{pq}^2$, và sau vài vòng quét, sự hội tụ là hội tụ bậc hai.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\bar{\mathbf{x}}$ | liên hợp phức của một vectơ, lấy theo từng thành phần | @sec:real-eigenvalues |
| $\Lambda$ | ma trận đường chéo của các trị riêng | @sec:spectral-theorem |
| $Q$ | một ma trận trực giao có các cột là vectơ riêng | @sec:spectral-theorem |
| $\mathbf{x}^{\mathsf T}A\mathbf{x}$ | dạng toàn phương của $A$, năng lượng của nó tại $\mathbf{x}$ | @sec:principal-axes |
| $LL^{\mathsf T}$ | phân tích Cholesky của một ma trận xác định dương | @sec:cholesky |
| $R(\mathbf{x})$ | thương Rayleigh của một ma trận đối xứng tại $\mathbf{x}$ | @sec:rayleigh |
| $\operatorname{off}(A)$ | căn bậc hai của tổng bình phương các phần tử ngoài đường chéo | @sec:rayleigh |
