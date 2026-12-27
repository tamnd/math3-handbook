---
title: Ghi chú
source: content/N1-calculus/11-fundamental-theorem-calculus/notes.md
source_hash: "1ca7454b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mối liên hệ giữa tiếp tuyến và diện tích xuất hiện vào thập niên 1660 dưới nhiều dạng. Isaac Barrow, thầy của Newton ở Cambridge, đã chứng minh một phiên bản hình học trong các bài giảng về hình học năm 1670 của ông. Isaac Newton tìm ra quy tắc này vào các năm 1665 và 1666 và viết nó ra trong *De analysi* năm 1669: tốc độ tăng của một diện tích là tung độ của đường cong [@oconnor2000n]. Gottfried Wilhelm Leibniz đạt tới nó vào năm 1675 với ký hiệu của ông, trong đó $\int$ là một tổng của các dải mỏng và $d$ là một hiệu, nên $d \int y \, dx = y \, dx$ [@oconnor1998l]. Với cả hai ông, tích phân là phép ngược của đạo hàm, và định lý là phương pháp tính toán chứ không phải một định lý cần chứng minh [@stillwell2010, Chapter 9].

Lôgarit như một diện tích còn có trước giải tích. Năm 1647, Grégoire de Saint-Vincent chứng minh rằng các diện tích dưới hypebol $y = 1/x$ trên các khoảng $[1, b]$ và $[a, ab]$ bằng nhau, như trong @fig:ftc-log-product. Năm 1649, Alphonse Antonio de Sarasa nhận xét rằng vì vậy các diện tích này có tính chất như lôgarit. Sau đó Newton và Nicholas Mercator tính các diện tích đó bằng chuỗi.

Augustin-Louis Cauchy, trong các bài giảng năm 1823, định nghĩa tích phân của một hàm liên tục là giới hạn của các tổng. Sau đó ông chứng minh hai dạng của định lý gần giống như cách chúng ta làm [@grabiner1983]. Ông chứng minh dạng thứ nhất bằng tính chất giá trị trung bình của tích phân, và dạng thứ hai từ dạng thứ nhất, như trong @rem:ftc-second-from-first. Khi tích phân đã có định nghĩa riêng của nó, định lý trở thành một mệnh đề cần có giả thiết. Năm 1881, Vito Volterra chỉ ra rằng một đạo hàm bị chặn không nhất thiết khả tích Riemann [@oconnor2013v], đó là @exr:ftc-volterra. Trong luận án năm 1902, Henri Lebesgue chứng minh rằng với tích phân của ông, dạng thứ hai đúng cho mọi hàm khả vi có đạo hàm bị chặn [@lebesgue1902]. [@bressoud2008] kể lại các ví dụ này đã dẫn từ Riemann đến Lebesgue như thế nào.

## Đi tiếp từ đây

Chương 12 dùng nguyên hàm, tích phân từng phần và đổi biến để lập một bảng tích phân, và mở rộng tích phân cho các khoảng vô hạn và các hàm không bị chặn. Chương 13 tính các tích phân không có nguyên hàm dạng đóng bằng các quy tắc số, và dạng tích phân của phần dư Taylor trong @exr:ftc-taylor-integral cho các cận sai số của chúng. Chương 14 hỏi khi nào đạo hàm của một giới hạn bằng giới hạn của các đạo hàm, và dạng thứ nhất là một trong các công cụ của chương đó. Chương 16 định nghĩa $\exp$ bằng chuỗi của nó và $\ln$ là hàm ngược của nó, và chứng minh $\ln = \ell$ bằng @prop:antiderivatives-differ-by-constant. N2 chứng minh định lý cơ bản cho tích phân đường. Nó cũng chứng minh các định lý Green, Stokes và Gauss cho các miền, mặt và khối đơn giản, và phát biểu chúng trong trường hợp tổng quát. Đó là các phiên bản của dạng thứ hai cho nhiều biến. Tập sách về độ đo và tích phân chứng minh dạng thứ hai cho tích phân Lebesgue và nghiên cứu những hàm nào là tích phân của đạo hàm của chúng.

## Sách khác

[@spivak2008, Chapters 14, 18 and 19] chứng minh cả hai dạng, định nghĩa lôgarit như một tích phân giống như chúng ta, và có một chương dài về các kỹ thuật. [@abbott2015, Chapter 7] chứng minh cả hai dạng với cùng giả thiết như @thm:ftc-first và @thm:ftc-second. [@rudin1976, Chapter 6] chứng minh chúng cho tích phân Riemann-Stieltjes. [@hairer2008, Chapter II] theo dõi lịch sử từ Newton và Leibniz đến Cauchy, với nhiều phép tính nguyên bản.
