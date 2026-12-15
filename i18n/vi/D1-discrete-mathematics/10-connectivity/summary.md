---
title: Tóm tắt
source: content/D1-discrete-mathematics/10-connectivity/summary.md
source_hash: "6d74d431"
translator: agent
reviewed_by: ""
---

- Một hành trình đi theo các cạnh từ đỉnh này sang đỉnh khác. Một đường đi không lặp cạnh không lặp lại cạnh nào, một đường đi không lặp lại đỉnh nào, và một chu trình là một hành trình khép kín có độ dài ít nhất 3 chỉ lặp lại đỉnh đầu tiên của nó (@def:walk, @def:trail, @def:path, @def:cycle). Mỗi hành trình từ $u$ tới $v$ đều chứa một đường đi từ $u$ tới $v$ (@prop:walk-contains-path).
- Quan hệ đi tới được là một quan hệ tương đương, và các lớp của nó là các thành phần của đồ thị (@def:connected, @def:connected-component). Một đồ thị có $n$ đỉnh và $m$ cạnh có ít nhất $n - m$ thành phần.
- Khoảng cách $d(u, v)$ là độ dài của một đường đi ngắn nhất (@def:graph-distance). Tìm kiếm theo chiều rộng dùng một hàng đợi và tìm ra mọi khoảng cách từ một đỉnh trong thời gian tỉ lệ với $n + m$ (@alg:bfs, @thm:bfs-distance).
- Tìm kiếm theo chiều sâu đi theo một lối đi xa nhất có thể trước khi quay lại (@alg:dfs). Mỗi cạnh không thuộc cây của nó nối một đỉnh với một tổ tiên, và tính chất này tìm ra các cầu (@def:bridge).
- Một đa đồ thị liên thông có một chu trình Euler khi và chỉ khi mọi bậc đều chẵn, và có một đường đi Euler khi và chỉ khi có nhiều nhất hai bậc lẻ (@thm:euler-trail). Thuật toán Hierholzer ghép các đường đi khép kín thành một chu trình (@alg:hierholzer).
- Một chu trình Hamilton ghé qua mỗi đỉnh một lần (@def:hamiltonian-cycle). Ta chưa biết phép kiểm tra nhanh nào. Một đồ thị có $n \ge 3$ đỉnh và mọi bậc ít nhất là $n/2$ là đồ thị Hamilton (@thm:dirac).
- Một đồ thị là hai phía khi và chỉ khi nó không có chu trình lẻ (@thm:bipartite-odd-cycle). Tìm kiếm theo chiều rộng tìm ra hai phía hoặc một chu trình lẻ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d(u, v)$ | khoảng cách giữa hai đỉnh của một đồ thị, độ dài của một đường đi ngắn nhất | @sec:breadth-first-search |
