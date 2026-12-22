---
title: "Tóm tắt"
source: content/D5-coding-theory/06-cyclic-codes/summary.md
source_hash: "ca3d1c5e"
translator: agent
reviewed_by: ""
---

- Các mã cyclic độ dài $n$ trên $\mathbb{F}_q$ là các iđêan của $R_n = \mathbb{F}_q[x]/(x^n - 1)$. Mỗi mã được sinh bởi một ước monic $g$ duy nhất của $x^n - 1$, và số chiều của nó là $n - \deg g$.
- Đa thức kiểm tra $h = (x^n - 1)/g$ cho một ma trận kiểm tra. Đa thức đảo ngược của nó, chia cho $h(0)$, sinh ra mã đối ngẫu.
- Một thanh ghi dịch có $\deg g$ ô nhớ mã hóa bằng phép chia và tính hội chứng $y \bmod g$. Mọi cụm lỗi độ dài nhiều nhất $n - k$ đều được phát hiện.
- Với $\gcd(n, q) = 1$, một mã cyclic được cho bởi tập xác định $T$ của nó, một hợp của các lớp kề chia đường tròn. Một từ thuộc mã khi biến đổi của nó bằng 0 trên $T$. Có $2^s$ mã như vậy khi có $s$ lớp kề.
- Với $\gcd(n, q) = 1$, mỗi mã cyclic có đúng một lũy đẳng sinh. Biến đổi của nó bằng 0 trên $T$ và bằng 1 ở những chỗ còn lại.
- Các mã thặng dư bậc hai nhị phân có độ dài nguyên tố $p \equiv \pm 1 \pmod 8$ và số chiều $(p + 1)/2$. Trọng số lẻ nhỏ nhất $d$ của chúng thỏa mãn $d^2 \ge p$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_n$ | vành $\mathbb{F}_q[x]/(x^n - 1)$ | @sec:cycc-opening |
| $g$ | đa thức sinh của một mã cyclic | @sec:cycc-ideals |
| $h$ | đa thức kiểm tra $(x^n - 1)/g$ | @sec:cycc-ideals |
| $T$ | tập xác định của một mã cyclic | @sec:cycc-zeros |
| $Q$, $N$ | các bình phương khác không và các phần tử không phải bình phương modulo $p$ | @sec:cycc-qr |
| $\mu_u$ | phép hoán vị $i \mapsto ui$ của các vị trí | @sec:cycc-limits |
