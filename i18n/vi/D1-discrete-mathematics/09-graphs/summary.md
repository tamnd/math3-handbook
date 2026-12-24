---
title: Tóm tắt
source: content/D1-discrete-mathematics/09-graphs/summary.md
source_hash: "e6925a03"
translator: agent
reviewed_by: ""
---

- Một đồ thị là một mô hình: nó giữ lại các đối tượng và các mối nối giữa chúng, và quên đi phần còn lại. Một đa đồ thị có thể có nhiều cạnh giữa hai đỉnh, và lập luận chẵn lẻ của Euler giải quyết bài toán các cây cầu ở Königsberg.
- Một đồ thị đơn $G = (V, E)$ là một tập hữu hạn $V$ các đỉnh cùng một tập $E$ các tập con 2 phần tử của $V$, gọi là các cạnh (@def:simple-graph). Bậc của một đỉnh là số đỉnh kề của nó (@def:degree).
- Bổ đề bắt tay: tổng các bậc bằng $2m$ (@thm:handshake), nên số đỉnh bậc lẻ là số chẵn (@thm:odd-degree-even). Phép thử Havel-Hakimi quyết định một danh sách có phải là dãy bậc của một đồ thị hay không (@thm:graph-havel-hakimi, @alg:havel-hakimi).
- Các đồ thị đặc biệt $K_n$, $P_n$, $C_n$, $K_{p,q}$, $Q_d$ và đồ thị Petersen đóng vai trò ví dụ và phản ví dụ. Một đồ thị là đồ thị hai phía khi các đỉnh của nó chia được thành hai phía sao cho mỗi cạnh nối hai phía với nhau (@def:bipartite-graph).
- Một đồ thị con giữ lại một số đỉnh và một số cạnh (@def:subgraph). Đồ thị con cảm sinh $G[S]$ giữ lại mọi cạnh nằm trong $S$ (@def:induced-subgraph). Đồ thị bù $\overline{G}$ có đúng những cặp đỉnh mà $G$ không có, nên các bậc trở thành $n - 1 - \deg v$ (@def:complement-graph).
- Một đẳng cấu là một song ánh giữa các tập đỉnh biến cạnh thành cạnh và biến cặp không kề thành cặp không kề (@def:graph-isomorphism). Để chứng minh hai đồ thị không đẳng cấu, hãy tìm một bất biến có giá trị khác nhau (@prop:isomorphism-invariants). Có $2^{\binom{n}{2}}$ đồ thị có nhãn trên $n$ đỉnh.
- Một chương trình lưu trữ đồ thị bằng danh sách kề, với $n + 2m$ phần tử, hoặc bằng một bảng có $n^2$ ô. Kiểu đồ thị của `examples/D1/graphs` dùng danh sách (@alg:graph-type). Theo ngôn ngữ của A1, các lũy thừa của bảng kề đếm các hành trình.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V(G)$ | tập đỉnh của một đồ thị $G$ | @sec:simple-graphs |
| $E(G)$ | tập cạnh của một đồ thị $G$ | @sec:simple-graphs |
| $N(v)$ | lân cận của một đỉnh $v$, tập các đỉnh kề của nó | @sec:simple-graphs |
| $\deg(v)$ | bậc của một đỉnh, số cạnh chứa đỉnh đó | @sec:simple-graphs |
| $\delta(G)$ | bậc nhỏ nhất của một đỉnh trong đồ thị $G$ | @sec:simple-graphs |
| $\Delta(G)$ | bậc lớn nhất của một đỉnh trong đồ thị $G$ | @sec:simple-graphs |
| $K_n$ | đồ thị đầy đủ trên $n$ đỉnh | @sec:special-graphs |
| $P_n$ | đồ thị đường đi có $n$ đỉnh | @sec:special-graphs |
| $C_n$ | đồ thị chu trình có $n$ đỉnh | @sec:special-graphs |
| $K_{p,q}$ | đồ thị hai phía đầy đủ với hai phía có $p$ và $q$ đỉnh | @sec:special-graphs |
| $Q_d$ | đồ thị siêu lập phương chiều $d$, đồ thị trên các từ nhị phân độ dài $d$ | @sec:special-graphs |
| $G[S]$ | đồ thị con của $G$ cảm sinh bởi một tập đỉnh $S$ | @sec:subgraphs-complements |
| $\overline{G}$ | đồ thị bù của một đồ thị $G$ | @sec:subgraphs-complements |
| $G \cong H$ | hai đồ thị đẳng cấu | @sec:isomorphism |
