---
title: "Tóm tắt"
source: content/D5-coding-theory/01-codes-channel/summary.md
source_hash: "5bdea5d1"
translator: agent
reviewed_by: ""
---

- Khoảng cách Hamming $d(x, y)$ đếm số vị trí mà ở đó hai từ độ dài $n$ khác nhau. Nó là một mêtric trên $A^n$, và là khoảng cách trong khối lập phương $Q_n$ với các từ nhị phân. Trên một trường, $d(x, y) = \operatorname{wt}(x - y)$.
- Quả cầu Hamming bán kính $r$ trong $A^n$ với $\lvert A \rvert = q$ có $V_q(n, r) = \sum_{i \le r} \binom{n}{i} (q - 1)^i$ từ.
- Một mã có khoảng cách tối thiểu $d$ phát hiện được $d - 1$ lỗi, sửa được $\lfloor (d - 1)/2 \rfloor$ lỗi bằng giải mã theo từ mã gần nhất, và sửa được đồng thời $t$ lỗi và $e$ ký hiệu bị xóa khi $2t + e \le d - 1$.
- Trên kênh nhị phân đối xứng với $0 < p < 1/2$, giải mã hợp lý cực đại chính là giải mã theo từ mã gần nhất. Số lỗi trong một từ độ dài $n$ có phân phối nhị thức với trung bình $pn$.
- Với $0 \le r \le (1 - 1/q) n$, thể tích quả cầu nằm giữa $q^{h_q(r/n) n}/(n + 1)$ và $q^{h_q(r/n) n}$.
- Định lý Shannon: với mọi tốc độ $R < 1 - h(p)$, có các mã nhị phân tốc độ ít nhất $R$ mà xác suất thất bại trên kênh nhị phân đối xứng nhỏ hơn một số bất kỳ $\varepsilon > 0$ cho trước, với mọi từ mã. Trên $1 - h(p)$, xác suất thất bại không tiến gần 0.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A^n$ | các từ độ dài $n$ trên bảng chữ cái $A$ | @sec:chan-opening |
| $d(x, y)$ | khoảng cách Hamming của hai từ | @sec:chan-distance |
| $\operatorname{wt}(x)$ | trọng số Hamming của một vectơ | @sec:chan-distance |
| $B(x, r)$ | quả cầu Hamming bán kính $r$ quanh $x$ | @sec:chan-distance |
| $V_q(n, r)$ | số từ trong một quả cầu Hamming | @sec:chan-distance |
| $(n, M, d)_q$ | một mã độ dài $n$ có $M$ từ mã và khoảng cách tối thiểu $d$ trên $q$ chữ cái | @sec:chan-codes |
| $d(C)$ | khoảng cách tối thiểu của một mã | @sec:chan-codes |
| $R$ | tốc độ $(\log_q M)/n$ của một mã | @sec:chan-codes |
| $\delta$ | khoảng cách tương đối $d/n$ của một mã | @sec:chan-codes |
| $p$ | xác suất lật hoặc xác suất xóa của một kênh | @sec:chan-channel |
| $\mathbb{P}(y \mid x)$ | xác suất để kênh trả về $y$ khi $x$ được gửi | @sec:chan-channel |
| $h(x)$ | hàm entropy nhị phân | @sec:chan-entropy |
| $h_q(x)$ | hàm entropy $q$-phân | @sec:chan-entropy |
