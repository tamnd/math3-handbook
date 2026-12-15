---
title: Ghi chú
source: content/F4-formal-mathematics/06-lemma-search/notes.md
source_hash: "9607ed2f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lean 3 đã có việc tìm kiếm của Mục 6.2 dưới tên `library_search`. Ngay từ khi đó, các tactic tìm kiếm của Mathlib đã có thể in ra những gì chúng tìm được, ở một dạng nhanh hơn và ít mong manh hơn lời gọi, để lời gọi có thể tự thay thế chính nó trong trình soạn thảo [@mathlib2020]. Trong Lean 4, việc tìm kiếm trở thành `exact?` và `apply?`, và nay nó là một phần của chính Lean, trong tệp mã nguồn mà tài liệu tham khảo đưa ra [@lean2026librarysearch]. Chỉ mục của nó là một cây phân biệt, một cấu trúc đến từ các chương trình chứng minh cho logic bậc nhất, dùng để tìm, giữa nhiều hạng thức, các hạng thức có thể khớp với một hạng thức cho trước.

Loogle, của Joachim Breitner, đã đưa tìm kiếm theo mẫu tới Mathlib [@breitner2026loogle]. Tên của nó gợi nhớ Hoogle, một công cụ tìm kiếm các hàm của ngôn ngữ Haskell theo kiểu của chúng. LeanSearch [@gao2024leansearch] là một trong vài công cụ tìm kiếm bằng lời xuất hiện vào năm 2024. Tất cả chúng đều phụ thuộc vào các mô hình ngôn ngữ dịch giữa phát biểu hình thức và phát biểu không hình thức. Thư viện `LeanSearchClient` [@gadgil2024leansearchclient] nối các dịch vụ này với trình soạn thảo, và lịch sử của nó cho thấy chúng thay đổi nhanh thế nào: hỗ trợ cho Moogle đã bị gỡ bỏ vào tháng 10 năm 2025, sau khi dịch vụ đó đóng cửa.

## Đi tiếp từ đây

Chương 7 đưa ra các tactic kết hợp nhiều bổ đề cùng lúc: `simp`, `linarith`, `nlinarith`, `positivity` và `aesop`. Với chúng, việc tìm một bổ đề thường hoàn toàn không cần thiết. Chương 9 dùng các cách tìm kiếm của chương này để hình thức hóa một chương của A1. Chương 11 cho thấy math3-lean phát biểu và sắp đặt các bổ đề mà Mathlib còn thiếu như thế nào, như Mục 6.5 đã làm ở quy mô nhỏ.

## Sách khác

*Mathematics in Lean* [@avigad2020mil] dùng `exact?` và `apply?` từ các chương đầu, và các bài tập của nó là một sân tập tốt cho các cách tìm kiếm của chương này. Tài liệu của Mathlib [@mathlib2026] và trang web của Loogle đều giải thích các truy vấn của riêng chúng, với nhiều dạng hơn những gì Mục 6.3 đưa ra.
