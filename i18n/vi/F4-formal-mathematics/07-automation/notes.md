---
title: Ghi chú
source: content/F4-formal-mathematics/07-automation/notes.md
source_hash: "b7c81a12"
translator: agent
reviewed_by: ""
---

## Lịch sử

Fourier mô tả phép khử biến khỏi các bất đẳng thức tuyến tính trong một ghi chú ngắn năm 1826 [@fourier1826]. Farkas công bố bổ đề của ông năm 1902 [@farkas1902], sau những bài báo trước đó về các bất đẳng thức của cơ học. Motzkin lại dùng phương pháp của Fourier trong luận án năm 1936 của ông tại Basel [@motzkin1936], và từ đó phương pháp mang cả hai tên. Quy hoạch tuyến tính đưa bổ đề Farkas lên vị trí trung tâm sau Chiến tranh thế giới thứ hai, và phương pháp đơn hình, mà `linarith` giờ dùng mặc định để tìm các chứng chỉ của nó, ra đời từ thời đó.

Presburger chứng minh năm 1929 rằng số học của các số tự nhiên với phép cộng, nhưng không có phép nhân, là quyết định được [@presburger1929]. Phương pháp của ông, phép khử lượng từ, là chủ đề của F8. Pugh điều chỉnh phép khử của Fourier và Motzkin cho các số nguyên năm 1991, với bóng tối và bóng xám, để phân tích sự phụ thuộc trong các trình biên dịch [@pugh1991]. Nelson và Oppen đưa ra bao đóng đồng dư năm 1980 như một thủ tục quyết định nhanh cho đẳng thức với các ký hiệu hàm [@nelson1980]. Nó là nền tảng của các bộ giải cho bài toán thỏa mãn modulo lý thuyết, và `grind` lấy thiết kế từ chúng.

Aesop là công trình của Limperg và From, những người gọi nó là một phép tìm kiếm tốt nhất trước kiểu hộp trắng [@limperg2023aesop]: hộp trắng vì người dùng có thể thêm và thay đổi các quy tắc của nó. Các tactic `ring`, `linarith`, `norm_num` và `positivity` đã có trong Mathlib cho Lean 3 [@mathlib2020], và chúng chuyển sang Lean 4 cùng phần còn lại của Mathlib. `omega` và `grind` là một phần của chính Lean 4 [@demoura2021].

## Đi tiếp từ đây

A1 giải các hệ phương trình tuyến tính bằng phép khử; Mục 7.4 làm điều tương tự cho các bất đẳng thức. Bổ đề Farkas trở lại trong C4, về tối ưu hóa, nơi nó cho tính đối ngẫu của các quy hoạch tuyến tính. F8 chứng minh rằng số học Presburger quyết định được bằng phép khử lượng từ, và F5 chứng minh rằng số học có phép nhân thì không. Mục 3.7 đã trình bày nhân kiểm tra mọi chứng minh mà các tactic này tạo ra. Chương 9 dùng các tactic trong một chứng minh lớn hơn, và Chương 10 trong các dự án có nhiều tác giả.

## Sách khác

*Mathematics in Lean* [@avigad2020mil] giới thiệu `ring`, `linarith`, `norm_num`, `positivity` và `gcongr` trong các chương đầu, với nhiều bài tập. Tài liệu của mỗi tactic nằm trong docstring của nó, mà trình soạn thảo hiển thị khi di chuột qua, và đó là tài liệu tham khảo cho các tùy chọn mà chương này không đề cập.
