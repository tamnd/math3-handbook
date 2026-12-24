---
title: Tóm tắt
source: content/G5-algebraic-topology/02-fundamental-group/summary.md
source_hash: "399b710c"
translator: agent
reviewed_by: ""
---

- Một vòng tại $x_0$ là một đường bắt đầu và kết thúc tại $x_0$, cũng tức là một ánh xạ từ đường tròn; các vòng $\omega_n$ đi $n$ lần quanh $S^1$ (@def:fgrp-loop, @eq:fgrp-omega).
- Đồng luân đường giữ cố định các đầu mút. Nó tương thích với tích, và tích các đường tuân theo các luật của một nhóm sai khác đồng luân đường, nhờ phép tham số hóa lại (@def:fgrp-path-homotopy, @lem:fgrp-product-classes, @prop:fgrp-path-laws).
- Các lớp vòng tại $x_0$ tạo thành nhóm cơ bản $\pi_1(X, x_0)$. Một đường $h$ từ $x_0$ đến $x_1$ cho một đẳng cấu $\beta_h$, và các tập lồi là đơn liên (@thm:fgrp-group, @thm:fgrp-basepoint, @ex:fgrp-convex).
- Một ánh xạ $f$ cảm sinh một đồng cấu $f_*$, với $(g f)_* = g_* f_*$. Một đồng luân chỉ thay đổi $f_*$ bởi một phép đổi điểm gốc, nên một tương đương đồng luân cảm sinh một đẳng cấu, và $\pi_1(X \times Y) \cong \pi_1(X) \times \pi_1(Y)$ (@def:fgrp-induced, @thm:fgrp-homotopy-invariance, @prop:fgrp-product).
- Các đường và các đồng luân trong đường tròn nâng được một cách duy nhất lên đường thẳng. Bậc của một vòng là độ thay đổi của phép nâng của nó, và nó cho $\pi_1(S^1) \cong \mathbb{Z}$ và $\pi_1(T^2) \cong \mathbb{Z}^2$ (@prop:fgrp-path-lifting, @prop:fgrp-homotopy-lifting, @thm:fgrp-circle, @cor:fgrp-torus).
- Hai ánh xạ $S^1 \to S^1$ đồng luân khi và chỉ khi chúng có cùng bậc, và bậc của một hợp thành là tích các bậc. Hình số tám không đơn liên và không tương đương đồng luân với đường tròn (@prop:fgrp-circle-classes, @ex:fgrp-figure-eight).
- Đĩa không có phép co rút nào lên biên của nó, nên mỗi ánh xạ $D^2 \to D^2$ có một điểm bất động. Mỗi đa thức phức bậc dương có một nghiệm, $S^n$ đơn liên với $n \ge 2$, và $\mathbb{R}^2 \not\cong \mathbb{R}^n$ với $n \ge 3$ (@cor:fgrp-no-retraction, @thm:fgrp-brouwer, @cor:fgrp-algebra, @prop:fgrp-sphere, @cor:fgrp-plane-not-space).
- Định lý điểm bất động đúng cho mỗi tập lồi compact khác rỗng trong mặt phẳng. Nó cho một vectơ riêng dương của một ma trận $3 \times 3$ có các phần tử dương, và một trường vectơ trên đĩa hướng ra ngoài trên biên thì có một không điểm (@ex:fgrp-positive-matrix, @ex:fgrp-vector-field).
- Mỗi ánh xạ $S^2 \to \mathbb{R}^2$ nhận cùng một giá trị tại hai điểm xuyên tâm đối nào đó (@thm:fgrp-borsuk-ulam-two).
- Với một vòng đa giác, bậc quanh $0$ là tổng các bước góc chia cho $2\pi$, hoặc là số đếm có dấu các lần cắt một tia (@alg:fgrp-winding, @alg:fgrp-crossing). Mục 2.7 chỉ ra rằng bậc quanh $0$ là số vòng quấn của N2.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c_x$ | đường hay vòng hằng tại $x$ | @sec:fgrp-examples |
| $\omega_n$ | vòng đi $n$ lần quanh $S^1$ | @sec:fgrp-examples |
| $f \simeq_p g$ | các đường $f$ và $g$ đồng luân đường | @sec:fgrp-path-homotopy |
| $[f]$ | lớp đồng luân đường của một đường $f$ | @sec:fgrp-path-homotopy |
| $f \cdot g$ | tích các đường: trước là $f$, sau là $g$ | @sec:fgrp-path-homotopy |
| $\bar{f}$ | đường đảo ngược, $\bar{f}(s) = f(1 - s)$ | @sec:fgrp-path-homotopy |
| $\pi_1(X, x_0)$ | nhóm cơ bản của $X$ tại $x_0$ | @sec:fgrp-group |
| $\beta_h$ | phép đổi điểm gốc dọc một đường $h$ | @sec:fgrp-group |
| $f_*$ | đồng cấu cảm sinh bởi một ánh xạ $f$ | @sec:fgrp-functor |
| $p$ | ánh xạ $\mathbb{R} \to S^1$, $p(x) = (\cos 2\pi x, \sin 2\pi x)$ | @sec:fgrp-circle |
| $\tilde{f}$ | một phép nâng của $f$ lên $\mathbb{R}$ | @sec:fgrp-circle |
| $\deg(f)$ | bậc của một vòng trong đường tròn, hoặc của một vòng trong mặt phẳng bỏ gốc tọa độ | @sec:fgrp-circle |
| $\sigma(u, v)$ | góc có dấu từ $u$ đến $v$ | @sec:fgrp-circle |
