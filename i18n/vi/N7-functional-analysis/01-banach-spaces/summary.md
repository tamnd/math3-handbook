---
title: Tóm tắt
source: content/N7-functional-analysis/01-banach-spaces/summary.md
source_hash: "239c7566"
translator: agent
reviewed_by: ""
---

- Các không gian đầu tiên là $C[0, 1]$ với chuẩn sup, các không gian dãy $\ell^p$ với $1 \le p \le \infty$, và các không gian con $c$, $c_0$ và $c_{00}$ của $\ell^\infty$ (@sec:bsp-examples). Với $p < q$, $\ell^p \subseteq \ell^q$, và mỗi bao hàm đều ngặt (@ex:bsp-inclusions). Chuẩn trong $\ell^p$ của một dãy hữu hạn được tính sau khi chia cho số hạng lớn nhất của nó (@alg:bsp-pnorm).
- Một không gian định chuẩn là đầy đủ đúng khi mỗi chuỗi hội tụ tuyệt đối đều hội tụ. Với tiêu chuẩn này, $\ell^p$ đầy đủ, và $c_0$ và $c$ đóng trong $\ell^\infty$ (@thm:bsp-ellp-complete). Mỗi không gian định chuẩn có một bổ sung đầy đủ, duy nhất sai khác một đẳng cấu đẳng cự (@thm:bsp-completion). Bổ sung đầy đủ của các đa thức với chuẩn sup là $C[0, 1]$.
- Trong số chiều hữu hạn, mọi chuẩn đều tương đương, và mọi ánh xạ tuyến tính đều bị chặn. Trong số chiều vô hạn, hình cầu đơn vị không compact, theo bổ đề Riesz, và một không gian Banach không có cơ sở Hamel đếm được (@sec:bsp-finite-dim).
- Chuẩn thương của $x + M$ là khoảng cách từ $x$ đến không gian con đóng $M$ (@def:bsp-quotient-norm). Nếu $X$ là một không gian Banach thì $X/M$ cũng vậy (@thm:bsp-quotient-banach). Một không gian con đóng có đối chiều hữu hạn là có bù (@def:bsp-complemented, @prop:bsp-finite-codim). @alg:bsp-quotient tìm chuẩn thương theo môđulô một đường thẳng trong $\mathbb{R}^n$.
- Trong một không gian lồi ngặt, mặt cầu đơn vị không chứa đoạn thẳng nào, và trong một không gian lồi đều, trung điểm của hai điểm cách xa nhau nằm sâu bên trong hình cầu (@def:bsp-uniformly-convex). $\ell^1$, $\ell^\infty$, $c_0$, $C[0, 1]$ và $L^1[0, 1]$ không lồi ngặt (@prop:bsp-not-strictly-convex). Theo các bất đẳng thức Clarkson, $L^p$ lồi đều với $1 < p < \infty$ (@prop:bsp-clarkson). Trong một không gian Banach lồi đều, mỗi điểm có đúng một điểm gần nhất trong một tập lồi đóng (@thm:bsp-nearest-point).
- $\ell^p$ với $p < \infty$, $c_0$ và $C[0, 1]$ là khả li, còn $\ell^\infty$ và $L^\infty[0, 1]$ thì không (@prop:bsp-ellinfty-nonseparable). Các hàm lều của hệ Faber-Schauder tạo thành một cơ sở Schauder của $C[0, 1]$, với các hệ số lấy từ các giá trị tại các điểm nhị phân (@thm:bsp-faber-schauder, @alg:bsp-faber). Một không gian có cơ sở Schauder thì khả li (@thm:bsp-basis-separable). Không gian của Enflo cho thấy điều ngược lại sai.
- Một đẳng cấu không gian định chuẩn là một song ánh tuyến tính, bị chặn theo cả hai chiều (@def:bsp-isomorphism). Các không gian $c$ và $c_0$ đẳng cấu nhưng không đẳng cự: hình cầu đơn vị của $c$ có một điểm cực biên, còn hình cầu đơn vị của $c_0$ không có điểm cực biên nào (@prop:bsp-c-c0).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c$ | không gian các dãy thực hội tụ, với chuẩn sup | @sec:bsp-examples |
| $c_0$ | không gian các dãy thực dần về 0, với chuẩn sup | @sec:bsp-examples |
| $c_{00}$ | không gian các dãy thực chỉ có hữu hạn số hạng khác 0 | @sec:bsp-examples |
| $X/M$ | thương của một không gian định chuẩn $X$ theo một không gian con đóng $M$, với chuẩn thương | @sec:bsp-quotient |
| $L_n f$ | đường gấp khúc đi qua các điểm $(m/2^n, f(m/2^n))$, hàm nội suy Faber-Schauder ở mức $n$ của $f$ | @sec:bsp-bases |
