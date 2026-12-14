---
title: Tóm tắt
source: content/A1-linear-algebra/05-dimension/summary.md
source_hash: "262a9a6a"
translator: agent
reviewed_by: ""
---

- Các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_k$ độc lập tuyến tính khi chỉ có tổ hợp tầm thường cho $\mathbf{0}$ (@def:linearly-independent). Chúng phụ thuộc khi và chỉ khi một trong chúng là tổ hợp của các vectơ còn lại. Thêm một vectơ nằm ngoài bao tuyến tính vào một danh sách độc lập thì danh sách vẫn độc lập.
- Các cột của $A$ độc lập khi và chỉ khi $N(A) = \{\mathbf{0}\}$, nghĩa là khi mỗi cột là một cột trụ (@prop:independence-test).
- Bổ đề trao đổi: $m$ vectơ độc lập nằm trong bao tuyến tính của $n$ vectơ thì $m \le n$ (@thm:exchange). Chứng minh đưa câu hỏi về một hệ thuần nhất có nhiều ẩn hơn số phương trình.
- Một cơ sở là một danh sách độc lập sinh ra cả không gian. Mỗi vectơ là tổ hợp của một cơ sở theo đúng một cách. Mỗi hệ sinh hữu hạn chứa một cơ sở, và mỗi danh sách độc lập bổ sung được thành một cơ sở (@thm:basis-exists).
- Mọi cơ sở của một không gian hữu hạn chiều có cùng độ dài, gọi là số chiều của không gian: $\dim \mathbb{R}^n = n$, $\dim \mathcal{P}_n = n + 1$, $\dim \mathbb{R}^{m \times n} = mn$. Một không gian con có số chiều nhỏ hơn, trừ khi nó là cả không gian. Trong một không gian có số chiều $n$, $n$ vectơ là một cơ sở khi chúng độc lập hoặc khi chúng sinh ra không gian.
- Các cột trụ của $A$ là một cơ sở của $C(A)$, và các nghiệm đặc biệt là một cơ sở của $N(A)$. Vậy $\dim C(A) = \operatorname{rank} A$ và $\dim N(A) = n - \operatorname{rank} A$.
- Vectơ tọa độ $[\mathbf{x}]_{\mathcal{B}}$ liệt kê các hệ số của $\mathbf{x}$ trong cơ sở $\mathcal{B}$. Tọa độ bảo toàn tổng và bội, nên một không gian có số chiều $n$ vận hành giống $\mathbb{F}^n$. Trong $\mathbb{R}^n$, $[\mathbf{x}]_{\mathcal{B}} = B^{-1}\mathbf{x}$.
- Một ma trận cỡ $m \times n$ có hạng $r$ có bốn không gian con cơ bản. Không gian hàng $C(A^{\mathsf T})$ và không gian null $N(A)$ nằm trong $\mathbb{R}^n$, có số chiều lần lượt là $r$ và $n - r$. Không gian cột $C(A)$ và không gian null trái $N(A^{\mathsf T})$ nằm trong $\mathbb{R}^m$, có số chiều lần lượt là $r$ và $m - r$. Một lần rút gọn $[\,A \mid I\,]$ cho một cơ sở của từng không gian. Hạng hàng bằng hạng cột (@thm:row-rank-column-rank).
- Với các không gian con $U$ và $W$, $\dim (U + W) + \dim (U \cap W) = \dim U + \dim W$ (@thm:dimension-of-sum). Do đó hai mặt phẳng qua $\mathbf{0}$ trong $\mathbb{R}^3$ luôn cắt nhau ít nhất theo một đường thẳng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\dim V$ | số chiều của $V$, tức số vectơ trong một cơ sở | @sec:dimension-of-a-space |
| $[\mathbf{x}]_{\mathcal{B}}$ | vectơ tọa độ của $\mathbf{x}$ trong cơ sở $\mathcal{B}$ | @sec:coordinate-vectors |
| $C(A^{\mathsf T})$ | không gian hàng của $A$, bao tuyến tính của các hàng của nó | @sec:four-subspaces |
| $N(A^{\mathsf T})$ | không gian null trái của $A$, gồm các vectơ $\mathbf{y}$ với $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$ | @sec:four-subspaces |
