---
title: Tóm tắt
source: content/G3-curves-and-surfaces/03-regular-surfaces/summary.md
source_hash: "603a7820"
translator: agent
reviewed_by: ""
---

- Một mặt chính quy là một tập $S \subseteq \mathbb{R}^3$ trong đó mỗi điểm có một bản đồ (@def:rsf-regular-surface). Một bản đồ là một ánh xạ trơn từ một tập mở của mặt phẳng, là một phép đồng phôi lên một mảnh mở của $S$ và có vi phân đơn ánh. Mặt cầu có sáu bản đồ đồ thị, một bản đồ theo vĩ độ và kinh độ, và hai bản đồ chiếu nổi (@prop:rsf-stereographic).
- Đồ thị của một hàm trơn và một tập mức $F^{-1}(c)$ của một giá trị chính quy $c$ là các mặt chính quy (@thm:rsf-graph, @thm:rsf-level-set). Mọi mặt chính quy địa phương là một đồ thị trên một mặt phẳng tọa độ (@prop:rsf-local-graph), và mặt nón không chính quy tại đỉnh của nó (@prop:rsf-cone).
- Một phép đổi tham số giữa hai bản đồ là một vi phôi (@thm:rsf-change-of-parameters). Vậy hàm trơn và ánh xạ trơn trên các mặt có thể được kiểm tra trong một bản đồ quanh mỗi điểm (@def:rsf-smooth-function, @def:rsf-smooth-map).
- Mặt phẳng tiếp xúc $T_{\mathbf{p}}S$ là tập các vận tốc của các đường cong trên $S$ đi qua $\mathbf{p}$. Nó là ảnh của $d\mathbf{x}$, sinh bởi $\mathbf{x}_u$ và $\mathbf{x}_v$, và với một tập mức nó là $\nabla F(\mathbf{p})^\perp$ (@thm:rsf-tangent-plane, @cor:rsf-level-tangent). Một ánh xạ trơn có một vi phân tuyến tính giữa các mặt phẳng tiếp xúc, và nó là một vi phôi địa phương tại nơi vi phân khả nghịch (@prop:rsf-differential, @thm:rsf-inverse-function).
- Một mặt định hướng được khi nó có một trường pháp tuyến đơn vị liên tục. Điều này đúng khi và chỉ khi nó có một tập bản đồ mà các phép đổi tham số có định thức Jacobi dương (@thm:rsf-orientable-atlas). Các tập mức của giá trị chính quy định hướng được (@prop:rsf-level-orientable), còn dải Möbius thì không.
- Các mặt tròn xoay là chính quy (@prop:rsf-revolution). Một mặt kẻ $\boldsymbol{\alpha}(t) + v\,\mathbf{w}(t)$ chính quy tại nơi $\boldsymbol{\alpha}' \times \mathbf{w} + v\,\mathbf{w}' \times \mathbf{w} \ne \mathbf{0}$, và hyperboloid một tầng là mặt kẻ kép (@prop:rsf-hyperboloid-ruled). Mặt ống bán kính $r$ quanh một đường cong chính quy tại nơi $r\kappa\cos\theta \ne 1$ (@eq:rsf-tube-normal).
- Bằng máy tính, pháp tuyến đến từ tích có hướng của các sai phân trung tâm, một phép kiểm tra trên lưới chặn dưới phần tử diện tích, và một lưới tam giác xấp xỉ diện tích với sai số bậc $1/n^2$ (@alg:rsf-surface, @alg:rsf-mesh). Các phép kiểm tra này không chứng minh tính chính quy hay tính đơn ánh của một bản đồ, như mặt Enneper cho thấy.
