---
title: "Quanh đường tròn: góc có số đo bất kỳ"
source: content/S19-trigonometry/05-any-angle/index.md
source_hash: "85066ba1"
translator: agent
reviewed_by: ""
---

Một vòng quay lớn có bán kính 10 m, và tâm $C$ của nó cao 12 m so với mặt đất. Một ghế xuất phát từ điểm $A$, ở cùng độ cao với tâm, và vòng quay quay ngược chiều kim đồng hồ. Sau khi vòng quay quay một góc $\theta$, ghế cao bao nhiêu? Với $\theta = 30^\circ$, một tam giác vuông có cạnh huyền 10 cho ta câu trả lời: ghế cao hơn tâm $10 \sin 30^\circ = 5$ m, tức là ở độ cao 17 m. Với $\theta = 150^\circ$ hoặc $\theta = 210^\circ$, không có tam giác vuông nào có góc này, và sin của Chương 1 không có nghĩa. Thế nhưng ghế vẫn có một độ cao, như @fig:uci-opening cho thấy.

::: figure fig:uci-opening {fig=s19-uci-opening width=0.65}
Một vòng quay có bán kính 10 m và tâm $C$ ở độ cao 12 m. Sau khi quay $30^\circ$ hoặc $150^\circ$ từ $A$, ghế ở độ cao 17 m. Sau khi quay $210^\circ$, ghế ở độ cao 7 m.
:::

Trong chương này, góc trở thành một lượng quay. Nó có thể lớn hơn $180^\circ$, lớn hơn $360^\circ$, hoặc âm. Ta đặt góc tại tâm của một đường tròn có bán kính 1 và đọc sin và côsin như tọa độ của một điểm trên đường tròn này. Với các góc nhọn, định nghĩa mới cho các giá trị cũ. Với các góc khác, các giá trị suy ra từ giá trị của góc nhọn bằng các phép đối xứng và phép quay của đường tròn. Cuối chương, độ cao của ghế là $12 + 10 \sin\theta$ với mọi góc $\theta$.

::: note {for=teachers}
Mục 1 đặt góc ở vị trí chuẩn và xem nó là một phép quay có dấu; các góc cùng cạnh cuối hơn kém nhau một số nguyên vòng. Mục 2 định nghĩa $\cos\theta$ và $\sin\theta$ là tọa độ của điểm $P(\theta)$ trên đường tròn đơn vị. Mục này chứng minh rằng định nghĩa đó trùng với các tỉ số của Chương 1 đối với góc nhọn, và tìm dấu trong bốn góc phần tư. Mục 3 giới thiệu góc tham chiếu và chứng minh các quy tắc cho $-\theta$, $180^\circ - \theta$, $180^\circ + \theta$ và $90^\circ - \theta$ bằng các phép đối xứng và phép quay nửa vòng của S12. Mục 4 cho tọa độ $(r\cos\theta, r\sin\theta)$ của một điểm bất kỳ, hệ số góc của một đường thẳng là tang của góc nghiêng của nó, và quy tắc cho phép quay một phần tư vòng. Cả chương dùng đơn vị độ; radian xuất hiện ở Chương 6. Những học sinh đã học thuộc lòng “SOH CAH TOA” có thể ngần ngại trước một định nghĩa không có tam giác. Hãy để các em kiểm tra định nghĩa mới với định nghĩa cũ cho các góc nhọn, như trong @prop:uci-agree.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. vẽ một góc có số đo bất kỳ ở vị trí chuẩn, và tìm các góc có cùng cạnh cuối với nó;
2. định nghĩa sin, côsin và tang của một góc bất kỳ bằng đường tròn đơn vị, và nêu dấu của chúng trong mỗi góc phần tư;
3. tìm giá trị chính xác cho các góc như $120^\circ$, $225^\circ$, $-30^\circ$ và $750^\circ$ từ một góc tham chiếu;
4. chứng minh và sử dụng các quy tắc cho $\sin(-\theta)$, $\sin(180^\circ - \theta)$, $\sin(180^\circ + \theta)$, $\sin(90^\circ - \theta)$ và các quy tắc tương tự cho côsin;
5. viết một điểm dưới dạng $(r\cos\theta, r\sin\theta)$, và tìm hệ số góc của một đường thẳng từ góc nghiêng của nó.

## Trước khi bắt đầu

Từ Chương 1, bạn cần [[sine-of-angle|sin]], [[cosine-of-angle|côsin]] và [[tangent-of-angle|tang]] của một góc nhọn như các tỉ số giữa các cạnh (@def:rtt-trig), và từ Chương 2, giá trị chính xác của chúng tại $30^\circ$, $45^\circ$ và $60^\circ$. Từ S12, bạn cần các phép đối xứng qua các trục và qua đường thẳng $y = x$ (@prop:mov-flip-axes, @prop:mov-flip-diagonal), phép quay nửa vòng (@prop:mov-half-turn) và phép quay một phần tư vòng (@prop:mov-quarter-turn) quanh gốc tọa độ. Từ S16, bạn cần công thức khoảng cách @eq:pyt-distance. Từ S14, bạn cần [[slope-of-line|hệ số góc]] của một đường thẳng.
