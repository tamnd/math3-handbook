---
title: "Tóm tắt"
source: content/A7-commutative-algebra/06-nullstellensatz/summary.md
source_hash: "eb38886a"
translator: agent
reviewed_by: ""
---

- Một trường là đại số affine trên $k$ thì là một mở rộng hữu hạn của $k$ (@thm:nlst-zariski). Vậy kéo lùi của các iđêan tối đại của đại số affine là iđêan tối đại (@prop:nlst-residue-fields).
- Trên một trường đóng đại số, các iđêan tối đại của $k[x_1, \dots, x_n]$ là các iđêan $\mathfrak{m}_a$, và một hệ không có không điểm thì có một chứng chỉ $1 = \sum g_i f_i$ (@thm:nlst-weak). Trên một trường bất kỳ, các không điểm nằm trong $\overline{k}^n$, còn chứng chỉ có hệ số trong $k$ (@cor:nlst-any-field).
- Theo thủ thuật Rabinowitsch, $f \in \operatorname{rad}(J)$ đúng khi $1 \in (J, 1 - tf)$ (@lem:nlst-rabinowitsch). Vậy $I(V(J)) = \operatorname{rad}(J)$ trên một trường đóng đại số (@thm:nlst-strong).
- Các iđêan căn tương ứng với các đa tạp affine, các iđêan nguyên tố với các đa tạp bất khả quy, và các iđêan tối đại với các điểm (@prop:nlst-varieties).
- Mọi đại số affine $A \neq 0$ đều hữu hạn trên một vành đa thức $k[y_1, \dots, y_d]$ (@prop:nlst-finite-field-normalization). Khi $k$ vô hạn, các $y_j$ có thể là các tổ hợp tuyến tính của các phần tử sinh (@thm:nlst-noether-normalization).
- Số chiều của một miền affine là bậc siêu việt của trường các thương của nó, và mọi xích tối đại các iđêan nguyên tố đều có độ dài này (@thm:nlst-dimension). Đặc biệt, $\dim k[x_1, \dots, x_n] = n$ (@cor:nlst-polynomial-dimension).
- Trong một miền affine, $\operatorname{ht}\mathfrak{p} + \dim A/\mathfrak{p} = \dim A$ (@prop:nlst-catenary).
- Trong một vành Jacobson, mọi iđêan nguyên tố đều là một giao của các iđêan tối đại. Một đại số có hữu hạn phần tử sinh trên một vành Jacobson là một vành Jacobson (@prop:nlst-jacobson), và các trường thặng dư của $\mathbb{Z}[x_1, \dots, x_n]$ là hữu hạn (@prop:nlst-z-residue).
- Với $n \geq 2$ và các đa thức bậc không quá $d$ theo $n$ biến không có không điểm chung trong $\overline{k}^n$, có một chứng chỉ với $\deg(g_i f_i) \leq \max(3, d)^n$ (@eq:nlst-kollar). Có thể cần tới bậc cỡ $d^n$ (@ex:nlst-degree, @exr:nlst-degree-three).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V(J)$ | các không điểm chung trong $k^n$ của các đa thức trong $J$ | @sec:nlst-opening |
| $k[a_1, \dots, a_n]$ | đại số affine trên $k$ sinh bởi $a_1, \dots, a_n$ | @sec:nlst-zariski |
| $\mathfrak{m}_a$ | iđêan tối đại $(x_1 - a_1, \dots, x_n - a_n)$ của điểm $a$ | @sec:nlst-weak |
| $\overline{k}$ | một bao đóng đại số của $k$ | @sec:nlst-weak |
| $I(X)$ | iđêan các đa thức triệt tiêu trên $X$ | @sec:nlst-strong |
| $k[X]$ | vành tọa độ của một đa tạp affine $X$ | @sec:nlst-strong |
