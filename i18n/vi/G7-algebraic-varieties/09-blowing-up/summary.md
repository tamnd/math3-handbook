---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/09-blowing-up/summary.md
source_hash: "c826639a"
translator: agent
reviewed_by: ""
---

- Phép nổ tại một điểm thay điểm đó bằng tập mọi hướng tại điểm ấy. Với mặt phẳng, phép nổ có hai bản đồ, $(x, y_1) \mapsto (x, xy_1)$ và $(x_1, y) \mapsto (x_1y, y)$ (@def:blw-plane, @def:blw-variety).
- Tại một điểm trơn của một mặt, phép nổ lại trơn, và $E$ đẳng cấu với $\mathbb{P}^1$ (@prop:blw-local).
- Biến đổi ngặt của $f$ là $f_1 = f(x, xy_1)/x^m$. Nó cắt $E$ tại các hướng của các tiếp tuyến (@prop:blw-strict).
- Với $X \subseteq \mathbb{A}^n$ tập ngoại lệ gồm các đường thẳng của nón tiếp xúc. Nón này dùng phần thấp nhất của mọi phần tử của $I(X)$ (@thm:blw-tangent-cone).
- Hữu hạn phép nổ làm cho một đường cong phẳng không có nhân tử bội trở thành trơn, trong mọi đặc số. Mỗi bước làm $\delta$ giảm đi $m(m - 1)/2$ (@thm:blw-resolution). Nếu $\operatorname{char} k \ne 2$ thì kiểu $A_n$ trở thành $A_{n - 2}$ (@prop:blw-double).
- Nếu $F$ và $G$ không có thành phần chung nào đi qua $p$ thì $i_p(F, G) = \sum_q m_q(F)m_q(G)$, lấy trên $p$ và các điểm vô cùng gần của nó (@thm:blw-noether).
- Trong đặc số $0$ một đường cong bất khả quy bậc $d$ có giống hình học $(d - 1)(d - 2)/2 - \sum_q m_q(m_q - 1)/2$ (@thm:blw-genus).
- Phép biến đổi Cremona bậc hai là ba phép nổ rồi đến ba phép co (@prop:blw-cremona). Một mặt bậc hai được nổ tại một điểm là một mặt phẳng được nổ tại hai điểm (@prop:blw-quadric).
- Trên một mặt phẳng được nổ tại $r$ điểm, hai đường cong không có thành phần chung có $dd' - \sum_i m_im_i'$ điểm chung, đếm cả bội (@thm:blw-classes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\widetilde{X}$, $\sigma$ | phép nổ một đa tạp $X$ tại một điểm, và ánh xạ của nó lên $X$ | @sec:blw-point |
| $E$, $E_i$ | đường cong ngoại lệ của một phép nổ, và đường cong nằm trên $p_i$ | @sec:blw-point |
| $\widetilde{C}$ | biến đổi ngặt của một đường cong $C$ | @sec:blw-strict |
| $C_0X$ | nón tiếp xúc của $X$ tại $0$ | @sec:blw-strict |
| $f_*$ | phần thấp nhất của $f$ tại gốc tọa độ | @sec:blw-strict |
| $\delta(p)$ | số chiều của $\mathcal{O}'/\mathcal{O}$ với vành địa phương $\mathcal{O}$ của một đường cong tại $p$ và bao đóng nguyên $\mathcal{O}'$ của nó | @sec:blw-resolution |
| $m_q(F)$ | bội của $F$ tại một điểm vô cùng gần $q$ | @sec:blw-noether |
| $(d; m_1, \dots, m_r)$ | lớp của một đường cong trên mặt phẳng được nổ tại $r$ điểm | @sec:blw-classes |
