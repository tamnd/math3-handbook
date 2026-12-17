---
title: Tóm tắt
source: content/N2-multivariable-calculus/09-lagrange/summary.md
source_hash: "0e87691d"
translator: agent
reviewed_by: ""
---

- Một cực trị có điều kiện là một giá trị lớn nhất hoặc nhỏ nhất của $f$ trong các điểm của một tập $S$, thường là một tập mức $\{g = c\}$ (@def:constrained-extremum). Tại một điểm như vậy, gradient của $f$ không nhất thiết bằng không, nhưng nó trực giao với vận tốc của mỗi đường cong trong $S$ đi qua điểm đó (@prop:lag-curve-velocity).
- Nếu $f$ có cực trị địa phương trên $\{g = c\}$ tại $\mathbf{a}$ và $\nabla g(\mathbf{a}) \ne \mathbf{0}$, thì $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$ với một số $\lambda$, gọi là nhân tử Lagrange (@thm:lagrange-one-constraint, @def:lagrange-multiplier). Chứng minh viết tập mức thành một đồ thị nhờ định lý hàm ẩn.
- Các ứng viên là các điểm tới hạn của hàm Lagrange $L = f - \lambda (g - c)$, cùng với các điểm tại đó $\nabla g = \mathbf{0}$. Quy tắc không cho ứng viên nào ở loại điểm thứ hai, và chúng có thể là điểm cực trị (@pit:lag-degenerate).
- Với $m$ ràng buộc có các gradient độc lập tuyến tính tại $\mathbf{a}$, $\nabla f(\mathbf{a})$ là một tổ hợp của $m$ gradient đó (@thm:lagrange-several-constraints). Chứng minh cho thấy $\nabla f(\mathbf{a})$ trực giao với không gian null của $D\mathbf{g}(\mathbf{a})$, nên nó nằm trong không gian hàng.
- Nhân tử là tốc độ thay đổi của giá trị cực trị theo mức $c$ (@prop:lag-multiplier-rate).
- Nhân tử giúp tìm hình hộp lớn nhất nằm trong một ellipsoid, điểm gần nhất của một đường cong, và chứng minh bất đẳng thức giữa các trung bình (@prop:lag-am-gm). Các giá trị cực trị của $\mathbf{x} \cdot A\mathbf{x}$ trên mặt cầu đơn vị là trị riêng lớn nhất và nhỏ nhất của một ma trận đối xứng $A$, đạt tại các vectơ riêng (@prop:rayleigh-quotient-extremum).
- Trên một miền $g \le c$, một điểm cực trị là một điểm tới hạn bên trong hoặc một điểm của mép. Một cực đại trên mép có $\lambda \ge 0$, và một cực tiểu có $\lambda \le 0$ (@prop:lag-boundary-sign). Các điều kiện Karush, Kuhn và Tucker mở rộng điều này cho nhiều bất đẳng thức (@rem:lag-kkt).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | hàm Lagrange của $f$ và một ràng buộc $g = c$ | @sec:lag-theorem |
