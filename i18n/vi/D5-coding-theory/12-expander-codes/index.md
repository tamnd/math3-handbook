---
title: "Mã giãn nở và giải mã trong thời gian tuyến tính"
source: content/D5-coding-theory/12-expander-codes/index.md
source_hash: "c1aaacbc"
translator: agent
reviewed_by: ""
---

Kiểm tra một từ mã thì rẻ khi mỗi phép kiểm tra chỉ đọc vài chữ cái. Sửa một từ sai thì có vẻ khó hơn nhiều. Các bộ giải mã của những chương trước giải phương trình hoặc nhân đa thức, và khối lượng công việc của chúng tăng nhanh hơn độ dài. Liệu một bộ giải mã có thể rẻ như chính phép kiểm tra không?

::: figure fig:expc-opening {fig=d5-expc-opening width=0.62}
Mã Hamming $[7, 4]$ dưới dạng một đồ thị. Bảy vị trí nằm bên trái và ba phép kiểm tra nằm bên phải. Một từ là từ mã khi và chỉ khi tại mỗi phép kiểm tra, các chữ cái ở những vị trí được nối với nó có tổng bằng 0.
:::

Trong chương này, một mã là một đồ thị (@fig:expc-opening), và bộ giải mã lật từng bit một. Mỗi bước chỉ xem vài phép kiểm tra gần một vị trí. Với những đồ thị phù hợp, các bước nhỏ này sửa được một tỉ lệ lỗi cố định, và tất cả các bước cộng lại mất thời gian tỉ lệ với độ dài.

## Mục tiêu

Sau chương này, bạn có thể:

- vẽ đồ thị Tanner của một ma trận kiểm tra, và chặn tốc độ của mã tương ứng bằng các bậc;
- nói đồ thị giãn nở hai phía là gì, và chứng minh rằng các đồ thị ngẫu nhiên là đồ thị giãn nở;
- tìm khoảng cách tối thiểu của một mã từ độ giãn nở của đồ thị của nó;
- giải mã bằng cách lật bit, và chứng minh rằng cách này sửa được một tỉ lệ lỗi cố định trong thời gian tuyến tính;
- chặn khoảng cách của một mã trên các cạnh của một đồ thị bằng các trị riêng của đồ thị đó.

## Kiến thức cần có

Từ Chương 2, bạn cần ma trận kiểm tra, và từ Chương 4, các họ mã tốt tiệm cận (@def:cbd-asymptotically-good). Từ D1, bạn cần đồ thị hai phía, bậc và kỳ vọng của một tổng. Mục 12.6 dùng định lý phổ của A1 (@thm:spectral-real).
