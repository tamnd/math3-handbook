---
title: "Ghi chú"
source: content/C6-signal-processing/04-filters/notes.md
source_hash: "d69de5f6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1934, Remez mô tả cách trao đổi điểm dẫn đến xấp xỉ đều tốt nhất bằng một đa thức [@remez1934]. Năm 1972, Parks và McClellan dùng một phương pháp trao đổi để thiết kế các bộ lọc có pha tuyến tính, với các đầu mút của các dải được cố định trước [@parksmcclellan1972]. Kaiser và Schafer bàn về việc dùng cửa sổ Kaiser cho phổ năm 1980 [@kaiserschafer1980].

Wiener viết công trình của ông về dự báo và làm trơn các chuỗi thời gian trong Chiến tranh thế giới thứ hai. Công trình này ra mắt thành sách năm 1949 [@wiener1949]. Widrow và Hoff giới thiệu quy tắc của @alg:fltr-lms năm 1960, cho một chiếc máy học cách phân loại các mẫu hình [@widrowhoff1960].

## Đi tiếp từ đây

Chương 5 nghiên cứu các bộ lọc có hồi tiếp. Chúng đạt cùng độ suy giảm với ít phép nhân hơn nhiều, nhưng không có pha tuyến tính. Chương 5 cũng phân tích một phổ thành thừa số, là bước mà một bộ lọc Wiener nhân quả cần đến. Chương 7 dùng các cặp bộ lọc, một thông thấp và một thông cao, tách một tín hiệu mà không mất gì. Chương 8 dùng bộ lọc Wiener cho các ảnh bị nhòe, và Chương 9 khử nhiễu bằng một quy tắc không tuyến tính.

## Sách khác

[@oppenheimschafer2010, Chapter 7] có các phương pháp thiết kế của chương này với những ví dụ giải chi tiết. [@golubvanloan2013, Section 4.7] có các phương pháp nhanh cho các hệ Toeplitz.

Mathlib có các công cụ cho những chứng minh của ta, nhưng không có các bộ lọc. `Polynomial.card_roots'` chặn số không điểm của một đa thức và cho tính duy nhất trong @thm:fltr-alternation. `IsCompact.exists_isMinOn` cho sự tồn tại của một xấp xỉ tốt nhất, và `Matrix.PosDef` là tính chất của $Q$ trong @prop:fltr-least-squares [@mathlib2026]. Chúng tôi không tìm thấy định lý luân phiên nào, phát biểu nào giống như @thm:fltr-causal-gap và bộ lọc Wiener nào trong Mathlib. Một mô-đun Lean cho chương này sẽ là `Math3/C6/Ch04Filters.lean`.
