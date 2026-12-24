---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/04-extremal/summary.md
source_hash: "3b6ad21e"
translator: agent
reviewed_by: ""
---

- [[extremal-principle|Nguyên lý cực hạn]] có ba bước: chọn một đại lượng, kiểm tra rằng một đối tượng làm nó lớn nhất hoặc nhỏ nhất tồn tại, và chứng minh rằng đối tượng này có tính chất ta muốn (@def:xtr-extremal-principle). Một tập hữu hạn khác rỗng các số thực luôn có một phần tử lớn nhất và một phần tử nhỏ nhất, và một tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất. Một tập vô hạn các số thực có thể không có cả hai.
- Đầu mút của một đường đi dài nhất có mọi láng giềng nằm trên đường đi (@lem:xtr-end). Vậy một đồ thị với $\delta(G) = d \ge 2$ có một chu trình độ dài ít nhất $d + 1$ (@prop:xtr-long-cycle).
- Một cặp điểm gần nhau nhất cho một phép quy nạp cho trận ném bánh (@ex:xtr-pie). Một điểm và một đường thẳng ở khoảng cách nhỏ nhất $d(P, \ell)$ cho chứng minh của Kelly cho định lý Sylvester-Gallai: hữu hạn điểm, không cùng nằm trên một đường thẳng, có một đường thẳng thường (@thm:xtr-sylvester-gallai).
- Một phản ví dụ nhỏ nhất không thể tồn tại khi nó sẽ cho một phản ví dụ nhỏ hơn. Chạy như một quy tắc, đây là phép lùi vô hạn. Trong IMO 1988, Bài 6, bước nhảy $(a, b) \mapsto (kb - a, b)$ làm giảm $a + b$ cho tới khi đạt tới một cặp có số 0, nên $k$ là số chính phương (@prop:xtr-imo1988).
- Một cách sắp xếp làm cho một đại lượng nhỏ nhất không có khiếm khuyết nếu mọi lần sửa một khiếm khuyết đều làm giảm đại lượng. Một tổng tích nhỏ nhất khi hai danh sách xếp theo thứ tự ngược nhau (@ex:xtr-rearrange). Một cặp ghép có tổng độ dài nhỏ nhất không có giao cắt (@prop:xtr-noncrossing), và quá trình gỡ giao cắt dừng vì độ dài là một đơn biến.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d(P, \ell)$ | khoảng cách từ một điểm $P$ tới một đường thẳng, khoảng cách nhỏ nhất từ $P$ tới một điểm của đường thẳng | @sec:xtr-geometry |
