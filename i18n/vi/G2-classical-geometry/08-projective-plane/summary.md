---
title: Tóm tắt
source: content/G2-classical-geometry/08-projective-plane/summary.md
source_hash: "bff96705"
translator: agent
reviewed_by: ""
---

- Một mặt phẳng afin trở thành một mặt phẳng lớn hơn khi mỗi lớp đường thẳng song song nhận một điểm ở vô cực, và các điểm này tạo thành đường thẳng ở vô cực (@def:rpp-point-at-infinity). Với $\mathbb{R}^2$, đây là tập các đường thẳng qua $0$ trong $\mathbb{R}^3$.
- Không gian xạ ảnh $\mathbf{P}(V)$ có các điểm là các không gian con số chiều $1$ của $V$ (@def:rpp-projective-space). Trong $\mathbf{P}^2(F)$, đường nối của hai điểm và giao điểm của hai đường thẳng là các tích có hướng (@thm:rpp-join-meet), và ba điểm thẳng hàng khi một định thức bằng $0$ (@thm:rpp-collinear-det). Các bản đồ afin phủ mặt phẳng (@def:rpp-affine-chart).
- Một mặt phẳng xạ ảnh thỏa P1 đến P3 (@def:rpp-projective-plane). Một mặt phẳng hữu hạn có một cấp $n$, với $n + 1$ điểm trên mỗi đường thẳng và tổng cộng $n^2 + n + 1$ điểm (@thm:rpp-counts, @def:rpp-order). Mặt phẳng Fano là $\mathbf{P}^2(\mathbb{F}_2)$ (@prop:rpp-fano).
- Một mặt phẳng afin cùng với các điểm ở vô cực của nó là một mặt phẳng xạ ảnh, và một mặt phẳng xạ ảnh bỏ đi một đường thẳng là một mặt phẳng afin (@thm:rpp-affine-completion).
- Đối ngẫu của một mặt phẳng xạ ảnh là một mặt phẳng xạ ảnh, nên đối ngẫu của mỗi định lý là một định lý (@thm:rpp-duality).
- Định lý Desargues đúng trong $\mathbf{P}^2(F)$ (@thm:rpp-desargues), đúng trong không gian chỉ nhờ quan hệ liên thuộc (@prop:rpp-desargues-space), và định lý đảo của nó cũng vậy (@cor:rpp-dual-desargues). Mặt phẳng Moulton không phải là mặt phẳng Desargues (@thm:rpp-moulton).
- Định lý Pappus đúng trong $\mathbf{P}^2(F)$ (@thm:rpp-pappus) và kéo theo định lý Desargues (@thm:rpp-hessenberg). Trên một vành chia, nó đúng khi và chỉ khi vành giao hoán (@thm:rpp-pappus-commutative), nên nó sai trên các quaternion.
- $\mathbb{RP}^2$ là một đĩa có các điểm biên đối diện được dán. Một đường thẳng không chia cắt nó (@prop:rpp-line-not-separating), và mỗi đường thẳng có một dải Möbius bao quanh.
- @alg:rpp-join-meet và @alg:rpp-enumerate tính toán trong $\mathbf{P}^2(\mathbb{F}_p)$, và các phép kiểm thử kiểm tra hai định lý trên mọi cấu hình của các mặt phẳng nhỏ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{P}(V)$ | không gian xạ ảnh của không gian vectơ $V$ | @sec:rpp-homogeneous |
| $\mathbf{P}^2(F)$ | mặt phẳng xạ ảnh trên trường $F$ | @sec:rpp-homogeneous |
| $[x : y : z]$ | điểm của $\mathbf{P}^2(F)$ sinh bởi $(x, y, z)$ | @sec:rpp-homogeneous |
| $\mathbb{RP}^2$ | mặt phẳng xạ ảnh thực $\mathbf{P}^2(\mathbb{R})$ | @sec:rpp-homogeneous |
| $AB \cap A'B'$ | điểm chung của các đường thẳng $AB$ và $A'B'$ | @sec:rpp-desargues-pappus |
