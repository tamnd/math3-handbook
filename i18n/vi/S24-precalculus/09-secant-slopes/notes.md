---
title: Ghi chú
source: content/S24-precalculus/09-secant-slopes/notes.md
source_hash: "63cc1302"
translator: agent
reviewed_by: ""
---

## Lịch sử

Pierre de Fermat tìm tiếp tuyến và giá trị lớn nhất vào khoảng năm 1636, hơn ba mươi năm trước khi giải tích có tên gọi. Để tìm tích lớn nhất $x(b - x)$, ông so sánh các giá trị tại $x$ và tại $x + e$, coi chúng như gần bằng nhau, chia cho $e$, rồi bỏ đi các số hạng vẫn còn chứa $e$ [@fermat1679]. Đây là phương pháp của @exr:sec-fermat. Ông dùng cùng ý tưởng ấy cho tiếp tuyến của các đường cong, và các bài viết của ông được truyền tay qua thư từ rất lâu trước khi được in năm 1679 [@stillwell2010].

Isaac Newton và Gottfried Wilhelm Leibniz biến các phương pháp này thành một phép tính vi tích phân vào những năm 1660 và 1680. Newton nói về vận tốc của một đại lượng chuyển động, gọi là lưu số của nó, còn Leibniz nói về tỉ số của hai hiệu nhỏ vô hạn. Cả hai đều thu được hệ số góc $n x^{n-1}$ của $x^n$ từ định lý nhị thức, như trong @thm:sec-power. Leonhard Euler viết cuốn sách giáo khoa đầy đủ đầu tiên về môn này năm 1755. Ông tính hệ số góc như tỉ số của các số gia tiêu biến, và tìm ra hệ số góc của $e^x$ và $\sin x$ dưới dạng như trong chương này [@euler1755; @hairer2008].

Các đại lượng nhỏ vô hạn làm nhiều người đọc băn khoăn. Năm 1734, nhà triết học George Berkeley hỏi làm sao một đại lượng có thể khác 0 khi ta chia cho nó và lại bằng 0 khi ta bỏ nó đi, chính là phản bác của @pit:sec-zero. Câu trả lời đến cùng với giới hạn. Augustin-Louis Cauchy định nghĩa hệ số góc năm 1823 như giới hạn của hệ số góc các cát tuyến, và chứng minh các kết quả của mình bằng những bất đẳng thức giống như trong @lem:sec-exp-bounds [@grabiner1983].

## Đi tiếp từ đây

Cuốn N1 *Giải tích* gọi hệ số góc của một đường cong là đạo hàm, và hàm hệ số góc là hàm đạo hàm, viết là $f'$. N1 định nghĩa trực tiếp giới hạn của một hàm số và chỉ ra rằng nó khớp với các dãy bước của @def:sec-slope. Cuốn sách chứng minh các quy tắc cho tích, như trong @exr:sec-product, cho thương và cho hàm hợp. Nó chứng minh định lý giá trị trung bình, mà @exr:sec-chord-midpoint là một ví dụ: mọi cát tuyến đều song song với một tiếp tuyến nào đó. Định lý về đỉnh và đáy trở thành bước đầu tiên của bài toán tối ưu, và tiếp tuyến trở thành xấp xỉ tuyến tính của Chương 12 và phương pháp Newton để giải phương trình. Chương 10 đặt câu hỏi thứ hai của giải tích, diện tích dưới một đường cong, và định lý cơ bản của giải tích trong N1 chỉ ra rằng hai câu hỏi này là ngược của nhau. Phương trình “hàm hệ số góc của $f$ là $f$” của @thm:sec-exp là phương trình vi phân đầu tiên, và sự tăng trưởng và suy giảm trong vật lý và sinh học đều suy ra từ nó.

## Sách khác

Axler [@axler2012] và Simmons [@simmons1981] kết thúc các cuốn sách tiền giải tích của họ bằng tốc độ thay đổi trung bình và một cái nhìn đầu tiên về hệ số góc của đường cong. Wu [@wu2020c] trình bày cẩn thận hệ số góc của một đường cong, với giới hạn của dãy số. Rusczyk [@rusczyk2009] có các bài toán về tốc độ và tiếp tuyến, còn Gelfand, Glagoleva và Shnol [@gelfand1990b] dạy cách đọc các phần đi lên, đi xuống và các điểm đổi chiều từ một đồ thị. Spivak [@spivak2008] là bước tiếp theo: một cuốn sách giải tích nhập môn định nghĩa đạo hàm ngay từ đầu và chứng minh mọi quy tắc. Hairer và Wanner [@hairer2008] kể câu chuyện của giải tích cùng các bài toán gốc, và Stillwell [@stillwell2010] đặt Fermat, Newton và Leibniz vào lịch sử toán học.
