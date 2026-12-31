---
title: "Định nghĩa bằng các đồng nhất thức"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/01-hsp-opening.md
source_hash: "ad2387d6"
translator: agent
reviewed_by: ""
---

Một nhóm là một đại số $(G, \cdot, {}^{-1}, 1)$ thỏa mãn năm đẳng thức: $(xy)z = x(yz)$, $x1 = x$, $1x = x$, $xx^{-1} = 1$ và $x^{-1}x = 1$, với mọi $x, y, z \in G$. Mỗi tiên đề là một đẳng thức giữa hai biểu thức, và nó phải đúng với mọi giá trị của các biến. Các tiên đề của vành và của dàn có cùng dạng đó.

Một trường là một vành giao hoán trong đó mỗi $x \ne 0$ có một nghịch đảo. Tiên đề này có một điều kiện, $x \ne 0$, nên nó không phải là một đẳng thức có dạng trên. Có tập đẳng thức nào khác định nghĩa được các trường không? Không. Vành $\mathbb{Q} \times \mathbb{Q}$ là một tích của hai trường, nhưng $(1, 0)(0, 1) = (0, 0)$, nên $(1, 0)$ không có nghịch đảo. Mỗi đẳng thức đúng trong $\mathbb{Q}$ cũng đúng trong $\mathbb{Q} \times \mathbb{Q}$, theo từng tọa độ. Vậy không có tập đẳng thức nào định nghĩa các trường.

Tương tự, $\mathbb{Z}$ là một miền nguyên, nhưng thương $\mathbb{Z}/4$ của nó có $2 \cdot 2 = 0$. Mỗi đẳng thức đúng trong $\mathbb{Z}$ cũng đúng trong $\mathbb{Z}/4$, vì ánh xạ tự nhiên là một đồng cấu toàn ánh lên thương đó. Vậy không có tập đẳng thức nào định nghĩa các miền nguyên. @exr:hsp-torsion-free làm điều tương tự với các nhóm không xoắn.

Như vậy, các đẳng thức được bảo toàn qua ba phép dựng: ảnh đồng cấu, đại số con và tích. Một lớp được định nghĩa bằng các đẳng thức thì đóng với cả ba phép dựng đó. Định lý của Birkhoff là chiều ngược lại: mỗi lớp đóng với ba phép dựng đó đều được định nghĩa bằng các đẳng thức. Chứng minh cần một mô hình của các đẳng thức của một lớp, và mô hình này không thỏa mãn đẳng thức nào khác, và đó là đại số tự do của lớp.

::: check chk:hsp-opening

1. Lớp các vành giao hoán có đóng với tích và với ảnh đồng cấu không?
2. $\mathbb{Z} \times \mathbb{Z}$ có phải là một miền nguyên không? Ví dụ này dùng phép dựng nào?
:::
