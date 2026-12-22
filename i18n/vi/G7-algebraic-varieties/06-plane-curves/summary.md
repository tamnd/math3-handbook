---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/06-plane-curves/summary.md
source_hash: "1f257b91"
translator: agent
reviewed_by: ""
---


- Một đường cong phẳng đại số là một dạng khác không $F$ sai khác một nhân tử hằng, và cho phép các nhân tử bội (@def:pcrv-curve). Các đường cong bậc $d$ lập thành một không gian xạ ảnh có số chiều $\frac{1}{2}d(d + 3)$.
- Phần thấp nhất của phương trình tại $p$ cho bội $m_p(F)$ và các tiếp tuyến (@def:pcrv-multiplicity). Chúng không phụ thuộc vào tọa độ (@prop:pcrv-invariant).
- Một điểm là trơn trên $F$ nếu $m_p(F) = 1$. Khi đó vành địa phương của nó là một vành định giá rời rạc, và mỗi đường thẳng đi qua $p$ trừ tiếp tuyến cho một phần tử đơn trị hóa (@thm:pcrv-dvr).
- Một đường thẳng đi qua $p$ gặp $F$ tại $p$ với cấp ít nhất $m_p(F)$, và với cấp lớn hơn khi và chỉ khi nó là một tiếp tuyến (@prop:pcrv-lines).
- Nếu $\operatorname{char} k \ne 2$ thì một điểm kép không nằm trên thành phần bội nào tương đương hình thức với gốc tọa độ trên $y^2 = x^{n + 1}$ với đúng một $n \ge 1$ (@thm:pcrv-double-points). Số $n$ có được từ việc bổ sung thành bình phương.
- Nếu $2(d - 1) \ne 0$ trong $k$ thì các điểm uốn là các điểm trơn mà tại đó Hesse bằng $0$ (@thm:pcrv-hessian). Khi đó một đường cong trơn bậc ít nhất $3$ có một điểm uốn (@cor:pcrv-flex).
- Nếu $\operatorname{char} k \ne 2, 3$ thì mọi đường bậc ba bất khả quy là $y^2z = x^3 + axz^2 + bz^3$ trong các tọa độ thích hợp, và nó trơn khi và chỉ khi $4a^3 + 27b^2 \ne 0$. Có một đường bậc ba bất khả quy có điểm nút và một đường có điểm lùi, sai khác tọa độ (@thm:pcrv-cubics).
- Một điểm bội $m$ tốn $\frac{1}{2}m(m + 1)$ điều kiện. Với nhiều điểm đây là một chặn trên (@prop:pcrv-conditions).
- Một đường cong bất khả quy bậc $d$ có một điểm bội $d - 1$ là hữu tỉ (@prop:pcrv-monoid).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $m_p(F)$, $m_p(f)$ | bội của điểm $p$ trên đường cong | @sec:pcrv-multiplicity |
| $\operatorname{ord}_p(G)$ | cấp của một hàm hoặc một dạng tại một điểm trơn $p$ của một đường cong | @sec:pcrv-order |
| $A_n$ | kiểu của một điểm kép trông giống như $y^2 = x^{n + 1}$ | @sec:pcrv-double |
| $H(F)$, $h_F$ | ma trận các đạo hàm cấp hai của $F$, và định thức của nó | @sec:pcrv-hessian |
| $S_d$ | không gian các dạng bậc $d$ theo $x, y, z$, cùng với $0$ | @sec:pcrv-systems |
