---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/01-exponents/notes.md
source_hash: "f5da1379"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bạn có biết? Các số lớn đã có từ rất lâu. Trong một tác phẩm ngắn tên là Người đếm cát (The Sand-Reckoner), Archimedes (khoảng năm 287 đến năm 212 trước Công nguyên) đã hỏi cần bao nhiêu hạt cát để lấp đầy cả vũ trụ như người Hy Lạp hình dung. Các từ chỉ số của người Hy Lạp dừng lại ở một vạn vạn (myriad myriads), tức $10^8$. Vì thế Archimedes đã tạo ra các đơn vị lớn hơn từ số đó: ông lấy $10^8$ làm một đơn vị mới, rồi $10^8$ đơn vị như thế, và cứ thế. Ước lượng của ông là một số nhỏ hơn số mà ngày nay ta viết là $10^{63}$. Trong hệ thống của mình, ông cũng đã phát biểu bằng lời quy tắc tích $10^m \cdot 10^n = 10^{m+n}$ [@heath1921v1].

Ký hiệu $a^n$ thì ra đời muộn hơn nhiều. Trong một thời gian dài, người ta dùng chữ hay chữ viết tắt cho bình phương và lập phương của ẩn. René Descartes đã viết $a^3$, $a^4$ và $a^5$ trong cuốn Hình học (Geometry) năm 1637, nhưng ông vẫn viết $aa$ thay cho $a^2$, như nhiều tác giả khác đã làm trong một trăm năm sau đó [@cajori1928]. Số mũ không và số mũ âm xuất hiện sớm hơn ký hiệu này. Năm 1484, tác giả người Pháp Nicolas Chuquet đã đưa ra các lũy thừa của ẩn với số mũ 0 và các số mũ âm. Năm 1544, tác giả người Đức Michael Stifel đã viết các lũy thừa của 2 với các số mũ $-3, -2, -1, 0, 1, 2, 3$ thành một hàng, như trong @fig:exp-ladder. Ký hiệu $a^{-n}$ của ta và quy tắc $a^{-n} = \frac{1}{a^n}$ trở nên phổ biến nhờ John Wallis và Isaac Newton trong nửa sau của thế kỷ 17 [@cajori1928].

Ý tưởng của @sec:exp-zero-negative, chọn một ý nghĩa mới sao cho các quy tắc cũ vẫn đúng, là một khuôn mẫu của toàn bộ toán học. Đôi khi nó được gọi là nguyên lý bảo toàn (principle of permanence). Bạn đã gặp nó trong S10, ở đó quy tắc $(-1)(-1) = 1$ là cách chọn duy nhất giữ được tính chất phân phối. Bạn sẽ gặp lại nó trong S18, ở đó $2^{1/2}$ được gán ý nghĩa $\sqrt{2}$.

## Kiến thức này dẫn tới đâu

Trong Chương 2 ta tính toán với căn bậc hai, và trong Chương 3 các lũy thừa $x^n$ của một chữ trở thành những viên gạch xây nên đa thức. Bậc của một đa thức là số mũ lớn nhất của nó, và quy tắc tích $x^m x^n = x^{m+n}$ là lý do vì sao các bậc cộng lại khi ta nhân các đa thức.

Trong S18, số mũ trở thành một số thực bất kỳ. Cuốn sách đó trước hết gán ý nghĩa cho $a^{1/n}$ và $a^{m/n}$ với $a > 0$, lại bằng cách giữ quy tắc $\left(a^m\right)^n = a^{mn}$. Sau đó số mũ trở thành biến, và hàm số $x \mapsto 2^x$ mô tả sự tăng trưởng gấp đôi sau những khoảng thời gian bằng nhau, giống như các lớp của tờ giấy được gấp. Lôgarit làm ngược lại phép nâng lên lũy thừa: lôgarit cơ số 10 của $10^n$ là $n$, số mà @fig:exp-scale cho thấy trên thang đo của nó.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] trình bày lũy thừa trong vài trang với nhiều bài toán ngắn; các bài toán của họ về chữ số tận cùng của lũy thừa là phần bổ sung tốt cho các bài tập ở đây. Rusczyk [@rusczyk2007] có một chương dài về số mũ với các bài toán khó hơn từ các kỳ thi. Jacobs [@jacobs1979] đưa ra các quy tắc với nhiều ví dụ từ khoa học và tiền bạc. Sách lớp 9 của Nhật Bản [@kodaira1992b] dùng lũy thừa bên trong các phép tính với đa thức, như Chương 3 làm.
