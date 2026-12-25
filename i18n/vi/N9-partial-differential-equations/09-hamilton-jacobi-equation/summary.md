---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/summary.md
source_hash: "777add57"
translator: agent
reviewed_by: ""
---

- Khoảng cách tới một tập đóng giải phương trình eikonal $|\nabla u| = 1$ tại những nơi nó khả vi (@prop:phj-distance). Trong một hình tròn không tồn tại nghiệm lớp $C^1$ nào với $u = 0$ trên biên.
- Hệ đặc trưng của $F(\nabla u, u, x) = 0$ là $x' = D_pF$, $z' = p \cdot D_pF$, $p' = -D_xF - pF_z$ (@prop:phj-characteristics). Nếu dữ kiện không đặc trưng đối với độ dốc đã chọn thì có đúng một nghiệm lớp $C^2$ gần điểm đó (@thm:phj-local).
- Bao hình của một họ nghiệm là một nghiệm (@prop:phj-envelope).
- Khoảng cách tới một đường cong trơn là độ dài dọc theo các pháp tuyến, nhiều nhất là cho tới tiêu điểm ở khoảng cách $\frac1\kappa$ (@prop:phj-eikonal). Với $x_2 = x_1^2$, tiêu điểm đầu tiên là $(0, \frac12)$.
- Với $u_t + H(\nabla u) = 0$, các đường đặc trưng là các đường thẳng có độ dốc $\nabla u$ không đổi. Nghiệm trơn có thể kết thúc sau một thời gian hữu hạn (@prop:phj-smooth).
- Với $H$ lồi và siêu tuyến tính, hàm $L(q) = \max_p (p \cdot q - H(p))$ lồi và siêu tuyến tính, và $H(p) = \max_q (p \cdot q - L(q))$ (@prop:phj-duality).
- Công thức Hopf-Lax $u(x, t) = \min_y \{ tL(\frac{x - y}{t}) + g(y) \}$ cho một hàm Lipschitz giải phương trình tại mọi nơi nó khả vi, và do đó hầu khắp nơi (@thm:phj-hopf-lax, @prop:phj-rademacher).
- Phương trình thỏa mãn hầu khắp nơi không xác định được $u$. Nếu $H$ thuộc lớp $C^2$ và lồi đều thì nghiệm Hopf-Lax nửa lõm với hằng số $\frac{1}{\theta t}$ (@prop:phj-semiconcave), và nó là nghiệm duy nhất thuộc loại này (@thm:phj-unique).
- Trên một lưới của đường thẳng, cực tiểu được tính trong thời gian tuyến tính nhờ một bao dưới của các parabol. Các lượt quét theo bốn thứ tự tính được một khoảng cách trong mặt phẳng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d_K$ | khoảng cách từ một điểm tới tập đóng $K$ | @sec:phj-opening |
| $H$ | hàm Hamilton, một hàm của độ dốc $p$ | @sec:phj-hamilton |
| $L$ | Lagrangian của một hàm Hamilton $H$, tức liên hợp lồi của nó | @sec:phj-duality |
| $\theta$ | hằng số lồi đều của hàm Hamilton $H$ | @sec:phj-uniqueness |
