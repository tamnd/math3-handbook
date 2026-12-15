---
title: Tóm tắt
source: content/N2-multivariable-calculus/05-chain-rule/summary.md
source_hash: "4fdfefb7"
translator: agent
reviewed_by: ""
---

- Đạo hàm của một hàm hợp là hợp của các đạo hàm: $D(\mathbf{g} \circ \mathbf{f})(\mathbf{a}) = D\mathbf{g}(\mathbf{f}(\mathbf{a})) \circ D\mathbf{f}(\mathbf{a})$ (@thm:chain-rule-rn). Chứng minh chặn hai phần dư và không bao giờ chia cho $\lVert \mathbf{k} \rVert$.
- Dưới dạng ma trận, $J_{\mathbf{g} \circ \mathbf{f}}(\mathbf{a}) = J_{\mathbf{g}}(\mathbf{f}(\mathbf{a})) J_{\mathbf{f}}(\mathbf{a})$, và mỗi phần tử là một tổng theo các biến trung gian (@thm:jacobian-product). Với các ma trận vuông, các định thức nhân với nhau.
- Quy tắc dây chuyền cần đạo hàm toàn phần của ánh xạ bên ngoài; các đạo hàm riêng là chưa đủ (@ex:chain-partials-not-enough).
- Dọc theo một đường cong, $(f \circ \boldsymbol{\gamma})' = \nabla f \cdot \boldsymbol{\gamma}'$. Vậy gradient trực giao với mỗi đường cong nằm trong một tập mức (@prop:chain-gradient-level-set), và phép lấy đạo hàm hàm ẩn cho $y' = -F_x / F_y$.
- Với một hàm thực, $f(\mathbf{b}) - f(\mathbf{a}) = \nabla f(\mathbf{c}) \cdot (\mathbf{b} - \mathbf{a})$ với một điểm $\mathbf{c}$ nào đó của đoạn thẳng (@prop:chain-mvt-scalar). Với các ánh xạ vào $\mathbb{R}^m$ chỉ có bất đẳng thức giá trị trung bình $\lVert \mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a}) \rVert \le M \lVert \mathbf{b} - \mathbf{a} \rVert$ là đúng (@thm:mean-value-inequality), và nó cần đoạn thẳng nằm trong miền xác định.
- Một ánh xạ có đạo hàm bằng không trên một tập mở liên thông đường thì không đổi (@prop:zero-derivative-constant-rn).
- Một hàm thuần nhất bậc $k$ khi và chỉ khi $\mathbf{x} \cdot \nabla f(\mathbf{x}) = k f(\mathbf{x})$ (@prop:euler-homogeneous).
- Các ánh xạ tọa độ cực, tọa độ trụ và tọa độ cầu có định thức Jacobi lần lượt là $r$, $r$ và $\rho^2 \sin\varphi$ (@prop:chain-spherical-determinant).
