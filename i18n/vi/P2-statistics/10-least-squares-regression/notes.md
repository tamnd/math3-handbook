---
title: Ghi chú
source: content/P2-statistics/10-least-squares-regression/notes.md
source_hash: "a54bafce"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1805, Adrien-Marie Legendre công bố phương pháp bình phương tối thiểu trong một phụ lục dài chín trang của một cuốn sách về quỹ đạo của sao chổi [@legendre1805]. Ông nhận xét rằng trung bình cộng và trọng tâm là những trường hợp riêng. Năm 1809, Carl Friedrich Gauss đưa ra một lý do xác suất cho phương pháp này, và nói rằng ông đã dùng nó từ năm 1795, điều này mở đầu một cuộc tranh chấp về quyền ưu tiên [@gauss1809; @stigler1981]. Cuốn lịch sử của Stephen Stigler kể lại câu chuyện của phương pháp và việc nó được đón nhận ra sao [@stigler1986].

Francis Galton tìm ra hiệu ứng hồi quy qua chiều cao của 928 người con đã trưởng thành của 205 cặp cha mẹ, mỗi cặp được đại diện bằng chiều cao trung bình của cha và mẹ: “the height-deviate of the offspring is, on the average, two-thirds of the height-deviate of its mid-parentage”, tức độ lệch chiều cao của con cái trung bình bằng hai phần ba độ lệch chiều cao trung bình của cha mẹ [@galton1886]. Ông gọi nó là sự hồi quy về mức tầm thường, và chữ hồi quy ở lại với phương pháp.

Các phép chẩn đoán của @sec:ols-diagnostics ra đời từ những năm 1970. Năm 1973, Francis Anscombe công bố bốn tập dữ liệu của ông để chỉ ra rằng một phép khớp cần được vẽ ra [@anscombe1973]. Năm 1977, R. Dennis Cook đưa ra khoảng cách của ông, như một thước đo dựa trên các ellipsoid tin cậy cho phần đóng góp của mỗi điểm vào ước lượng bình phương tối thiểu [@cook1977]. Năm 1978, David Hoaglin và Roy Welsch nghiên cứu ma trận mũ, và ghi công John Tukey đã đặt tên cho nó [@hoaglin1978].

Năm 1970, Arthur Hoerl và Robert Kennard đề xuất hồi quy ridge: cộng những đại lượng dương nhỏ vào đường chéo của $X^{\mathsf T}X$ [@hoerl1970]. Họ chọn lượng cộng thêm bằng một đồ thị của các ước lượng theo $\lambda$, mà họ gọi là vết ridge. Năm 1974, Mervyn Stone mô tả kiểm định chéo như một cách vừa để chọn một bộ dự báo vừa để đánh giá nó [@stone1974]. Năm 1958, Alston Householder đưa ra phép tam giác hóa bằng các phép phản xạ [@householder1958]. Năm 1965, Gene Golub dùng nó để giải các bài toán bình phương tối thiểu mà không cần hệ phương trình chuẩn [@golub1965b].

## Đi tiếp từ đây

Chương 11 viết phân tích phương sai như một hồi quy trên các cột chỉ thị, và so sánh hai mô hình lồng nhau bằng một kiểm định $F$. Chương 12 chứng minh rằng $\hat{\boldsymbol{\beta}}$ là ước lượng tuyến tính không chệch tốt nhất, phát triển bình phương tối thiểu tổng quát cho các sai số tương quan, và dẫn ra kiểm định $F$ của một giả thuyết tuyến tính từ định lý Cochran. Chương đó tính các phép khớp bằng gói của chương này. Hồi quy với số cột nhiều hơn số hàng, nơi bình phương tối thiểu thất bại và cần đến các số hạng phạt như ridge, thuộc về thống kê nhiều chiều.

## Đọc thêm

Freedman, Pisani và Purves (2007) đọc các biểu đồ phân tán và các đường hồi quy với nhiều lời cảnh báo về dự báo và nguyên nhân [@freedman2007]. Golub và Van Loan (2013) cùng Trefethen và Bau (1997) trình bày QR, SVD và tính điều kiện của các bài toán bình phương tối thiểu [@golubvanloan2013; @trefethenbau1997]. Efron và Hastie (2016) đặt hồi quy ridge và kiểm định chéo vào bối cảnh tính toán hiện đại [@efron2016]. Wasserman (2004) trình bày nội dung của chương này trong một chương [@wasserman2004].

## Lean

Chứng minh của @thm:ols-estimator-formula dùng sự kiện phép chiếu trực giao cực tiểu hóa khoảng cách đến một không gian con. Mathlib phát biểu điều này là `Submodule.norm_eq_iInf_iff_real_inner_eq_zero`, và điều kiện về hạng $\operatorname{rank}(X^{\mathsf T}X) = \operatorname{rank} X$ là `Matrix.rank_transpose_mul_self`. Với @prop:ols-hat-properties, $H^2 = H$ là vị từ `IsIdempotentElem`, và bước về vết là `Matrix.trace_mul_comm`. Mathlib định nghĩa hiệp phương sai của hai biến ngẫu nhiên thực là `ProbabilityTheory.covariance`; dạng ma trận của @thm:ols-moments cần một lớp bọc theo từng phần tử. Một mô-đun Lean `Math3/P2/Ch10LeastSquares.lean` sẽ chứng minh các kết quả này, cùng với @thm:ols-normal-inference, @thm:ols-loocv-shortcut và @thm:ols-ridge-mse, những kết quả chưa có bản tương ứng trong Mathlib.
