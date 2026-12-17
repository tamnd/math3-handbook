---
title: "Hàm số nào khớp? Mô hình từ dữ liệu và từ định luật"
source: content/S24-precalculus/11-fitting-models/index.md
source_hash: "584edb66"
translator: agent
reviewed_by: ""
---

Năm 1600 các nhà thiên văn biết sáu hành tinh. Với mỗi hành tinh, họ biết khoảng cách trung bình $a$ của nó đến Mặt Trời, đo với khoảng cách của Trái Đất làm đơn vị, và thời gian $T$ của một vòng quỹ đạo tính bằng năm. Sao Thủy có $a = 0.387$ và $T = 0.241$, Sao Hỏa có $a = 1.524$ và $T = 1.881$, Sao Mộc có $a = 5.203$ và $T = 11.862$, và Sao Thổ có $a = 9.537$ và $T = 29.457$. Sao Thổ ở xa gấp 9.5 lần Trái Đất, nhưng một năm của nó dài gấp 29.5 lần. Có quy luật nào liên hệ $T$ với $a$ không? Johannes Kepler đã tìm kiếm một quy luật như thế trong nhiều năm.

::: figure fig:fit-opening {fig=s24-fit-opening width=0.85}
Sáu hành tinh được biết năm 1600, với khoảng cách $a$ đến Mặt Trời tính theo đơn vị khoảng cách của Trái Đất trên trục ngang, và chu kỳ $T$ tính bằng năm trên trục dọc. Các điểm nằm trên một đường cong uốn lên trên. Đó là hàm số nào?
:::

@fig:fit-opening thể hiện sáu điểm. Chúng nằm trên một đường cong trơn, nhưng một parabol, một hàm mũ và nhiều hàm số khác cũng uốn lên trên. Chương này nói về việc chọn một hàm số cho dữ liệu hay cho một tình huống. Ta học cách đọc họ hàm của một mô hình từ một bảng: từ các hiệu của nó, từ các tỉ số của nó, và từ hai loại đồ thị với thang lôgarit biến họ hàm đúng thành một đường thẳng. Sau đó ta xây dựng mô hình từ định luật thay vì từ dữ liệu, và ta đo xem một mô hình khớp tốt đến đâu. Trong @sec:fit-power-laws, các hành tinh để lộ quy luật của chúng.

::: note {for=teachers}
Từ @sec:fit-differences đến @sec:fit-power-laws, ta đọc họ hàm của một mô hình từ một bảng: hiệu cho đường thẳng và parabol, tỉ số và đồ thị nửa lôgarit cho hàm mũ, và đồ thị log-log cho mô hình lũy thừa. @sec:fit-laws xây dựng mô hình từ định luật và kiểm tra đơn vị của chúng, còn @sec:fit-residuals đánh giá một sự khớp bằng phần dư và trình bày ý tưởng của phương pháp bình phương nhỏ nhất. Học sinh hay lấy hiệu của một bảng có các bước không bằng nhau, hay lấy lôgarit của một nhiệt độ thay vì phần nhiệt độ vượt quá nhiệt độ phòng. Các em cũng hay tin vào một mô hình ở rất xa ngoài vùng dữ liệu của nó. Một bảng tính giúp tiết kiệm thời gian, nhưng học sinh nên tự tay tính một bảng của mỗi loại.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. quyết định từ các hiệu của một bảng có bước đều xem một mô hình tuyến tính hay bậc hai có khớp không, và tìm mô hình đó;
2. quyết định từ các tỉ số xem một mô hình hàm mũ có khớp không, vẽ một đồ thị nửa lôgarit, và đọc từ đường thẳng của nó hệ số tăng trưởng, giá trị ban đầu và thời gian nhân đôi hay chu kỳ bán rã;
3. vẽ một đồ thị log-log, nhận ra một mô hình lũy thừa như một đường thẳng trong đó, và đọc số mũ từ hệ số góc;
4. xây dựng một mô hình từ một mô tả hay một định luật, kiểm tra đơn vị của nó, và chọn giữa các mô hình tuyến tính, bậc hai, hàm mũ, lũy thừa, tuần hoàn và logistic;
5. tính phần dư, tự tay vẽ một đường thẳng khớp đi qua điểm trung bình, đọc một đồ thị phần dư, giải thích mối nguy của phép ngoại suy, và nói rõ bình phương nhỏ nhất nghĩa là gì.

## Kiến thức cần có

Từ S9 bạn cần [[proportional-relationship|quan hệ tỉ lệ thuận]] và [[inverse-proportion|tỉ lệ nghịch]]. Từ S14 bạn cần [[slope-of-line|hệ số góc]] của một đường thẳng, [[scatter-plot|biểu đồ phân tán]], [[trend-line|đường xu hướng]] với đường thẳng của hai nhóm @prop:trd-groups, và [[linear-model|mô hình tuyến tính]]. Từ S15 bạn cần [[quadratic-function|hàm số bậc hai]]. Từ S18 bạn cần [[exponential-model|mô hình hàm mũ]], [[logarithm|lôgarit]] với các quy tắc @thm:logl-product và @thm:logl-power, [[doubling-time|thời gian nhân đôi]], [[half-life|chu kỳ bán rã]], [[semi-log-graph|đồ thị nửa lôgarit]] và [[logarithmic-scale|thang lôgarit]]. Từ S19 bạn cần [[sinusoid|hàm sin tổng quát]] với [[amplitude|biên độ]] và chu kỳ của nó. Từ S20 bạn cần [[difference-sequence|dãy hiệu]], [[second-differences|hiệu bậc hai]] với @thm:npt-second, và [[geometric-sequence|cấp số nhân]]. Từ cuốn sách này bạn cần mười hai hàm số của @sec:twelve-functions, hàm logistic @def:twf-logistic, và các quỹ đạo của Kepler từ @sec:fdx-orbits.
