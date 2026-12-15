---
title: Ghi chú
source: content/N2-multivariable-calculus/08-inverse-implicit/notes.md
source_hash: "068703b2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hàm ẩn cũng lâu đời như phép tính vi tích phân. Newton và Leibniz tìm hệ số góc của một đường cong $F(x, y) = 0$ bằng cách lấy đạo hàm phương trình, như trong @eq:inv-implicit-derivative, và họ không đặt câu hỏi liệu có tồn tại một hàm $y = \varphi(x)$ hay không. Sách của Krantz và Parks kể lịch sử của định lý [@krantz2013, Chapter 2]. Cauchy đưa ra chứng minh sự tồn tại đầu tiên, cho các hàm cho bởi chuỗi lũy thừa. Dini đưa ra phiên bản cho các hàm thực thuộc lớp $C^1$ trong các bài giảng của ông ở Pisa vào thập niên 1870, với giả thiết $F_y \ne 0$ của @thm:implicit-function-two-variables. Năm 1841, Jacobi nghiên cứu định thức của các đạo hàm riêng của $n$ hàm theo $n$ biến [@jacobi1841]. Ông chứng tỏ rằng định thức này bằng không khi và chỉ khi các hàm phụ thuộc, nghĩa là khi một trong số chúng là hàm của các hàm còn lại. Định thức này là điều kiện của định lý hàm ngược.

Chứng minh của @sec:inv-inverse giải một phương trình bằng các xấp xỉ liên tiếp. Năm 1903, Goursat dùng phương pháp này để chứng minh định lý hàm ẩn mà không cần chuỗi lũy thừa [@goursat1903]. Banach phát biểu nguyên lý ánh xạ co trong một không gian định chuẩn đầy đủ trong luận án năm 1922 của ông [@banach1922], và nguyên lý của @thm:contraction-rn ngày nay mang tên ông.

Phương pháp Newton cho hệ phương trình bắt nguồn từ các phương pháp của Newton và Raphson cho một phương trình. Năm 1948, Kantorovich chứng minh rằng các điều kiện tại điểm xuất phát, khi chưa biết trước nghiệm nào, cho ta một nghiệm và sự hội tụ của phương pháp [@kantorovich1948], đó là định lý của @exr:inv-kantorovich. Năm 1879, Cayley đặt câu hỏi điểm xuất phát nào trong mặt phẳng phức dẫn phương pháp Newton tới nghiệm nào [@cayley1879]. Ông giải được trường hợp đa thức bậc hai, và thấy trường hợp bậc ba khó. Các hình vẽ miền hút, như trong @fig:inv-newton-basins, xuất hiện một thế kỷ sau, cùng với máy tính.

## Đi tiếp từ đây

Chương 9 dùng định lý hàm ẩn để biện minh cho phương pháp nhân tử Lagrange: trên tập mức của một giá trị chính quy, không gian tiếp xúc của @prop:tangent-space-kernel là tập các hướng mà bạn có thể di chuyển. Tại một điểm cực trị, gradient của hàm pháp tuyến với không gian đó. Chương 11 đổi biến trong tích phân bội bằng một vi phôi, và định lý hàm ngược cho bạn biết khi nào một ánh xạ là vi phôi. Các tập mức của giá trị chính quy là những ví dụ đầu tiên về đa tạp, đối tượng chính của hình học vi phân, và các định lý hàm ngược và hàm ẩn là công cụ làm cho lý thuyết đa tạp vận hành. Phương pháp Newton cho hệ phương trình là bộ giải chuẩn cho các phương trình phi tuyến trong giải tích số, và nó trở lại trong các tập về tối ưu hóa và về phương trình vi phân.

## Sách khác

[@rudin1976, Chapter 9] chứng minh cả hai định lý bằng nguyên lý ánh xạ co trong vài trang. [@spivak1965, Chapter 2] còn ngắn hơn. [@munkres1991, Chapter 2] và [@apostol1974, Chapter 13] cho chứng minh đầy đủ ở mức của chương này. [@hubbard2015, Chapter 2] chứng minh định lý hàm ngược từ định lý Kantorovich về phương pháp Newton, một cách tiếp cận cho kích thước tường minh của các tập $V$ và $W$. [@krantz2013] là cả một cuốn sách về định lý hàm ẩn, với lịch sử và các phiên bản của nó trong không gian vô hạn chiều. [@ortega2000] là sách chuẩn về phương pháp Newton và các phương pháp lặp khác cho hệ phương trình.
