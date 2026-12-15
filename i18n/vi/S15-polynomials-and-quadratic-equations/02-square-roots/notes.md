---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/02-square-roots/notes.md
source_hash: "e8836950"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bạn có biết? Căn bậc hai cũng lâu đời như định lí Pythagoras. Để tìm đường chéo của một hình vuông, người ta cần $\sqrt{2}$. Một tấm bảng đất sét thời Babylon cổ, YBC 7289, cho giá trị của nó trong hệ cơ số 60 là $1;24,51,10$, tức là $1.4142129\ldots$ trong hệ thập phân, và giá trị này khớp với $\sqrt{2} = 1.4142135\ldots$ tới năm chữ số thập phân [@oconnor2000py]. Những người Hy Lạp thuộc trường phái Pythagoras đã có một phát hiện làm lung lay quan niệm của họ về số: đường chéo và cạnh của một hình vuông không có độ đo chung. Theo ngôn ngữ của ta, $\sqrt{2}$ không phải là một phân số [@heath1921v1].

Trong cuộc đối thoại Theaetetus, Plato kể rằng thầy của ông là Theodorus xứ Cyrene đã chứng minh điều tương tự cho $\sqrt{3}, \sqrt{5}, \ldots, \sqrt{17}$, từng căn một, và dừng lại ở 17 [@heath1921v1]. Không ai biết ông đã làm như thế nào. Một giả thuyết là ông đã dùng một hình giống đường xoắn ốc của @fig:surd-spiral, hình này dừng lại gần $\sqrt{17}$ vì tam giác tiếp theo sẽ chồng lên tam giác đầu tiên. Học trò của ông là Theaetetus sau đó đã chứng minh quy tắc tổng quát của @exr:surd-whole-or-surd: căn của một số tự nhiên là một số tự nhiên, hoặc nó không có độ đo chung với 1. Euclid đã đưa lí thuyết về các độ dài không có độ đo chung này vào Quyển X của bộ Cơ sở (Elements), quyển dài nhất của bộ sách [@oconnor1999c].

Từ “surd” có một lịch sử lạ lùng. Al-Khwarizmi gọi các số hữu tỉ là “nghe được” và các số vô tỉ là “không nghe được”. Các dịch giả Ả Rập của thế kỉ thứ chín đã chuyển từ Hy Lạp chỉ số vô tỉ thành một từ tiếng Ả Rập có nghĩa là “điếc”, và từ Latin surdus, nghĩa là “điếc” hoặc “câm”, bắt nguồn từ đó. Gherardo xứ Cremona, vào khoảng năm 1150, là tác giả châu Âu đầu tiên được biết là đã dùng thuật ngữ này [@miller2026s]. Vậy một surd là một số “điếc”.

Dấu $\sqrt{\phantom{a}}$ xuất hiện lần đầu trên sách in trong một cuốn sách đại số tiếng Đức của Christoff Rudolff năm 1525. Nó có thể bắt nguồn từ chữ r viết thường, của radix, từ Latin có nghĩa là căn. René Descartes đã thêm gạch ngang phía trên biểu thức dưới dấu căn vào năm 1637, để $\sqrt{a + b}$ cho thấy căn bao trùm tới đâu [@cajori1928]. Trước khi có gạch ngang, người ta dùng các dấu chấm hay dấu ngoặc cho cùng mục đích đó.

## Kiến thức này dẫn tới đâu

Trong Chương 6, phương trình $x^2 = c$ trở thành một tích $\left(x - \sqrt{c}\right)\left(x + \sqrt{c}\right) = 0$. Trong Chương 7, mọi phương trình bậc hai được đưa về dạng $(x - h)^2 = k$ của @ex:surd-shifted, và trong Chương 8 điều này cho ta công thức nghiệm, với một dấu $\pm\sqrt{\phantom{a}}$ ở trung tâm. Căn đó có tồn tại hay không, và nó có là căn thức hay không, quyết định có bao nhiêu nghiệm và các nghiệm trông như thế nào.

Biểu thức liên hợp $p - q\sqrt{r}$ quay lại trong S23, ở đó số phức liên hợp $a - bi$ của một số phức $a + bi$ đóng cùng vai trò: tích của chúng $a^2 + b^2$ là một số thực. Trong S18, căn bậc hai trở thành lũy thừa với số mũ $\frac{1}{2}$, nên các quy tắc của chương này là các quy tắc tính lũy thừa. Trong các sách về lí thuyết số sau này, các số $p + q\sqrt{r}$ tạo thành một hệ số riêng, với các số nguyên tố riêng và cách phân tích thừa số riêng.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] có một mục ngắn về căn với các bài toán về biểu thức liên hợp, như @ex:surd-compare-conjugate. Rusczyk [@rusczyk2007] có một chương dài về căn thức với nhiều bài toán từ các kì thi, kể cả các căn lồng nhau như $\sqrt{3 + 2\sqrt{2}}$ (xem @exr:surd-nested). Jacobs [@jacobs1979] trình bày căn bậc hai với nhiều ví dụ từ hình học. Sách lớp 9 của Nhật Bản [@kodaira1992b] có cả một chương về căn bậc hai, theo cùng thứ tự như ở đây: ý nghĩa, tích và thương, dạng tối giản, trục căn thức.
