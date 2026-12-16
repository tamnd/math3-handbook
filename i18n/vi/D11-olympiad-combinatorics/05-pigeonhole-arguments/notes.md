---
title: Ghi chú
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/notes.md
source_hash: "3d5874fd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Nguyên lý chuồng bồ câu có một tên cổ trong tiếng Đức, Schubfachprinzip, nguyên lý ngăn kéo, theo tên P. G. L. Dirichlet. Ông dùng nó năm 1842 để xấp xỉ các số thực bằng phân số, kết quả mà Mục 3 gặp lại qua định lý Minkowski. Các bài toán Olympic của chương này đến từ bốn kỳ Olympic Toán học Quốc tế. Bài 1 của kỳ Olympic thứ 14, tổ chức tại Toruń năm 1972, là bài toán mười số [@imo1972]. Bài 6 của kỳ Olympic thứ 20, tổ chức tại Bucharest năm 1978, là bài toán hội 1978 hội viên [@imo1978]. Bài 4 của kỳ Olympic thứ 26, tổ chức tại Joutsa năm 1985, là bài toán lũy thừa bậc bốn [@imo1985]. Bài 3 và Bài 4 của kỳ Olympic thứ 42, tổ chức tại Washington năm 2001, là bài toán 21 bạn nam và 21 bạn nữ và bài toán của @exr:php-imo2001-p4 [@imo2001].

H. Minkowski tìm ra định lý của ông về tập lồi và điểm lưới vào những năm 1890, và cuốn sách năm 1896 của ông đã đặt tên cho hình học các số [@minkowski1896]. H. F. Blichfeldt chứng minh bổ đề của ông năm 1914 [@blichfeldt1914]. Với bổ đề này, định lý Minkowski chỉ cần vài dòng, và Blichfeldt dùng nó để cải thiện các cận của Minkowski về giá trị của các dạng toàn phương.

P. Erdős, A. Ginzburg và A. Ziv công bố định lý của họ năm 1961 trong một bài báo ngắn ba trang [@egz1961]. Nay nó là điểm khởi đầu của lý thuyết tổng không, ngành đặt cùng câu hỏi đó trong các nhóm abel khác. Bổ đề vòng được A. Dvoretzky và Th. Motzkin chứng minh năm 1947, trong một bài báo về các cách sắp xếp phiếu bầu [@dvoretzky1947]. G. N. Raney tìm lại nó năm 1960 và dùng nó để đếm các hệ số của nghịch đảo của một chuỗi lũy thừa [@raney1960].

I. Schur chứng minh định lý của ông năm 1916, như một bước hướng tới một kết quả về phương trình Fermat theo môđun một số nguyên tố [@schur1916]. Giá trị $S(5) = 160$ cần một tính toán lớn với một bộ giải SAT, và chứng chỉ chứng minh của nó được kiểm tra bằng một chương trình riêng [@heule2018].

Esther Klein hỏi về năm điểm và một tứ giác lồi ở Budapest vào đầu những năm 1930. P. Erdős và G. Szekeres trả lời bà bằng định lý về chén và nắp và bằng cận của @cor:php-convex-polygon [@erdos1935]. Klein và Szekeres kết hôn vài năm sau đó, và Erdős gọi câu hỏi này là bài toán kết thúc có hậu. Erdős và Szekeres hỏi liệu $2^{n-2} + 1$ điểm ở vị trí tổng quát có luôn chứa một $n$-giác lồi hay không. Điều này đã biết với $n \le 6$, và trường hợp $n = 6$ cần một cuộc tìm kiếm bằng máy tính. A. Suk chứng minh năm 2017 rằng $2^{n + o(n)}$ điểm là đủ, nên câu hỏi nay gần như đã được giải quyết, nhưng số chính xác vẫn còn mở.

## Đi tiếp từ đây

Chương 6 tính các tổng bằng cách đếm chúng theo hai cách, bước đã làm cho các giá trị trung bình của Mục 2 hoạt động. Chương 9 dùng giá trị trung bình của các bậc trong đồ thị, và Chương 10 quay lại các điểm ở vị trí tổng quát, đa giác lồi và diện tích. Phương pháp xác suất là một giá trị trung bình ở dạng khác: nếu giá trị trung bình của một đại lượng trên các lựa chọn ngẫu nhiên nhỏ hơn 1, thì có một lựa chọn làm nó bằng 0.

Bổ đề Blichfeldt và định lý Minkowski đúng trong mọi số chiều, với một lưới có thể tích 1 và thừa số $2^n$ thay cho 4. Chúng là những định lý đầu tiên của hình học các số, với các ứng dụng vào tổng các bình phương, vào các đơn vị của trường số và vào các lưới của mật mã học hiện đại. Định lý Erdős, Ginzburg và Ziv đúng trong mọi nhóm abel hữu hạn có $n$ phần tử, và cùng câu hỏi đó cho lưới các cặp số dư theo môđun $n$ đã được C. Reiher giải quyết năm 2007.

## Sách khác

[@engel1998, Chapter 4] là một tuyển tập dài các bài toán nguyên lý hộp ở trình độ Olympic, nhiều bài trong số đó lấy từ các kỳ Olympic cũ của Đông Âu. [@zeitz2017] xem nguyên lý chuồng bồ câu là một trong các chiến thuật chính, bên cạnh nguyên lý cực hạn, với nhiều bài toán ở trình độ của chương này.
