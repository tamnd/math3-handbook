---
title: "Kiểm định hạng và kiểm định hoán vị"
source: content/P2-statistics/08-rank-permutation-tests/index.md
source_hash: "6f325f91"
translator: agent
reviewed_by: ""
---

Sara có 8 cây đậu. Cô chọn ngẫu nhiên 4 cây để bón một loại phân mới. Sau ba tuần, chiều cao tính bằng centimét là 31, 32, 30, 28 với các cây được bón phân và 24, 22, 25, 29 với các cây còn lại. Trung bình các cây được bón phân cao hơn 5.25 cm. Phân bón là nguyên nhân, hay nhóm được bón phân tình cờ nhận được các cây lớn hơn?

Một kiểm định $t$ sẽ trả lời bằng một mô hình: hai mẫu chuẩn có phương sai bằng nhau. Tám giá trị không thể xác nhận một mô hình như vậy. Chính lựa chọn ngẫu nhiên của Sara cho một câu trả lời khác. Nếu phân bón không có tác dụng, mỗi cây sẽ đạt cùng một chiều cao dù ở nhóm nào, và lần rút của cô làm cho mỗi cách trong $\binom{8}{4} = 70$ cách chia 8 chiều cao đều có khả năng như nhau. @fig:perm-opening tính hiệu hai trung bình cho mọi cách chia. Chỉ 2 trong 70 cách chia cho hiệu từ 5.25 trở lên, nên xác suất có một cách chia cực đoan như của cô là $\frac{2}{70} = 0.029$. Không có phân phối chuẩn nào tham gia vào phép tính.

::: figure fig:perm-opening {fig=p2-perm-opening width=0.82}
(a) 8 chiều cao của Sara, các cây được bón phân tô đặc và các cây còn lại để rỗng. (b) Hiệu hai trung bình cho cả 70 cách chia 8 chiều cao thành hai nhóm 4 cây, dưới dạng biểu đồ tần số ghép nhóm. Hai cách chia có hiệu từ 5.25 trở lên, cách chia quan sát được và một cách chia khác, được tô đậm.
:::

Chương này xây dựng các kiểm định loại này. Mức của chúng đúng với mọi phân phối liên tục, và chúng cần một giả thiết: một tính đối xứng của dữ liệu dưới giả thuyết. Chương bắt đầu với các biến hoán đổi được và phân phối đều của các hạng của chúng. Sau đó chương trình bày các kiểm định hạng cổ điển, kiểm định dấu, kiểm định hạng có dấu và kiểm định tổng hạng, cùng với các phân phối chính xác dưới giả thuyết không và các ước lượng của chúng. Kiểm định hoán vị giữ nguyên các giá trị dữ liệu, và ta chứng minh rằng phiên bản chính xác và phiên bản Monte Carlo của nó đều đạt mức của chúng. Tiếp theo là các kiểm định cho nhiều nhóm và cho tính độc lập, kiểm định Kolmogorov-Smirnov cho cả một phân phối, và một thước đo cái giá của các kiểm định này khi dữ liệu là chuẩn.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích tính hoán đổi được và chứng minh rằng các hạng của một mẫu liên tục i.i.d. có phân phối đều;
- thực hiện kiểm định dấu, kiểm định hạng có dấu và kiểm định tổng hạng, với các phân phối chính xác dưới giả thuyết không và các xấp xỉ chuẩn, và tính các khoảng tương ứng cùng ước lượng Hodges-Lehmann;
- thực hiện các kiểm định hoán vị chính xác và Monte Carlo và chứng minh rằng chúng đạt mức của chúng;
- dùng kiểm định Kruskal-Wallis, các hệ số tương quan hạng của Spearman và Kendall, và kiểm định Kolmogorov-Smirnov;
- so sánh các kiểm định qua hiệu quả tương đối tiệm cận và qua lực mô phỏng;
- tính các phân phối chính xác dưới giả thuyết không bằng quy hoạch động trong Go.

## Kiến thức cần có

Từ P1, bạn cần các phân phối nhị thức và siêu bội (@def:binomial, @def:hypergeometric, @prop:normal-approximation-binomial), hàm sinh (@def:pgf, @thm:pgf-sum-independent), hàm phân vị (@def:quantile-function), các ước lượng Monte Carlo (@def:monte-carlo-estimator, @thm:monte-carlo-error) và khoảng cách Kolmogorov-Smirnov (@prop:sim-ks-free). Từ Chương 1, bạn cần các thống kê thứ tự, hàm phân phối thực nghiệm và định lý Glivenko-Cantelli (@def:desc-order-statistics, @def:desc-ecdf, @thm:desc-glivenko-cantelli). Từ Chương 2, bạn cần định lý Slutsky (@thm:sdist-slutsky), từ Chương 5 là độ phủ và khoảng Welch (@def:cint-coverage, @prop:cint-welch), và từ Chương 9 là bootstrap tham số và mức của một kiểm định Monte Carlo (@def:boot-parametric, @prop:boot-test-level). Từ Chương 6, bạn cần ngôn ngữ của kiểm định: giả thuyết, thống kê kiểm định, giá trị p, mức và lực (@def:hyt-hypotheses, @def:hyt-test, @def:hyt-p-value, @def:hyt-size, @def:hyt-power-function), kiểm định ngẫu nhiên hóa (@def:hyt-randomized) và các kiểm định $t$ (@prop:hyt-t-test, @prop:hyt-two-sample).
