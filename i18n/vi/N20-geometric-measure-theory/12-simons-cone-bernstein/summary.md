---
title: "Tóm tắt"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/summary.md
source_hash: "448d97fb"
translator: agent
reviewed_by: ""
---

- Một siêu mặt có tính đối xứng của $S^k \times S^k$ là một đường cong trong góc phần tư, và diện tích của nó là độ dài với trọng số $(uv)^k$ (@prop:scon-weight). Nón là đường chéo, với chi phí $\frac{\sqrt2}{2k+1}$.
- Biến phân bậc hai của diện tích là $\int_M \lvert \nabla \varphi \rvert^2 - \lvert A \rvert^2 \varphi^2$ (@thm:scon-second-variation). Phần chính quy của một tập cực tiểu hóa chu vi là ổn định (@prop:scon-minimizer-stable).
- Một nón cực tiểu có $\lvert A \rvert^2 = c / r^2$ là ổn định khi và chỉ khi $c \le \frac{(n-3)^2}{4}$ (@prop:scon-cone-stability).
- Trên một siêu mặt cực tiểu, $\frac12 \Delta \lvert A \rvert^2 = \lvert \nabla A \rvert^2 - \lvert A \rvert^4$ (@thm:scon-simons-identity).
- Với $3 \le n \le 7$, một nón cực tiểu ổn định trơn ở ngoài đỉnh của nó là một siêu phẳng (@thm:scon-stable-cones).
- Biên của một tập cực tiểu hóa chu vi trong $\mathbb{R}^n$ là trơn với $n \le 7$. Các điểm kỳ dị của nó là cô lập với $n = 8$, và tập kỳ dị có số chiều không quá $n - 8$ với $n \ge 9$ (@thm:scon-regularity).
- Nón trên $S^k \times S^k$ có diện tích nhỏ nhất với $k \ge 3$, nhờ một trường có divergence mang một dấu xác định ở mỗi phía (@thm:scon-simons). Vậy số chiều $8$ là tốt nhất (@cor:scon-sharp).
- Một nghiệm của phương trình mặt cực tiểu trên toàn bộ $\mathbb{R}^m$ là hàm affine với $m \le 7$ (@thm:scon-bernstein), và với mọi $m$ nếu gradient của nó bị chặn (@thm:scon-moser). Trên $\mathbb{R}^8$ có những nghiệm khác (@rem:scon-nonaffine).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M_\gamma$ | siêu mặt trên một đường cong $\gamma$ trong góc phần tư | @sec:scon-opening |
| $A$, $\lvert A \rvert$ | dạng cơ bản thứ hai của một siêu mặt, và căn bậc hai của tổng bình phương các độ cong chính | @sec:scon-second-variation |
| $H$ | độ cong trung bình, tổng của các độ cong chính | @sec:scon-second-variation |
| $Q(\varphi)$ | biến phân bậc hai của diện tích theo hướng $\varphi$ | @sec:scon-second-variation |
| $\delta_i f$ | thành phần thứ $i$ của gradient của $f$ dọc theo một siêu mặt | @sec:scon-simons-identity |
| $\lvert \nabla A \rvert$ | độ dài của đạo hàm của dạng cơ bản thứ hai | @sec:scon-simons-identity |
| $\xi$ | trường $\nabla f / \lvert \nabla f \rvert$ của nón Simons | @sec:scon-simons-cone |
| $\lambda_1(R)$ | trị riêng đầu tiên của biến phân bậc hai trên vành $1 < r < R$ của một nón | @sec:scon-computing |
