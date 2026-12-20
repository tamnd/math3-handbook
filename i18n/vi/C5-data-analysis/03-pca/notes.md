---
title: Ghi chú
source: content/C5-data-analysis/03-pca/notes.md
source_hash: "3ed7a906"
translator: agent
reviewed_by: ""
---

## Lịch sử

K. Pearson khớp các đường thẳng và mặt phẳng gần nhất với các điểm năm 1901 [@pearson1901], và H. Hotelling dẫn ra các thành phần chính từ ma trận hiệp phương sai năm 1933 [@hotelling1933]. C. Eckart và G. Young chứng minh xấp xỉ hạng thấp hơn tốt nhất trong chuẩn Frobenius năm 1936 [@eckart1936]. J. von Neumann đặc trưng các chuẩn bất biến unita bằng các hàm cỡ đối xứng năm 1937 [@vonneumann1937]. K. Fan tìm ra dạng cực đại của các tổng trị riêng [@fan1951], và L. Mirsky mở rộng định lý của Eckart và Young cho mọi chuẩn bất biến unita năm 1960 [@mirsky1960].

Các quy tắc chọn số thành phần đến từ tâm lý học. H. Kaiser đề xuất quy tắc của ông năm 1960 [@kaiser1960], J. Horn đề xuất phân tích song song năm 1965 [@horn1965], và R. Cattell đặt tên cho biểu đồ scree năm 1966 [@cattell1966]. C. Davis và W. Kahan chứng minh định lý sin theta năm 1970 [@davis1970], và B. Efron đưa ra bootstrap năm 1979 [@efron1979].

I. Schoenberg đặc trưng các ma trận khoảng cách Euclid năm 1935 [@schoenberg1935], và G. Young cùng A. Householder đưa ra phép thử với ma trận quy tâm kép năm 1938 [@younghouseholder1938]. W. Torgerson biến nó thành một phương pháp của tâm lý học năm 1952 [@torgerson1952]. J. Gower chỉ ra năm 1966 rằng nó cho các thành phần chính khi các khoảng cách đến từ các điểm, và ông đặt tên cho nó là phân tích tọa độ chính [@gower1966]. K. Gabriel đưa ra biểu đồ kép năm 1971 [@gabriel1971]. M. Tipping và C. Bishop đưa ra mô hình xác suất năm 1999 [@tipping1999]. Cuốn sách của I. Jolliffe là tài liệu chuẩn về toàn bộ chủ đề này [@jolliffe2002].

## Đi tiếp từ đây

Chương 4 của tập này dùng các hướng chính để đọc hồi quy ridge như phép co rút dọc theo chúng. Chương 12 hoàn thiện một ma trận hạng thấp từ một vài phần tử của nó, với chuẩn hạt nhân của @cor:eym-nuclear làm thay thế lồi cho hạng. Chương đó cũng tách một ma trận dữ liệu thành một phần hạng thấp và một phần thưa gồm các sai số thô. C4, Chương 12, nghiên cứu các bài toán không lồi lành tính của @sec:eym-choose một cách tổng quát. Tập C12 Toán học của học máy đưa các thành phần chính đi xa hơn, chẳng hạn với các nhân, và C30 Phân tích dữ liệu tôpô gặp lại phép co giãn cổ điển.

## Sách khác

I. Jolliffe [@jolliffe2002] trình bày sâu về các thành phần chính, với nhiều ví dụ ứng dụng, và I. Jolliffe cùng J. Cadima [@jolliffe2016] cho một bài tổng quan hiện đại ngắn. T. Hastie, R. Tibshirani và J. Friedman [@hastie2009, Chapter 14] xét các thành phần chính, phép co giãn đa chiều và phân tích thành phần độc lập cùng nhau. R. Horn và C. Johnson [@hornjohnson2013] chứng minh định lý của von Neumann về các chuẩn bất biến unita. G. Stewart [@stewart1993] kể lịch sử ban đầu của SVD và của định lý xấp xỉ của Schmidt, Eckart và Young.
