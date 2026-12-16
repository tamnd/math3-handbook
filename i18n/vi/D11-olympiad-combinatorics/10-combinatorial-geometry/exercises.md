---
title: Bài tập
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/exercises.md
source_hash: "b626c5d3"
translator: agent
reviewed_by: ""
---

::: exercise exr:cgeo-corners-count {level=1}
(a) Chứng minh rằng bao lồi của ba điểm trở lên ở vị trí tổng quát có ít nhất ba đỉnh. (b) Với mỗi $m$ từ 3 đến 8, tìm 8 điểm ở vị trí tổng quát mà bao lồi của chúng có đúng $m$ đỉnh.
:::

::: exercise exr:cgeo-chain-run {level=1}
Chạy @alg:cgeo-hull trên sáu điểm $(0, 0)$, $(2, 3)$, $(3, 1)$, $(5, 4)$, $(6, 0)$, $(1, 6)$. Ghi lại mỗi lần bỏ điểm, cùng điểm gây ra nó, và bao lồi nhận được.
:::

::: exercise exr:cgeo-regions-six {level=1}
Sáu đường thẳng ở vị trí tổng quát. Chúng tạo ra bao nhiêu miền, bao nhiêu miền trong số đó bị chặn, và bao nhiêu miền không bị chặn? Kiểm tra rằng một đường thẳng thứ bảy ở vị trí tổng quát thêm 7 miền, và tìm xem bao nhiêu miền trong số đó bị chặn.
:::

::: exercise exr:cgeo-pick-check {level=1}
Đa giác lưới hình chữ L có các đỉnh $(0, 0)$, $(5, 0)$, $(5, 2)$, $(2, 2)$, $(2, 5)$ và $(0, 5)$. Đếm $B$ và $I$, và kiểm tra @eq:cgeo-pick với diện tích nhận được từ hai hình chữ nhật.
:::

::: exercise exr:cgeo-visible-count {level=1}
Trong 36 điểm $(a, b)$ với $1 \le a, b \le 6$, có bao nhiêu điểm nhìn thấy được từ gốc tọa độ? Liệt kê các điểm bị che với $a = 6$, và với mỗi điểm hãy chỉ ra điểm nhìn thấy được che nó.
:::

::: exercise exr:cgeo-comb-small {level=1}
(a) Chứng minh rằng một người canh có thể trông mọi đa giác có 4 hoặc 5 đỉnh. (b) Vẽ một đa giác có 6 đỉnh cần hai người canh, và giải thích vì sao một người là không đủ.
:::

::: exercise exr:cgeo-convex-count {level=2}
Cho $n \ge 5$ điểm ở vị trí tổng quát. Chứng minh rằng có ít nhất $\binom{n}{5} / (n - 4)$ tập con 4 điểm của chúng ở vị trí lồi. (Dùng @prop:php-klein cho mỗi tập năm điểm, và đếm xem một tập bốn điểm được đếm bao nhiêu lần.)
:::

::: exercise exr:cgeo-two-colour-regions {level=2}
Vẽ hữu hạn đường thẳng trên mặt phẳng, ở vị trí bất kỳ. Chứng minh rằng các miền có thể được tô bằng hai màu sao cho hai miền có một cạnh chung có độ dài dương nhận hai màu khác nhau. (Cho mỗi đường thẳng một hướng, và đếm các đường thẳng có một điểm của miền ở bên trái.)
:::

::: exercise exr:cgeo-halving-count {level=2}
Cho $n$ chẵn, và cho $n$ điểm ở vị trí tổng quát. Một đường thẳng chia đôi là một đường thẳng đi qua hai trong số các điểm với $(n - 2)/2$ điểm ở mỗi phía. Chứng minh rằng mọi điểm nằm trên một đường thẳng chia đôi, và suy ra rằng có ít nhất $n/2$ đường thẳng chia đôi.
:::

::: exercise exr:cgeo-windmill-hull {level=2}
Cho $P$ là một đỉnh của bao lồi của $S$. Bắt đầu một cối xay gió với một đường thẳng qua $P$ có mọi điểm khác của $S$ ở bên phải. (a) Chứng minh rằng đường thẳng không có điểm nào ở bên trái vào mọi thời điểm nó chỉ đi qua một điểm. (b) Chứng minh rằng các tâm quay đúng là các đỉnh của bao lồi. (c) Suy ra rằng điểm bắt đầu này thất bại khi có một điểm của $S$ nằm bên trong bao lồi.
:::

::: exercise exr:cgeo-angles {level=2}
Chứng minh rằng mọi đa giác có ít nhất ba đỉnh mà tại đó góc của nó nhỏ hơn $180°$. Hãy đưa ra hai chứng minh: một chứng minh dùng tổng các góc sau @thm:cgeo-triangulation, và một chứng minh dùng bao lồi của các đỉnh.
:::

::: exercise exr:cgeo-two-ears {level=2}
Một tai của một phép tam giác phân là một tam giác có hai cạnh nằm trên biên của đa giác. Chứng minh rằng mọi phép tam giác phân của một đa giác có $n \ge 4$ đỉnh có ít nhất hai tai. (Đếm các cạnh của đa giác, và xem mỗi tam giác có thể chứa bao nhiêu cạnh.)
:::

::: exercise exr:cgeo-pick-equilateral {level=2}
Chứng minh rằng không có tam giác đều nào có cả ba đỉnh tại các điểm lưới. (So sánh diện tích từ @eq:cgeo-pick với diện tích $\frac{\sqrt{3}}{4} s^2$, trong đó $s^2$ là một số nguyên.)
:::

