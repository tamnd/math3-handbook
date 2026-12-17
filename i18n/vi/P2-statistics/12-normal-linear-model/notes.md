---
title: "Ghi chú"
source: content/P2-statistics/12-normal-linear-model/notes.md
source_hash: e5ff7b42
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss đưa ra hai lý do cho bình phương tối thiểu. Năm 1809 ông giả định các sai số có phân phối chuẩn và tìm các giá trị có xác suất lớn nhất [@gauss1809]. Trong công trình năm 1821 và 1823, ông chỉ giả định các sai số không tương quan có cùng phương sai, và chứng minh rằng bình phương tối thiểu cho các ước lượng tuyến tính không chệch có phương sai nhỏ nhất [@gauss1995]. Jerzy Neyman gọi kết quả này là định lý Markoff vào năm 1934 [@neyman1934]. Robin Plackett so sánh hai tác giả vào năm 1949 và thấy rằng Markov chưa đi xa hơn Gauss [@plackett1949]. Cái tên Gauss-Markov, một sự dung hòa, về sau trở thành chuẩn [@miller2026g].

Alexander Aitken mở rộng định lý cho các quan sát tương quan vào năm 1936, và viết nó bằng ma trận [@aitken1936]. Plackett chứng minh các định lý chính của bình phương tối thiểu dưới dạng ma trận vào năm 1950, cùng các công thức cập nhật ước lượng khi thêm quan sát [@plackett1950].

Fisher tách các tổng bình phương trong phân tích phương sai trong cuốn sách năm 1925 của ông [@fisher1925]. William Cochran đưa ra lý do tổng quát vào năm 1934, dưới dạng một định lý về các dạng toàn phương của các biến chuẩn, với ứng dụng vào phân tích hiệp phương sai [@cochran1934]. Holbrook Working và Harold Hotelling đưa ra dải tin cậy cho cả một đường hồi quy vào năm 1929 [@working1929]. Henry Scheffé đưa ra các khoảng đồng thời cho mọi tương phản vào năm 1953 [@scheffe1953]. Halbert White chứng minh vào năm 1980 rằng ước lượng sandwich vững khi các phương sai sai số không bằng nhau [@white1980].

## Đi tiếp từ đây

Chương 11 đã dùng kiểm định $F$, mà chương này chứng minh ở dạng tổng quát, cho các thí nghiệm được thiết kế với một hay nhiều nhân tố, và đã so sánh các trung bình nhóm bằng các tương phản. Trong P7 Thống kê toán học, lý thuyết mẫu lớn của @prop:nlm-large-sample được chứng minh, và ước lượng sandwich quay lại cho các mô hình tuyến tính tổng quát hóa và cho các phương trình ước lượng. P15 Thống kê nhiều chiều xét hồi quy khi $p$ gần $n$ hoặc lớn hơn, nơi các định lý của chương này không còn đúng.

## Đọc thêm

Seber và Lee (2003) trình bày đầy đủ về mô hình tuyến tính, với các dạng toàn phương, kiểm định các giả thuyết tuyến tính và các khoảng đồng thời [@seber2003]. Rao (1973) xét các hàm ước lượng được và định lý Gauss-Markov trong Chương 4, trong một bối cảnh tổng quát cho phép thiết kế có hạng thấp hơn [@rao1973]. Lehmann và Casella (1998) đặt bình phương tối thiểu vào lý thuyết ước lượng không chệch [@lehmann1998]. Bản dịch của Stewart (1995) cho công trình của Gauss cho phép bạn đọc chứng minh gốc của định lý [@gauss1995].

## Lean

Một mô-đun Lean `Math3/P2/Ch12NormalLinearModel.lean` sẽ phát biểu mô hình bằng phân phối Gauss thực của Mathlib `ProbabilityTheory.gaussianReal` cho mỗi tọa độ. Thứ tự trên các ma trận hiệp phương sai trong @thm:nlm-gauss-markov là `Matrix.PosSemidef` của hiệu, và điều kiện về $V$ trong @thm:nlm-aitken là `Matrix.PosDef`. Các điều kiện $A^2 = A$ của @thm:nlm-idempotent-chi-squared và @thm:nlm-cochran là vị từ `IsIdempotentElem`, và bước về hạng dùng `Matrix.trace_mul_comm`. Năm định lý của chương, và các phân phối không trung tâm của @def:nlm-noncentral-chi-squared, sẽ là mới trong một mô-đun như vậy.
