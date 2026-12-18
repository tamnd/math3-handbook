---
title: Ghi chú
source: content/C3-numerical-linear-algebra/02-backward-stability/notes.md
source_hash: "88df9ad3"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Wilkinson đã biến phân tích sai số ngược thành công cụ tiêu chuẩn của đại số tuyến tính số. Bài báo của ông về phép nghịch đảo ma trận [@wilkinson1961] chỉ ra rằng phép khử có chọn trụ giải một hệ gần đó. Cuốn sách năm 1963 của ông [@wilkinson1963] làm điều tương tự cho các phép toán cơ bản, với mô hình @eq:bks-model và các cận mà @lem:bks-gamma-rules thu thập. W. Givens đã dùng ý tưởng về một sai số ngược cho các bài toán giá trị riêng vài năm trước đó, nhưng chính Wilkinson đã biến nó thành một phương pháp.

W. Oettli và W. Prager đã hỏi khi nào một nghiệm xấp xỉ tương thích với dữ liệu chỉ được biết tới các dung sai cho trước, và tìm ra @thm:bks-oettli-prager [@oettli1964]. J. Rigal và J. Gaches trả lời câu hỏi theo chuẩn ba năm sau đó [@rigal1967]. Cả hai bài báo được viết cho dữ liệu có sai số đo. Việc dùng chúng làm phép kiểm tra cho các nghiệm tính được đến sau.

B. Welford đã đưa ra phép cập nhật của ông cho phương sai trong một ghi chú ngắn [@welford1962]. T. Chan, G. Golub và R. LeVeque đã so sánh các thuật toán cho phương sai, định nghĩa số điều kiện @eq:bks-variance-kappa và khuyên dùng thuật toán hai lượt có hiệu chỉnh [@chan1983]. V. Strassen công bố phương pháp của ông năm 1969 [@strassen1969]. Phân tích sai số của nó đến sau, từ R. Brent và W. Miller cùng những người khác, và @prop:bks-strassen là dạng trong sách của Higham.

Chuẩn IEEE năm 1985, với W. Kahan là kiến trúc sư chính, đã cố định các định dạng nhị phân và phép làm tròn đến số gần nhất với trường hợp hòa thì về số chẵn. Bản sửa đổi năm 2008 của nó thêm FMA và định dạng độ chính xác nửa, và phiên bản năm 2019 là phiên bản hiện hành [@ieee2019]. Bfloat16 đến từ phần cứng học máy. N. Higham và T. Mary đã chứng minh các cận xác suất của @prop:bks-probabilistic [@highammary2019]. Làm tròn ngẫu nhiên có từ những năm 1950. Việc huấn luyện mạng nơron trong độ chính xác thấp đã làm sống lại sự quan tâm tới nó, và M. Connolly, N. Higham và T. Mary đã đưa ra phân tích sai số xác suất của nó [@connollyhighammary2021].

## Đi tiếp từ đây

Chương 3 áp dụng các công cụ của chương này cho phép khử Gauss: sai số ngược của LU phụ thuộc vào hệ số tăng trưởng, và tinh chỉnh lặp với độ chính xác hỗn hợp làm giảm sai số ngược theo thành phần, như @fig:bks-oettli-prager cho thấy. Chương 4 chứng minh rằng QR Householder là ổn định ngược theo nghĩa chuẩn, còn phương pháp phương trình chuẩn thì không. Các Chương 6 và 7 đo sai số ngược của các giá trị riêng bằng phần dư, như trong @exr:bks-eigen-backward.

Các phương pháp lặp của các Chương 9 tới 13 dừng khi một sai số ngược nhỏ. Phép kiểm tra $\lVert r \rVert \le \mathrm{tol} \, (\lVert A \rVert \, \lVert x \rVert + \lVert b \rVert)$ chính là @thm:bks-rigal-gaches dưới một dạng khác. Các cận sai số chạy cùng phép tính quay lại trong các ước lượng sai số của các bộ giải lặp.

## Sách khác

N. Higham [@higham2002, Chapters 1 to 4, 7 and 8] là nguồn tiêu chuẩn cho chương này: mô hình, các hằng số $\gamma_n$, tổng và tích trong, sai số ngược của hệ tuyến tính và hệ tam giác. Chương 23 trong sách của ông bàn về phương pháp Strassen. G. Golub và C. Van Loan [@golubvanloan2013, Chapter 2] trình bày mô hình dấu phẩy động và sai số của tích ma trận ở dạng ngắn gọn. L. Trefethen và D. Bau [@trefethenbau1997, Lectures 13 to 15 and 17] định nghĩa tính ổn định và tính ổn định ngược với ký hiệu $O(\epsilon_{\text{machine}})$, và Bài giảng 17 chứng minh tính ổn định ngược của phép thế ngược.
