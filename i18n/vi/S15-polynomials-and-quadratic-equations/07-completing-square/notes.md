---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/07-completing-square/notes.md
source_hash: "05f26200"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hoàn thành bình phương là một trong những phương pháp lâu đời nhất của đại số. Các tấm bảng đất sét thời Babylon cổ, khoảng từ năm 1900 đến năm 1600 trước Công nguyên [@oconnor2000py], giải các bài toán mà ngày nay ta viết là $x^2 + bx = c$ [@oconnor2000z]. Những người chép sách viết các bước bằng lời và bằng các số trong hệ cơ số 60, không có chữ. Trong một bài toán, một hình chữ nhật có diện tích 60 và có chiều dài hơn chiều rộng 7. Người chép sách chia đôi 7, bình phương một nửa đó, cộng thêm 60, lấy căn bậc hai, rồi lại trừ đi một nửa đó. Đây là các bước của @exr:cs-babylon, và kết quả là chiều rộng 5.

Các nhà hình học Hi Lạp viết về các hình vuông và hình chữ nhật thay cho các phương trình. Quyển II của bộ Cơ sở của Euclid, khoảng năm 300 trước Công nguyên, chứng minh các sự kiện về diện tích của các hình vuông và hình chữ nhật dựng từ các đoạn của một đoạn thẳng [@heath1921v1]. Ngày nay ta đọc một số sự kiện đó như các đẳng thức, ví dụ $(a + b)^2 = a^2 + 2ab + b^2$.

Muhammad al-Khwarizmi làm việc ở Baghdad vào nửa đầu thế kỉ thứ chín. Cuốn sách của ông về al-jabr và al-muqabala đã đặt tên cho môn đại số [@oconnor1999a]. Từ al-jabr có nghĩa là “hoàn thành”, hay “khôi phục”: đó là bước chuyển một hạng tử bị trừ sang vế kia. Ông xếp các phương trình bậc 1 và bậc 2 vào sáu dạng chuẩn, ví dụ “bình phương và gốc bằng số”, chỉ với các số dương. Với mỗi dạng, ông đưa ra một quy tắc bằng lời và một chứng minh bằng hình vẽ. Bài toán $x^2 + 10x = 39$ ở phần mở đầu và hình vẽ với bốn dải của nó lấy từ cuốn sách này.

Cách viết kí hiệu ra đời muộn hơn nhiều. Dấu căn bậc hai được in lần đầu năm 1525, Viète dùng chữ cho các số năm 1591, và Descartes viết $x$ cho ẩn và $x^3$ cho lập phương của nó năm 1637 [@cajori1928; @oconnor2000a]. Với cách viết kí hiệu này, các bước của al-Khwarizmi trở thành phép tính ngắn của Mục 4.

## Kiến thức này dẫn tới đâu

Chương 8 hoàn thành bình phương trong $ax^2 + bx + c = 0$ với các chữ cho mọi hệ số, như ở @prop:cs-equivalent. Kết quả là công thức nghiệm và biệt thức $b^2 - 4ac$. Chương 9 dùng dạng hoàn thành bình phương $a(x - h)^2 + k$ để vẽ đồ thị của mọi đa thức bậc hai như một bản dời chỗ của $y = ax^2$, với điểm thấp nhất hoặc cao nhất $(h, k)$. Chương 10 áp dụng @prop:cs-least cho các bài toán về diện tích lớn nhất và cú ném cao nhất.

Các tập sau còn hoàn thành bình phương nhiều lần nữa. Phương trình của một đường tròn $x^2 + y^2 - 4x + 6y = 3$ trở thành $(x - 2)^2 + (y + 3)^2 = 16$, một đường tròn có tâm $(2, -3)$ và bán kính 4. Trong giải tích và thống kê, cùng bước này làm đơn giản các tích phân, và @exr:cs-cubic cho thấy bước đầu tiên của cách giải phương trình bậc ba.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] hoàn thành bình phương trong nhiều bài toán, kể cả các bất đẳng thức như @exr:cs-positive. Rusczyk [@rusczyk2007] dùng phương pháp hoàn thành bình phương để tìm giá trị lớn nhất và nhỏ nhất của các đa thức bậc hai, như ở Mục 5. Jacobs [@jacobs1979] giải phương trình bậc hai bằng phương pháp hoàn thành bình phương trước khi đưa ra công thức tổng quát. Cuốn sách Nhật Bản cho lớp 9 [@kodaira1992b] giải phương trình bậc hai trước hết ở dạng $(x + h)^2 = k$ và sau đó bằng phương pháp hoàn thành bình phương, theo đúng thứ tự của chương này.
