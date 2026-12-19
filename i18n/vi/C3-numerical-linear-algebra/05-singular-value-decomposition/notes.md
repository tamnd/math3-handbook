---
title: Ghi chú
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/notes.md
source_hash: "e445b7a9"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. Beltrami và C. Jordan tìm ra SVD vào các năm 1873 và 1874 [@beltrami1873; @jordan1874]. C. Eckart và G. Young chứng minh định lý xấp xỉ cho ma trận năm 1936 [@eckart1936], và L. Mirsky mở rộng nó cho mọi chuẩn bất biến unita năm 1960 [@mirsky1960]. G. Stewart kể lại câu chuyện thời kỳ đầu [@stewart1993].

G. Golub và W. Kahan đưa một ma trận về dạng hai đường chéo năm 1965 [@golub1965]. G. Golub và C. Reinsch công bố bước QR ẩn trên ma trận hai đường chéo năm 1970 [@golub1970]. T. Chan đề xuất tính phân tích QR trước cho các ma trận cao năm 1982 [@chan1982]. J. Demmel và W. Kahan chứng minh độ chính xác tương đối của các giá trị kỳ dị của ma trận hai đường chéo và đưa ra bước không dịch năm 1990 [@demmel1990]. P.-Å. Wedin chặn sự thay đổi của các không gian con kỳ dị [@wedin1972].

A. Tikhonov đưa ra phép chỉnh hóa của ông năm 1963 [@tikhonov1963], và A. Hoerl và R. Kennard mang cùng phương pháp đó vào thống kê dưới tên hồi quy ridge [@hoerl1970]. P. C. Hansen đặt tên cho điều kiện Picard rời rạc [@hansen1990] và đề xuất góc của đường cong L [@hansen1992]. K. Pearson khớp đường thẳng bằng các khoảng cách vuông góc năm 1901 [@pearson1901]. G. Golub và C. Van Loan phân tích bình phương tối thiểu toàn phần bằng SVD năm 1980 [@golubvanloan1980]. N. Halko, P.-G. Martinsson và J. Tropp phân tích SVD ngẫu nhiên [@halko2011].

## Đi tiếp từ đây

Chương 6 suy ra trường hợp Frobenius của định lý Mirsky từ định lý Hoffman-Wielandt. Chương 7 phát triển thuật toán QR, mà bước Golub-Reinsch là một biến thể. Chương 12 dựng LSQR, một phương pháp lặp cho các bài toán bình phương tối thiểu lớn, trên phép đưa về dạng hai đường chéo Golub-Kahan khởi đầu từ $b$. Với các bài toán đặt không chỉnh, số bước đóng vai trò một tham số chỉnh hóa, giống như $\lambda$ ở đây. C26 Đại số tuyến tính số ngẫu nhiên đưa SVD ngẫu nhiên đi xa hơn nhiều.

## Sách khác

G. Golub và C. Van Loan [@golubvanloan2013, Chapter 8] trình bày phép rút gọn Golub-Kahan, thuật toán Golub-Reinsch và SVD Jacobi. P. C. Hansen [@hansen2010] bàn về các bài toán đặt không chỉnh và phép chỉnh hóa với nhiều ví dụ. S. Van Huffel và J. Vandewalle [@vanhuffel1991] trình bày bình phương tối thiểu toàn phần.
