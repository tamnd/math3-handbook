---
title: Ghi chú
source: content/F7-type-theory/05-system-f/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Girard định nghĩa Hệ F trong luận án năm 1972 của ông [@girard1972]. Mục đích của ông là một diễn giải hàm cho số học bậc hai, theo sau diễn giải của Gödel cho số học bậc nhất bằng các hạng thức của System T. Ông chứng minh rằng mọi hạng thức đều chuẩn hóa, bằng các ứng viên khả quy của Chương 6, và rằng các hàm trên số Church mà các hạng thức định nghĩa chính là các hàm mà số học bậc hai chứng minh được là toàn phần. Cũng luận án đó chỉ ra rằng một hệ có một kiểu của mọi kiểu là mâu thuẫn, nghịch lý của Chương 10.

Reynolds tìm ra cùng phép tính đó cùng thời gian, từ phía lập trình [@reynolds1974]. Ông muốn có một chương trình cho mỗi hàm đa hình, như trong @sec:sysf-why, và một nghĩa chính xác cho việc một chương trình dùng một kiểu trừu tượng không phụ thuộc vào cách kiểu đó được biểu diễn. Câu trả lời của ông đến năm 1983 với diễn giải quan hệ và định lý trừu tượng hóa [@reynolds1983], dưới dạng của @sec:sysf-parametricity. Năm sau, ông chỉ ra rằng Hệ F không có mô hình nào trong đó các kiểu là các tập và mũi tên là không gian hàm đầy đủ [@reynolds1984], định lý của @sec:sysf-impredicative và của @exr:sysf-reynolds1984. Wadler đọc định lý trừu tượng hóa như một nguồn sinh các phương trình từ các kiểu, dưới nhan đề “Theorems for free!” [@wadler1989b].

Suy luận kiểu cho phong cách Curry là một bài toán mở từ những năm 1970. Wells chứng minh năm 1994 rằng tính định kiểu được và việc kiểm tra kiểu là không quyết định được, và công bố chứng minh đầy đủ năm 1999 [@wells1999]. Vì vậy các ngôn ngữ lập trình giới hạn tính đa hình, như ML làm với các kiểu của Hindley và Milner, hoặc đòi hỏi chú thích kiểu, như Lean làm.

## Đi tiếp từ đây

Chương 6 chứng minh tính chuẩn hóa mạnh cho Hệ F bằng các ứng viên khả quy của Girard, và cùng với nó là tính phi mâu thuẫn đã báo trước trong @sec:sysf-logic. Chương 7 thêm các kiểu phụ thuộc vào các hạng thức; Hệ F là một đỉnh của khối lập phương λ ở đó. Chương 10 trở lại với tính phi vị từ, trong `Prop` của Lean, và với nghịch lý của một kiểu của mọi kiểu. Các kiểu quy nạp trong Chương 8 thay các mã hóa của @sec:sysf-encodings bằng các kiểu có các hàm dựng và các hàm đệ quy.

## Sách khác

Các chương về Hệ F của [@girard1989] cho các mã hóa, các ứng viên khả quy và các hàm biểu diễn được, với cách nhìn riêng của Girard về chủ đề này. [@sorensen2006] xét Hệ F cùng với logic bậc hai, trong khung của tương ứng Curry-Howard của Chương 3.
