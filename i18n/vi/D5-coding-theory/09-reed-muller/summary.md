---
title: "Tóm tắt"
source: content/D5-coding-theory/09-reed-muller/summary.md
source_hash: "713fdbd5"
translator: agent
reviewed_by: ""
---

- Mọi hàm $\mathbb{F}_2^m \to \mathbb{F}_2$ là đúng một đa thức có bậc nhiều nhất là 1 theo mỗi biến. Mã $\operatorname{RM}(r, m)$ gồm các đa thức có bậc toàn phần nhiều nhất là $r$.
- Đó là một mã $[2^m, \sum_{i \le r} \binom{m}{i}, 2^{m-r}]$. Mã đối ngẫu của nó là $\operatorname{RM}(m - r - 1, m)$.
- Mã gồm mọi từ $(u, u + v)$ có khoảng cách $\min(2d_1, d_2)$, và nó dựng $\operatorname{RM}(r, m)$ từ hai mã có độ dài bằng một nửa.
- Một đa thức khác không có bậc toàn phần $d$ trên $\mathbb{F}_q$ có nhiều nhất $d q^{m-1}$ nghiệm trong $\mathbb{F}_q^m$.
- Với $r < m$, thuật toán Reed tìm mỗi hệ số bằng bỏ phiếu theo đa số và sửa được $2^{m-r-1} - 1$ lỗi.
- Biến đổi Walsh-Hadamard cho khoảng cách tới mọi từ của $\operatorname{RM}(1, m)$. Dạng nhanh của nó cần $m 2^m$ phép cộng và phép trừ.
- Trong mã Hadamard, hai chữ cái cho một bit của thông điệp với xác suất ít nhất là $1 - 2\delta$.
- Các mã Reed-Muller không tốt tiệm cận, nhưng chúng đạt dung lượng của kênh xóa nhị phân.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x_S$, $a_S$ | tích của các biến $x_i$ với $i \in S$, và hệ số của nó | @sec:rmc-opening |
| $\operatorname{RM}(r, m)$ | mã Reed-Muller bậc $r$ và độ dài $2^m$ | @sec:rmc-definition |
| $(u, u + v)$ | từ có hai nửa $u$ và $u + v$ | @sec:rmc-plotkin |
| $e_i$ | điểm có một chữ số 1 duy nhất ở vị trí $i$ | @sec:rmc-definition |
| $Q_S(b)$ | khối lập phương con đi qua $b$, trong đó các tọa độ thuộc $S$ là tự do | @sec:rmc-majority |
| $H_m$ | ma trận Sylvester cấp $2^m$ | @sec:rmc-hadamard |
| $a \cdot x$ | tích vô hướng $a_1 x_1 + \dots + a_m x_m$ trong $\mathbb{F}_2$ | @sec:rmc-hadamard |
| $\widehat{F}$ | biến đổi Walsh-Hadamard của $F$ | @sec:rmc-hadamard |