::: exercise exr:cgeo-isosceles-small {level=2}
Dùng ngôn ngữ của @prop:cgeo-isosceles cho bát giác đều, $m = 4$. (a) Những bộ ba cung nào cho tam giác cân tốt? (b) Tìm một phép chia có 4 tam giác cân tốt dùng một tam giác có các cung $3, 3, 2$. (c) Tìm một phép chia có 4 tam giác cân tốt không dùng tam giác nào như vậy.
:::

::: exercise exr:cgeo-pick-cases {level=2}
Hoàn tất Bước 3 của chứng minh của @thm:cgeo-pick. (a) Chứng minh rằng có một đỉnh của một tam giác lưới $T$ là một đỉnh của hình chữ nhật nhỏ nhất có các cạnh trên các đường lưới chứa $T$. (b) Liệt kê các cách mà $T$ có thể nằm trong hình chữ nhật này. Trong mỗi trường hợp, viết hình chữ nhật thành $T$ cùng với các tam giác vuông có các cạnh góc vuông trên các đường lưới và nhiều nhất một hình chữ nhật nhỏ hơn. (c) Suy ra công thức Pick cho $T$ trong mỗi trường hợp.
:::

::: exercise exr:cgeo-windmill-code {level=2 compute=true}
Dùng hàm `Windmill` của examples/D11/hull. Lấy 100 tập ngẫu nhiên gồm 8 điểm ở vị trí tổng quát. Với mỗi tập và mỗi số đếm $k$ từ 0 đến 7, bắt đầu cối xay gió với $k$ điểm ở bên trái, và ghi lại xem cả 8 điểm có đều là tâm quay trong vòng một vòng quay trọn hay không. Những giá trị nào của $k$ dùng được với mọi tập? Giải thích câu trả lời bằng @lem:cgeo-turn.
:::

::: exercise exr:cgeo-hull-code {level=2 compute=true}
Dùng hàm `Hull` của examples/D11/hull. Lấy $n$ điểm ngẫu nhiên có tọa độ trong $\{0, 1, \dots, 10^6\}$ với $n = 10, 100, 1000, 10\,000, 100\,000$, và tìm số đỉnh trung bình trên 20 tập với mỗi $n$. Giá trị trung bình thay đổi thế nào khi $n$ tăng lên mười lần?
:::

::: exercise exr:cgeo-chain-proof {level=3}
Chứng minh rằng @alg:cgeo-hull đúng với các điểm ở vị trí tổng quát. Dùng quy nạp theo số điểm đã đọc. Chứng minh rằng chuỗi dưới, sau điểm thứ $j$, liệt kê các đỉnh của phần dưới của bao lồi của $j$ điểm đầu tiên, và làm tương tự với chuỗi trên.
:::

::: exercise exr:cgeo-lattice-pentagon {level=3}
Chứng minh rằng mọi ngũ giác lưới lồi đều có một điểm lưới bên trong nó.
:::

::: exercise exr:cgeo-circle-three {level=3}
Cho $2n + 3$ điểm, không có ba điểm nào thẳng hàng và không có bốn điểm nào cùng nằm trên một đường tròn. Chứng minh rằng có một đường tròn đi qua ba trong số các điểm có đúng $n$ điểm bên trong nó và $n$ điểm bên ngoài nó.
:::

::: exercise exr:cgeo-lines-triangles {level=3}
Cho $n \ge 3$ đường thẳng ở vị trí tổng quát. Chứng minh rằng mọi đường thẳng là một cạnh của ít nhất một miền là tam giác, và suy ra rằng có ít nhất $n/3$ miền là tam giác.
:::

::: exercise exr:cgeo-pentagon-nine {level=4 source=kalbfleisch1970}
Chứng minh rằng mọi tập gồm 9 điểm ở vị trí tổng quát chứa 5 điểm ở vị trí lồi, và tìm 8 điểm ở vị trí tổng quát mà không có 5 điểm nào ở vị trí lồi. E. Makai đã chứng minh khẳng định thứ nhất; J. D. Kalbfleisch, J. G. Kalbfleisch và R. G. Stanton công bố một chứng minh năm 1970.
:::

::: exercise exr:cgeo-reeve {level=4 source=reeve1957}
Với một số nguyên $r \ge 1$, cho $T_r$ là tứ diện có các đỉnh $(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$ và $(1, 1, r)$. Chứng minh rằng $T_r$ không có điểm lưới nào ngoài các đỉnh của nó và thể tích của nó là $r/6$. Suy ra rằng thể tích của một khối đa diện lưới không phải là một hàm của số điểm lưới bên trong và trên biên của nó. Các tứ diện này là của J. E. Reeve.
:::

## Cùng trao đổi

- Một số chứng minh của chương này đếm các điểm ở hai phía của một đường thẳng và theo dõi số đếm trong khi đường thẳng di chuyển. Hãy cùng một người bạn thảo luận đó là những chứng minh nào, và cái gì đóng vai trò của đường thẳng trong định lý Pick.
- Hãy dạy định lý phòng tranh cho một người bạn với một đa giác bằng giấy. Để bạn của bạn tam giác phân nó và tô màu các đỉnh, rồi đặt các đồng xu lên các đỉnh của lớp màu nhỏ nhất làm người canh.
- Một dự án nhỏ: mở rộng chương trình examples/D11/hull để vẽ cối xay gió dưới dạng văn bản, từng bước một, và đếm số lần mỗi điểm là tâm quay trong mười vòng quay trọn.
