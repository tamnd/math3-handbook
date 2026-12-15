---
title: Ghi chú
source: content/N1-calculus/01-real-numbers/notes.md
source_hash: "f47e9b11"
translator: agent
reviewed_by: ""
---

## Lịch sử

Người Hy Lạp đã biết lỗ hổng của @sec:rationals-not-enough. Phái Pythagoras phát hiện ra rằng cạnh và đường chéo của một hình vuông không có độ đo chung, và Eudoxus, vào thế kỷ thứ tư trước Công nguyên, xây dựng một lý thuyết về tỉ số của các độ dài dùng được cho những cặp như vậy. Định nghĩa của ông về hai tỉ số bằng nhau, mà Euclid đưa ra trong Quyển V của bộ *Cơ sở*, so sánh hai tỉ số thông qua mọi phân số nằm dưới và nằm trên chúng. Nó gần với ý tưởng lát cắt. Tính chất Archimedes còn có trước Archimedes: ông ghi công nó cho các nhà hình học trước mình, và Euclid phát biểu nó thành Định nghĩa 4 của Quyển V.

Trong hai nghìn năm, các nhà toán học dùng số thực mà không có định nghĩa. Simon Stevin viết số thập phân năm 1585 và coi mọi độ dài là một số. Giải tích trong thế kỷ mười bảy và mười tám coi đường thẳng là điều có sẵn. Augustin-Louis Cauchy đặt giải tích trên nền giới hạn năm 1821, nhưng ông thừa nhận không chứng minh rằng một dãy có các số hạng tiến lại gần nhau thì có giới hạn. Bernard Bolzano chứng minh năm 1817 rằng một tập bị chặn có cận trên nhỏ nhất, với một chứng minh cũng ngầm giả định điều cần chứng minh. Lịch sử của những nỗ lực này được kể trong [@oconnor2005a].

Các định nghĩa ra đời trong cùng một năm. Năm 1872, Richard Dedekind công bố các lát cắt của ông [@dedekind1872], và Georg Cantor, Eduard Heine và Charles Méray (người đã có phiên bản của mình từ năm 1869) đưa ra cách dựng bằng dãy số hữu tỉ. Chứng minh của Cantor rằng $\mathbb{R}$ không đếm được ra đời tiếp theo, năm 1874 [@cantor1874]. Nó xuất hiện trong một bài báo về số đại số, và kết quả chính của bài là tập các số đại số đếm được, nên số siêu việt tồn tại. David Hilbert liệt kê các tiên đề của trường sắp thứ tự đầy đủ năm 1900 và đặt câu hỏi chứng minh rằng chúng không mâu thuẫn với nhau.

## Đi tiếp từ đây

Chương 2 dùng giá trị tuyệt đối và tính chất Archimedes trong mọi chứng minh về giới hạn: khoảng cách $\lvert a_n - L \rvert$ phải trở nên nhỏ hơn mỗi $\varepsilon > 0$. Chương 3 biến tính đầy đủ thành các định lý về dãy. Một dãy tăng bị chặn hội tụ về cận trên đúng của nó, một dãy bị chặn có một dãy con hội tụ, và một dãy có các số hạng tiến lại gần nhau thì hội tụ. Chương 6 lại dùng tính đầy đủ cho định lý giá trị trung gian, mà chứng minh là một phép chia đôi giống @alg:reals-bisection-sqrt, và cho định lý nói rằng một hàm liên tục trên $[a, b]$ có giá trị lớn nhất. Trong các tập sau, phép làm đầy $\mathbb{Q}$ bằng dãy Cauchy trở thành phép làm đầy một không gian mêtric bất kỳ, và lát cắt trở thành một công cụ của lý thuyết thứ tự.

## Sách khác

[@abbott2015, Chapter 1] bắt đầu, như chương này, từ tính vô tỉ của $\sqrt{2}$, và có một mục rõ ràng về lập luận của Cantor. [@spivak2008, Chapters 1, 8 and 27 to 29] phát biểu cẩn thận các tiên đề của trường sắp thứ tự, chứng minh chi tiết các hệ quả, và dựng $\mathbb{R}$ bằng lát cắt ở cuối sách. [@rudin1976, Chapter 1] ngắn gọn và đầy đủ, và phụ lục của nó thực hiện cách dựng bằng lát cắt mà @exr:reals-dedekind yêu cầu.
