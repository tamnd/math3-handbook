---
title: "Ghi chú"
source: content/C1-numerical-analysis/07-direct-methods/notes.md
source_hash: "dde8b344"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phép khử có từ lâu trước ma trận, và Gauss đã dùng nó trong công trình về bình phương tối thiểu của ông; lịch sử này được kể trong phần ghi chú của Chương 9 sách Higham [@higham2002]. Câu hỏi của chương này, phép khử làm gì với các sai số làm tròn, nảy sinh cùng những máy tính điện tử đầu tiên. Năm 1947, J. von Neumann và H. H. Goldstine [@vonneumanngoldstine1947] đưa ra một phép phân tích sai số dài cho việc nghịch đảo các ma trận xác định dương, trong đó số điều kiện xuất hiện theo nghĩa hiện đại của nó. Năm 1948, A. M. Turing [@turing1948] viết phép khử thành phép phân tích một ma trận thành các nhân tử tam giác và nghiên cứu các sai số của nó. Các phép phân tích này chặn trực tiếp sai số của kết quả, và các cận của chúng là bi quan đối với các hệ lớn.

J. H. Wilkinson đã thay đổi cách nhìn này. Bài báo năm 1961 của ông [@wilkinson1961] đưa ra phép phân tích sai số ngược của phép khử, với hệ số tăng trưởng, cận $2^{n - 1}$ cho chọn trụ một phần và cận nhỏ hơn nhiều cho chọn trụ toàn phần. Cuốn sách năm 1963 của ông [@wilkinson1963] biến phép phân tích ngược thành phương pháp tiêu chuẩn. C. B. Moler [@moler1967] phân tích phép tinh chỉnh lặp vào năm 1967. Các hệ thức truy hồi cho hệ ba đường chéo được đặt theo tên nhà vật lý L. H. Thomas.

Phép khử thưa bắt đầu trong quy hoạch tuyến tính và trong các mạng điện. H. M. Markowitz [@markowitz1957] chọn các phần tử trụ để giảm phần lấp đầy vào năm 1957, S. Parter [@parter1961] mô tả phép khử trên đồ thị của một ma trận vào năm 1961, và W. F. Tinney và J. W. Walker [@tinneywalker1967] dùng thứ tự bậc nhỏ nhất vào năm 1967. Về bình phương tối thiểu, G. Golub [@golub1965b] đề xuất QR Householder vào năm 1965, và P. Läuchli [@lauchli1961] đã chỉ ra từ năm 1961 cách hệ phương trình chuẩn làm mất thông tin trong ma trận.

## Đi tiếp từ đây

Chương 8 giải các hệ thưa mà phần lấp đầy của @sec:dls-sparse quá lớn, bằng các phương pháp chỉ nhân với $A$. Chương 9 tính giá trị riêng bằng phân tích QR, và Chương 12 giải một hệ tuyến tính với ma trận Jacobi ở mỗi bước của một phương pháp ẩn, thường là một hệ băng. Tập C3, Đại số tuyến tính số, trình bày đầy đủ: các thuật toán theo khối, ước lượng số điều kiện, phép phân tích sai số của QR và của SVD, và các bộ giải trực tiếp cho ma trận thưa với phép chia lồng nhau.

## Sách khác

Sách của Higham [@higham2002] là tài liệu tham khảo cho các sai số làm tròn của mọi thuật toán trong chương này, với chứng minh của các cận mà ta chỉ trích dẫn. Trefethen và Bau [@trefethenbau1997] trình bày LU, Cholesky, bình phương tối thiểu và tính ổn định trong các bài giảng ngắn. Golub và Van Loan [@golubvanloan2013] đưa ra các thuật toán ở dạng khối, với các hệ băng, hệ thưa và hệ có cấu trúc. Björck [@bjorck1996] là tài liệu tham khảo chuẩn về bình phương tối thiểu.
