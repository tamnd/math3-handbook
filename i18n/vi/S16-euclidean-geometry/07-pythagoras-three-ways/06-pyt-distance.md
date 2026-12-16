---
title: "Khoảng cách và các ứng dụng khác"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/06-pyt-distance.md
source_hash: "d6ac47bb"
translator: agent
reviewed_by: ""
---

Định lý Pythagore biến các câu hỏi về độ dài thành phép tính. Mục này dùng nó để tính khoảng cách giữa hai điểm có tọa độ, đường chéo của một hình hộp và một vài độ dài trong thực tế.

## Khoảng cách giữa hai điểm

Ở S10, Chương 11, bạn đã đặt các điểm trong một mặt phẳng có hai trục vuông góc, và mỗi điểm $P$ có tọa độ $(x, y)$. Trên một đường thẳng nằm ngang, khoảng cách giữa hai điểm là hiệu các hoành độ của chúng, lấy giá trị dương, và trên một đường thẳng thẳng đứng là hiệu các tung độ. Chương 12 xây dựng các trục từ các tiên đề của chúng ta. Ở đây ta lấy các sự kiện này từ những cuốn sách trước. @fig:pyt-distance cho thấy định lý Pythagore biến chúng thành một công thức như thế nào.

::: corollary cor:pyt-distance (Khoảng cách giữa hai điểm)
Khoảng cách giữa hai điểm $P = (x_1, y_1)$ và $Q = (x_2, y_2)$ là
$$ PQ = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} . $$ {#eq:pyt-distance}
:::

::: figure fig:pyt-distance {fig=s16-pyt-distance width=0.6}
Hai điểm $P$, $Q$ và điểm $R = (x_2, y_1)$. Đoạn thẳng $PR$ nằm ngang, đoạn thẳng $RQ$ thẳng đứng, và $PQ$ là cạnh huyền của tam giác vuông $PRQ$.
:::

::: proof
Lấy $R = (x_2, y_1)$, như trong @fig:pyt-distance. Điểm $R$ nằm trên đường thẳng nằm ngang qua $P$ và trên đường thẳng thẳng đứng qua $Q$, nên $PR = |x_2 - x_1|$ và $RQ = |y_2 - y_1|$. Nếu cả hai đều dương thì tam giác $PRQ$ vuông tại $R$, vì đường nằm ngang và đường thẳng đứng vuông góc với nhau. Theo định lý Pythagore,
$$ PQ^2 = PR^2 + RQ^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2 , $$
và $PQ$ là căn bậc hai dương. Nếu $x_1 = x_2$ thì hai điểm nằm trên một đường thẳng đứng, $PQ = |y_2 - y_1|$, và công thức cho cùng số đó, vì $\sqrt{t^2} = |t|$. Trường hợp $y_1 = y_2$ cũng tương tự.
:::

::: example ex:pyt-distance-points (Một tam giác vuông trên lưới ô vuông)
Lấy $K = (1, 1)$, $L = (4, 5)$ và $M = (8, 2)$. Theo @eq:pyt-distance,
$$ KL = \sqrt{3^2 + 4^2} = 5, \quad LM = \sqrt{4^2 + 3^2} = 5, \quad KM = \sqrt{7^2 + 1^2} = \sqrt{50} . $$
Vì $5^2 + 5^2 = 50$, tam giác $KLM$ vuông tại $L$ (@thm:pyt-converse), và nó là tam giác cân. Vậy các góc của nó là $45^\circ$, $45^\circ$ và $90^\circ$. Ta đã tìm ra góc vuông từ các tọa độ, không cần thước đo góc.
:::

Đường tròn tâm $(x_0, y_0)$ bán kính $r$ là tập hợp các điểm cách tâm một khoảng $r$. Theo @eq:pyt-distance, đó là các điểm $(x, y)$ thỏa mãn $(x - x_0)^2 + (y - y_0)^2 = r^2$. Chương 12 dùng phương trình này cho các chứng minh bằng tọa độ.

## Đường chéo của một hình hộp

Một hình hộp có các cạnh $a$, $b$ và $c$, với các góc vuông ở mỗi đỉnh. Đường chéo của hình hộp đi từ một đỉnh, qua bên trong hình hộp, đến đỉnh đối diện (@fig:pyt-box).

::: figure fig:pyt-box {fig=s16-pyt-box width=0.5}
Một hình hộp có các cạnh $a$, $b$ và $c$. Đường chéo $PR$ của mặt đáy thỏa mãn $PR^2 = a^2 + b^2$, và đường chéo $PS$ của hình hộp thỏa mãn $PS^2 = PR^2 + c^2$.
:::

::: proposition prop:pyt-box (Đường chéo của một hình hộp)
Hình hộp có các cạnh $a$, $b$ và $c$ có đường chéo $d = \sqrt{a^2 + b^2 + c^2}$.
:::

::: proof
Gọi $PR$ là đường chéo của mặt đáy, một hình chữ nhật có hai cạnh $a$ và $b$. Định lý Pythagore trong mặt đáy cho $PR^2 = a^2 + b^2$. Cạnh thẳng đứng $RS$ vuông góc với mặt đáy, nên nó vuông góc với đường thẳng $PR$ nằm trong mặt đáy. Trong tam giác vuông $PRS$, $PS^2 = PR^2 + RS^2 = a^2 + b^2 + c^2$.
:::

Chứng minh dùng một sự kiện của hình học không gian: một cạnh vuông góc với mặt đáy thì vuông góc với mọi đường thẳng nằm trong mặt đáy đi qua chân của nó. Các tiên đề của chúng ta chỉ mô tả một mặt phẳng, nên ở đây ta lấy sự kiện này về hình hộp từ S7, Chương 10. Trong S23, vectơ trong không gian cho cùng công thức, dưới dạng $\sqrt{x^2 + y^2 + z^2}$ cho độ dài của vectơ $(x, y, z)$.

::: example ex:pyt-box-rod (Một cây gậy trong hình hộp)
Một cây gậy dài 1.3 m có nằm được trong một chiếc hộp kích thước 1.2 m, 0.4 m và 0.3 m không? Đường chéo của hộp thỏa mãn $d^2 = 1.44 + 0.16 + 0.09 = 1.69$, nên $d = 1.3$ m. Cây gậy vừa khít theo đường chéo của hộp, nhưng không nằm được theo cạnh nào hay theo đường chéo của mặt nào: đường chéo mặt dài nhất là $\sqrt{1.44 + 0.16} \approx 1.26$ m.
:::

## Một vài độ dài trong thực tế

::: example ex:pyt-door (Đưa mặt bàn qua cửa)
Một mặt bàn tròn có đường kính 2.6 m. Nếu nghiêng nó, ta có đưa được nó qua một cánh cửa rộng 1 m và cao 2.4 m không? Đường chéo của cửa có độ dài $\sqrt{1^2 + 2.4^2} = \sqrt{6.76} = 2.6$ m. Vậy một mặt bàn mỏng vừa khít theo đường chéo, không thừa chút nào. Các số này là bộ ba $(5, 12, 13)$ chia cho 5.
:::

::: example ex:pyt-horizon (Bạn nhìn được bao xa)
Bạn đứng trên một ngọn tháp ở độ cao $h$ so với mặt biển, và nhìn điểm $T$ ở đường chân trời. Gọi $O$ là tâm Trái Đất và $R \approx 6370$ km là bán kính của nó. Tia nhìn $ET$ từ mắt $E$ của bạn tiếp xúc với Trái Đất tại $T$, và Chương 8 chứng minh rằng nó vuông góc với bán kính $OT$. Trong tam giác vuông $OTE$,
$$ ET^2 = (R + h)^2 - R^2 = 2Rh + h^2 . $$
Với $h = 0.05$ km, một ngọn tháp cao 50 m, $ET^2 = 637 + 0.0025$, nên $ET \approx 25$ km. Vì $h^2$ rất nhỏ so với $2Rh$, khoảng cách gần bằng $\sqrt{2Rh}$, và nó tăng theo căn bậc hai của độ cao. Cao gấp bốn lần thì bạn nhìn xa gấp đôi.
:::

::: check chk:pyt-distance
1. Tính khoảng cách giữa $(-2, 3)$ và $(4, -5)$.
2. Tam giác có các đỉnh $(0, 0)$, $(5, 0)$ và $(1, 2)$ có vuông không? Vuông tại đâu?
3. Tính đường chéo của hình lập phương cạnh 1 m.
:::
