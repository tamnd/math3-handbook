---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/08-quadratic-formula/notes.md
source_hash: "b08217e6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Những người chép sách ở Babylon trong Chương 7 đã giải các bài toán như $x^2 + 7x = 60$ bằng các bước cố định viết bằng lời: chia đôi, bình phương, cộng, lấy căn, trừ. Viết bằng chữ của chúng ta, các bước này là công thức cho $x^2 + bx = c$ [@oconnor2000z]. Họ không viết công thức nào, vì họ không có chữ để chỉ các số. Mỗi bài toán có các số riêng của nó, và phương pháp được trình bày qua các ví dụ.

Nhà thiên văn học Ấn Độ Brahmagupta viết cuốn Brahmasphutasiddhanta vào năm 628. Cuốn sách trình bày các phương pháp giải phương trình bậc hai, và đưa ra các quy tắc tính toán với số 0 và với các số âm, mà ông gọi là các khoản nợ, bên cạnh các số dương, mà ông gọi là các khoản của cải [@oconnor2000br]. Với các quy tắc này, một nghiệm có thể âm, và các bước giải dùng được cho mọi dấu.

Al-Khwarizmi, vào thế kỉ thứ chín, chia các phương trình thành sáu dạng để mọi số đều dương [@oconnor1999a]. Một trong các dạng của ông là @exr:qf-khwarizmi. Một công thức duy nhất cho cả sáu dạng cần các số âm và các chữ cho các hệ số. Cả hai điều này đến châu Âu muộn hơn.

Thomas Harriot, ở Anh vào khoảng năm 1600, dùng một cách kí hiệu đơn giản hơn cho đại số. Ông chấp nhận các nghiệm âm và căn bậc hai của các số âm trong các lời giải của mình. Ông cũng thấy rằng một phương trình bậc ba có các nghiệm $a$, $b$ và $c$ là $(x - a)(x - b)(x - c) = 0$. Cuốn sách của ông, Artis analyticae praxis, ra đời năm 1631, mười năm sau khi ông mất. Những người biên tập đã bỏ đi nhiều phần trong số này; ví dụ, cuốn sách không bàn về các nghiệm âm [@oconnor2000b]. Mối liên hệ giữa nghiệm và nhân tử sẽ trở lại trong Chương 11.

## Kiến thức này dẫn tới đâu

Chương 9 vẽ đồ thị của $y = ax^2 + bx + c$. Các nghiệm là các điểm tại đó đồ thị gặp trục $x$, và ba trường hợp của biệt thức là ba hình của @fig:qf-three-cases. Chương 10 dùng công thức trong các bài toán về chuyển động và diện tích. Chương 11 tìm tổng $-\frac{b}{a}$ và tích $\frac{c}{a}$ của hai nghiệm ngay từ công thức, và Chương 12 dùng biệt thức để xác định một đường thẳng có gặp một đường cong hay không (@thm:sys-line-parabola).

Khi $D < 0$, không có nghiệm thực. Tập S23 thêm một số mới $i$ với $i^2 = -1$. Với số đó, $\sqrt{D}$ có nghĩa với mọi $D$, và mọi phương trình bậc hai đều có nghiệm. Khi đó công thức của chương này dùng được mà không cần thay đổi gì.

Các phương trình bậc 3 và bậc 4 cũng có công thức. Người ta tìm ra chúng ở Ý vào thế kỉ mười sáu, và Cardano in chúng vào năm 1545 [@oconnor1998]. Chúng dài hơn nhiều, và cần cả căn bậc hai lẫn căn bậc ba. Với bậc 5 trở lên, không có công thức tổng quát nào kiểu này. Chứng minh của sự kiện này thuộc về một tập sau.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] thiết lập công thức bằng phương pháp hoàn thành bình phương và bàn về các trường hợp của biệt thức với nhiều bài toán. Rusczyk [@rusczyk2007] dùng biệt thức trong các bài toán chứa tham số, như trong @ex:qf-parameter. Jacobs [@jacobs1979] đưa ra công thức sau phần hoàn thành bình phương và dùng nó trong nhiều bài toán có lời văn. Sách giáo khoa lớp 9 của Nhật Bản [@kodaira1992b] cũng đi tới công thức từ phương pháp hoàn thành bình phương. Trong sách giáo khoa ở Việt Nam, biệt thức thu gọn $\Delta'$ của Mục 3 là một phần của chương trình chuẩn.
