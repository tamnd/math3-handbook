---
title: Tóm tắt
source: content/A1-linear-algebra/07-determinants/summary.md
source_hash: "bec1ac35"
translator: agent
reviewed_by: ""
---

- Diện tích có dấu của hình bình hành dựng trên $(a, b)$ và $(c, d)$ là $ad - bc$. Dấu của nó cho biết cạnh thứ hai có đi sau cạnh thứ nhất theo chiều ngược kim đồng hồ hay không. Tích hỗn tạp cho thể tích có dấu của một hình hộp theo cách tương tự.
- Một hàm định thức tuyến tính theo từng hàng, bằng 0 khi có hai hàng bằng nhau, và bằng 1 tại $I$. Với mỗi cỡ $n$ có đúng một hàm như vậy (@thm:det-unique), và đó là $\det$.
- Đổi chỗ hai hàng làm đổi dấu $\det A$. Nhân một hàng với $c$ thì $\det A$ được nhân với $c$. Cộng một bội của một hàng vào một hàng khác không làm thay đổi $\det A$.
- Định thức của một ma trận tam giác bằng tích các phần tử trên đường chéo. Vì vậy phép khử tính $\det A$ bằng $\pm$ tích các phần tử trụ, với dấu tùy theo số phép đổi chỗ, trong khoảng $\tfrac13 n^3$ phép nhân.
- Định thức là tổng của $n!$ số hạng, mỗi số hạng ứng với một hoán vị và mang dấu của hoán vị đó (@thm:det-formula). Từ công thức này, $\det A^{\mathsf T} = \det A$, nên mọi quy tắc về hàng cũng đúng cho cột.
- Khai triển theo phần bù đại số viết $\det A$ dọc theo một hàng hay một cột bất kỳ qua các định thức cấp $n - 1$, với các dấu xếp theo kiểu bàn cờ. Cách này tốt cho các ma trận có nhiều số 0 và cho các chứng minh, nhưng chi phí của nó tăng như $n!$.
- Một ma trận vuông khả nghịch khi và chỉ khi $\det A \neq 0$. Quy tắc tích $\det AB = \det A \det B$ đúng với mọi ma trận vuông cùng cỡ, và $\det A^{-1} = 1/\det A$.
- Ma trận phụ hợp cho $A^{-1} = \operatorname{adj} A / \det A$, và quy tắc Cramer cho mỗi ẩn dưới dạng thương của hai định thức. Cả hai là công thức dành cho chứng minh và cho các hệ nhỏ; với các hệ lớn, phép khử nhanh hơn và chính xác hơn.
- Một ma trận $A$ nhân mọi diện tích hay thể tích với $|\det A|$, và nó giữ nguyên định hướng khi và chỉ khi $\det A > 0$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\det A$ | định thức của ma trận vuông $A$ | @sec:three-rules |
| $\operatorname{sgn} \sigma$ | dấu của hoán vị $\sigma$ | @sec:permutations |
| $M_{ij}$ | định thức con của $A$ ứng với hàng $i$ và cột $j$ | @sec:cofactors |
| $C_{ij}$ | phần bù đại số $(-1)^{i+j} M_{ij}$ | @sec:cofactors |
| $\operatorname{adj} A$ | ma trận phụ hợp của $A$, ma trận chuyển vị của ma trận các phần bù đại số | @sec:cramer |
| $\operatorname{vol} S$ | thể tích của một miền $S$, hay diện tích của nó trong mặt phẳng | @sec:volume-scaling |
