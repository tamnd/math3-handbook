---
title: Tóm tắt
source: content/G6-riemann-surfaces/01-riemann-surfaces/summary.md
source_hash: "a7123196"
translator: agent
reviewed_by: ""
---

- Một mặt Riemann là một không gian Hausdorff liên thông có cơ sở đếm được và một tập bản đồ chỉnh hình cực đại. Nó là một mặt trơn định hướng được, vì một ánh xạ chuyển chỉnh hình có định thức Jacobi $|f'|^2 > 0$ (@def:rsurf-complex-chart, @def:rsurf-holomorphic-atlas, @def:rsurf-riemann-surface, @prop:rsurf-orientable).
- Các ví dụ đầu tiên là các tập mở của $\mathbb{C}$, mặt cầu $\mathbb{P}^1$ với các bản đồ $z$ và $1/z$, và các hình xuyến $\mathbb{C}/\Lambda$, có ánh xạ thương là một ánh xạ phủ (@ex:rsurf-sphere, @ex:rsurf-torus).
- Cấp của một hàm phân hình tại một điểm không phụ thuộc vào bản đồ. Một hàm chỉnh hình trên một mặt compact là hằng. Các hàm phân hình trên $\mathbb{P}^1$ là các hàm hữu tỉ, và tổng các cấp của chúng bằng $0$ (@def:rsurf-meromorphic, @thm:rsurf-compact-constant, @prop:rsurf-sphere-functions).
- Trong các bản đồ thích hợp, một ánh xạ chỉnh hình có dạng $z \mapsto z^k$. Vậy nó là ánh xạ mở, và một ánh xạ từ một mặt compact hoặc là toàn ánh hoặc là hằng. Các hàm phân hình là các ánh xạ chỉnh hình vào $\mathbb{P}^1$ khác hằng $\infty$ (@thm:rsurf-local-normal-form, @thm:rsurf-open-mapping, @prop:rsurf-onto, @prop:rsurf-meromorphic-maps).
- Các tự đẳng cấu của $\mathbb{P}^1$ là các ánh xạ Möbius, và các tự đẳng cấu của $\mathbb{C}$ là các ánh xạ $az + b$ (@thm:rsurf-automorphisms).
- Cho $F(x, y) = 0$ là một đường cong phẳng mà $F$, $F_x$ và $F_y$ không có không điểm chung. Mỗi thành phần liên thông là một mặt Riemann, với $x$ hoặc $y$ là một bản đồ tại mỗi điểm. Một đường cong xạ ảnh trơn là compact, nên các thành phần của nó là các mặt Riemann compact, và các đường cong Fermat cùng đường bậc bốn Klein là trơn. Một bản đồ thứ hai đóng $y^2 = x^5 - 1$ lại bằng một điểm tại vô cùng (@thm:rsurf-affine-curve, @thm:rsurf-projective-curve, @prop:rsurf-fermat-klein-smooth, @eq:rsurf-second-chart).
- Một mặt Riemann compact đồng phôi với $S^2$ hoặc với $M_g$, và giống $g$ của nó thỏa $\chi = 2 - 2g$. Mặt cầu có giống $0$ và mỗi hình xuyến có giống $1$ (@def:rsurf-genus, @eq:rsurf-euler-genus).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{P}^1$ | mặt cầu Riemann, tức $\mathbb{C}$ cùng điểm $\infty$, với các bản đồ $z$ và $1/z$ | @sec:rsurf-first-examples |
| $H$ | nửa mặt phẳng trên $\operatorname{Im} z > 0$ | @sec:rsurf-first-examples |
| $\mathbb{D}$ | đĩa đơn vị $\lvert z \rvert < 1$ | @sec:rsurf-first-examples |
| $\operatorname{ord}_p f$ | cấp của một hàm phân hình $f$ tại một điểm $p$ | @sec:rsurf-functions |
| $\operatorname{Aut}(X)$ | nhóm các tự đẳng cấu của một mặt Riemann $X$ | @sec:rsurf-maps |
| $\mathbb{P}^2$ | mặt phẳng xạ ảnh phức, tức các đường thẳng qua $0$ trong $\mathbb{C}^3$, với tọa độ thuần nhất $(x : y : z)$ | @sec:rsurf-projective-curves |
| $g(X)$ | giống của một mặt Riemann compact $X$ | @sec:rsurf-genus |
| $\chi(X)$ | đặc trưng Euler của một mặt Riemann compact $X$ | @sec:rsurf-genus |
