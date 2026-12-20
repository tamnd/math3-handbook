---
title: "Ghi chú"
source: content/C5-data-analysis/02-linear-models/notes.md
source_hash: "2f9cd05f"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. M. Legendre công bố phương pháp bình phương tối thiểu năm 1805, trong một phụ lục về quỹ đạo của sao chổi [@legendre1805]. C. F. Gauss cho nó một cơ sở xác suất năm 1809, với sai số có phân phối chuẩn, và nói rằng ông đã dùng nó từ năm 1795 [@gauss1809]. Cả hai giải hệ phương trình chuẩn bằng phép khử, và đó là phương pháp được dùng trong 150 năm cho đến các phép phản xạ của Householder năm 1958 [@householder1958] và phương pháp QR của Golub năm 1965 [@golub1965b].

Spline đi vào hồi quy qua lý thuyết xấp xỉ. Công thức truy hồi của @eq:linm-cox-de-boor được M. G. Cox [@cox1972] và C. de Boor [@deboor1972] tìm ra độc lập với nhau năm 1972, và công trình của de Boor đã biến B-spline thành cơ sở chuẩn để tính toán với spline [@deboor1978]. Đồng nhất thức của Marsden trong @exr:linm-bases-same có từ năm 1970 [@marsden1970].

P. J. Huber đặt nền móng cho thống kê vững với bài báo năm 1964 [@huber1964]. Ông tìm ước lượng vị trí tốt nhất trong trường hợp xấu nhất ở gần mô hình chuẩn, và tìm được $\rho_c$ (@exr:linm-huber). F. R. Hampel định nghĩa điểm sụp đổ trong luận án năm 1968 và trong một bài báo năm 1971 [@hampel1971], và năm 1984 P. J. Rousseeuw đề xuất các ước lượng trung vị bình phương tối thiểu và bình phương tối thiểu cắt tỉa, có điểm sụp đổ gần $1/2$ trong hồi quy [@rousseeuw1984].

R. Koenker và G. Bassett định nghĩa các phân vị hồi quy năm 1978 [@koenker1978]. Phương pháp độ lệch tuyệt đối nhỏ nhất thì cũ hơn: năm 1757 R. J. Boscovich đã dùng nó để khớp một đường thẳng với các phép đo hình dạng của Trái Đất [@stigler1986].

Dữ liệu là dữ liệu của Chương 1. J. R. Quinlan dùng chúng năm 1993 để kiểm tra các phương pháp dự báo mức tiết kiệm nhiên liệu [@quinlan1993].

## Đi tiếp từ đây

Chương 3 tìm các hướng có phương sai lớn nhất của các biến dự báo (@sec:eym-svd). Chương 4 thêm các số hạng phạt vào bình phương tối thiểu: hồi quy ridge, và lasso, mà nghiệm của nó nằm ở các góc giống như các phân vị hồi quy. Chương 6 chọn giữa các mô hình, chẳng hạn bậc của một đa thức hay số nút, bằng kiểm định chéo. Chương 8 điền sáu giá trị mã lực bị thiếu bằng EM, và Chương 11 thay một khai triển cơ sở bằng một nhân, có thể dùng vô hạn hàm cơ sở.

## Sách khác

Hastie, Tibshirani và Friedman [@hastie2009] trình bày khai triển cơ sở, spline và làm trơn với nhiều ví dụ. Seber và Lee [@seber2003] trình bày đầy đủ lý thuyết của mô hình tuyến tính, cùng với các phép chẩn đoán. Huber [@huber1981] là cuốn kinh điển về thống kê vững, và de Boor [@deboor2001] là cuốn kinh điển về tính toán với spline.
