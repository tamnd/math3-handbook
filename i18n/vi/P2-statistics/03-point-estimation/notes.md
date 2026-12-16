---
title: Ghi chú
source: content/P2-statistics/03-point-estimation/notes.md
source_hash: "c0f37ec8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Pearson đưa ra phương pháp mômen năm 1894, trong một bài báo về việc tách một đường cong tần số thành hai thành phần chuẩn [@pearson1894]. Dữ liệu của ông là các số đo của loài cua ở vịnh Naples. Ông cân bằng năm mômen, đưa bài toán về một phương trình bậc 9, tìm được hai nghiệm chấp nhận được, và chọn giữa chúng bằng mômen thứ sáu. Améndola, Faugère và Sturmfels xem lại phép tính này bằng đại số hiện đại, và họ gọi bài báo đó là bài báo đầu tiên của thống kê đại số [@amendola2016].

R. A. Fisher đặt ra ngôn ngữ của chương này năm 1922, trong một bài báo dài về nền tảng của thống kê lý thuyết [@fisher1922]. Ông nêu ba tiêu chuẩn của ước lượng: tính vững, tính hiệu quả và tính đủ. Tính vững của ông khác với của ta (@pit:pest-fisher-consistency).

Định lý Rao-Blackwell xuất hiện trong một bài báo của C. R. Rao năm 1945 và trong một bài báo của David Blackwell năm 1947 [@rao2008; @blackwell1947]. Tên bài báo của Blackwell, “Conditional expectation and unbiased sequential estimation”, gọi tên công cụ. Năm 1950 Erich Lehmann và Henry Scheffé đưa ra các thống kê đầy đủ, chứng minh định lý mang tên họ, và gọi kết quả trước đó là định lý Rao-Blackwell [@lehmann1950; @rao2008].

Bài toán số sê-ri có một ứng dụng nổi tiếng. Trong Chiến tranh thế giới thứ hai, Richard Ruggles, Henry Brodie và các đồng nghiệp ở London ước lượng sản lượng lốp xe, xe tăng và các thiết bị khác của Đức từ số sê-ri trên những món đồ thu được [@ruggles1947]. Sau chiến tranh các giá trị ước lượng được so sánh với hồ sơ của Đức, và chúng gần đúng hơn các ước tính của tình báo thông thường [@simon2023].

## Đi tiếp từ đây

Chương 4 xây dựng công thức tổng quát thứ hai, hợp lý cực đại, và cận Cramér-Rao cho phương sai của một ước lượng không chệch. Chương 5 biến các ước lượng và sai số chuẩn của chúng thành khoảng tin cậy. Chương 7 đưa ra các ước lượng Bayes, và Chương 9 ước lượng độ chệch và phương sai bằng lấy mẫu lại. P7 xét tổng quát tính đủ, tính đầy đủ, tính chấp nhận được và các ước lượng minimax. Ở đó, với một trung bình chuẩn trong ba chiều trở lên, một ước lượng co thắng trung bình mẫu tại mọi tham số. P15 và học máy dựa trên sự đánh đổi giữa độ chệch và phương sai của @thm:pest-bias-variance: chính quy hóa chấp nhận một chút độ chệch để giảm phương sai.

## Đọc thêm

Lehmann và Casella (1998) là tài liệu tham khảo chuẩn cho ước lượng điểm [@lehmann1998]. Wasserman (2004) trình bày nội dung chương này trong vài mục ngắn [@wasserman2004]. Blitzstein và Hwang (2019) đưa ra nhiều bài tập về độ chệch và sai số bình phương trung bình [@blitzstein2019], và Grimmett và Stirzaker (2020) đưa ra phần xác suất đằng sau chúng [@grimmett2020].

## Lean

Mathlib có các thành phần cho những định lý đầu tiên nhưng chưa có tính đủ. @thm:pest-bias-variance suy ra từ `ProbabilityTheory.variance_eq_sub` áp dụng cho $T - g(\theta)$, cùng với `ProbabilityTheory.variance_sub_const`. @thm:pest-rao-blackwell dựa trên công thức phương sai toàn phần, `ProbabilityTheory.integral_condVar_add_variance_condExp`, với σ-đại số của $T$. Sai số bình phương trung bình là rủi ro `ProbabilityTheory.avgRisk` của `Mathlib/Probability/Decision/Risk/Defs.lean` với hàm tổn thất bình phương và khối lượng điểm tại $\theta$; cùng tệp đó định nghĩa `bayesRisk` và `minimaxRisk`. @def:pest-estimator, @thm:pest-factorization, @thm:pest-lehmann-scheffe và @def:pest-exponential-family chưa có trong Mathlib, và mô-đun `Math3/P2/Ch03PointEstimation.lean` sẽ phát biểu chúng.
