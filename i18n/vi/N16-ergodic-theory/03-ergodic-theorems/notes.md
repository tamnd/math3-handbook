---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/03-ergodic-theorems/notes.md
source_hash: "0f63eb5f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tháng 10 năm 1931, von Neumann nói với Birkhoff rằng các trung bình hội tụ theo trung bình. Birkhoff gửi định lý từng điểm của mình tới tạp chí Proceedings of the National Academy ngày 1 tháng 12, và nó được đăng trong tháng đó [@birkhoff1931]. Bài báo của von Neumann ra tiếp vào tháng 1 năm 1932 [@vonneumann1932a]. Ít lâu sau, Birkhoff và Koopman viết rõ rằng kết quả của von Neumann có trước. Moore kể lại câu chuyện này [@moore2015].

Hopf viết một cuốn sách từ thời kỳ đầu của đề tài này [@hopf1937]. Năm 1954 ông chứng minh định lý cực đại cho các toán tử bảo toàn thứ tự [@hopf1954], và năm 1965 Garsia tìm ra chứng minh ngắn của @thm:bkh-maximal [@garsia1965]. Khinchin chứng minh @thm:bkh-khinchin cho các dòng [@khinchin1934].

Borel nghiên cứu các số chuẩn tắc năm 1909 [@borel1909], khi chưa có định lý ergodic nào. Furstenberg và Kesten xét tích các ma trận ngẫu nhiên năm 1960 [@furstenbergkesten1960]. Định lý năm 1968 của Kingman được làm ra cho một mô hình của một chất lỏng trong một môi trường ngẫu nhiên, và nó chứa định lý của họ [@kingman1968].

Bourgain chứng minh rằng các trung bình $\frac1N \sum_{n<N} f(T^{n^2}x)$ hội tụ hầu khắp nơi với $f \in L^p$ và $p > 1$ [@bourgain1989].

## Đi tiếp đến đâu

Chương 4 thay các trung bình bằng chính các số hạng và hỏi về tính trộn. Chương 6 áp dụng @thm:bkh-birkhoff cho các liên phân số, và Chương 8 định nghĩa entropy bằng @lem:bkh-fekete. Chương 10 cắt một hệ thành các phần ergodic, và Chương 11 nghiên cứu các trung bình trên nhiều lũy thừa của $T$. Định lý Oseledets nằm trong quyển dự kiến N42, và định lý Bourgain thuộc về N37.

Chứng minh của @cor:bkh-strong-law là chứng minh thứ ba trong bộ sách này, sau các Chương 4 và 11 của P3. Bổ đề mặt trời mọc trong Chương 1 của N13 có cùng bức tranh như @fig:bkh-maximal.

## Sách khác

Einsiedler và Ward chứng minh các định lý này trong Chương 2 [@einsiedler2011], còn Petersen trong Chương 2 của cuốn sách của ông [@petersen1983]. Walters cũng chứng minh chúng [@walters1982]. Cuốn sách của Krengel chỉ viết về các định lý ergodic [@krengel1985].

Mathlib có @thm:bkh-von-neumann dưới tên `ContinuousLinearMap.tendsto_birkhoffAverage_orthogonalProjection`, @thm:bkh-maximal dưới tên `setIntegral_support_birkhoffMax_nonneg`, và @lem:bkh-fekete cho các số thực dưới tên `Subadditive.tendsto_lim` [@mathlib2026].
