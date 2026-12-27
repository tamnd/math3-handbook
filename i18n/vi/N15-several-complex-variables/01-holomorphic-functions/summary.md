---
title: "Tóm tắt"
source: content/N15-several-complex-variables/01-holomorphic-functions/summary.md
source_hash: "5ffb7101"
translator: agent
reviewed_by: ""
---

- Một hàm chỉnh hình có đạo hàm trên $\mathbb{C}$ tại mỗi điểm. Đó cũng chính là các hàm liên tục và chỉnh hình theo từng biến, các tổng của chuỗi lũy thừa, và các hàm thuộc lớp $C^1$ có $\bar\partial f = 0$ (@thm:hsev-equivalent).
- Các giá trị trên hình xuyến cho ta các giá trị trong đa đĩa (@thm:hsev-cauchy).
- Một hàm bị chặn địa phương và chỉnh hình theo từng biến thì chỉnh hình (@prop:hsev-osgood).
- Chuỗi Taylor hội tụ trong mỗi đa đĩa là tập con của tập mở (@thm:hsev-taylor), với các ước lượng Cauchy (@prop:hsev-estimates) và các giá trị trung bình (@prop:hsev-mean).
- Các định lý về tính đồng nhất, cực đại, giới hạn và họ chuẩn tắc vẫn đúng (@thm:hsev-identity, @thm:hsev-maximum, @thm:hsev-weierstrass, @thm:hsev-montel). Với $n \ge 2$, không điểm không bao giờ cô lập.
- Định thức thực của một ánh xạ chỉnh hình là $\lvert \det F' \rvert^2$ (@prop:hsev-jacobian). Ở nơi $\det F' \ne 0$, ánh xạ có một ánh xạ ngược chỉnh hình ở gần điểm đó (@thm:hsev-inverse).
- Trên các dạng, ta có $d = \partial + \bar\partial$, và $\bar\partial$ giao hoán với kéo lùi bởi các ánh xạ chỉnh hình (@prop:hsev-dbar).
- Một ánh xạ chỉnh hình từ một miền bị chặn vào chính nó với $F(a) = a$ và $F'(a) = I$ là ánh xạ đồng nhất (@thm:hsev-cartan).
- Với $n \ge 2$, hình cầu và đa đĩa không song chỉnh hình với nhau (@thm:hsev-poincare).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle z, w \rangle$ | tích vô hướng $\sum_j z_j \bar w_j$ | @sec:hsev-space |
| $B_n$ | hình cầu đơn vị của $\mathbb{C}^n$ | @sec:hsev-space |
| $P(a, r)$ | đa đĩa có tâm $a$ và các bán kính $r$ | @sec:hsev-space |
| $\mathbb{T}(a, r)$ | biên đặc biệt của đa đĩa đó, một hình xuyến | @sec:hsev-space |
| $\Delta$, $\Delta^n$ | đĩa đơn vị và đa đĩa đơn vị | @sec:hsev-space |
| $\partial_j$, $\bar\partial_j$ | các đạo hàm Wirtinger theo $z_j$ | @sec:hsev-space |
| $\mathcal{O}(\Omega)$ | các hàm chỉnh hình trên $\Omega$ | @sec:hsev-cauchy |
| $K_\delta$ | các điểm cách $K$ không quá $\delta$ theo chuẩn $\lvert \cdot \rvert_\infty$ | @sec:hsev-series |
| $F'$, $J_F$ | ma trận phức của $F$ và định thức thực của $F$ | @sec:hsev-maps |
| $\partial$, $\bar\partial$ | hai phần của $d$ trên các dạng | @sec:hsev-forms |
| $\varphi_a$ | tự đẳng cấu của hình cầu đổi chỗ $a$ và 0 | @sec:hsev-ball |
