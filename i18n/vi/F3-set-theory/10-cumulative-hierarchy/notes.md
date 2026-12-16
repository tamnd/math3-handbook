---
title: Ghi chú
source: content/F3-set-theory/10-cumulative-hierarchy/notes.md
source_hash: "d50905db"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ernst Zermelo công bố phân cấp tích lũy năm 1930, trong một bài báo về các mô hình của các tiên đề của ông [@zermelo1930]. Bài báo đưa vào cả tiên đề thay thế lẫn tiên đề chính quy, và nghiên cứu các bản số không đạt tới được như chiều cao của các mô hình này. Wacław Sierpiński và Alfred Tarski đưa ra cùng các bản số đó trong cùng năm. Tên gọi “phân cấp von Neumann” là phổ biến, nhưng bài báo của Zermelo là công bố đầu tiên về phân cấp này. Von Neumann đã chứng minh năm 1928 rằng các định nghĩa bằng đệ quy siêu hạn hoạt động được trong lý thuyết tập hợp, công cụ mà các tầng cần đến.

Azriel Lévy nghiên cứu các nguyên lý phản chiếu năm 1960, trong một bài báo về các sơ đồ tiên đề về tính vô hạn mạnh [@levy1960]. Richard Montague nghiên cứu sự phản chiếu năm 1961, trong một bài báo về tiên đề thay thế của Fraenkel [@montague1961]. Vì vậy định lý của Mục 10.6 thường được gọi là nguyên lý phản chiếu Lévy-Montague.

## Đi tiếp từ đây

Các tầng giúp ta nói về các mô hình của ZFC bên trong ZFC. F9 dựng các mô hình mới của ZFC bằng forcing, và nó bắt đầu từ các mô hình là tập, như các tầng $V_\kappa$ của Mục 10.5. Các bản số không đạt tới được là bản số đầu tiên trong các bản số lớn, vốn cho một thang các tiên đề về tính vô hạn mạnh. Các bản số đo được của Chương 9 nằm cao hơn chúng rất xa. Nguyên lý phản chiếu là nền tảng của nhiều tiên đề trong số này. Trong Lean, các vũ trụ đóng vai trò của các bản số không đạt tới được, như Mục 10.7 và Chương 11 chỉ ra.

## Sách khác

Jech [@jech2003] và Kunen [@kunen2011] trình bày phân cấp tích lũy, hạng, các bản số không đạt tới được và nguyên lý phản chiếu.
