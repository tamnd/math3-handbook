---
title: Ghi chú
source: content/A1-linear-algebra/02-systems/notes.md
source_hash: "12dc9803"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ghi chép cổ nhất được biết về phép khử nằm ở chương 8 của *Nine Chapters on the Mathematical Art*, một tuyển tập bài toán kèm phương pháp giải của Trung Quốc, được biên soạn khoảng hai nghìn năm trước. Bài toán thóc ở đầu chương lấy từ đó. Phương pháp của sách, *fangcheng*, viết các hệ số của một hệ thành các cột que tính trên một bàn tính và khử các phần tử bằng cách nhân chéo rồi trừ nguyên cả cột, chính là phép khử không dùng phân số của @ex:nine-chapters. Phương pháp này cũng xử lý số âm, với các quy tắc cộng và trừ chúng, từ rất lâu trước khi những số như vậy được chấp nhận ở châu Âu [@hart2011, Chapter 1].

Ở châu Âu, quy tắc sách giáo khoa khử lần lượt từng ẩn xuất hiện trong các bài giảng về đại số của Isaac Newton (1707), được in thành *Arithmetica Universalis*, rồi lan rộng qua các sách giáo khoa thế kỷ mười tám [@grcar2011]. Carl Friedrich Gauss (1809) dùng phép khử để giải hệ phương trình chuẩn của phương pháp bình phương tối thiểu khi ông tính quỹ đạo các hành tinh, và ông đưa ra một cách ký hiệu cho phép khử mà các nhà thiên văn và trắc địa đã dùng theo [@grcar2011]. Grcar lần theo con đường để phương pháp này mang tên Gauss vào giữa thế kỷ hai mươi, trong giới những người đầu tiên dùng máy tính điện tử [@grcar2011]. Biến thể khử cả phía trên lẫn phía dưới phần tử trụ được đặt theo tên Wilhelm Jordan (1888), một nhà trắc địa đã mô tả nó trong một cuốn sổ tay đo đạc; Althoen và McLaughlin phát hiện rằng B.-I. Clasen đã công bố cùng phương pháp đó trong cùng năm [@althoen1987].

Gustav Kirchhoff (1845) phát biểu các định luật về dòng điện của @sec:networks khi còn là sinh viên [@kirchhoff1845]. David Hilbert (1894) nghiên cứu ma trận nay mang tên ông trong một bài báo về đa thức Legendre [@hilbert1894]; việc dùng nó làm phép thử cho các chương trình máy tính đến muộn hơn nhiều [@higham2002, Chapter 28]. Chứng minh của @thm:rref-unique bằng quy nạp theo số cột lấy từ một ghi chú dài một trang của Thomas Yuster (1984) [@yuster1984]. Việc phân tích sai số làm tròn của phép khử, cho thấy vì sao chọn trụ một phần hiệu quả trong thực tế, là một thành tựu chính của giải tích số trong những năm 1950 và 1960; Trefethen và Bau trình bày ngắn gọn về điều này [@trefethenbau1997, Lecture 22].

## Đi tiếp từ đây

Chương 3 viết mỗi phép biến đổi hàng thành phép nhân với một ma trận và biến phép khử thành phân tích $A = LU$. Chương 4 gọi tập nghiệm của $A\mathbf{x} = \mathbf{0}$ là không gian null. Chương 5 chứng minh rằng các nghiệm đặc biệt là một cơ sở của nó. Chương 6 biến @thm:rank-nullity thành định lý hạng và số khuyết cho mọi ánh xạ tuyến tính. Các điều kiện tương đương cho một ma trận vuông ở cuối @sec:homogeneous phát triển thành danh sách dài các điều kiện cho một ma trận khả nghịch ở Chương 3 và Chương 7.

Phép khử vẫn là cách máy tính giải các hệ có ma trận đầy: các thủ tục của thư viện LAPACK, mà phần lớn phần mềm khoa học gọi đến, dùng phép khử có chọn trụ một phần, sắp xếp theo khối để các con số nằm lại trong bộ nhớ nhanh. Các hệ lớn có ma trận thưa, chẳng hạn các hệ sinh ra khi mô phỏng chất lỏng hay kết cấu, được giải bằng phép khử giữ lại các số không hoặc bằng các phương pháp lặp, chủ đề của tập C3 Đại số tuyến tính số. Phép khử có chọn trụ một phần có thể mất nhiều chữ số trên một ma trận gặp trong thực tế hay không, trong khi trường hợp xấu nhất của nó mất hết mọi chữ số: câu hỏi này đến nay vẫn chưa được giải thích đầy đủ. Trefethen và Bau bàn về những gì đã biết [@trefethenbau1997, Lecture 22].

Trong thư viện Lean đi kèm cuốn sách này, rút gọn hàng là một hàm tính toán được, và các định lý của @sec:row-reduction được chứng minh cho chính hàm đó. Mô-đun này nối hạng của cuốn sách, tức số phần tử trụ, với hạng mà Mathlib định nghĩa qua số chiều.

## Sách khác

Strang [@strang2023, Chapter 2] xây dựng phép khử với hình ảnh theo cột và phân tích $A = LU$ ngay từ đầu, với nhiều hình vẽ. Hefferon [@hefferon2020, Chapter One, Section I] chứng minh cẩn thận các sự kiện của chương này, với một chứng minh khác cho tính duy nhất của dạng rút gọn, và sách của ông được đọc miễn phí. Trefethen và Bau [@trefethenbau1997, Lectures 20 to 22] đếm số phép tính của phép khử và giải thích tính ổn định của nó cho người đọc đã học xong tập này. Hart [@hart2011] kể đầy đủ câu chuyện về bàn tính, kèm bản dịch các bài toán của *Nine Chapters*.
