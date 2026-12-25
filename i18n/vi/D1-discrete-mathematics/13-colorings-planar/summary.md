---
title: Tóm tắt
source: content/D1-discrete-mathematics/13-colorings-planar/summary.md
source_hash: "148d99bd"
translator: agent
reviewed_by: ""
---

- Một cách tô bằng $k$ màu cho các đỉnh các màu từ $\{1, \dots, k\}$ sao cho hai đầu mút của mỗi cạnh có màu khác nhau (@def:coloring). Sắc số $\chi(G)$ là số $k$ nhỏ nhất như vậy (@def:chromatic-number).
- Một clique buộc $\chi(G) \ge \omega(G)$, và các tập độc lập nhỏ buộc $\chi(G) \ge n / \alpha(G)$ (@prop:col-lower-bounds).
- Thuật toán tham lam tô các đỉnh theo một thứ tự cố định, mỗi đỉnh bằng màu trống nhỏ nhất (@alg:greedy-coloring). Nó dùng nhiều nhất $\Delta(G) + 1$ màu (@thm:greedy-bound). Thứ tự có ảnh hưởng (@ex:col-crown).
- Một đồ thị tô được bằng 2 màu khi và chỉ khi nó là hai phía, và khi và chỉ khi nó không có chu trình lẻ (@thm:col-two-colorable). Chu trình $C_n$ có $\chi = 2$ với $n$ chẵn và $\chi = 3$ với $n$ lẻ (@prop:odd-cycle-chromatic).
- Định lý Brooks: một đồ thị liên thông không đầy đủ và không phải là chu trình lẻ có $\chi(G) \le \Delta(G)$ (@thm:brooks).
- Một đồ thị phẳng đã vẽ là một đồ thị được vẽ không có giao điểm, và hình vẽ của nó chia mặt phẳng thành các mặt (@def:plane-graph, @def:face).
- Công thức Euler: một đồ thị phẳng đã vẽ liên thông có $v - e + f = 2$ (@thm:euler-formula).
- Một đồ thị phẳng liên thông với $v \ge 3$ có $e \le 3v - 6$, và $e \le 2v - 4$ nếu không có tam giác (@prop:planar-edge-bound). Vậy $K_5$ và $K_{3,3}$ không phẳng (@cor:col-k5-k33), và mỗi đồ thị phẳng có một đỉnh bậc nhiều nhất 5 (@cor:col-degree-five).
- Mỗi đồ thị phẳng tô được bằng 5 màu (@thm:five-color), bằng quy nạp và một phép đổi hai màu dọc theo một xích Kempe (@lem:col-kempe-swap). Bốn màu cũng đủ (@thm:four-color), nhưng mọi chứng minh đã biết đều dùng máy tính.
- Một cách tô màu cạnh cho các cạnh kề nhau các màu khác nhau (@def:edge-coloring). Chỉ số sắc thỏa mãn $\Delta \le \chi'(G) \le \Delta + 1$ (@thm:col-vizing), và $\chi'(K_n) = n - 1$ với $n$ chẵn, nhờ một lịch thi đấu vòng tròn (@prop:col-round-robin).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi(G)$ | sắc số của một đồ thị $G$, số $k$ nhỏ nhất sao cho $G$ có một cách tô màu đúng bằng $k$ màu | @sec:vertex-colorings |
| $\alpha(G)$ | số độc lập của một đồ thị $G$, cỡ lớn nhất của một tập độc lập các đỉnh | @sec:vertex-colorings |
| $\chi'(G)$ | chỉ số sắc của một đồ thị $G$, số $k$ nhỏ nhất sao cho $G$ có một cách tô màu cạnh đúng bằng $k$ màu | @sec:edge-colorings |
