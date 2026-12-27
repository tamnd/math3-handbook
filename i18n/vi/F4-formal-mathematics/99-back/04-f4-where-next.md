---
title: Đi tiếp từ đây
source: content/F4-formal-mathematics/99-back/04-f4-where-next.md
source_hash: "d55c7ebc"
translator: agent
reviewed_by: ""
---

Bây giờ bạn có thể phát biểu toán học trong Lean để nhân kiểm tra nó, tìm những gì Mathlib đã biết, chứng minh các bước ở giữa, và đọc một thư viện lớn cùng các công cụ của nó. Bạn đã hình thức hóa một chương của A1 từ các định nghĩa tới định lý về hạng và số khuyết. Các kỹ năng này mở ra ba con đường.

## F7 Lý thuyết kiểu

Cuốn sách này dùng các quy tắc của Lean như một người dùng gặp chúng. F7 phát biểu chúng như các hệ hình thức: phép tính lambda, tương ứng Curry-Howard, System F, và phép tính các cấu trúc quy nạp với các vũ trụ của nó. Nó chứng minh các sự kiện về các hệ này mà cuốn sách này đã chấp nhận mà không chứng minh, như tính chuẩn hóa, và nó nghiên cứu siêu lý thuyết của nhân ở Chương 3. F7 cũng cần F2 Logic.

## F24 Hình thức hóa quy mô lớn

Chương 10 mô tả các dự án lớn của hai mươi năm qua, và Chương 11 mô tả thư viện của sổ tay này. F24 tiếp nối cả hai. Nó dạy cách thiết kế các định nghĩa mở rộng được tới một thư viện hàng triệu dòng và cách lập kế hoạch với một bản thiết kế. Nó cũng kể những gì Liquid Tensor Experiment, dự án PFR và dự án FLT đã dạy.

## Lean của các tập khác

Nhiều tập của sổ tay này có các liên kết Lean: một phát biểu của văn bản được liên kết với một khai báo của math3-lean. Hãy đọc phần Lean của các tập mà bạn học, và làm các bài tập có `lean=true` trong một bản checkout của math3-lean, như ở Mục 11.5. A3 Nhóm và A4 Vành dùng hệ thống cấp bậc đại số của Chương 4. A2 Đại số tuyến tính nâng cao tiếp nối Chương 9, với không gian thương của chứng minh thứ hai của chương đó.

## Về sau

Hãy lấy một chương của một tập mà bạn biết và hình thức hóa nó như ở Chương 9. Lập kế hoạch các phát biểu, phát biểu chúng với `sorry`, so sánh mỗi phát biểu với sách, rồi chứng minh chúng. Khi một sự kiện mà bạn cần còn thiếu trong Mathlib, hãy chứng minh nó ở dạng tổng quát nhất, và đưa nó vào Mathlib như một pull request nhỏ, như ở Mục 10.6. Kênh Zulip của Lean là nơi để đặt câu hỏi và tìm một dự án cần giúp đỡ.
