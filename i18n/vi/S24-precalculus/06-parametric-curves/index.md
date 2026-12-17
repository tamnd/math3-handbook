---
title: "Những đường cong vẽ theo thời gian: phương trình tham số"
source: content/S24-precalculus/06-parametric-curves/index.md
source_hash: "cc4aa8bf"
translator: agent
reviewed_by: ""
---

Một chiếc xe đạp chạy trên một con đường thẳng vào ban đêm, và một miếng phản quang nhỏ được gắn trên vành bánh trước của nó. Một chiếc máy ảnh đặt trên chân máy giữ màn trập mở khi chiếc xe đạp đi qua. Bánh xe có bán kính 0.35 mét. Miếng phản quang vẽ nên hình gì trên bức ảnh? Các điểm nó chạm mặt đường cách nhau bao xa, và nó lên cao đến đâu? Khi chiếc xe đạp chạy với tốc độ đều, miếng phản quang có chuyển động với tốc độ đều không?

::: figure fig:pmc-opening {fig=s24-pmc-opening width=0.95}
Một bánh xe bán kính 1 lăn sang phải không trượt, được vẽ sau khi nó đã quay được một phần tư vòng, nửa vòng, ba phần tư vòng và một vòng trọn. Miếng phản quang trên vành bắt đầu ở điểm thấp nhất và vẽ nên một vòm, rộng $2\pi$ và cao 2.
:::

@fig:pmc-opening vẽ quỹ đạo đó. Nó không phải là đồ thị của hàm nào trong mười hai hàm số của @sec:twelve-functions, và nó cũng không phải là một đường cônic. Tuy vậy, nó dễ mô tả nếu ta nói miếng phản quang ở đâu tại mỗi thời điểm. Tâm bánh xe chuyển động dọc theo một đường thẳng, miếng phản quang quay quanh tâm, và vị trí tại thời điểm $t$ là tổng của hai chuyển động đó. Đường cong này là một đường xicloit. Chương này mô tả các đường cong theo cách đó, bằng hai tọa độ đều là hàm số của một số $t$. Nhiều đường cong không có phương trình $y = f(x)$ trở nên đơn giản ở dạng này, và chuyển động dọc theo đường cong có một tốc độ mà ta tính được. Ở cuối chương, ta trả lời cả ba câu hỏi. Câu trả lời cuối cùng là một bất ngờ: điểm cao nhất của bánh xe chuyển động nhanh gấp đôi chiếc xe đạp, còn điểm thấp nhất thì hoàn toàn không chuyển động.

::: note {for=teachers}
@sec:pmc-motion định nghĩa đường cong tham số là một cặp hàm số của $t$, vẽ một đường như vậy từ một bảng giá trị, và nhấn mạnh rằng một đường cong không chỉ là quỹ đạo của nó. @sec:pmc-eliminate biến phương trình tham số thành một phương trình theo $x$ và $y$, và chỉ ra việc này có thể làm mất thông tin về phần nào của đường cong được vạch ra. @sec:pmc-cycloid thiết lập đường xicloit từ điều kiện lăn không trượt và xét các điểm ở bên trong và bên ngoài vành bánh. @sec:pmc-lissajous nghiên cứu các đường cong $x = \sin(at + \varphi)$, $y = \sin(bt)$ và giải thích khi nào chúng khép kín. @sec:pmc-speed tính vận tốc bằng cách thu nhỏ bước thời gian, cho đường tròn, quả bóng được ném và bánh xe lăn, mà không dùng từ đạo hàm. Các lỗi thường gặp là coi $t$ như một góc trên hình vẽ, quên miền giá trị của $x$ và $y$ sau khi khử $t$, và tính theo độ trong khi điều kiện lăn không trượt cần radian. Phần mềm vẽ đồ thị có vẽ được đường cong tham số giúp ích rất nhiều trong chương này.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. vẽ một đường cong cho bởi $x = f(t)$, $y = g(t)$ từ một bảng giá trị, cùng với hướng của nó, và tìm các thời điểm nó đi qua một điểm cho trước;
2. khử tham số để tìm một phương trình theo $x$ và $y$, và chỉ ra phần nào của đường cong đó được vạch ra;
3. viết phương trình tham số cho đường thẳng, đoạn thẳng, đường tròn và đường elip, và thiết lập đường xicloit $x = r(t - \sin t)$, $y = r(1 - \cos t)$;
4. xác định khi nào một đường Lissajous khép kín, và đọc tỉ số của hai tần số của nó từ hình vẽ;
5. tìm vectơ vận tốc và tốc độ của một điểm chuyển động từ các bước thời gian thu nhỏ dần, cho một đường tròn, một quả bóng được ném và một bánh xe lăn.

## Kiến thức cần có

Từ S9 bạn cần [[speed|vận tốc]] và [[average-speed|vận tốc trung bình]]. Từ S15 bạn cần [[quadratic-function|hàm số bậc hai]] và parabol của nó. Từ S19 bạn cần [[radian|radian]], [[unit-circle|đường tròn đơn vị]], [[trigonometric-function|sin và côsin của một số thực]], [[pythagorean-identity|hằng đẳng thức Pythagore]], [[addition-formulas|các công thức cộng]], [[double-angle-formulas|các công thức nhân đôi]], [[periodic-function|các hàm số tuần hoàn]] và @prop:rad-arc-sector về độ dài của một cung. Từ S23 bạn cần [[position-vector|vectơ vị trí]] và [[parametric-equations|phương trình tham số]] của một đường thẳng. Từ sách này bạn cần $\frac{\sin x}{x}$ ở gần 0 từ @thm:nfo-sinc, và đường elip và đường hypebol của @sec:con-ellipse và @sec:con-hyperbola.
