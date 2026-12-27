---
title: Ghi chú
source: content/S18-exponentials-and-logarithms/07-logarithms/notes.md
source_hash: "517d1d72"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lôgarit được phát minh để đỡ tốn công. Các nhà thiên văn và các thủy thủ của thế kỷ 16 ngày nào cũng nhân những số dài bằng tay. Nhà điền chủ người Scotland John Napier đã dành khoảng hai mươi năm cho một phương pháp [@hobson1914] biến một tích thành một tổng. Năm 1614 ông công bố nó bằng tiếng Latinh, với tên *Mirifici logarithmorum canonis descriptio*, “mô tả quy tắc kỳ diệu của lôgarit”, kèm theo một bảng các số của ông [@napier1614]. Ông tạo ra từ này từ các từ Hy Lạp *logos*, tỉ số, và *arithmos*, số [@miller2026l]. Lôgarit của Napier không phải là lôgarit của chúng ta: chúng không có cơ số theo nghĩa của ta, và chúng được xây dựng cho các giá trị sin của thiên văn học.

Henry Briggs, một giáo sư hình học ở Gresham College tại London, đã đọc cuốn sách và đi tới Edinburgh năm 1615 để gặp Napier. Briggs đề xuất lôgarit cơ số 10, và Napier đề xuất rằng lôgarit của 1 nên bằng 0. Điều này cho ra lôgarit thập phân của @sec:logd-common-natural. Năm 1624 Briggs công bố lôgarit thập phân của các số tự nhiên từ 1 đến 20 000 và từ 90 000 đến 100 000, với 14 chữ số thập phân [@oconnor1999bg]. Trong hơn ba trăm năm, bảng lôgarit thập phân và thước trượt, gồm hai thước kẻ mang thang số của @fig:logd-common (@fig:logd-slide-rule), là công cụ của các kỹ sư [@smithsonian2026b].

::: figure fig:logd-slide-rule {fig=s18-logd-slide-rule width=1}
Thước trượt nhân bằng cách cộng các độ dài. Mỗi thang đặt số $y$ ở khoảng cách $\log y$ tính từ điểm đầu của nó. Thang trên được trượt sao cho số 1 của nó nằm phía trên số 2 của thang dưới. Khi đó số 3 của nó nằm phía trên số 6, tích $2 \cdot 3$. Lý do là quy tắc $\log 2 + \log 3 = \log 6$ của Chương 8.
:::

Napier và Briggs không xem lôgarit là một số mũ, vì số mũ phân số và số mũ thực khi đó chưa được dùng. Euler đưa ra định nghĩa hiện đại trong cuốn Introductio năm 1748 [@euler1748, Chapter 6; @euler1748bruce, section 102]: nếu $a^z = y$ thì $z$ là lôgarit cơ số $a$ của $y$. Ông chứng tỏ rằng mọi số dương đều có lôgarit, như trong @thm:logd-exists, và ông dùng cơ số $e$ cho lôgarit tự nhiên. Các tên ngắn $\log$ và $\ln$ xuất hiện về sau, và các sách vẫn còn khác nhau về chúng [@cajori1928].

## Kiến thức này dẫn tới đâu

Chương 8 chứng minh các quy tắc lôgarit, chẳng hạn $\log_b (xy) = \log_b x + \log_b y$. Quy tắc này là lý do Napier phát minh ra lôgarit: nó biến một tích thành một tổng. Chương 8 cũng chứng minh quy tắc $\log_b y = \frac{\log y}{\log b}$, giúp tìm mọi lôgarit chỉ với nút $\log$. Chương 9 giải phương trình mũ bằng lôgarit, Chương 10 tính chu kỳ bán rã và thời gian nhân đôi, và Chương 11 nghiên cứu các thang lôgarit thập phân cho âm thanh, động đất và độ axit.

N1 Giải tích định nghĩa lôgarit tự nhiên là hàm ngược của $e^x$. Cuốn đó chỉ ra rằng $\ln x$ cũng là diện tích dưới đường cong $y = \frac{1}{t}$ từ 1 đến $x$, và chứng minh rằng hệ số góc của $\ln x$ tại $x$ là $\frac{1}{x}$. Với điều này, hệ số góc của $b^x$ tại $(0, 1)$ là $\ln b$ với mọi dây cung, không chỉ với dãy của @prop:logd-slope. Các phân số kẹp $\log_2 3$ trong @sec:logd-estimate đến từ liên phân số của $\log_2 3$, một chủ đề của lý thuyết số.

## Sách tham khảo

Axler [@axler2012] định nghĩa lôgarit như các hàm số ngược và vẽ đồ thị của chúng. Simmons [@simmons1981] giới thiệu lôgarit thập phân và lôgarit tự nhiên cho một giáo trình tiền giải tích. Maor [@maor1994] kể câu chuyện về Napier, Briggs và thước trượt, và gắn nó với số $e$.
