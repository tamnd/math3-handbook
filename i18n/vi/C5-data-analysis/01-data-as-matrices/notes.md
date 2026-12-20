---
title: Ghi chú
source: content/C5-data-analysis/01-data-as-matrices/notes.md
source_hash: "673cf24a"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. C. Mahalanobis định nghĩa khoảng cách của ông năm 1936 để so sánh các nhóm người qua các số đo hộp sọ và cơ thể của họ, và bài báo của ông có tính đến các tương quan giữa các số đo [@mahalanobis1936]. I. J. Schoenberg tìm ra năm 1935 phép thử cho một ma trận các bình phương khoảng cách Euclid mà Chương 3 chứng minh [@schoenberg1935]. D. B. Rubin định nghĩa dữ liệu thiếu ngẫu nhiên và quan sát ngẫu nhiên năm 1976, và chỉ ra khi nào có thể bỏ qua cơ chế thiếu trong một hàm hợp lý [@rubin1976]. Các tên gọi MCAR và MNAR cho hai cơ chế còn lại được dùng về sau. Cuốn sách năm 1977 của J. W. Tukey đã biến phân tích dữ liệu khám phá thành một chuyên ngành, với các biểu đồ vẽ bằng tay [@tukey1977]. R. Bellman viết về “lời nguyền của số chiều” trong cuốn Dynamic Programming năm 1957 của ông, và cuốn sách năm 1961 của ông về điều khiển thích nghi làm cho cụm từ này được biết đến rộng rãi [@bellman1961].

Các tập dữ liệu có lịch sử riêng của chúng. R. A. Fisher dùng các số đo hoa diên vĩ của E. Anderson năm 1936 để giới thiệu hàm phân biệt tuyến tính của ông [@fisher1936; @anderson1935], và J. C. Bezdek cùng các cộng sự đã liệt kê các lỗi trong những bản sao được lưu hành [@bezdek1999]. K. B. Gorman, T. D. Williams và W. R. Fraser đo các con chim cánh cụt từ năm 2007 đến năm 2009 [@gorman2014]. A. Azzalini và A. W. Bowman phân tích các lần phun của Old Faithful vào tháng 8 năm 1985 [@azzalini1990]. Các loại rượu vang đỏ đến từ P. Cortez và các cộng sự [@cortez2009], và các khối u từ W. N. Street, W. H. Wolberg và O. L. Mangasarian [@street1993]. E. Alpaydin và C. Kaynak thu thập các chữ số [@alpaydin1998], và J. R. Quinlan dùng các chiếc xe của Auto MPG [@quinlan1993]. W. W. Zachary chứng kiến câu lạc bộ karate tách đôi [@zachary1977], và vị trí các thành phố lấy từ GeoNames [@geonames].

## Đi tiếp từ đây

Chương 2 khớp các mô hình tuyến tính cho các chiếc xe, với các cách mã hóa của @sec:dmx-variables. Chương 3 tính các thành phần chính của dữ liệu chuẩn hóa và chứng minh định lý Schoenberg cho phép co giãn đa chiều. Chương 5 phân lớp bằng khoảng cách Mahalanobis và bằng các láng giềng gần nhất, nơi @thm:dmx-distance-concentration quay trở lại. Chương 8 điền các giá trị mã lực bị thiếu bằng EM, và Chương 12 hoàn thiện một ma trận có nhiều lỗ hổng.

## Sách khác

Jolliffe [@jolliffe2002] bàn kỹ về việc chọn giữa ma trận hiệp phương sai và ma trận tương quan cho các thành phần chính. Strang [@strang2019] trình bày ma trận Gram và các ma trận khoảng cách từ phía đại số tuyến tính. Tukey [@tukey1977] vẫn là cuốn sách hay nhất về việc nhìn vào dữ liệu.
