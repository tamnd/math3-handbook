---
title: Đi tiếp từ đây
source: content/C5-data-analysis/99-back/02-c5-where-next.md
source_hash: "b1285010"
translator: agent
reviewed_by: ""
---

## C12 Toán học của học máy

Cuốn sách này kiểm tra mọi khẳng định về dự đoán trên dữ liệu mà mô hình khớp chưa thấy. C12 hỏi khi nào một chứng minh có thể thay cho phép kiểm tra ấy, với các bộ phân loại của Chương 5 và việc chọn mô hình ở Chương 6. Nó chặn sai số của một bộ phân loại trên dữ liệu mới bằng sai số của nó trên dữ liệu huấn luyện cộng với một số hạng theo cỡ mẫu và độ phong phú của lớp. Cột mốc của nó là định lý cơ bản của học PAC: một lớp bộ phân loại học được từ một mẫu hữu hạn khi và chỉ khi chiều VC của nó hữu hạn. C12 đi tiếp đến độ phức tạp Rademacher, lề, các không gian Hilbert hạt nhân tái sinh của Chương 11, tính ổn định, nơi hạng phạt ridge của Chương 4 giải thích vì sao một phương pháp tổng quát hóa được, boosting và mạng nơ-ron. Ngoài cuốn sách này, C12 cần P8 Xác suất nhiều chiều.

## C30 Phân tích dữ liệu tôpô

Các Chương 7 và 9 tìm các nhóm, vốn là những hình dạng đơn giản nhất trong dữ liệu. Các điểm được lấy mẫu gần một đường tròn tạo thành một nhóm có một vòng mà không phép phân cụm nào thấy được. C30 đo hình dạng như thế bằng đồng điều bền vững. Nó dựng một phức trên dữ liệu ở mọi thang đo và ghi lại khi mỗi thành phần, vòng hay khoảng rỗng sinh ra và mất đi, trong một mã vạch. Ở chiều $0$, mã vạch chính là phân cụm liên kết đơn: các thành phần mất đi tại độ dài các cạnh của cây khung nhỏ nhất ở Mục 7.5. Cột mốc của C30 là định lý đẳng cự: khoảng cách đan xen giữa hai môđun bền vững bằng khoảng cách nút cổ chai giữa các mã vạch của chúng. Vậy một thay đổi nhỏ trong dữ liệu chỉ làm mã vạch thay đổi một lượng nhỏ. Ngoài cuốn sách này, C30 cần G5 Tôpô đại số và P3 Lý thuyết xác suất.

## C26 Đại số tuyến tính số ngẫu nhiên

Chương 10 giải bài toán bình phương tối thiểu trên một bản phác, và Mục 10.7 đọc SVD ngẫu nhiên của C3 như một phép chiếu ngẫu nhiên. C26 biến các bản phác thành công cụ chính cho các ma trận lớn. Cột mốc của nó là cận của Halko, Martinsson và Tropp cho bộ tìm miền giá trị ngẫu nhiên. Với một bản phác Gauss và một vài cột thêm, sai số kỳ vọng của nó nằm trong phạm vi một thừa số nhỏ của sai số tốt nhất ở hạng $k$. C26 cũng dựng các phép nhúng thưa, tiền điều kiện hóa bài toán bình phương tối thiểu bằng một bản phác, và ước lượng vết của một ma trận từ các tích của nó với các vectơ. Xấp xỉ Nyström của nó nén các ma trận Gram của Chương 11. C26 cần C3 Đại số tuyến tính số và P8 Xác suất nhiều chiều.

## P3 Lý thuyết xác suất

Các chứng minh của Chương 10 dựa trên các cận cho đuôi của một tổng các biến độc lập. P3 xây dựng xác suất trên độ đo và đặt các cận này vào đúng vị trí. Mục 8.5 của nó chứng minh định lý Cramér, tốc độ mũ chính xác của các đuôi như thế. Cận khi bình phương ở Mục 10.3 có số mũ nhỏ hơn, $(\varepsilon^2/2 - \varepsilon^3/3)/2$ so với $(\varepsilon - \ln(1 + \varepsilon))/2$, nên đó là một cận trên yếu hơn. Mục 8.6 của nó chứng minh định lý Sanov với entropy tương đối, mà ở Chương 8 là khoảng cách giữa hàm log hợp lý và cận dưới mà EM nâng lên. Mục 10.8 của nó chứng minh bất đẳng thức Azuma và Hoeffding cho các martingale có bước bị chặn. P3 cần P1 Xác suất và N6 Độ đo.

## N7 Giải tích hàm

Chương 11 dựng một không gian Hilbert các hàm từ một hàm nhân. N7 là lý thuyết của những không gian như thế. Chương 2 của nó dựng các phép chiếu trực giao trong một không gian Hilbert từ định lý chiếu của N6, bước nằm sau định lý biểu diễn. Chương 10 của nó chứng minh định lý phổ cho các toán tử compact tự liên hợp, và Mục 10.6 của nó chứng minh định lý Mercer. Một hàm nhân liên tục xác định dương trên một tập compact là một tổng hội tụ đều của các tích những hàm riêng của toán tử tích phân của nó. Tổng này viết ánh xạ đặc trưng của Chương 11 thành một dãy tọa độ, và các thành phần chính nhân xấp xỉ các hàm riêng tại các điểm dữ liệu. N7 cần N6 Độ đo và A2 Đại số tuyến tính nâng cao.

## Sách khác

The Elements of Statistical Learning của Hastie, Tibshirani và Friedman [@hastie2009] trình bày phần lớn các phương pháp của cuốn sách này với nhiều ví dụ hơn, và có miễn phí trên mạng. Foundations of Data Science của Blum, Hopcroft và Kannan [@blumhopcroftkannan2020] trình bày số chiều cao, phép chiếu ngẫu nhiên, SVD và phân cụm từ phía khoa học máy tính. Linear Algebra and Learning from Data của Strang [@strang2019] đặt đại số tuyến tính của Chương 3 và 12 lên hàng đầu. Pattern Recognition and Machine Learning của Bishop [@bishop2006] trình bày các mô hình hỗn hợp, EM và hàm nhân từ phía Bayes. High-Dimensional Statistics của Wainwright [@wainwright2019] chứng minh đầy đủ các tốc độ của lasso, sự tập trung và việc khôi phục các ma trận hạng thấp.
