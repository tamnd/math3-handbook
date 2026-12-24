---
title: "Ghi chú"
source: content/F9-forcing/02-constructible-universe/notes.md
source_hash: "0dfa75d3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1938, Kurt Gödel công bố rằng tiên đề chọn và giả thuyết continuum suy rộng phi mâu thuẫn tương đối với các tiên đề khác [@godel1938]. Các chứng minh đầy đủ xuất hiện thành một cuốn sách năm 1940 [@godel1940]. Trong sách đó, ông dựng các tập xây dựng được bằng hữu hạn phép toán, như trong @exr:cstr-goedel-operations.

András Hajnal [@hajnal1956] và Azriel Lévy [@levy1960a] nghiên cứu tính xây dựng được tương đối với một tập cho trước. John Myhill và Dana Scott công bố một bài báo về tính định nghĩa được từ số thứ tự năm 1971 [@myhillscott1971]. Cùng năm đó, Kenneth McAloon chứng minh các kết quả về tính phi mâu thuẫn cho khái niệm này [@mcaloon1971], và năm 1974 ông nghiên cứu điều gì xảy ra nếu ta lập $\mathbf{HOD}$ lặp đi lặp lại [@mcaloon1974].

## Đi tiếp từ đây

Chương 3 tìm một thứ tự tốt định nghĩa được chung cho toàn bộ $\mathbf{L}$ và chứng minh GCH trong $\mathbf{L}$. Chứng minh của GCH dùng câu $\sigma$ của Mục 2.6. Các mô hình của phương pháp forcing trong Chương 4 thường bắt đầu từ một mô hình của $\mathbf{V} = \mathbf{L}$. Mục 6.8 dùng ý tưởng gọi tên bằng các số thứ tự của Mục 2.8 cho một mô hình không có tiên đề chọn, và Chương 11 nghiên cứu $\mathbf{L}(\mathbb{R})$. Cuốn F16 về các bản số lớn trình bày các mô hình trong lớn hơn $\mathbf{L}$.

## Sách khác

[@kunen2011, Section II.6] và [@jech2003, Chapter 13] trình bày vũ trụ xây dựng được, và chương sách của Jech cũng trình bày các tập định nghĩa được từ số thứ tự. Cuốn sách [@devlin1984, Chapter II] nghiên cứu $\mathbf{L}$ chi tiết hơn, và các chương sau của sách đi xa hơn nhiều.

Mathlib có các tập định nghĩa được dưới tên `Set.Definable` và `Set.Definable₁`, và các tầng $V_\alpha$ dưới tên `ZFSet.vonNeumann` [@mathlib2026]. Một định nghĩa của $L_\alpha$ trong Lean có thể bắt đầu từ hai khái niệm này.
