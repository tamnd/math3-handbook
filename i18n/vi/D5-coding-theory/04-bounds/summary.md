---
title: "Tóm tắt"
source: content/D5-coding-theory/04-bounds/summary.md
source_hash: "e352659a"
translator: agent
reviewed_by: ""
---

- Số $A_q(n, d)$ là kích thước lớn nhất của một mã độ dài $n$ trên $q$ chữ cái với mọi khoảng cách ít nhất là $d$. Với $d$ lẻ, $A_2(n, d) = A_2(n + 1, d + 1)$.
- Singleton: $A_q(n, d) \le q^{n - d + 1}$. Các mã có dấu bằng là các mã MDS. Một mã tuyến tính là MDS khi và chỉ khi $k$ cột bất kỳ của một ma trận sinh đều độc lập, và khi đó, với $k \le n - 1$, mã đối ngẫu của nó cũng là MDS.
- Hamming: $A_q(n, d) \, V_q(n, t) \le q^n$ với $t = \lfloor (d - 1)/2 \rfloor$. Các mã có dấu bằng là các mã hoàn hảo.
- Plotkin: $A_q(n, d) \le d/(d - \theta n)$ khi $d > \theta n$. Bằng cách rút ngắn, nó cũng giới hạn tốc độ khi $d$ nhỏ hơn.
- Gilbert-Varshamov: $A_q(n, d) \ge q^n/V_q(n, d - 1)$, nhờ một cách chọn tham lam. Cách chọn các cột của $H$ và một mã tuyến tính ngẫu nhiên cho những mã tuyến tính có kích thước gần như vậy.
- Khi $0 < \delta < \theta$, tốc độ tốt nhất của các mã dài nằm giữa $1 - h_q(\delta)$ và số nhỏ nhất trong các số $1 - \delta$, $1 - h_q(\delta/2)$ và $1 - \delta/\theta$. Đã biết những cận trên tốt hơn, và với các mã nhị phân, giá trị đúng vẫn còn là câu hỏi mở.
- Các mã tuyến tính ngẫu nhiên là tốt tiệm cận. Các mã Hamming và các mã đơn hình thì không.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_q(n, d)$ | kích thước lớn nhất của một mã độ dài $n$ với mọi khoảng cách ít nhất là $d$ | @sec:cbd-opening |
| $\theta$ | số $1 - 1/q$ | @sec:cbd-plotkin |
| $\alpha_q(\delta)$ | tốc độ tốt nhất của các mã dài với khoảng cách tương đối ít nhất $\delta$ | @sec:cbd-asymptotic |
| $H_r$ | một ma trận có một cột lấy từ mỗi đường thẳng của $\mathbb{F}_q^r$ | @sec:cbd-explicit |
