---
title: Tóm tắt
source: content/D3-graph-theory/01-graph-connectivity/summary.md
source_hash: "86ab7abf"
translator: agent
reviewed_by: ""
---

- Độ liên thông $\kappa(G)$ là kích thước nhỏ nhất của một tập tách, hoặc $n - 1$ với $K_n$. Độ liên thông cạnh $\kappa'(G)$ là kích thước nhỏ nhất của một lát cắt cạnh. Bất đẳng thức Whitney nói rằng $\kappa \le \kappa' \le \delta$.
- Một khối là một đồ thị con liên thông tối đại không có đỉnh cắt. Các khối và các đỉnh cắt của một đồ thị liên thông tạo thành một cây, và một lần tìm kiếm theo chiều sâu tìm ra chúng.
- Một đồ thị có ít nhất ba đỉnh là 2-liên thông khi và chỉ khi mọi hai đỉnh cùng nằm trên một chu trình, và khi và chỉ khi nó có một phân tích tai. Các tai đóng mô tả các đồ thị 2-liên thông cạnh.
- Mọi đồ thị 3-liên thông khác $K_4$ đều có một cạnh $e$ mà $G/e$ là 3-liên thông.
- Định lý Menger: kích thước nhỏ nhất của một tập tách $A$ khỏi $B$ bằng số lớn nhất các đường đi $A$-$B$ rời nhau.
- Các đường tăng trong đồ thị thặng dư tìm ra số lớn nhất các đường đi có hướng rời cung, cùng một lát cắt có cùng kích thước.
- Một đồ thị có bậc trung bình ít nhất $4k$ có một đồ thị con $(k + 1)$-liên thông.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa(G)$ | độ liên thông của một đồ thị $G$, số đỉnh ít nhất mà bỏ đi thì $G$ mất liên thông hoặc chỉ còn một đỉnh | @sec:kcon-separators |
| $\kappa'(G)$ | độ liên thông cạnh của một đồ thị $G$, số cạnh ít nhất mà bỏ đi thì $G$ mất liên thông | @sec:kcon-separators |
| $G/e$ | đồ thị $G/e$ mà phép co cạnh $e$ của $G$ cho | @sec:kcon-three-connected |
| $\deg^{+}(v)$ | bậc ra của một đỉnh $v$ của một đồ thị có hướng, số cung rời $v$ | @sec:kcon-directed |
| $\deg^{-}(v)$ | bậc vào của một đỉnh $v$ của một đồ thị có hướng, số cung đi vào $v$ | @sec:kcon-directed |
