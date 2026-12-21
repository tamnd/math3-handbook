---
title: "Ghi chú"
source: content/C5-data-analysis/06-model-selection/notes.md
source_hash: "1e201795"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1974, M. Stone biến kiểm định chéo thành một phương pháp, vừa để chọn một bộ dự đoán vừa để đánh giá nó [@stone1974]. C. Mallows đã dùng thống kê $C_p$ của ông từ những năm 1960 để so sánh các tập con biến hồi quy, và ông công bố bản trình bày của mình về nó năm 1973 [@mallows1973].

Năm 1974, H. Akaike suy ra tiêu chuẩn của ông từ độ phân kỳ Kullback-Leibler, như một ước lượng của log hợp lý kỳ vọng của một mô hình khớp trên dữ liệu mới [@akaike1974]. Năm 1978, G. Schwarz suy ra BIC như các số hạng chính của một nghiệm Bayes cho mẫu lớn, với một số hạng phạt tăng theo $\log n$ [@schwarz1978].

Năm 1979, P. Craven và G. Wahba đưa ra kiểm định chéo tổng quát hóa để chọn trọng số của một spline làm trơn, và chứng minh rằng nó gần với trọng số tốt nhất khi mẫu lớn [@craven1979]. Cùng năm đó, G. Golub, M. Heath và G. Wahba dùng nó cho hồi quy ridge và chỉ ra rằng nó là sai số bỏ một sau một phép quay dữ liệu [@golub1979].

B. Efron đưa ra bootstrap năm 1979 [@efron1979]. Năm 1983 ông áp dụng nó cho tỉ lệ sai của một quy tắc dự đoán và đề xuất bộ ước lượng .632 [@efron1983]. Ông viết độ lạc quan thành một tổng các hiệp phương sai năm 1986 [@efron1986], và năm 2004 ông so sánh các số hạng phạt hiệp phương sai này với kiểm định chéo [@efron2004b]. Cùng với R. Tibshirani, ông đề xuất bộ ước lượng .632+ năm 1997 [@efron1997].

Năm 2002, C. Ambroise và G. McLachlan chỉ ra rằng các tỉ lệ sai đã công bố của các bộ phân loại trên dữ liệu biểu hiện gen là quá nhỏ, vì các gen đã được chọn trên mọi mẫu mô trước kiểm định chéo [@ambroise2002].

## Đi tiếp từ đây

Chương 8 về mô hình hỗn hợp chọn số thành phần bằng BIC. Một mô hình hỗn hợp có quá nhiều thành phần nằm trên biên của mô hình lớn hơn, nơi các điều kiện chính quy của @thm:msel-bic-consistent không thỏa mãn, nên định lý không bao quát cách dùng đó. Hồi quy ridge hạch trong Chương 11 là một bộ làm trơn tuyến tính, nên @thm:msel-smoother-loocv và GCV áp dụng được cho nó. Chương 12 giữ lại một số phần tử đã quan sát của một ma trận để chọn trọng số của chuẩn hạt nhân.

Với bài toán phân loại của Chương 5, các ý tưởng đó vẫn đúng với tỉ lệ sai làm mất mát.

## Sách khác

T. Hastie, R. Tibshirani và J. Friedman trình bày mọi phương pháp của chương này trong chương về đánh giá và chọn mô hình của họ [@hastie2009]. Họ cũng đưa ra một ví dụ về việc chọn trên nhiễu giống như ví dụ của @sec:msel-pitfalls.
