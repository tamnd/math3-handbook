---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/03-bipartite-turan/summary.md
source_hash: "7832bea6"
translator: agent
reviewed_by: ""
---

- Hàm $z(m, n; s, t)$ là số lớn nhất các số 1 trong một ma trận cỡ $m$ nhân $n$ không có khối toàn số 1 nào cỡ $s$ nhân $t$ (@def:zara-function). Với các ma trận rộng, $z(m, n; 2, 2) = n + \binom{m}{2}$ (@prop:zara-wide).
- Kővári, Sós và Turán: ta có $z(m, n; s, t) \le (t - 1)^{1/s} m \, n^{1 - 1/s} + (s - 1) n$ với mọi $m, n, s, t \ge 1$ (@thm:zara-kst-matrix). Vì $2 \operatorname{ex}(n, K_{s,t}) \le z(n, n; s, t)$, điều này cho cận cho đồ thị (@prop:zara-graphs).
- Reiman: ta có $z(n, n; 2, 2) \le \frac{n}{2} (1 + \sqrt{4n - 3})$, và đẳng thức xảy ra khi và chỉ khi ma trận là ma trận liên thuộc của một mặt phẳng xạ ảnh (@thm:zara-reiman).
- Với một số nguyên tố lẻ $p$, đồ thị chuẩn có $p^3 - p^2$ đỉnh bậc $p^2 - 1$ hoặc $p^2 - 2$, và ba đỉnh có không quá 2 đỉnh kề chung (@thm:zara-norm-graph). Vậy $\operatorname{ex}(n, K_{3,3})$ có cấp $n^{5/3}$ (@cor:zara-k33).
- Chia tập đỉnh của một chu trình có dây cung thành hai phần. Khi đó có các đường đi với mọi độ dài giữa hai phần, trừ khi hai phần này là hai phía của một đồ thị hai phía (@lem:zara-ab-paths).
- Bondy và Simonovits: với $k \ge 2$, một đồ thị trên $n$ đỉnh không chứa $C_{2k}$ có ít hơn $8k \, n^{1 + 1/k}$ cạnh (@thm:zara-bondy-simonovits).
- Các điểm của $\mathbb{F}_p^k$ và các đường thẳng có phương $(1, z, \dots, z^{k-1})$ cho một đồ thị có $2p^k$ đỉnh và $p^{k+1}$ cạnh. Đồ thị này không chứa $C_{2j}$ với $j \in \{2, 3, 5\}$ mà $j \le k$ (@thm:zara-wenger). Vậy số mũ $1 + 1/k$ là đúng với $k = 2, 3, 5$ (@cor:zara-three-orders).
- Một đồ thị có ít nhất hai cạnh có số mũ 2 nếu nó không phải là đồ thị hai phía, và có số mũ 1 nếu nó là một rừng. Với mọi đồ thị khác, cấp nằm giữa hai lũy thừa của $n$ có số mũ nằm hẳn giữa 1 và 2 (@prop:zara-exponents).
- Một đồ thị khoảng cách đơn vị không chứa $K_{2,3}$, nên $u(n) \le n^{3/2}$ (@prop:zara-unit). Các giao cắt cho $u(n) \le 5 n^{4/3}$ (@exr:zara-unit-four-thirds).
- Một phép tìm kiếm với các hàng được sắp thứ tự, các lớp cột bằng nhau và một cận cho các hàng còn thiếu tìm được $z(n, n; 2, 2)$ với $n$ nhỏ (@alg:zara-search).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $z(m, n; s, t)$ | số lớn nhất các số 1 trong một ma trận cỡ $m$ nhân $n$ không có khối toàn số 1 nào cỡ $s$ nhân $t$ | @sec:zara-opening |
| $\mathbb{F}_p[\sqrt d]$ | trường gồm các phần tử $x + y \sqrt d$ với $x, y \in \mathbb{F}_p$, trong đó $d$ không là thặng dư bậc hai | @sec:zara-norm-graph |
| $\bar X$ | phần tử liên hợp $x - y \sqrt d$ của $X = x + y \sqrt d$ | @sec:zara-norm-graph |
| $N(X)$ | chuẩn $X \bar X = x^2 - d y^2$ của $X = x + y \sqrt d$ | @sec:zara-norm-graph |
| $\theta_{k,\ell}$ | đồ thị theta với $\ell$ đường đi có độ dài $k$ giữa hai đỉnh | @sec:zara-even-cycles |
| $\gamma(z)$ | phương $(1, z, \dots, z^{k-1})$ trong $\mathbb{F}_p^k$ | @sec:zara-wenger |
| $W_k(p)$ | đồ thị gồm các điểm của $\mathbb{F}_p^k$ và các đường thẳng có phương $\gamma(z)$ | @sec:zara-wenger |
| $u(P)$ | số cặp điểm của $P$ ở khoảng cách 1 | @sec:zara-unit-distances |
| $u(n)$ | giá trị lớn nhất của $u(P)$ với $n$ điểm trong mặt phẳng | @sec:zara-unit-distances |
