---
title: "Ghi chú"
source: content/F9-forcing/03-choice-gch-in-l/notes.md
source_hash: "0d83415f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kurt Gödel công bố tính phi mâu thuẫn của AC và GCH năm 1938 [@godel1938], và cuốn sách năm 1940 của ông có các chứng minh đầy đủ [@godel1940]. Ronald Jensen nghiên cứu $\mathbf{L}$ kỹ hơn nhiều. Bài báo [@jensen1972] có nguyên lý kim cương và cây Suslin trong $\mathbf{L}$.

Câu hỏi của Michail Suslin là Bài toán 3 trong tập đầu tiên của tạp chí Fundamenta Mathematicae [@suslin1920]. Đuro Kurepa biến nó thành một câu hỏi về các cây trong công trình của ông về các tập phân nhánh [@kurepa1935]. Công trình này cũng có cây của Nachman Aronszajn. Stanley Tennenbaum [@tennenbaum1968] và Thomas Jech [@jech1967] dùng phương pháp forcing để chỉ ra rằng ZFC không bác bỏ sự tồn tại của một đường thẳng Suslin. Robert Solovay và Tennenbaum chỉ ra rằng ZFC không chứng minh sự tồn tại đó [@solovaytennenbaum1971].

## Đi tiếp từ đây

Chương 6 và Chương 8 thường bắt đầu từ một mô hình của GCH, và @thm:gchl-consistency cho mô hình này mà không tốn thêm gì. Mục 7.6 dùng các cây Suslin như các poset, còn Mục 9.4 và Mục 9.7 cho một mô hình không có cây Suslin. Chương 10 dùng bổ đề cô đặc cho các bản số đo được. Mục 11.6 xét các số thực của $\mathbf{L}$ và thứ tự tốt của chúng.

## Sách khác

Các cuốn sách [@kunen2011, Sections II.6, III.5 and III.7] và [@jech2003, Chapters 9, 13 and 15] trình bày mọi chủ đề của chương này. Cuốn sách [@devlin1984] viết về $\mathbf{L}$ từ trang đầu đến trang cuối.

Mathlib có các tập club dưới tên `IsClub` và các tập dừng dưới tên `IsStationary`, và các bản số $\mathfrak{c}$ và $\aleph_1$ dưới tên `Cardinal.continuum` và `Cardinal.aleph 1` [@mathlib2026]. Trong thư viện này, có thể phát biểu GCH bằng một dòng. Lớp $\mathbf{L}$ và các cây Suslin chưa có trong đó.
