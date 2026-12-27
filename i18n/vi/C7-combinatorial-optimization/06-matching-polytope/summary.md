---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/06-matching-polytope/summary.md
source_hash: "c5d933a1"
translator: agent
reviewed_by: ""
---

- Khi chỉ có $x \ge 0$ và các phương trình của các đỉnh, một bài toán quy hoạch tuyến tính có thể chọn các số một nửa. Một lát cắt lẻ tách một điểm như thế khỏi mọi cặp ghép hoàn hảo (@def:mpol-perfect).
- Các ma trận ngẫu nhiên kép là các tổ hợp lồi của các ma trận hoán vị (@thm:mpol-birkhoff). Với một đồ thị hai phía, các bất đẳng thức của các đỉnh mô tả mọi cặp ghép (@thm:mpol-bipartite).
- Cùng với các lát cắt lẻ, các phương trình mô tả các cặp ghép hoàn hảo của mỗi đồ thị (@thm:mpol-edmonds). Một chứng minh dùng thuật toán của Chương 5, chứng minh kia dán hai tổ hợp lồi lại với nhau tại một lát cắt chặt.
- Cùng với các bất đẳng thức bông hoa, các bất đẳng thức của các đỉnh mô tả mọi cặp ghép (@thm:mpol-matching-polytope). Với các trọng số nguyên, bài toán đối ngẫu có một nghiệm tối ưu nguyên (@thm:mpol-cunningham-marsh).
- Với $K_n$ có $n \ge 6$ chẵn, mỗi $x_e \ge 0$ và mỗi lát cắt lẻ có ít nhất ba đỉnh ở mỗi phía cho một mặt tối đa (@thm:mpol-facets).
- Các điểm nằm phía trên các tổ hợp lồi của các $T$-nối được cho bởi các $T$-lát cắt (@thm:mpol-t-join).
- Một cây Gomory-Hu có một lát cắt lẻ nhỏ nhất trong số $n - 1$ lát cắt của nó (@thm:mpol-padberg-rao, @alg:mpol-odd-cut).
- Cỡ nhỏ nhất của một mô tả mở rộng là hạng không âm của ma trận độ hở (@thm:mpol-yannakakis).
- Một bài toán quy hoạch tuyến tính với một vài lát cắt được thêm vào tìm được một cặp ghép hoàn hảo rẻ nhất. Các trọng số ngẫu nhiên cô lập một cặp ghép (@sec:mpol-computing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{PM}(G)$ | đa diện cặp ghép hoàn hảo của $G$ | @sec:mpol-opening |
| $D_n$ | tập các ma trận ngẫu nhiên kép cỡ $n \times n$ | @sec:mpol-bipartite |
| $\operatorname{M}(G)$ | đa diện cặp ghép của $G$ | @sec:mpol-bipartite |
| $Q(G)$ | tập nghiệm của hệ của Edmonds | @sec:mpol-edmonds |
| $E[U]$ | tập các cạnh có cả hai đầu trong $U$ | @sec:mpol-matching |
| $\widehat{G}$ | hai bản của $G$, với một cạnh giữa mỗi đỉnh và bản sao của nó | @sec:mpol-matching |
| $R(G, T)$ | các điểm $x \ge 0$ có giá trị ít nhất là 1 trên mỗi $T$-lát cắt | @sec:mpol-t-join |
| $\operatorname{xc}(P)$ | độ phức tạp mở rộng của $P$ | @sec:mpol-extension |
| $S$ | ma trận độ hở | @sec:mpol-extension |
| $\operatorname{rk}_+(S)$ | hạng không âm của $S$ | @sec:mpol-extension |
