---
title: "Tóm tắt"
source: content/F9-forcing/10-measurable-cardinals/summary.md
source_hash: "612e18a7"
translator: agent
reviewed_by: ""
---

- Một bản số không đếm được $\kappa$ là đo được nếu có một siêu lọc không chính trên $\kappa$ đóng với các giao của ít hơn $\kappa$ tập (@def:msbl-measurable). Bản số nhỏ nhất mà trên đó có một siêu lọc không chính đầy đủ đếm được là một bản số đo được (@prop:msbl-least).
- Mỗi bản số đo được là không đạt tới được (@thm:msbl-inaccessible), và có $\kappa$ bản số không đạt tới được nhỏ hơn nó (@prop:msbl-many-inaccessibles).
- Mỗi bản số đo được có một siêu lọc chuẩn tắc (@thm:msbl-normal). Nếu $U$ chuẩn tắc, thì mỗi phép tô màu các tập con hữu hạn của $\kappa$ với ít hơn $\kappa$ màu đều thuần nhất trên một tập thuộc $U$ (@thm:msbl-rowbottom).
- Một công thức đúng trong $\operatorname{Ult}(\mathbf{V}, U)$ khi và chỉ khi nó đúng tại các điểm của một tập lớn (@thm:msbl-los). Siêu lũy thừa bị chặn dưới tốt khi và chỉ khi $U$ là đầy đủ đếm được (@thm:msbl-ultrapower-wf).
- Một bản số đo được cũng chính là điểm tới hạn của một phép nhúng sơ cấp $j : \mathbf{V} \to M$ (@thm:msbl-embedding). Lớp $M$ chứa mọi dãy có độ dài $\kappa$ các phần tử của nó, nhưng không chứa $U$ (@prop:msbl-closure).
- Nếu có một bản số đo được, thì $\mathbf{V} \ne \mathbf{L}$ (@thm:msbl-scott), chỉ có đếm được số thực thuộc $\mathbf{L}$ (@thm:msbl-reals-of-l), và $\omega_1$ không đạt tới được trong $\mathbf{L}$ (@cor:msbl-omega-one).
- Forcing với ít hơn $\kappa$ điều kiện bảo toàn tính đo được của $\kappa$ (@thm:msbl-levy-solovay). Vậy các bản số đo được không quyết định CH (@cor:msbl-ch).
- Các bản số mạnh, bản số Woodin và bản số siêu compact đòi hỏi $M$ gần $\mathbf{V}$ hơn (@def:msbl-large). Trường hợp tốt nhất $M = \mathbf{V}$ không thể xảy ra (@thm:msbl-kunen).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f <_U g$ | $f(\xi) < g(\xi)$ trên một tập thuộc $U$ | @sec:msbl-normal |
| $[A]^n$ | tập các tập con của $A$ có $n$ phần tử | @sec:msbl-normal |
| $[A]^{<\omega}$ | tập các tập con hữu hạn của $A$ | @sec:msbl-normal |
| $[f]$ | phần tử của siêu lũy thừa mà $f$ đại diện | @sec:msbl-ultrapower |
| $\operatorname{Ult}(\mathbf{V}, U)$ | siêu lũy thừa của vũ trụ theo $U$ | @sec:msbl-ultrapower |
| $c_x$ | hàm hằng có giá trị $x$ | @sec:msbl-ultrapower |
| $j$ | một phép nhúng sơ cấp của $\mathbf{V}$ vào một lớp $M$ | @sec:msbl-embedding |
| $\operatorname{crit}(j)$ | điểm tới hạn của $j$, số thứ tự nhỏ nhất mà $j$ dời | @sec:msbl-embedding |
| $U_j$ | siêu lọc $\{X \subseteq \kappa : \kappa \in j(X)\}$ | @sec:msbl-embedding |
| $0^\#$ | không thăng, lý thuyết của $\omega$ phần tử không phân biệt được cho $\mathbf{L}$ | @sec:msbl-reals-of-l |
