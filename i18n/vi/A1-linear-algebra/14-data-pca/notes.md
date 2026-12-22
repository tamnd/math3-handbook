---
title: Ghi chú
source: content/A1-linear-algebra/14-data-pca/notes.md
source_hash: "e8c78876"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Pearson đặt ra bài toán của @sec:best-subspace năm 1901, trong một bài báo về các đường thẳng và mặt phẳng khớp gần nhất với các điểm trong không gian [@pearson1901]. Ông muốn có một đường thẳng đối xử với mọi tọa độ như nhau, khác với các đường hồi quy thời đó. Ông tìm ra nó qua các trục của ellipsoid dựng từ các mômen bậc hai của các điểm. Ba mươi năm sau, Harold Hotelling, người làm việc với điểm số của các bài kiểm tra ở trường học, đi tìm các tổ hợp của nhiều biến mang phần lớn phương sai của chúng [@hotelling1933]. Ông gọi chúng là các thành phần chính, làm việc với ma trận hệ số tương quan, và đưa ra một phương pháp lặp để tính chúng, gần với phương pháp lũy thừa của @sec:power-method. Hai bài toán, không gian con gần nhất và phương sai lớn nhất, có cùng một lời giải, như @eq:pca-distance cho thấy.

Năm 1936, trong tập đầu tiên của tạp chí Psychometrika, Carl Eckart và Gale Young chứng minh rằng SVD cắt cụt là xấp xỉ tốt nhất với hạng thấp hơn [@eckart1936]. Mục đích của họ giống như của Hotelling: giải thích một bảng điểm kiểm tra bằng một vài nhân tố. Cũng trong năm đó, Fisher công bố các số đo hoa diên vĩ của Edgar Anderson [@anderson1935] trong một bài báo về phân tích phân biệt [@fisher1936]. Ở đó ông không dùng các thành phần chính; ông dùng nhãn loài để tìm tổ hợp phân tách tốt nhất. Bảng số liệu này trở thành một trong những tập dữ liệu được dùng nhiều nhất trong thống kê và trong học máy, và những lỗi nhỏ lọt vào các bản sao điện tử của nó được ghi lại trong [@bezdek1999].

PCA lan rộng cùng với máy tính. Từ những năm 1970, SVD của dữ liệu đã quy tâm, tính theo một cách ổn định, là con đường chuẩn. Năm 1991, Matthew Turk và Alex Pentland áp dụng PCA cho ảnh khuôn mặt, với mỗi điểm ảnh là một đặc trưng, và dùng các điểm thành phần chính đầu tiên để nhận dạng người [@turk1991]. Các hướng chính của họ, khi vẽ dưới dạng ảnh, chính là các khuôn mặt riêng của @exr:pca-eigenfaces.

## Đi tiếp từ đây

Phần thống kê của PCA thuộc về các tập sách về xác suất và thống kê. Ở đó dữ liệu là một mẫu lấy từ một vectơ ngẫu nhiên, $S$ ước lượng ma trận hiệp phương sai của vectơ đó, và câu hỏi trở thành các hướng tính được cách các hướng thật bao xa. Thừa số $1/(N - 1)$ của @def:sample-covariance có được lý do của nó ở đó.

Tập sách về đại số tuyến tính số xét SVD của các ma trận dữ liệu lớn. Nó trình bày phương pháp của Golub và Kahan, các phương pháp cho ma trận thưa, và các phương pháp ngẫu nhiên hóa của Chương 13 chỉ tính $k$ hướng đầu tiên. Nhiều phương pháp của học máy bắt đầu từ PCA, hoặc thay đổi một trong các phần của nó. PCA hạt nhân thay các tích vô hướng giữa các mẫu bằng một hàm khác, và nhờ đó tìm được một phần cấu trúc cong của @fig:pca-fails. Phương pháp principal component pursuit tách dữ liệu thành một ma trận hạng thấp và một vài sai số lớn, để chống lại các điểm ngoại lai của cùng hình đó. Phân tích nhân tố, một họ hàng đến từ tâm lý học, thêm một sai số riêng cho mỗi đặc trưng.

## Sách khác

Chuyên khảo chuẩn là sách của Jolliffe [@jolliffe2002]. Các chương đầu trình bày các tính chất của thành phần chính, và các chương sau xét việc chọn $k$, các điểm ngoại lai và nhiều ứng dụng. Jolliffe và Cadima viết một bài tổng quan ngắn có thể đọc miễn phí [@jolliffe2016]. Strang trình bày PCA và SVD cùng nhau, cùng với đại số tuyến tính của khoa học dữ liệu xung quanh chúng [@strang2019].
