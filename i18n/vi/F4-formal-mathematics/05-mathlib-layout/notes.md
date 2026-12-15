---
title: Ghi chú
source: content/F4-formal-mathematics/05-mathlib-layout/notes.md
source_hash: "402e78fc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 2020 của cộng đồng mô tả Mathlib ba năm sau khi nó bắt đầu [@mathlib2020]. Nó nêu quyết định giữ một thư viện duy nhất, và giải thích các lớp kiểu của Chương 4, dạng chuẩn simp và lệnh `#lint` của Mục 5.6. Việc chuyển sang Lean 4, được tuyên bố hoàn tất ngày 16 tháng 7 năm 2023 [@mathlibport2023], đi dần lên theo đồ thị import, vì một tệp chỉ có thể được dịch sau các import của nó. Cùng với việc chuyển đổi là các quy ước về kiểu chữ của Mục 5.5, thay các tên dạng `snake_case` của mathlib3, như `nat.prime`, bằng các tên như `Nat.Prime`.

Bài báo năm 2025 của Baanen và các cộng sự mô tả cách thư viện được giữ nguyên vẹn trong khi nó lớn lên: duyệt theo lĩnh vực, một bot hợp nhất, lỗi thời hóa có độ trễ, các linter, và việc dựng nhanh hơn [@baanen2025]. Hệ thống mô-đun của Mục 5.3 còn mới hơn nữa. Mục đích của nó là để một thay đổi ở một phần của tệp mà các tệp khác không thấy, như một chứng minh, khiến ít tệp phải biên dịch lại hơn.

## Đi tiếp từ đây

Chương 6 dùng các quy ước của chương này để tìm bổ đề: bằng cách đoán tên, bằng `exact?`, theo dạng của một phát biểu, và bằng lời. Chương 7 giải thích `simp`, tactic có dạng chuẩn mà Mục 5.6 đã gặp. Chương 9 hình thức hóa một chương của A1 với các tệp của `LinearAlgebra` mà Mục 5.2 đã định vị. Chương 11 cho thấy math3-lean tuân theo các quy ước và phong cách của Mathlib như thế nào. Trong các tập khác, F24 xem một thư viện chứng minh lớn như một dự án cần quản lý. Nó tiếp nhận các vấn đề về duyệt và về dựng mà chương này đếm.

## Sách khác

*Mathematics in Lean* [@avigad2020mil] dùng Mathlib từ chương đầu tiên, và các ví dụ của nó dạy các quy ước đặt tên qua việc dùng. *Theorem Proving in Lean 4* [@avigad2024tpil] giải thích không gian tên, section, `variable` và `open` trong chương về tương tác với Lean, với nhiều tùy chọn hơn Mục 5.4 đưa ra. Các trang web của cộng đồng Lean cho đầy đủ các quy ước đặt tên và hướng dẫn phong cách. Chúng thay đổi cùng thư viện, nên hãy đọc chúng ở phiên bản cố định của bạn.
