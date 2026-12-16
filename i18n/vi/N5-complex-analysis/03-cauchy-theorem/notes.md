---
title: Ghi chú
source: content/N5-complex-analysis/03-cauchy-theorem/notes.md
source_hash: "ac40c7d7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Augustin-Louis Cauchy định nghĩa tích phân của một hàm biến phức giữa hai cận phức trong một tiểu luận in năm 1825. Ông chứng tỏ rằng giá trị không thay đổi khi đường đi được di chuyển, miễn là hàm vẫn hữu hạn và liên tục giữa hai đường đi [@cauchy1825]. Trong một ghi chú năm 1846 ông phát biểu định lý cho một đường cong đóng và chứng minh nó từ công thức của định lý Green, công thức mà ông phát biểu không chứng minh [@cauchy1846]. Đó là chứng minh của @prop:cint-green, và nó cần đạo hàm liên tục.

Édouard Goursat bỏ đi điều kiện này. Năm 1900 ông chứng minh định lý cho một hàm có đạo hàm phức tại mỗi điểm, không có điều kiện nào trên đạo hàm, bằng cách cắt miền thành các hình vuông nhỏ [@goursat1900]. Alfred Pringsheim chỉ ra trong tập tiếp theo rằng phép chia nhỏ đơn giản hơn với tam giác [@pringsheim1901], và dạng của ông, với các tam giác lồng nhau, là chứng minh của @thm:cint-goursat trong phần lớn các sách.

Dạng tổng quát @thm:cint-general có nhiều chứng minh. Năm 1971 John Dixon đưa ra một chứng minh dài một trang chỉ dùng công thức tích phân cho đĩa và định lý Liouville [@dixon1971], và Chương 4 theo chứng minh này.

## Đi tiếp từ đây

Chương 4 dùng định lý Cauchy trên đĩa để chứng minh công thức tích phân Cauchy, và từ đó chứng minh @thm:cint-general. Chương 5 khai triển một hàm chỉnh hình trên một hình vành khăn thành chuỗi Laurent. Chương 6 tính các tích phân thực bằng định lý thặng dư, ước lượng theo độ dài và các đường cong lỗ khóa. Nguyên lý acgumen của Chương 7 là chỉ số của đường cong ảnh $f \circ \gamma$ đối với $0$. Chương 10 chứng minh định lý ánh xạ Riemann cho các miền đơn liên.

## Sách khác

[@ahlfors1979, Chapter 4] chứng minh định lý Goursat cho hình chữ nhật và phát biểu định lý Cauchy cho các chu trình với điều kiện về chỉ số, như trong @thm:cint-general. [@steinshakarchi2003, Chapter 2] chứng minh định lý Goursat cho tam giác, rồi định lý Cauchy trên đĩa và trên các miền bao bởi các chu tuyến “đồ chơi”, với đồng luân và tính đơn liên ở Chương 3. [@needham2023, Chapters 7 to 9] giải thích tích phân, chỉ số và sự biến dạng của các đường cong bằng nhiều hình vẽ. [@trefethen2014] phân tích sự hội tụ theo cấp số nhân của công thức hình thang của @alg:cint-trapezoid với các hàm tuần hoàn. Trong Mathlib tích phân trên một đường tròn là `circleIntegral`, và tích phân dọc các đường là `curveIntegral`. @prop:cint-circle-powers là `circleIntegral.integral_sub_zpow_of_ne`. Định lý Goursat cho hình chữ nhật là `Complex.integral_boundary_rect_eq_zero_of_differentiableOn`, và nguyên hàm trên đĩa đến từ `DifferentiableOn.isExactOn_ball` [@mathlib2026].
