---
title: Tóm tắt
source: content/F4-formal-mathematics/06-lemma-search/summary.md
source_hash: "3dd1afa0"
translator: agent
reviewed_by: ""
---

- Hãy tìm theo thứ tự của @fig:srch-opening: đoán tên, tìm kiếm thư viện, một mẫu, bằng lời, và cuối cùng là một chứng minh của chính bạn. Mỗi bước tốn nhiều hơn bước trước.
- Một lời đoán đi theo các quy ước đặt tên của Mục 5.5. Hãy kiểm tra nó bằng `#check`, bằng `#check @` cho các đối số ẩn, bằng rê chuột, tự động hoàn thành và đi tới định nghĩa. Các tên lân cận của một tên thường tồn tại, chỉ khác một từ.
- Một tìm kiếm thư viện (@def:srch-library-search) hợp nhất kết luận của mỗi ứng viên với mục tiêu và đóng các giả thiết còn lại từ ngữ cảnh. Một chỉ mục các kết luận, được dựng ở lần gọi đầu tiên, làm cho nó nhanh. `exact?` đóng mục tiêu, `apply?` liệt kê các câu trả lời một phần và `rw?` liệt kê các phép viết lại. Không tactic nào trong số đó kết hợp các bổ đề ngang hàng nhau hay làm đại số trên mục tiêu.
- Hạng thức mà một lần tìm kiếm tìm ra đi qua hạt nhân như mọi hạng thức khác, nên việc tìm kiếm không đòi hỏi thêm sự tin cậy (@prop:srch-exact-question). Hãy giữ dòng được in ra trong tệp, chứ không giữ lời gọi tìm kiếm.
- Một tìm kiếm theo mẫu (@def:srch-type-search) tìm các khai báo chứa một mẫu có các chỗ trống `_` và `?a`. Loogle trước hết chọn các khai báo dùng mọi hằng, rồi hợp nhất. Hãy dùng `?a` để ràng các vị trí, `⊢` cho kết luận, và các dạng của Mathlib.
- Một dịch vụ web chạy phiên bản Mathlib của riêng nó, có thể khác phiên bản cố định của bạn. Hãy kiểm tra mỗi tên trong dự án của bạn. `#find` tìm trong các import của chính bạn, và nó chỉ dùng được trong thực tế với các import nhỏ.
- Một lần tìm kiếm bằng lời, như LeanSearch, so sánh nghĩa, không so sánh từ ngữ. Các dịch vụ có thể hỏng hoặc đóng cửa; tài liệu, các chuỗi tài liệu của mô-đun và mã nguồn trong `.lake/packages/mathlib` thì luôn có sẵn.
- Khi một sự kiện còn thiếu, hãy chứng minh nó, phát biểu nó cho kiểu tổng quát nhất mà chứng minh cho phép, đặt tên cho nó theo các quy ước trong không gian tên của riêng bạn, và đặt nó vào đúng chỗ.
- Một lần tìm kiếm thất bại khi mục tiêu là một dạng bị dịch đi của một bổ đề. Hãy đổi mục tiêu sang dạng của thư viện, và việc tìm kiếm làm phần còn lại.
