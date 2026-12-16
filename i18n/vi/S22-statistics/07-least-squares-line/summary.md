---
title: Tóm tắt
source: content/S22-statistics/07-least-squares-line/summary.md
source_hash: "2e57a982"
translator: agent
reviewed_by: ""
---

1. Với một đường thẳng $y = a + bx$, phần dư của một điểm là $e_i = y_i - \hat{y}_i$, giá trị quan sát trừ đi giá trị dự đoán. Tổng bình phương phần dư $\sum e_i^2$ đo độ lệch của đường thẳng.
2. Trong các đường nằm ngang, đường $y = \bar{y}$ có tổng bình phương phần dư nhỏ nhất, bằng $n\sigma_y^2$.
3. Đường thẳng bình phương tối thiểu có hệ số góc $b = r\frac{\sigma_y}{\sigma_x}$ và đi qua điểm trung bình $(\bar{x}, \bar{y})$. Theo điểm z, nó dự đoán $z_y = r z_x$.
4. Khi $|r| < 1$, giá trị dự đoán nằm gần trung bình hơn giá trị đã cho, tính theo đơn vị chuẩn. Hiệu ứng hồi quy này không cần nguyên nhân nào. Gán cho nó một nguyên nhân là ngụy biện hồi quy.
5. Các phần dư của đường thẳng bình phương tối thiểu có tổng bằng 0, không tương quan với $x$, và có độ lệch chuẩn $\sigma_e = \sigma_y\sqrt{1 - r^2}$.
6. Phương sai của $y$ tách thành phương sai của các dự đoán và phương sai của các phần dư. Phần của các dự đoán là hệ số xác định $r^2$.
7. Một biểu đồ phần dư biểu diễn các phần dư theo $x$. Một dải không có hình mẫu ủng hộ đường thẳng. Một đường cong hay một độ phân tán tăng dần là một lời cảnh báo.
8. Một dự đoán bên ngoài khoảng của số liệu là một phép ngoại suy và có thể sai rất nhiều. Để dự đoán $x$ từ $y$, hãy dùng đường thẳng bình phương tối thiểu thứ hai, không dùng đường thẳng thứ nhất giải theo $x$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{y}$ | giá trị của $y$ mà một đường thẳng dự đoán | @sec:lsl-residuals |
| $e_i$ | phần dư của điểm $(x_i, y_i)$ | @sec:lsl-residuals |
| $\sigma_e$ | độ lệch chuẩn của các phần dư | @sec:lsl-fit |
