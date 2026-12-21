---
title: "Ghi chú"
source: content/C5-data-analysis/04-ridge-lasso/notes.md
source_hash: "1f9e0b5c"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. Tikhonov đề xuất số hạng phạt trên bình phương độ dài năm 1963 cho các phương trình tích phân đặt không chỉnh [@tikhonov1963]. A. Hoerl và R. Kennard đưa nó vào hồi quy năm 1970 dưới tên hồi quy ridge [@hoerl1970]. Mục tiêu của họ là sự bất ổn định của bình phương tối thiểu khi các cột tương quan, và họ chỉ ra rằng luôn có một $\lambda > 0$ cho sai số bình phương trung bình nhỏ hơn bình phương tối thiểu, đó là kết quả của @thm:ols-ridge-mse.

R. Tibshirani đưa ra lasso năm 1996, như bình phương tối thiểu dưới một cận trên chuẩn 1 [@tibshirani1996]. Tên gọi này là viết tắt của least absolute shrinkage and selection operator (toán tử co rút và chọn lọc theo giá trị tuyệt đối nhỏ nhất). Ông giải nó như một quy hoạch toàn phương, cách này chậm khi có nhiều cột. Năm 2004 B. Efron, T. Hastie, I. Johnstone và R. Tibshirani đưa ra hồi quy góc nhỏ nhất [@efron2004]. Với cải biên của @alg:rgl-lars, phương pháp này tính toàn bộ đường đi với chi phí cỡ một phép khớp bình phương tối thiểu. Họ cũng chỉ ra rằng đường đi là tuyến tính từng khúc.

P. Tseng chứng minh năm 2001 rằng hạ theo tọa độ tuần hoàn hội tụ với các hàm mục tiêu có phần không trơn là một tổng theo các tọa độ [@tseng2001]. J. Friedman, T. Hastie và R. Tibshirani xây dựng tiếp trên kết quả đó năm 2010 [@friedman2010]. Phương pháp của họ dùng khởi động ấm, một tập hoạt động và các quy tắc sàng lọc, và nó trở thành cách tiêu chuẩn để khớp lasso, lưới đàn hồi và các phiên bản của chúng cho các mô hình tuyến tính tổng quát.

H. Zou và T. Hastie đề xuất lưới đàn hồi năm 2005 cho các nhóm cột tương quan [@zou2005]. H. Zou, T. Hastie và R. Tibshirani chỉ ra năm 2007 rằng số hệ số khác không là một giá trị ước lượng không chệch của số bậc tự do của lasso [@zou2007]. R. J. Tibshirani chứng minh năm 2013 rằng phép khớp của lasso là duy nhất, và ông đưa ra các điều kiện để các hệ số là duy nhất [@tibshirani2013].

Lý thuyết khôi phục phát triển trong cùng những năm đó. P. Zhao và B. Yu phát biểu điều kiện không biểu diễn được năm 2006 [@zhao2006]. M. Wainwright tìm ra ngưỡng sắc cho các ma trận thiết kế Gauss năm 2009 [@wainwright2009]. Cùng năm đó P. Bickel, Y. Ritov và A. Tsybakov đưa ra điều kiện giá trị riêng hạn chế và chứng minh tốc độ nhanh [@bickel2009]. Công trình liên quan về cảm biến nén của E. Candès, J. Romberg, T. Tao và D. Donoho nghiên cứu cùng bài toán đó khi không có nhiễu.

## Đi tiếp từ đây

Chương 5 về phân loại khớp hồi quy logistic. Các số hạng phạt của chương này cũng áp dụng được ở đó, và hạ theo tọa độ khớp chúng với một bước bình phương tối thiểu có trọng số bên trong. Chương 6 về chọn mô hình trình bày kiểm định chéo, phương pháp chọn $\lambda$ mà không cần một tập kiểm tra riêng. Nó thay cho tập kiểm tra của @sec:rgl-choose, tập chỉ được dùng một lần. Chương 12 về hoàn thiện ma trận dùng chuẩn hạt nhân của một ma trận, tức tổng các giá trị kỳ dị của nó, ở vị trí của chuẩn 1 của một vectơ. Khi đó ngưỡng mềm tác động lên các giá trị kỳ dị, và cùng những ý tưởng về một vectơ hệ số thật thưa và về một điều kiện hạn chế trên ma trận thiết kế quay trở lại.

Các phương pháp gradient gần kề của C4 giải tất cả các bài toán này trong một khuôn khổ chung, với ngưỡng mềm là bước gần kề.

## Sách khác

T. Hastie, R. Tibshirani và J. Friedman [@hastie2009] trình bày hồi quy ridge, lasso, hồi quy góc nhỏ nhất và lưới đàn hồi trong chương về co rút của họ, với nhiều ví dụ dữ liệu. M. Wainwright [@wainwright2019] chứng minh các tốc độ chậm và nhanh, điều kiện giá trị riêng hạn chế và khôi phục giá trong một chương về các mô hình tuyến tính thưa, với đầy đủ các hằng số.
