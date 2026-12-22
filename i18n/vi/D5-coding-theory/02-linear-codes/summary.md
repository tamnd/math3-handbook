---
title: "Tóm tắt"
source: content/D5-coding-theory/02-linear-codes/summary.md
source_hash: "067c7236"
translator: agent
reviewed_by: ""
---

- Một mã tuyến tính là một không gian con của $\mathbb{F}_q^n$. Một mã $[n, k]_q$ có $q^k$ từ và tốc độ $k/n$, và khoảng cách tối thiểu của nó là trọng số khác không nhỏ nhất của nó.
- Một ma trận sinh có các hàng là một cơ sở của $C$. Sau các phép biến đổi hàng và một hoán vị của các vị trí, nó là $[\, I_k \mid A \,]$, và khi đó $[\, -A^{\mathsf T} \mid I_{n-k} \,]$ là một ma trận kiểm tra chẵn lẻ.
- Khoảng cách tối thiểu là số nhỏ nhất các cột phụ thuộc của $H$.
- Mã đối ngẫu có số chiều $n - k$, và đối ngẫu của đối ngẫu là $C$. Một mã nhị phân tự trực giao chỉ có các trọng số chẵn.
- Hội chứng $H y^{\mathsf T}$ đặt tên cho lớp kề của $y$. Một bảng gồm $q^{n-k}$ đại diện lớp kề cho một từ mã gần nhất.
- Có $\binom{n}{k}_q$ mã với các tham số $[n, k]_q$. Một từ khác không nằm trong một mã ngẫu nhiên với xác suất $(q^k - 1)/(q^n - 1)$, và $mG$ có phân phối đều với một ma trận ngẫu nhiên $G$ và $m \ne 0$.
- Giải mã theo tập thông tin đoán $k$ vị trí không có lỗi. Với các mã tuyến tính tổng quát, giải mã theo từ mã gần nhất là NP-khó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[n, k]_q$, $[n, k, d]_q$ | một mã tuyến tính độ dài $n$, số chiều $k$ và khoảng cách tối thiểu $d$ trên $\mathbb{F}_q$ | @sec:lcod-opening |
| $G$ | một ma trận sinh | @sec:lcod-generator |
| $\operatorname{Aut}(C)$ | các hoán vị của các vị trí đưa $C$ lên chính nó, với $C$ nhị phân | @sec:lcod-generator |
| $H$ | một ma trận kiểm tra chẵn lẻ | @sec:lcod-parity |
| $C^{\perp}$ | mã đối ngẫu | @sec:lcod-dual |
| $s(y)$ | hội chứng $H y^{\mathsf T}$ | @sec:lcod-syndrome |
| $e(s)$ | đại diện đã chọn của lớp kề có hội chứng $s$ | @sec:lcod-syndrome |
| $\binom{n}{k}_q$ | số các mã $[n, k]_q$ | @sec:lcod-counting |
