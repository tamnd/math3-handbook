---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/03-paths-trees/summary.md
source_hash: "b5abc567"
translator: agent
reviewed_by: ""
---

- Một thế chấp nhận được tăng dọc theo mỗi cung nhiều nhất bằng chi phí của cung (@def:spst-potential). Nó tồn tại khi và chỉ khi không có chu trình âm.
- Khoảng cách từ $s$ đến $t$ là hiệu $\pi(t) - \pi(s)$ lớn nhất (@thm:spst-duality). Một đường đi là ngắn nhất khi và chỉ khi mọi cung của nó đều chặt với một thế tối ưu.
- Một ước đoán $h$ về khoảng cách còn lại được phép dùng nếu $-h$ là một thế chấp nhận được. Một ước đoán lớn hơn không hoàn tất nhiều đỉnh hơn, trừ những trường hợp bằng nhau (@thm:spst-astar).
- Với các chi phí nguyên không âm, khoảng cách là số lớn nhất các lát cắt xếp vừa vào các chi phí (@thm:spst-cut-packing).
- Công thức Karp tìm trung bình nhỏ nhất của một chu trình từ các chi phí của những hành trình có đúng $k$ cung, trong $O(nm)$ bước (@thm:spst-karp).
- Đa diện cây khung có một bất đẳng thức cho mỗi tập đỉnh (@thm:spst-tree-polytope). Thuật toán Kruskal cho một nghiệm đối ngẫu.
- Bài toán nới lỏng theo lát cắt có thể làm mất một hệ số đến $2(1 - 1/n)$ (@prop:spst-cut-gap). Khi thay các lát cắt bằng các phân hoạch thì không mất gì (@thm:spst-partition).
- Phép co các chu trình tìm một cây có hướng từ gốc rẻ nhất, cùng với một phép xếp các lát cắt (@alg:spst-edmonds-arborescence, @thm:spst-arborescence).
- Có $k$ cây có hướng từ gốc $r$ không có cung chung khi và chỉ khi có ít nhất $k$ cung đi vào mỗi tập khác rỗng không chứa $r$ (@thm:spst-disjoint-arborescences).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi$ | một thế chấp nhận được | @sec:spst-potentials |
| $c_\pi(a)$ | chi phí rút gọn $c(a) + \pi(v) - \pi(w)$ của cung $a = (v, w)$ | @sec:spst-potentials |
| $\delta(s, v)$ | khoảng cách từ $s$ đến $v$ | @sec:spst-potentials |
| $\delta^+(U)$ | tập các cung đi ra khỏi $U$ | @sec:spst-cut-packing |
| $\delta^-(U)$ | tập các cung đi vào $U$ | @sec:spst-cut-packing |
| $\mu^*$ | trung bình nhỏ nhất của một chu trình | @sec:spst-mean-cycle |
| $d_k(v)$ | chi phí nhỏ nhất của một hành trình có đúng $k$ cung từ $s$ đến $v$ | @sec:spst-mean-cycle |
| $E[U]$ | tập các cạnh có cả hai đầu trong $U$ | @sec:spst-tree-polytope |
| $\delta(U)$ | tập các cạnh có đúng một đầu trong $U$ | @sec:spst-cut-relaxation |
| $\delta(\mathcal{P})$ | tập các cạnh giữa các lớp khác nhau của phân hoạch $\mathcal{P}$ | @sec:spst-cut-relaxation |
