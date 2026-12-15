---
title: Ghi chú
source: content/N1-calculus/03-completeness/notes.md
source_hash: "d4555a6b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Quy tắc tính căn bậc hai của Heron có trong cuốn *Metrica* của ông, từ thế kỷ thứ nhất; Heath mô tả quy tắc này với ví dụ $\sqrt{720}$ [@heath1921]. Các phiến đất sét Babylon gợi ý rằng quy tắc này còn cổ hơn nhiều. Heron dùng nó như một phương pháp tính toán, và ông không hỏi các bước có giới hạn hay không.

Jacob Bernoulli gặp dãy $(1 + 1/n)^n$ năm 1683, trong một bài toán về lãi kép, và chứng minh rằng nó luôn nằm giữa 2 và 3. Euler dùng chữ $e$ để chỉ giới hạn của nó vào những năm 1730, và trong cuốn *Introductio in analysin infinitorum* năm 1748, ông đưa ra chuỗi $\sum 1/k!$ và tính $e$ đến 23 chữ số thập phân. Với Euler, giới hạn đương nhiên tồn tại. Chứng minh bằng bất đẳng thức Bernoulli ở @sec:cpl-number-e có từ thế kỷ mười chín.

Bernard Bolzano, trong bài báo năm 1817 về định lý giá trị trung gian, đã phát biểu tiêu chuẩn mà nay mang tên Cauchy: một dãy có các số hạng tiến lại gần nhau thì có giới hạn [@russ1980]. Ông cũng chứng minh rằng một tính chất bị chặn có một cận trên nhỏ nhất, bằng cách chia đôi một khoảng nhiều lần. Cauchy phát biểu tiêu chuẩn này cho chuỗi trong cuốn *Cours d'analyse* năm 1821 [@cauchy1821]. Cả hai ông đều không chứng minh được nó trọn vẹn, vì khi đó chưa có định nghĩa số thực. Công trình của Bolzano ít được đọc cho đến những năm 1860 [@oconnor2005b].

Karl Weierstrass, trong các bài giảng ở Berlin từ những năm 1860 trở đi, đã chứng minh rằng mọi tập số vô hạn và bị chặn đều có một điểm tụ. Ông dùng phương pháp chia đôi của Bolzano, và định lý nay mang tên cả hai người [@oconnor1998w]. Năm 1884, Leopold Kronecker chứng minh định lý về các bội của một số vô tỉ, là cơ sở của @exr:cpl-sin-n-dense [@hardy2008]. Dedekind và Cantor công bố các cách xây dựng số thực của họ năm 1872 [@oconnor2005a]. Với các cách xây dựng đó, tiên đề đầy đủ, định lý hội tụ đơn điệu, định lý Bolzano-Weierstrass và tiêu chuẩn Cauchy đều trở thành các định lý về cùng một đối tượng.

## Đi tiếp từ đây

Chương 4 dùng tiêu chuẩn Cauchy cho chuỗi và định lý hội tụ đơn điệu cho chuỗi có các số hạng không âm. Chương 6 chứng minh định lý giá trị lớn nhất nhỏ nhất bằng @thm:bolzano-weierstrass: một hàm liên tục trên một khoảng đóng và bị chặn đạt giá trị lớn nhất. Cùng định lý đó cho tính liên tục đều của một hàm như vậy, điều mà lý thuyết tích phân cần đến. Chương 16 chứng minh $e = \sum 1/k!$ và định nghĩa hàm mũ. Trong các tập sau, tiêu chuẩn Cauchy trở thành định nghĩa của không gian mêtric đầy đủ, và định lý Bolzano-Weierstrass trở thành tính compact của các tập đóng và bị chặn trong $\mathbb{R}^n$. Chương 13 chỉ ra rằng phép lặp Heron chính là phương pháp Newton cho $x^2 - c = 0$, và chứng minh rằng phương pháp Newton làm số chữ số đúng tăng gấp đôi ở gần một nghiệm đơn.

## Sách khác

[@abbott2015, Chapter 2] trình bày định lý hội tụ đơn điệu, định lý Bolzano-Weierstrass và tiêu chuẩn Cauchy theo cùng thứ tự như ở đây, và chỉ ra rằng chúng tương đương. [@spivak2008, Chapter 22] có chứng minh định lý Bolzano-Weierstrass bằng các đỉnh và nhiều bài toán. [@rudin1976, Chapter 3] trình bày giới hạn trên và tiêu chuẩn Cauchy cho không gian mêtric chỉ trong vài trang. [@knopp1990] là một tài liệu kinh điển và dài về dãy và chuỗi, với nhiều nội dung về số $e$.
