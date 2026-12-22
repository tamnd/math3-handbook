---
title: "Tóm tắt"
source: content/D5-coding-theory/07-reed-solomon-bch/summary.md
source_hash: "79de2907"
translator: agent
reviewed_by: ""
---

- Một mã Reed-Solomon gồm các giá trị của các đa thức bậc nhỏ hơn $k$ tại $n \le q$ điểm phân biệt. Đó là một mã $[n, k, n - k + 1]_q$, nên nó là mã MDS.
- Mã đối ngẫu của một mã Reed-Solomon tổng quát là một mã cùng loại với cùng các điểm và các hệ số nhân khác.
- Với các điểm $1, \alpha, \dots, \alpha^{q-2}$, một mã Reed-Solomon là mã cyclic với các không điểm $\alpha, \dots, \alpha^{n-k}$.
- Cận BCH: một mã cyclic khác $\{0\}$ có $\delta - 1$ số mũ liên tiếp trong tập xác định thì có khoảng cách tối thiểu ít nhất là $\delta$. Khoảng cách đúng có thể lớn hơn.
- Mã BCH độ dài $q^m - 1$ là mã con trên trường con của một mã Reed-Solomon. Mã đối ngẫu của một mã con trên trường con là vết của mã đối ngẫu.
- Phép nối tiếp nhân các số chiều và các độ dài, và khoảng cách của mã nối tiếp ít nhất bằng tích $dD$. Phép xen kẽ trải một cụm lỗi ra trên nhiều từ mã.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{RS}_q[n, k]$ | mã Reed-Solomon với $n$ điểm và số chiều $k$ trên $\mathbb{F}_q$ | @sec:rsb-rs |
| $\alpha_i$, $v_i$, $u_i$ | các điểm, các hệ số nhân và các hệ số nhân của mã đối ngẫu | @sec:rsb-rs |
| $\alpha$, $g$ | một phần tử cấp $n$, và đa thức sinh | @sec:rsb-cyclic |
| $\delta$, $b$ | khoảng cách thiết kế và số mũ đầu của một mã BCH | @sec:rsb-bch |
| $C\vert_{\mathbb{F}_q}$ | mã con trên trường con của $C$, gồm các từ mã có mọi chữ cái thuộc $\mathbb{F}_q$ | @sec:rsb-subfield |
| $\operatorname{Tr}(D)$ | các từ $(\operatorname{Tr}(y_1), \dots, \operatorname{Tr}(y_n))$ với $y \in D$ | @sec:rsb-subfield |
| $I$ | độ sâu xen kẽ | @sec:rsb-practice |
