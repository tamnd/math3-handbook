---
title: "Tóm tắt"
source: content/A9-lie-algebras/01-lie-algebras/summary.md
source_hash: "64ec26af"
translator: agent
reviewed_by: ""
---

- Một đại số Lie có một móc song tuyến tính với $[x, x] = 0$ và đồng nhất thức Jacobi (@def:lalg-lie-algebra), mà ta thử được trên một cơ sở (@prop:lalg-jacobi-basis). Các đại số kết hợp cho các đại số Lie (@prop:lalg-associative), và số chiều $2$ có hai đại số (@prop:lalg-dim-two).
- Các đại số cổ điển $\mathfrak{gl}_n$, $\mathfrak{sl}_n$, $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$ có các số chiều $n^2$, $n^2 - 1$, $n(n - 1)/2$ và $n(2n + 1)$ (@prop:lalg-classical-dimensions). Đại số thực $\mathfrak{so}_3$ là $\mathbb{R}^3$ với tích có hướng (@prop:lalg-so3-cross).
- $[\mathfrak{gl}_n, \mathfrak{gl}_n] = \mathfrak{sl}_n$ và $Z(\mathfrak{gl}_n) = kI$ (@prop:lalg-derived-gl). $\mathfrak{sl}_2$ là đơn ngoài đặc số $2$ (@thm:lalg-sl2-simple).
- Các định lý đẳng cấu đúng (@thm:lalg-isomorphism). Trên $\mathbb{C}$, $\mathfrak{so}_3 \cong \mathfrak{sl}_2$ và $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$ (@prop:lalg-so4).
- Các phép suy dẫn tạo thành một đại số Lie (@prop:lalg-der-subalgebra). $\operatorname{ad}$ là một biểu diễn (@prop:lalg-adjoint), và các môđun có đối ngẫu và tích tensor (@prop:lalg-new-modules).
- Các đại số cổ điển là các vectơ tiếp xúc của các nhóm ma trận (@prop:lalg-det-exp), và hoán tử nhóm là $I + t^2 [X, Y]$ đến cấp $t^3$ (@prop:lalg-group-commutator).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[x, y]$ | móc của một đại số Lie | @sec:lalg-definition |
| $c_{ij}^{k}$ | các hằng số cấu trúc của một cơ sở | @sec:lalg-definition |
| $\mathfrak{gl}(V)$, $\mathfrak{gl}_n$ | đại số Lie tuyến tính tổng quát | @sec:lalg-classical |
| $\mathfrak{sl}_n$ | các ma trận có vết $0$ | @sec:lalg-classical |
| $\mathfrak{so}(V, \beta)$, $\mathfrak{so}_n$ | đại số Lie trực giao | @sec:lalg-classical |
| $\mathfrak{sp}(V, \beta)$, $\mathfrak{sp}_{2n}$ | đại số Lie symplectic | @sec:lalg-classical |
| $\mathfrak{b}_n$, $\mathfrak{n}_n$ | các ma trận tam giác trên và tam giác trên ngặt | @sec:lalg-classical |
| $e$, $h$, $f$ | cơ sở chính tắc của $\mathfrak{sl}_2$, với $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$ | @sec:lalg-classical |
| $\hat{\mathbf{v}}$ | ma trận của $\mathfrak{so}_3$ với $\hat{\mathbf{v}} \mathbf{w} = \mathbf{v} \times \mathbf{w}$ | @sec:lalg-classical |
| $L/I$ | đại số Lie thương | @sec:lalg-ideals |
| $Z(L)$ | tâm của $L$ | @sec:lalg-ideals |
| $\operatorname{Der} L$ | các phép suy dẫn của $L$ | @sec:lalg-derivations |
| $\operatorname{ad} x$ | ánh xạ $y \mapsto [x, y]$ | @sec:lalg-derivations |
