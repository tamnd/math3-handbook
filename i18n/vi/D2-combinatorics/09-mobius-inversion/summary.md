---
title: Tóm tắt
source: content/D2-combinatorics/09-mobius-inversion/summary.md
source_hash: "bf7793d2"
translator: agent
reviewed_by: ""
---

- Một xích là một tập các phần tử đôi một so sánh được, và một phản xích là một tập các phần tử đôi một không so sánh được. Đoạn $[s, t]$ là tập các $u$ với $s \le u \le t$, và một tập sắp thứ tự là hữu hạn địa phương khi mỗi đoạn đều hữu hạn. Một tập sắp thứ tự phân bậc có một hàm hạng tăng thêm một dọc theo mỗi quan hệ phủ.
- Một dàn là một tập sắp thứ tự trong đó mỗi cặp phần tử có một cận trên nhỏ nhất và một cận dưới lớn nhất. Các ví dụ chính là dàn Boole $B_n$, dàn ước $D_n$, dàn $L_n(p)$ các không gian con của $\mathbb{F}_p^n$ và dàn phân hoạch $\Pi_n$. Mỗi đoạn của $\Pi_n$ là một tích của các dàn phân hoạch nhỏ hơn.
- Đại số liên thuộc của một tập sắp thứ tự hữu hạn địa phương gồm các hàm trên các đoạn của nó, với tích $(f g)(s, t) = \sum_{s \le u \le t} f(s, u) \, g(u, t)$. Một hàm có nghịch đảo khi và chỉ khi các giá trị của nó trên đường chéo khác không, và nghịch đảo được tính bằng một hệ thức truy hồi dọc theo các đoạn.
- Hàm Möbius $\mu$ là nghịch đảo của hàm zeta $\zeta$, hàm bằng $1$ trên mỗi đoạn. Nó thỏa mãn $\mu(s, s) = 1$ và $\mu(s, t) = -\sum_{s \le u < t} \mu(s, u)$, và nó nghịch đảo các tổng trên một tập sắp thứ tự từ dưới lên và từ trên xuống.
- Hàm Möbius của một tích các tập sắp thứ tự là tích các hàm Möbius. Trong $B_n$ nó bằng $(-1)^{\lvert T \setminus S \rvert}$, và phép nghịch đảo ở đó là nguyên lý bao hàm và loại trừ. Trên các ước nó là hàm Möbius của lý thuyết số.
- Trong $L_n(p)$, $\mu(U, W) = (-1)^k p^{\binom{k}{2}}$ khi $\dim W - \dim U = k$. Trong $\Pi_n$, $\mu(\hat{0}, \hat{1}) = (-1)^{n-1} (n - 1)!$, và phép nghịch đảo trên $\Pi_n$ đếm các đồ thị liên thông.
- Định lý Hall: $\mu(s, t)$ là tổng đan dấu $-c_1 + c_2 - c_3 + \dots$ của các số xích từ $s$ đến $t$.
- Số các từ Lyndon độ dài $n$ trên $k$ chữ cái là $\frac{1}{n} \sum_{d \mid n} \mu(d) \, k^{n/d}$, và đó cũng là số các vòng cổ nguyên thủy. Mỗi từ phân tích theo đúng một cách thành một tích không tăng của các từ Lyndon, và thuật toán Duval tìm các nhân tử trong thời gian tuyến tính. Với $k = p$, cùng số đó đếm các đa thức monic bất khả quy bậc $n$ trên $\mathbb{F}_p$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{0}$ | phần tử nhỏ nhất của một tập sắp thứ tự; $\hat{1}$ là phần tử lớn nhất | @sec:mob-posets |
| $\Pi_n$ | dàn các phân hoạch tập hợp của $[n]$, sắp theo quan hệ mịn hơn | @sec:mob-lattices |
| $\zeta(s, t)$ | hàm zeta của một tập sắp thứ tự, bằng $1$ khi $s \le t$ | @sec:mob-incidence-algebra |
| $\mu(s, t)$ | hàm Möbius của một tập sắp thứ tự hữu hạn địa phương | @sec:mob-mobius-function |
