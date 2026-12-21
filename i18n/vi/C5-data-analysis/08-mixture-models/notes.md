---
title: "Ghi chú"
source: content/C5-data-analysis/08-mixture-models/notes.md
source_hash: "e6902647"
translator: agent
reviewed_by: ""
---

## Lịch sử

K. Pearson khớp hỗn hợp đầu tiên của hai đường cong chuẩn vào năm 1894, cho một biểu đồ tần suất bị lệch của 1000 con cua ở Naples do W. F. R. Weldon đo. Ông khớp năm mômen và giải bằng tay một phương trình bậc chín [@pearson1894]. S. Yakowitz và J. Spragins chứng minh vào năm 1968 rằng các hỗn hợp hữu hạn của các phân phối chuẩn là khả định [@yakowitz1968].

A. Dempster, N. Laird và D. Rubin đưa ra dạng tổng quát vào năm 1977, đặt tên cho nó, chứng minh rằng hàm hợp lý không bao giờ giảm, và cho tốc độ hội tụ theo lượng thông tin bị thiếu [@dempster1977]. Chứng minh của họ về sự hội tụ của các tham số có một lỗ hổng. C. F. J. Wu tìm ra lỗ hổng ấy và đưa ra các điều kiện đúng vào năm 1983 [@wu1983]. R. Neal và G. Hinton đọc EM như phép tăng theo tọa độ trên một hàm duy nhất vào năm 1998, điều này biện minh cho các biến thể tăng dần và thưa [@neal1998].

D. Rubin định nghĩa các cơ chế của dữ liệu bị thiếu vào năm 1976 và chỉ ra khi nào có thể bỏ qua cơ chế [@rubin1976]. G. Schwarz rút ra tiêu chuẩn thông tin Bayes vào năm 1978 như một xấp xỉ của xác suất hậu nghiệm của một mô hình [@schwarz1978]. Dữ liệu Old Faithful lấy từ A. Azzalini và A. W. Bowman [@azzalini1990], dữ liệu chim cánh cụt từ K. Gorman, T. Williams và W. Fraser [@gorman2014], và dữ liệu xe từ R. Quinlan [@quinlan1993].

## Đi tiếp từ đây

Tập C12 Toán học của học máy bàn về các mô hình biến ẩn và suy luận biến phân, nơi ELBO của @def:gmm-elbo được cực đại hóa trên một họ các phân phối đơn giản $q$. Chương này bỏ qua các hỗn hợp của phân phối $t$ và các phân phối không chuẩn khác, các hỗn hợp Bayes, các dạng tăng tốc của EM, và dữ liệu thiếu không ngẫu nhiên. Loại cuối cần một mô hình của cơ chế. McLachlan và Peel bàn về ba loại đầu.

## Sách khác

G. McLachlan và D. Peel [@mclachlan2000] bàn sâu về các hỗn hợp hữu hạn, với tính khả định, hàm hợp lý không bị chặn, và việc chọn số thành phần. C. Bishop [@bishop2006, Chapter 9] rút ra EM cho các hỗn hợp Gauss, giới hạn k-means và cách nhìn qua ELBO. T. Hastie, R. Tibshirani và J. Friedman [@hastie2009, Section 8.5] trình bày EM như một phép cực đại hóa trên hai khối biến.
