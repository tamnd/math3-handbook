---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/05-weighted-matchings/summary.md
source_hash: "6696249e"
translator: agent
reviewed_by: ""
---

- Các số ở các đỉnh với $y_u + y_v \le c_{uv}$ cho một cận dưới của chi phí của mỗi cặp ghép hoàn hảo. Trong đồ thị hai phía, cận tốt nhất loại này là chính xác (@thm:wmat-egervary).
- Phương pháp Hungary giữ các giá và một cặp ghép gồm các cặp chặt, và tìm được một phép phân công rẻ nhất trong $O(n^3)$ bước (@alg:wmat-hungarian).
- Với một bảng các đế và các cây cầu, thuật toán bông hoa tìm được một cặp ghép lớn nhất trong $O(n^3)$ bước (@prop:wmat-cardinality-time).
- Trong các đồ thị khác, các tập có số đỉnh lẻ cũng cần một biến. Một cặp ghép hoàn hảo phải vượt qua mỗi lát cắt lẻ (@def:wmat-dual, @prop:wmat-weak-duality).
- Thuật toán Edmonds phát triển các cây, co lại và mở ra các bông hoa, và thay đổi các hình tròn và các hào (@alg:wmat-weighted-blossom).
- Nó kết thúc với một cặp ghép hoàn hảo rẻ nhất và một nghiệm đối ngẫu có cùng giá trị, hoặc với một chứng minh rằng không có cặp ghép hoàn hảo nào (@thm:wmat-edmonds-weighted). Với chi phí nguyên, nghiệm đối ngẫu gồm các bội của $\frac12$ (@prop:wmat-half-integral).
- Nếu thuật toán dừng sớm hơn, nó cho một cặp ghép có trọng số lớn nhất (@cor:wmat-max-weight). Một cặp ghép như thế cho một phủ cạnh rẻ nhất (@prop:wmat-edge-cover).
- Một $T$-nối rẻ nhất có được từ một cặp ghép hoàn hảo rẻ nhất trên $T$, với các khoảng cách làm chi phí (@thm:wmat-t-join).
- Người đưa thư dùng hai lần các cạnh của một $T$-nối rẻ nhất, trong đó $T$ gồm các đỉnh có bậc lẻ (@thm:wmat-postman).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $y_v$ | biến đối ngẫu của đỉnh $v$, bán kính của một hình tròn | @sec:wmat-opening |
| $u_i$, $v_j$ | các giá của người $i$ và của việc $j$ | @sec:wmat-hungarian |
| $\varepsilon$ | mức thay đổi của nghiệm đối ngẫu trong một vòng | @sec:wmat-hungarian |
| $\delta(S)$ | tập các cạnh có đúng một đầu mút trong $S$ | @sec:wmat-dual |
| $\mathcal{O}$ | họ các tập có số đỉnh lẻ và ít nhất ba đỉnh | @sec:wmat-dual |
| $y_S$ | biến đối ngẫu của tập lẻ $S$, bề rộng của một con hào | @sec:wmat-dual |
| $V(B)$ | tập các đỉnh trong bông hoa $B$ | @sec:wmat-blossom |
| $p(v)$ | tổng của $y_v$ và mọi $y_S$ với $v \in S$ | @sec:wmat-correct |
| $Y_v$, $z_S$ | các biến đối ngẫu cho trọng số lớn nhất | @sec:wmat-variants |
| $X \mathbin{\triangle} Y$ | tập các phần tử nằm trong đúng một trong hai tập $X$ và $Y$ | @sec:wmat-t-join |
