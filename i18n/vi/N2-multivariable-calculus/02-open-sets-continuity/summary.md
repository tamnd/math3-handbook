---
title: Tóm tắt
source: content/N2-multivariable-calculus/02-open-sets-continuity/summary.md
source_hash: "da20fc1b"
translator: agent
reviewed_by: ""
---

- Hình cầu mở $B(\mathbf{a}, r)$ là tập các điểm có khoảng cách tới $\mathbf{a}$ nhỏ hơn $r$. Một tập là mở nếu nó chứa một hình cầu quanh mỗi điểm của nó. Một tập đóng là một tập có phần bù là mở (@def:open-set, @def:closed-set).
- Hợp của các tập mở và giao hữu hạn của các tập mở là các tập mở. Giao và hợp hữu hạn của các tập đóng là các tập đóng (@prop:top-unions-intersections).
- Phần trong $\operatorname{int} A$ là tập mở lớn nhất nằm trong $A$, bao đóng $\overline{A}$ là tập đóng nhỏ nhất chứa $A$, và biên là $\partial A = \overline{A} \setminus \operatorname{int} A$ (@prop:top-interior-closure).
- Một dãy trong $\mathbb{R}^n$ hội tụ khi và chỉ khi mỗi tọa độ hội tụ (@prop:coordinatewise-convergence). Một tập là đóng khi và chỉ khi nó chứa các giới hạn của các dãy hội tụ của nó (@prop:top-closed-sequences), và mỗi dãy Cauchy đều hội tụ (@prop:top-cauchy-complete).
- Mỗi dãy bị chặn trong $\mathbb{R}^n$ có một dãy con hội tụ (@thm:bolzano-weierstrass-rn). Một tập là compact nếu mỗi dãy trong nó có một dãy con hội tụ trong tập, và các tập compact chính là các tập đóng bị chặn (@thm:heine-borel).
- Ta định nghĩa giới hạn và tính liên tục bằng chuẩn như trong N1. Tổng, tích, thương và hợp của các hàm liên tục là liên tục (@prop:top-continuity-rules). Một giới hạn phải đúng dọc mọi đường đi tới điểm, không chỉ dọc các đường thẳng (@ex:top-limit-along-lines).
- Nghịch ảnh của các tập mở qua các ánh xạ liên tục là mở, và điều tương tự đúng với các tập đóng (@prop:top-preimages). Vậy các tập như $\{g < c\}$ là mở, và các tập mức $\{g = c\}$ của một hàm liên tục $g$ là các tập đóng.
- Một hàm liên tục trên một tập compact khác rỗng có một giá trị lớn nhất và một giá trị nhỏ nhất (@thm:extreme-value-rn), và nó liên tục đều (@thm:uniform-continuity-rn).
- Một tập là liên thông đường nếu mỗi hai điểm của nó được nối bởi một đường đi trong tập. Mỗi tập lồi có tính chất này, và một hàm liên tục trên một tập liên thông đường nhận mọi giá trị nằm giữa hai giá trị của nó (@prop:path-connected-ivt).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B(\mathbf{a}, r)$ | hình cầu mở bán kính $r$ quanh một điểm $\mathbf{a}$ của $\mathbb{R}^n$ | @sec:top-open-sets |
| $\overline{B}(\mathbf{a}, r)$ | hình cầu đóng bán kính $r$ quanh một điểm $\mathbf{a}$ của $\mathbb{R}^n$ | @sec:top-open-sets |
| $\operatorname{int} A$ | phần trong của một tập $A$ của $\mathbb{R}^n$ | @sec:top-open-sets |
| $\overline{A}$ | bao đóng của một tập $A$ của $\mathbb{R}^n$ | @sec:top-open-sets |
| $\partial A$ | biên của một tập $A$ của $\mathbb{R}^n$ | @sec:top-open-sets |
