---
title: Tóm tắt
source: content/A3-groups/08-abelian-groups/summary.md
source_hash: "ea6be87e"
translator: agent
reviewed_by: ""
---

- Một nhóm abel là hữu hạn sinh khi nó bằng $\langle g_1, \dots, g_n \rangle$, tập các tổ hợp nguyên của hữu hạn phần tử (@def:fab-finitely-generated). Một nhóm như thế là một nhóm thương $\mathbb{Z}^n / K$, trong đó $K$ là nhóm con các quan hệ (@prop:fab-quotient-of-zn).
- Nhóm con xoắn $T(G)$ là tập các phần tử có cấp hữu hạn (@def:fab-torsion), và $G / T(G)$ là không xoắn.
- Một nhóm abel tự do có một cơ sở, và nó đẳng cấu với $\mathbb{Z}^n$ (@def:fab-free-abelian). Các hàng của một ma trận số nguyên vuông tạo thành một cơ sở của $\mathbb{Z}^n$ khi và chỉ khi định thức của nó là $\pm 1$ (@prop:fab-unimodular). Số phần tử của một cơ sở, tức là hạng, được định nghĩa tốt (@thm:fab-rank-invariant), và mọi nhóm con của $\mathbb{Z}^n$ là tự do với hạng nhỏ hơn hoặc bằng $n$ (@thm:fab-subgroup-free).
- Các phép biến đổi hàng và cột nguyên đưa mọi ma trận số nguyên về dạng Smith $PAQ = \operatorname{diag}(d_1, \dots, d_r)$ với $d_1 \mid d_2 \mid \dots$ (@thm:fab-smith, @alg:fab-smith). Các tích $d_1 \cdots d_k$ là ước chung lớn nhất của các định thức con cấp $k \times k$, nên dạng này là duy nhất (@prop:fab-smith-minors).
- Mọi nhóm abel hữu hạn sinh đều là $\mathbb{Z}^s \times \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ với $d_1 \mid \dots \mid d_t$, và hạng $s$ cùng các nhân tử bất biến $d_i$ được xác định bởi nhóm (@thm:fab-structure). Chúng được đọc ra từ dạng Smith của một ma trận quan hệ (@alg:fab-structure). Chỉ số của lưới con được căng bởi các hàng của $A$ là $|\det A|$ (@prop:fab-index-det).
- Định lý phần dư Trung Hoa tách mỗi nhân tử bất biến thành các lũy thừa nguyên tố, tức là các ước sơ cấp (@def:fab-elementary-divisors). Chúng được xác định bởi các số $|G[p^j]|$ các phần tử bị $p^j$ triệt tiêu (@thm:fab-uniqueness). Có $p(n)$ nhóm abel cấp $p^n$, mỗi nhóm ứng với một phân hoạch của $n$ (@prop:fab-count-p-power).
- Số mũ của một nhóm abel hữu hạn là nhân tử bất biến lớn nhất của nó, và có một phần tử có cấp này (@prop:fab-exponent-element). Một nhóm con hữu hạn của nhóm nhân của một trường là cyclic (@prop:fab-field-cyclic). Nhóm $U(p^k)$ là cyclic với $p$ lẻ, và $U(2^k) \cong \mathbb{Z}/2 \times \mathbb{Z}/2^{k-2}$ với $k \geq 3$ (@prop:fab-units-structure).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T(G)$ | nhóm con xoắn của một nhóm abel $G$ | @sec:fab-additive |
