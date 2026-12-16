---
title: "Tóm tắt"
source: content/D12-algorithms/05-union-find/summary.md
source_hash: "e2e75044"
translator: agent
reviewed_by: ""
---

- Một cấu trúc các tập rời nhau giữ một phân hoạch dưới các thao tác MakeSet, Find và Union (@def:dsu-disjoint-sets). Các danh sách liên kết đổi nhãn danh sách ngắn hơn tốn $O(m + n \log n)$ (@prop:dsu-lists).
- Một rừng với hợp theo hạng (@def:dsu-rank, @alg:dsu-union) có các hạng tăng dọc theo các đường đi, các gốc hạng $r$ với ít nhất $2^r$ nút, và các hạng nhiều nhất là $\log_2 n$ (@prop:dsu-rank-properties). Nhiều nhất $n/2^r$ nút có hạng $r$ (@lem:dsu-rank-count). Một lần tìm không có nén tốn $O(\log n)$.
- Nén đường đi (@alg:dsu-find) treo mỗi nút của một đường đi tìm dưới gốc. Với lôgarit lặp $\log^{*}$ (@def:dsu-log-star) và các khối hạng, $m$ thao tác tốn $O(m \log^{*} n)$ (@thm:dsu-log-star).
- Hàm Ackermann $A_0(j) = j + 1$, $A_k(j) = A_{k-1}^{(j+1)}(j)$ (@def:dsu-ackermann) có $A_1(j) = 2j + 1$, $A_2(j) = 2^{j+1}(j + 1) - 1$, $A_3(1) = 2047$ và $A_4(1) > 2^{2048}$ (@prop:dsu-ackermann-values). Hàm ngược $\alpha(n)$ của nó (@def:dsu-inverse-ackermann) nhiều nhất là 4 với $n \le 2^{2048}$ (@prop:dsu-alpha-small).
- Mức và số lần lặp của một nút (@def:dsu-level) cho thế năng $(\alpha(n) - \mathrm{level}(x)) \, \mathrm{rank}(x) - \mathrm{iter}(x)$, không bao giờ tăng tại một nút không phải gốc (@lem:dsu-potential-drop). Theo khấu hao, một phép nối tốn nhiều nhất $\alpha(n) + 1$ và một lần tìm nhiều nhất $\alpha(n) + 2$, nên $m$ thao tác tốn $O(m \, \alpha(n))$ (@thm:dsu-alpha).
- Chia đôi đường đi (@alg:dsu-halving) và tách đường đi giữ được cận này. Các thuật toán con trỏ và mô hình dò ô nhớ cần $\Omega(m \, \alpha(m, n))$ (@thm:dsu-lower-bound).
- Union-find chạy thuật toán Kruskal trong $O(m \log m)$, tổ tiên chung thấp nhất ngoại tuyến trong $O((n + q) \, \alpha(n))$ (@alg:dsu-offline-lca, @thm:dsu-lca), và sự thấm trên một lưới (@alg:dsu-percolation).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\log^{*} x$ | lôgarit lặp, số lần $\log_2$ đưa $x$ xuống nhiều nhất bằng 1 | @sec:dsu-log-star |
| $A_k(j)$ | hàm Ackermann, $A_0(j) = j + 1$ và $A_k(j) = A_{k-1}^{(j+1)}(j)$ | @sec:dsu-ackermann |
| $\alpha(n)$ | hàm Ackermann ngược, $k$ nhỏ nhất với $A_k(1) \geq n$ | @sec:dsu-ackermann |
