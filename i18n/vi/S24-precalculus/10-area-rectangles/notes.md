---
title: Ghi chú
source: content/S24-precalculus/10-area-rectangles/notes.md
source_hash: "32866fd0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Archimedes, vào thế kỷ thứ ba trước Công nguyên, đã tìm ra diện tích của hình viên phân parabol trong cuốn *Cầu phương parabol* của ông. Ông lấp đầy hình viên phân bằng các tam giác: một tam giác lớn, rồi hai tam giác nhỏ hơn ở các chỗ trống, rồi bốn, và cứ thế. Mỗi hàng mới có diện tích bằng $\frac14$ diện tích hàng trước, nên tổng là tam giác lớn nhân với $1 + \frac14 + \frac{1}{16} + \dots = \frac43$ [@heath1897]. Ông chứng minh kết quả bằng phản chứng, theo phương pháp vét kiệt.

Vào thế kỷ mười bảy, các tổng của chương này trở thành một phương pháp. Bonaventura Cavalieri so sánh các miền theo từng lát cắt. Pierre de Fermat tìm ra diện tích dưới $x^m$ với mọi số mũ bằng các hình chữ nhật có độ rộng lập thành một cấp số nhân, nhờ đó tránh được các công thức tính tổng lũy thừa [@fermat1679]. John Wallis, trong cuốn *Arithmetica Infinitorum* năm 1656, đã tính các tỉ số $\frac{0^m + 1^m + \dots + n^m}{(n + 1)\,n^m}$ với $n$ lớn và đoán rằng chúng dần tới $\frac{1}{m + 1}$ [@wallis1656]. Grégoire de Saint-Vincent và Alphonse Antonio de Sarasa nhận thấy vào khoảng năm 1650 rằng diện tích dưới hypebol $\frac1x$ hành xử như lôgarit, chính là sự kiện của @prop:are-stretch [@maor1994].

Isaac Newton và Gottfried Wilhelm Leibniz, trong những năm 1660 và 1670, mỗi người độc lập phát hiện ra rằng hệ số góc của hàm diện tích là độ cao của đường cong, chính là mối liên hệ của @sec:are-area-function. Nó biến công việc khó khăn là tìm diện tích thành công việc dễ hơn là đoán một hàm số có hệ số góc cho trước. Đây là *định lý cơ bản của giải tích* [@stillwell2010]. Một định nghĩa của diện tích như giới hạn của các tổng đến muộn hơn. Augustin-Louis Cauchy định nghĩa nó bằng tổng trái vào năm 1823, và Bernhard Riemann đưa ra định nghĩa tổng quát, với một điểm bất kỳ của mỗi dải, vào năm 1854 [@riemann1867; @grabiner1983].

## Đi tiếp từ đây

Cuốn N1 *Giải tích* định nghĩa *tích phân* của một hàm số là giới hạn của những tổng giống như các tổng của chương này, với các dải có độ rộng bất kỳ và một điểm ở bất cứ đâu trong mỗi dải. Cuốn sách chứng minh rằng giới hạn đó tồn tại với mọi hàm liên tục. Nó chứng minh mối liên hệ của @thm:are-slope-height trong trường hợp tổng quát, dưới tên định lý cơ bản của giải tích, và nó gọi một hàm số $G$ có hệ số góc $f$ là một *nguyên hàm* của $f$. Công thức trung điểm, công thức hình thang và công thức Simpson trở lại trong giải tích số. Diện tích dưới $\frac1x$ trở thành định nghĩa của $\ln$ trong nhiều cuốn sách. Chương 12 đặt hệ số góc và diện tích cạnh nhau thêm một lần nữa.

## Sách khác

Courant và Robbins [@courant1996] giải thích diện tích như giới hạn của các tổng và mối liên hệ giữa hệ số góc và diện tích, có kèm lịch sử và không dùng ký hiệu nặng nề. Simmons [@simmons1981] và Spivak [@spivak2008] trình bày tích phân trong một giáo trình giải tích nhập môn, Spivak với đầy đủ chứng minh. Stillwell [@stillwell2010] và Maor [@maor1994] kể câu chuyện về diện tích dưới hypebol và về lôgarit. Ấn bản Archimedes của Heath [@heath1897] có cuốn *Cầu phương parabol* bằng tiếng Anh.
