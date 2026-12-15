---
title: Ghi chú
source: content/F4-formal-mathematics/04-structures-and-classes/notes.md
source_hash: "c266d3c2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lớp kiểu đến từ các ngôn ngữ lập trình. Wadler và Blott đề xuất chúng năm 1989 cho ngôn ngữ Haskell, để đặt một tên như `+` hay `==` cho nhiều hàm một cách có quy củ [@wadler1989]. Bài báo của họ cũng đưa ra phép dịch mà các trình biên dịch vẫn dùng. Một lớp trở thành một bản ghi các hàm, gọi là một từ điển, và một hàm có ràng buộc lớp trở thành một hàm có thêm một đối số, chính là từ điển. Đây là đối số thể hiện của Mục 4.3, và việc tìm một thể hiện là việc tìm đúng từ điển.

Các trợ lý chứng minh lấy ý tưởng này cho toán học, nơi các từ điển chứa cả chứng minh lẫn hàm. Trong Coq, thư viện Mathematical Components dựng hệ thống cấp bậc đại số của nó bằng các bản ghi và các cấu trúc chính tắc (canonical structures), một cơ chế gợi ý hợp nhất. Garillot, Gonthier, Mahboubi và Rideau mô tả thiết kế này, các lớp đóng gói chặt (packed classes), năm 2009 [@garillot2009]. Thư viện Mathlib của Lean 3 dùng lớp kiểu cho hệ thống cấp bậc của nó ngay từ đầu, và bài báo năm 2020 của nó mô tả thiết kế cùng các cái giá của thiết kế đó [@mathlib2020].

Tìm kiếm thể hiện của Lean 3 là một phép tìm kiếm theo chiều sâu không có bảng. Selsam, Ullrich và de Moura chỉ ra rằng nó tốn thời gian mũ trên các tháp hình thoi và có thể lặp mãi trên các chu trình thể hiện, và cả hai điều đó đều xuất hiện trong một thư viện cỡ Mathlib. Phép giải có bảng của họ, với một bảng các mục tiêu đã bắt đầu và đã giải, là phép tìm kiếm của Lean 4 [@selsam2020]. Chương trình của Mục 4.4 chỉ giữ bảng các mục tiêu đã giải.

Các hình thoi của Mục 4.4 có một cái tên và một cách sửa. Affeldt, Cohen, Kerjean, Mahboubi, Rouhling và Sakaguchi nghiên cứu các con đường thừa kế cạnh tranh nhau trong một hệ thống cấp bậc cho giải tích, và họ gọi cách sửa là thừa kế quên [@affeldt2020]. Một lớp giữ một trường cho mỗi cấu trúc mà một con đường bên dưới nó có thể dựng, như `nsmul` trong `AddMonoid`, để mỗi thể hiện có thể điền vào trường đó giá trị mà nó đã có sẵn.

## Đi tiếp từ đây

Chương 5 là một chuyến tham quan các thư mục của Mathlib, nơi các lớp của Mục 4.5 nằm trong `Mathlib/Algebra`. Chương 7 quay lại với `decide`, `norm_num` và `push_cast` trong số các tactic tính toán. Chương 8 biến tập hợp, hàm và thương thành các kiểu, với các kiểu con và các phép ép kiểu của chương này. Chương 9 dùng `Module` và các ánh xạ tuyến tính đóng gói để hình thức hóa một chương của A1. Ở các tập khác, A3 Nhóm đưa ra lý thuyết đứng sau `Group`, và F7 Lý thuyết kiểu đưa ra các quy tắc của các kiểu quy nạp và các bản ghi đứng sau các cấu trúc.

## Sách khác

*Theorem Proving in Lean 4* [@avigad2024tpil] có một chương về cấu trúc và bản ghi và một chương về lớp kiểu, nói chi tiết hơn về các tham số đầu ra, các thể hiện mặc định và các phép ép kiểu. *Mathematics in Lean* [@avigad2020mil] có một chương về các hệ thống cấp bậc, dựng một hệ thống cấp bậc đại số nhỏ bằng tay và giải thích thừa kế quên trên đó. Về thiết kế của hệ thống cấp bậc, hãy đọc bài báo về Mathlib [@mathlib2020] và bài báo về các lớp đóng gói chặt [@garillot2009]; bài thứ hai cho thấy một thư viện với các công cụ khác giải quyết cùng những vấn đề đó như thế nào.
