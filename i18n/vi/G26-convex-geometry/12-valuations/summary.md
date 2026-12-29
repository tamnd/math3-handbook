---
title: "Tóm tắt"
source: content/G26-convex-geometry/12-valuations/summary.md
source_hash: "a63356be"
translator: agent
reviewed_by: ""
---

- Hai đa giác có cùng diện tích thì đồng dư cắt ghép (@thm:vltn-bolyai-gerwien).
- Một hàm định giá thỏa mãn $\mu(K \cup L) + \mu(K \cap L) = \mu(K) + \mu(L)$ khi $K \cup L$ lồi (@def:vltn-valuation). Các thể tích nội tại là các hàm định giá (@prop:vltn-intrinsic).
- Một hàm định giá liên tục mở rộng được cho các hợp hữu hạn của các vật thể lồi (@thm:vltn-groemer). Mở rộng của $V_0$ là đặc trưng Euler $\chi$ (@cor:vltn-euler).
- Bất biến Dehn có tính cộng theo các cách cắt (@prop:vltn-dehn-invariant). Vì vậy một tứ diện đều và một hình lập phương có cùng thể tích thì không đồng dư cắt ghép (@thm:vltn-dehn).
- Một hàm định giá liên tục, đơn, bất biến qua phép tịnh tiến và bằng không trên hình lập phương đơn vị thì bằng không trên mọi vật thể đối xứng tâm (@thm:vltn-klain). Cùng với cách cắt đối xứng của một đơn hình (@lem:vltn-mirror-cut), ta được: mỗi hàm định giá liên tục, đơn và bất biến qua phép dời hình là một bội của thể tích (@thm:vltn-volume).
- Mỗi hàm định giá liên tục và bất biến qua phép dời hình có dạng $\sum_j c_j V_j$ (@thm:vltn-hadwiger). Nếu nó thuần nhất bậc $j$, thì nó bằng $c V_j$ (@cor:vltn-homogeneous).
- Giá trị trung bình của $V_j(K \cap gL)$ trên mọi phép dời hình $g$ bằng $\sum_k c_{njk} V_k(K) V_{n+j-k}(L)$ (@thm:vltn-kinematic). Giá trị trung bình của $V_j(K \cap E)$ trên mọi không gian con afin $q$ chiều $E$ là một bội của $V_{n+j-q}(K)$ (@thm:vltn-crofton). Một cái kim có độ dài $\ell \le d$ gặp một trong các đường thẳng cách nhau $d$ với xác suất $2\ell/(\pi d)$ (@cor:vltn-buffon).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \sim B$ | $A$ và $B$ đồng dư cắt ghép | @sec:vltn-opening |
| $\mathcal{U}^n$ | các hợp hữu hạn của các vật thể lồi trong $\mathbb{R}^n$ | @sec:vltn-valuations |
| $\chi$ | đặc trưng Euler trên $\mathcal{U}^n$ | @sec:vltn-valuations |
| $D_f$ | bất biến Dehn ứng với một ánh xạ $\mathbb{Q}$-tuyến tính $f$ với $f(\pi) = 0$ | @sec:vltn-dehn |
| $\alpha_P(x)$ | góc của $P$ tại $x$ quanh một hướng cố định | @sec:vltn-dehn |
| $\psi_v$ | giá trị của $\mu$ trên các hình trụ $C + [0, v]$ | @sec:vltn-klain |
| $G_n$ | các phép dời hình thuận của $\mathbb{R}^n$ | @sec:vltn-kinematic |
| $\nu_+$ | độ đo xác suất bất biến trên $SO(n)$ | @sec:vltn-kinematic |
| $c_{njk}$ | các hằng số của công thức động học | @sec:vltn-kinematic |
| $\mu_q$ | độ đo bất biến qua phép dời hình trên các không gian con afin $q$ chiều | @sec:vltn-kinematic |
