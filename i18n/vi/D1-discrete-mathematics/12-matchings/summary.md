---
title: Tóm tắt
source: content/D1-discrete-mathematics/12-matchings/summary.md
source_hash: "2d448107"
translator: agent
reviewed_by: ""
---

- Một cặp ghép là một tập cạnh không có đầu mút chung, và một cặp ghép hoàn hảo phủ mọi đỉnh (@def:matching, @def:perfect-matching). Một phủ đỉnh là một tập đỉnh chạm tới mọi cạnh (@def:vertex-cover). Luôn có $\nu(G) \le \beta(G)$, nên một cặp ghép và một phủ đỉnh có cùng cỡ chứng minh lẫn nhau là tối ưu (@prop:match-weak-duality).
- Định lý Hall: một đồ thị hai phía với hai phía $X$ và $Y$ có một cặp ghép phủ $X$ khi và chỉ khi $\lvert N(S) \rvert \ge \lvert S \rvert$ với mọi $S \subseteq X$ (@thm:hall). Mỗi đồ thị hai phía $k$-chính quy với $k \ge 1$ có một cặp ghép hoàn hảo, và mỗi hình chữ nhật Latin mở rộng được thành một hình vuông Latin.
- Định lý Kőnig: trong một đồ thị hai phía $\nu(G) = \beta(G)$ (@thm:konig). Trong một bảng gồm số 0 và số 1, số lớn nhất các số 1 không có hai số nào cùng nằm trên một đường bằng số nhỏ nhất các đường chứa mọi số 1.
- Một đường tăng là một đường đi luân phiên giữa hai đỉnh tự do (@def:augmenting-path). Một phép đổi dọc theo nó cho một cặp ghép lớn hơn, và định lý Berge nói rằng một cặp ghép là lớn nhất khi và chỉ khi nó không có đường tăng (@thm:berge).
- Với đồ thị hai phía, @alg:bipartite-matching lần lượt tìm một đường tăng từ mỗi đỉnh của $X$, và tìm ra một cặp ghép lớn nhất trong thời gian tỉ lệ với $n (n + m)$. Lần tìm kiếm cuối cùng của nó cho một phủ đỉnh nhỏ nhất, hoặc một tập không thỏa mãn điều kiện Hall.
- Một cặp ghép ổn định không có cặp nào thích nhau hơn bạn ghép của mình (@def:stable-matching). Thuật toán của Gale và Shapley tìm ra một cặp ghép như vậy sau nhiều nhất $n^2$ đề nghị (@alg:gale-shapley, @thm:gale-shapley), và đó là cặp ghép ổn định tốt nhất cho phía đưa ra đề nghị.
- Định lý Tutte: một đồ thị có một cặp ghép hoàn hảo khi và chỉ khi $\operatorname{odd}(G - S) \le \lvert S \rvert$ với mọi tập đỉnh $S$ (@thm:tutte). Vậy mỗi đồ thị 3-chính quy không có cầu có một cặp ghép hoàn hảo (@thm:match-petersen).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\nu(G)$ | cỡ lớn nhất của một cặp ghép của $G$ | @sec:matchings-covers |
| $\beta(G)$ | cỡ nhỏ nhất của một phủ đỉnh của $G$ | @sec:matchings-covers |
| $\operatorname{odd}(H)$ | số thành phần liên thông của $H$ có số đỉnh lẻ | @sec:tutte-theorem |
