---
title: Ghi chú
source: content/S24-precalculus/08-sequence-limits/notes.md
source_hash: "a49d41d2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các công thức truy hồi tính căn có trước khái niệm giới hạn. Heron thành Alexandria, vào thế kỷ thứ nhất, giải thích trong cuốn *Metrica* của ông cách tìm căn bậc hai của 720. Ông lấy trung bình của một giá trị đoán và 720 chia cho giá trị đoán ấy, rồi lặp lại để được một giá trị tốt hơn [@heath1921]. Một tấm bảng đất sét Babylon cổ hơn hơn một nghìn năm cho $\sqrt2$ chính xác đến sáu chữ số thập phân, viết theo cơ số 60, và phương pháp này có thể có từ thời đó. Archimedes, vào thế kỷ thứ ba trước Công nguyên, kẹp đường tròn giữa các đa giác có 6, 12, 24, 48 và 96 cạnh và tìm ra $3\frac{10}{71} < \pi < 3\frac17$ [@heath1921]. Ông không bao giờ nói đến giới hạn: ông chứng minh bằng phản chứng rằng diện tích một hình tròn không thể lớn hơn mà cũng không thể nhỏ hơn một giá trị cho trước, cách làm mà người Hy Lạp gọi là phương pháp vét cạn.

Leonhard Euler viết số $e$ như giá trị của $\left(1 + \frac1i\right)^i$ với một số $i$ lớn vô hạn, và khai triển nó thành chuỗi $1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \dots$ trong cuốn *Introductio* năm 1748 [@euler1748]. Ông đã chứng minh từ năm 1737 rằng $e$ là số vô tỉ, bằng liên phân số. Chứng minh ngắn của @thm:sql-e-irrational thường được ghi công cho Joseph Fourier và được in năm 1815 [@maor1994].

Định nghĩa giới hạn mất một thời gian dài mới thành hình. Augustin-Louis Cauchy, trong cuốn *Cours d'analyse* năm 1821, mô tả giới hạn là một giá trị mà một biến tiến tới gần bao nhiêu cũng được, và ông dùng bất đẳng thức trong các chứng minh của mình [@cauchy1821]. Bernard Bolzano đã dùng một ý tưởng tương tự năm 1817. Dạng với $\varepsilon$ và $N$, trong đó mọi cụm từ về “tiến tới” được thay bằng bất đẳng thức, trở thành chuẩn mực qua các bài giảng ở Berlin của Karl Weierstrass vào những năm 1860. Khoảng năm 1872, Richard Dedekind và Georg Cantor định nghĩa tập số thực theo cách chứng minh được tính đầy đủ mà @thm:sql-monotone cần [@stillwell2010].

## Đi tiếp từ đây

Hai chương tiếp theo dùng giới hạn của dãy số mà không nhắc đến ở mỗi bước. Chương 9 tìm hệ số góc của một đường cong như giới hạn của hệ số góc các cát tuyến, và Chương 10 tìm diện tích dưới một đường cong như giới hạn của các tổng hình chữ nhật. Cuốn N1 *Giải tích* bắt đầu từ tính đầy đủ của tập số thực, chứng minh @thm:sql-monotone từ đó, và xây dựng giới hạn của hàm số, tính liên tục, đạo hàm và tích phân trên định nghĩa của chương này. Tiêu chuẩn tỉ số của @prop:sql-ratio trở thành tiêu chuẩn tỉ số cho chuỗi, và bậc thang tăng trưởng trở thành công cụ để so sánh các số hạng của chuỗi. Các công thức truy hồi của @sec:sql-tables dẫn tới việc nghiên cứu phép lặp và tốc độ của những phương pháp như phương pháp Heron, một trường hợp riêng của phương pháp Newton.

## Sách khác

Simmons [@simmons1981] và Axler [@axler2012] đều trình bày dãy số và giới hạn của chúng trước giải tích, với nhiều ví dụ. Wu [@wu2020c] đưa ra các định nghĩa và chứng minh cẩn thận ở mức của chương này. Rusczyk [@rusczyk2009] có các bài toán về dãy truy hồi và về giới hạn, còn Gelfand, Glagoleva và Shnol [@gelfand1990b] chỉ ra cách đọc dáng điệu của một hàm số từ đồ thị của nó, điều giúp ích cho hình mạng nhện. Abbott [@abbott2015] là một cuốn sách giải tích nhập môn bắt đầu từ định nghĩa giới hạn và chứng minh đầy đủ các định lý của chương này. Maor [@maor1994] kể câu chuyện về số $e$, và Stillwell [@stillwell2010] kể câu chuyện về giới hạn và về tập số thực.
