---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/06-counting-twice/summary.md
source_hash: "5c6980f6"
translator: agent
reviewed_by: ""
---

- Để đếm một tập theo hai cách, viết nó thành các số 1 của một bảng rồi cộng theo hàng và theo cột. Các hàng của ma trận liên thuộc của một hệ tập cho kích thước của các tập, và các cột cho số tập đi qua mỗi điểm (@eq:dbc-rows-columns). Các cặp số 1 trong một hàng đếm các cặp điểm bên trong các tập (@eq:dbc-pairs).
- Một hệ tập đều với $m$ tập, mỗi tập $k$ điểm, trên $n$ điểm, với $r$ tập qua mỗi điểm và $\lambda$ tập qua mỗi cặp, có $nr = mk$, $\lambda \binom{n}{2} = m \binom{k}{2}$ và $\lambda (n - 1) = r (k - 1)$ (@prop:dbc-design). Khi các đẳng thức này cho ra phân số, hệ không tồn tại, như với các ủy ban bốn người trong mười người (@ex:dbc-committees).
- Với một tổng cố định, một tổng các $\binom{x_i}{2}$ nhỏ nhất khi các $x_i$ bằng nhau (@lem:dbc-convex). Điều này biến một phép đếm cặp thành một cận. Trong $b = 2m + 1$ giám khảo, mỗi thí sinh cho ít nhất $m^2$ cặp đồng ý, và vì vậy $k/a \ge (b - 1)/(2b)$ (@prop:dbc-judges).
- Một bảng có thể chứa trọng số. Số cặp gồm một hoán vị và một điểm bất động là $n \cdot (n - 1)! = n!$, nên $\sum_k k \, p_n(k) = n!$ (@prop:dbc-fixed-points), và tính trung bình một hoán vị ngẫu nhiên có một điểm bất động. Tính tuyến tính của kỳ vọng chính là cùng phép đổi thứ tự tổng đó.
- Trong một đồ thị, các quả anh đào đếm theo đỉnh giữa và theo đầu mút cho $\sum_v \binom{\deg(v)}{2} = \sum_{\{u, w\}} \lvert N(u) \cap N(w) \rvert$ (@eq:dbc-cherries). Khi không có tam giác, $\deg(u) + \deg(v) \le n$ trên mỗi cạnh và $e \le n^2/4$ (@ex:dbc-mantel). Khi không có chu trình độ dài 4, mỗi cặp có nhiều nhất một láng giềng chung, và $e \le \frac{n}{4} (1 + \sqrt{4n - 3})$ (@prop:dbc-no-c4).
- Một tập kích thước $k$ nằm trên $k! \, (n - k)!$ trong $n!$ xích tối đại, và một xích chứa nhiều nhất một tập của một phản xích. Vậy $\sum_{A} 1/\binom{n}{\lvert A \rvert} \le 1$ với một phản xích (@thm:dbc-lym), điều này cho cận Sperner $\binom{n}{\lfloor n/2 \rfloor}$.
- Một tập $k$ phần tử là một cung của $k! \, (n - k)!$ trong $(n - 1)!$ thứ tự vòng, và với $n \ge 2k$, một họ giao nhau chứa nhiều nhất $k$ cung của một thứ tự vòng (@lem:dbc-katona). Vậy một họ giao nhau các tập $k$ phần tử có nhiều nhất $\binom{n - 1}{k - 1}$ tập (@thm:dbc-ekr).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p_n(k)$ | số hoán vị của $1, \dots, n$ có đúng $k$ điểm bất động | @sec:dbc-weights |
