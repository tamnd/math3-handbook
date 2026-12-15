---
title: Ghi chú
source: content/N2-multivariable-calculus/12-line-integrals/notes.md
source_hash: "fe4dd9cb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phép thử $\partial P / \partial y = \partial Q / \partial x$ cho một biểu thức khớp $P \, dx + Q \, dy$ có trước khái niệm trường vectơ. Nó xuất hiện trong các bài báo năm 1739 và 1740 của Clairaut về phương trình vi phân [@katz1981], ở đó nó quyết định phương trình $P \, dx + Q \, dy = 0$ có nghiệm dạng $f(x, y) = \text{hằng số}$ hay không. Tích phân đường dọc theo các đường cong trở thành một công cụ riêng vào thế kỷ mười chín. Green, Cauchy và Riemann dùng chúng cho các tích phân trong mặt phẳng, và chúng là một phần của lý thuyết thế về lực hấp dẫn và điện. Từ “thế” cho một hàm có gradient là một lực có từ Green năm 1828 và Gauss năm 1840 [@green1828; @gauss1840].

Chứng minh @thm:poincare-lemma bằng tích phân dọc theo các đoạn thẳng xuất phát từ một tâm là chứng minh chuẩn của bổ đề Poincaré cho các dạng vi phân. Poincaré nghiên cứu các tích phân loại này trên các mặt trong các bài báo năm 1886 và 1887 của ông về tích phân kép [@poincare1887]. Vito Volterra phát biểu và chứng minh bổ đề trong $n$ chiều năm 1889 [@volterra1889; @samelson2001]. Trường góc là ví dụ đầu tiên về một trường đóng nhưng không khớp. Số các ví dụ độc lập loại này trên một tập mở đo các lỗ của nó, và ý tưởng này phát triển thành đối đồng điều de Rham của thế kỷ hai mươi.

Luận án năm 1799 của Gauss đưa ra một chứng minh của định lý cơ bản của đại số dựa trên hình học của các đường cong phẳng [@gauss1799]. Ông xét các đường cong mà trên đó phần thực và phần ảo của đa thức bằng 0, ở xa gốc tọa độ và bên trong một đường tròn lớn, và lập luận rằng chúng phải cắt nhau. Một số bước về dáng điệu của các đường cong này không được chứng minh, ngay cả theo tiêu chuẩn của thời ông [@smale1981]. Alexander Ostrowski lấp khoảng trống này năm 1920 [@ostrowski1920]. Chứng minh của @exr:li-fta, với số vòng quấn và một phép đồng luân của các đường cong, là một dạng hiện đại của cùng ý tưởng đó. Luận án năm 1799 là chứng minh đầu tiên của Gauss. Ông đưa ra thêm hai chứng minh năm 1816, bằng các phương pháp khác, và một chứng minh thứ tư năm 1849, quay lại các đường cong của chứng minh đầu tiên.

## Đi tiếp đến đâu

Chương 13 chứng minh định lý Green, định lý biến một tích phân đường quanh biên của một miền phẳng thành một tích phân kép trên miền đó. Nó giải thích @exr:li-ellipse-circulation và @ex:li-square, và nó tính số vòng quấn của một đường cong đóng đơn. Chương 14 và 15 lấy tích phân trên các mặt và chứng minh các định lý Stokes và Gauss trong không gian. Chương 16 viết $P \, dx + Q \, dy$ thành một dạng vi phân bậc 1, các trường đóng của chương này thành các dạng đóng, và các trường bảo toàn thành các dạng khớp. Một tập về giải tích phức dùng tích phân đường trong mặt phẳng phức, và số vòng quấn cho nguyên lý acgumen và định lý thặng dư. Trong tô pô, số vòng quấn là bậc của một ánh xạ từ đường tròn vào chính nó, và nó cho thấy trong mặt phẳng bỏ đi một điểm, có những vòng lặp không thể co về một điểm.

## Sách khác

[@fulton1995, Part I] xây dựng một giáo trình nhập môn tô pô dựa trên tích phân đường và số vòng quấn của các tập phẳng, và dùng chúng để chứng minh định lý cơ bản của đại số và định lý đường cong Jordan. [@spivak1965, Chapter 4] chứng minh bổ đề Poincaré cho các dạng mọi bậc trên các tập hình sao, bằng cùng tích phân dọc theo các đoạn thẳng. [@munkres1991, Chapter 6] và [@hubbard2015, Chapter 6] xem tích phân đường là tích phân của các dạng trên đường cong và chứng minh bổ đề theo cùng cách. Mathlib có tích phân đường của một dạng bậc $1$ dọc theo một đường đi dưới tên `curveIntegral`, và đạo hàm của một tích phân theo một tham số dưới tên `hasFDerivAt_integral_of_dominated_of_fderiv_le` [@mathlib2026].
