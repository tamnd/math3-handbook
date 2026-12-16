---
title: "Phân tích phương sai"
source: content/P2-statistics/11-analysis-of-variance/index.md
source_hash: "8d48d55d"
translator: agent
reviewed_by: ""
---

Lan thử bốn loại phân bón trên một cánh đồng gồm 20 thửa. Mỗi loại phân được bón cho 5 thửa chọn ngẫu nhiên, và cô cân sản lượng thu hoạch của từng thửa theo kilôgam. @fig:anova-opening cho thấy dữ liệu của cô. Bốn trung bình nhóm khác nhau: 21, 25, 22 và 26 kg. Nhưng các thửa trong cùng một nhóm cũng khác nhau vài kilôgam. Các khác biệt giữa các trung bình có lớn hơn mức mà độ phân tán trong các nhóm có thể tạo ra một cách ngẫu nhiên không?

::: figure fig:anova-opening {fig=p2-anova-opening width=1}
Sản lượng của Lan, tính bằng kg, với các loại phân A đến D, mỗi loại 5 thửa. Các vạch ngắn là các trung bình nhóm, và đường nét đứt là trung bình chung 23.5. Với thửa được đánh dấu của nhóm D, độ lệch $29 - 23.5 = 5.5$ tách thành phần $26 - 23.5 = 2.5$ giữa các nhóm và phần $29 - 26 = 3$ trong nhóm.
:::

Chương 6 so sánh hai trung bình bằng một kiểm định $t$. Với bốn nhóm thì có sáu cặp, và sáu kiểm định ở mức 0.05 bác bỏ một giả thuyết đúng thường xuyên hơn nhiều so với 5 phần trăm số lần. Phân tích phương sai trả lời câu hỏi bằng một kiểm định duy nhất. Nó tách sự biến thiên của dữ liệu thành một phần giữa các nhóm và một phần trong các nhóm, rồi so sánh hai phần bằng phân phối $F$ của Chương 2. Cùng cách tách đó, với nhiều phần hơn, xử lý được hai nhân tố cùng lúc và các thiết kế có khối.

Chương này trước hết xây dựng mô hình một nhân tố, phép phân tích các tổng bình phương và kiểm định $F$, với một chứng minh bằng các phép chiếu trực giao. Sau đó nó tính kỳ vọng của mỗi bình phương trung bình, điều giải thích lực của kiểm định. Các tương phản và ba phương pháp so sánh bội cho biết những trung bình nào khác nhau. Tiếp theo là các bố trí hai nhân tố và các khối, rồi việc kiểm tra các giả định, và cuối cùng là phân tích phương sai như một phép hồi quy trên các cột chỉ thị.

## Mục tiêu

Sau chương này, bạn có thể:

- viết mô hình một nhân tố, tách tổng bình phương toàn phần thành phần giữa các nhóm và phần trong nhóm, và điền một bảng ANOVA;
- chứng minh rằng thống kê $F$ có phân phối $F(k - 1, N - k)$ dưới giả thuyết không, và tính các bình phương trung bình dưới giả thuyết đối;
- ước lượng các tương phản, và đưa ra các khoảng đồng thời theo các phương pháp Bonferroni, Tukey và Scheffé;
- phân tích một bố trí hai nhân tố cân bằng có tương tác và một thiết kế khối ngẫu nhiên;
- kiểm tra các giả định bằng phần dư, và xem phân tích phương sai như một phép so sánh hai mô hình tuyến tính lồng nhau.

## Kiến thức cần có

Từ Chương 2 bạn cần các phân phối $F$ và $t$ (@def:sdist-f, @def:sdist-t) và phân phối của các hình chiếu của vectơ chuẩn (@thm:sdist-projection-chi-squared, @cor:sdist-independent-projections). Từ Chương 5 bạn cần các khoảng Bonferroni (@prop:cint-bonferroni) và khoảng ghép cặp (@prop:cint-paired). Từ Chương 6 bạn cần các kiểm định, lực và kiểm định $t$ hai mẫu (@def:hyt-power-function, @prop:hyt-two-sample, @def:hyt-fwer). Từ Chương 10 bạn cần mô hình tuyến tính và lý thuyết chuẩn của nó (@def:ols-linear-model, @def:ols-hat-matrix, @thm:ols-normal-inference). Từ A1 bạn cần bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz). Các điểm $t_{k,\alpha}$ và $F_{m,n,\alpha}$ nằm trong các bảng ở cuối tập sách (@sec:p2-tables).
