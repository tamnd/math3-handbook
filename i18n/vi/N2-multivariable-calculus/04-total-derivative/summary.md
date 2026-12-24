---
title: Tóm tắt
source: content/N2-multivariable-calculus/04-total-derivative/summary.md
source_hash: "9fe7d1fe"
translator: agent
reviewed_by: ""
---

- Đạo hàm riêng $\partial_i f(\mathbf{a})$ là đạo hàm của $t \mapsto f(\mathbf{a} + t\mathbf{e}_i)$ tại 0, và đạo hàm theo hướng $D_{\mathbf{u}} f(\mathbf{a})$ là đạo hàm của $t \mapsto f(\mathbf{a} + t\mathbf{u})$ tại 0 (@def:partial-derivative, @def:directional-derivative). Ta tính $\partial f / \partial x$ bằng cách giữ các biến còn lại không đổi.
- Một hàm có thể có mọi đạo hàm riêng tại một điểm mà vẫn không liên tục tại đó, như $xy/(x^2 + y^2)$ tại gốc tọa độ (@ex:tot-bad-function). Nó thậm chí có thể có mọi đạo hàm theo hướng mà vẫn không liên tục, như $x^2y/(x^4 + y^2)$ (@ex:tot-all-directions).
- Ánh xạ $\mathbf{f}$ khả vi tại $\mathbf{a}$ nếu có một ánh xạ tuyến tính $D\mathbf{f}(\mathbf{a})$ cho $\mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})\mathbf{h} + \lVert \mathbf{h} \rVert \, \boldsymbol{\varepsilon}(\mathbf{h})$ với $\boldsymbol{\varepsilon}(\mathbf{h}) \to \mathbf{0}$ (@def:total-derivative). Ánh xạ tuyến tính này là duy nhất (@thm:total-derivative-unique), và một ánh xạ khả vi thì liên tục (@prop:differentiable-continuous-rn).
- Một ánh xạ khả vi có mọi đạo hàm theo hướng, và $D_{\mathbf{u}} \mathbf{f}(\mathbf{a}) = D\mathbf{f}(\mathbf{a})\mathbf{u}$ tuyến tính theo $\mathbf{u}$ (@prop:tot-directional-linear). Một ánh xạ khả vi khi và chỉ khi mỗi tọa độ của nó khả vi (@prop:tot-coordinates).
- Ma trận của $D\mathbf{f}(\mathbf{a})$ là ma trận Jacobi $J_{\mathbf{f}}(\mathbf{a})$, với các phần tử $\partial_j f_i(\mathbf{a})$ (@def:jacobian-matrix, @thm:jacobian-represents-derivative). Với tọa độ cực, định thức của nó bằng $r$.
- Nếu mọi đạo hàm riêng tồn tại và liên tục trên $U$ thì ánh xạ khả vi trên $U$ (@thm:c1-implies-differentiable). Chứng minh đi dọc theo các trục và dùng định lý giá trị trung bình trên từng đoạn. Chiều ngược lại sai (@pit:tot-c1-not-necessary).
- Gradient $\nabla f(\mathbf{a})$ là vectơ các đạo hàm riêng, và $D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u}$ (@def:gradient, @prop:directional-from-gradient). Gradient chỉ theo hướng tăng nhanh nhất, với hệ số góc $\lVert \nabla f(\mathbf{a}) \rVert$ (@thm:gradient-steepest), và nó trực giao với các đường mức.
- Mặt phẳng tiếp xúc của đồ thị $z = f(x, y)$ tại $(a, b, f(a, b))$ là $z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)$ (@def:tangent-plane).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\partial_i f(\mathbf{a})$ | đạo hàm riêng của $f$ theo biến thứ $i$ tại một điểm | @sec:tot-partial |
| $D_{\mathbf{u}} f(\mathbf{a})$ | đạo hàm theo hướng của $f$ tại một điểm dọc theo một vectơ $\mathbf{u}$ | @sec:tot-partial |
| $D\mathbf{f}(\mathbf{a})$ | đạo hàm toàn phần của một ánh xạ tại một điểm, là một ánh xạ tuyến tính | @sec:tot-derivative |
| $J_{\mathbf{f}}(\mathbf{a})$ | ma trận Jacobi của một ánh xạ tại một điểm, là ma trận các đạo hàm riêng của nó | @sec:tot-jacobian |
| $\nabla f(\mathbf{a})$ | gradient của một hàm thực tại một điểm, là vectơ các đạo hàm riêng của nó | @sec:tot-gradient |
