---
title: Khoảng cách giữa hai điểm
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/01-dist-two-points.md
source_hash: "73eede20"
translator: agent
reviewed_by: ""
---

Ở S10, bạn đã tìm khoảng cách giữa hai điểm trên cùng một đường lưới (@prop:quad-distance). Các điểm $(a, b)$ và $(c, b)$ nằm trên cùng một đường nằm ngang, và khoảng cách giữa chúng là $|a - c|$. Các điểm $(a, b)$ và $(a, d)$ nằm trên cùng một đường thẳng đứng, và khoảng cách giữa chúng là $|b - d|$. Bây giờ hai điểm có thể nằm ở bất kỳ đâu trong mặt phẳng.

## Một tam giác vuông trên lưới

Lấy hai điểm $A(x_1, y_1)$ và $B(x_2, y_2)$. Các số nhỏ 1 và 2 dưới chân các chữ cho biết tọa độ thuộc về điểm nào. Đi từ $A$ theo đường nằm ngang cho đến khi bạn ở ngay dưới hoặc ngay trên $B$. Bạn dừng lại ở đỉnh $C(x_2, y_1)$, như trong @fig:dist-legs.

::: figure fig:dist-legs {fig=s12-dist-legs width=0.55}
Các điểm $A(x_1, y_1)$ và $B(x_2, y_2)$, và đỉnh $C(x_2, y_1)$. Cạnh góc vuông $AC$ nằm ngang và cạnh góc vuông $CB$ thẳng đứng, nên góc tại $C$ là một góc vuông.
:::

Đoạn thẳng $AC$ nằm ngang và đoạn thẳng $CB$ thẳng đứng. Vậy tam giác $ACB$ có một góc vuông tại $C$, và $AB$ là cạnh huyền của nó. Theo @prop:quad-distance, các cạnh góc vuông là
$$
AC = |x_2 - x_1|, \qquad CB = |y_2 - y_1| .
$$
Định lý Pythagore cho $AB^2 = AC^2 + CB^2$. Bình phương của một số và bình phương của giá trị tuyệt đối của nó bằng nhau, nên ta có thể bỏ các dấu giá trị tuyệt đối.

::: theorem thm:dist-formula (Công thức khoảng cách)
Khoảng cách giữa hai điểm $A(x_1, y_1)$ và $B(x_2, y_2)$ là
$$
AB = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} .
$$
:::

::: proof
Nếu $x_1 = x_2$ hoặc $y_1 = y_2$ thì hai điểm nằm trên cùng một đường lưới. Khi đó một trong hai bình phương bằng 0, và công thức cho $|y_2 - y_1|$ hoặc $|x_2 - x_1|$, như trong @prop:quad-distance.

Trong trường hợp còn lại, đỉnh $C(x_2, y_1)$ khác $A$ và khác $B$. Đoạn thẳng $AC$ nằm trên đường nằm ngang $y = y_1$, và đoạn thẳng $CB$ nằm trên đường thẳng đứng $x = x_2$. Hai đường này vuông góc, nên tam giác $ACB$ có một góc vuông tại $C$. Theo @prop:quad-distance, $AC = |x_2 - x_1|$ và $CB = |y_2 - y_1|$. Theo @thm:pyth-theorem,
$$
AB^2 = |x_2 - x_1|^2 + |y_2 - y_1|^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2 .
$$
Độ dài $AB$ dương, nên nó là căn dương của số này.
:::

Công thức này là **công thức khoảng cách**. Nói bằng lời: trừ các tọa độ thứ nhất, trừ các tọa độ thứ hai, bình phương hai hiệu, cộng lại, và lấy căn. Thứ tự của các điểm không quan trọng. Chẳng hạn, $(x_1 - x_2)^2 = (x_2 - x_1)^2$, vì một số và số đối của nó có cùng bình phương.

::: example ex:dist-first (Những khoảng cách đầu tiên)
Tìm khoảng cách giữa các điểm.

1. $O(0, 0)$ và $P(3, 4)$
2. $A(-4, -3)$ và $B(1, 9)$
3. $K(2, -1)$ và $L(4, 2)$

Lời giải.

1. $OP = \sqrt{(3 - 0)^2 + (4 - 0)^2} = \sqrt{9 + 16} = \sqrt{25} = 5$. Điều này trả lời câu hỏi của S10: điểm $(3, 4)$ cách gốc tọa độ 5 đơn vị.
2. Các hiệu là $1 - (-4) = 5$ và $9 - (-3) = 12$. Vậy $AB = \sqrt{25 + 144} = \sqrt{169} = 13$. @fig:dist-example vẽ tam giác vuông.
3. Các hiệu là $4 - 2 = 2$ và $2 - (-1) = 3$. Vậy $KL = \sqrt{4 + 9} = \sqrt{13} \approx 3.61$. Đáp số chính xác là $\sqrt{13}$, một số không phải là phân số.
:::

::: figure fig:dist-example {fig=s12-dist-example width=0.5}
Các điểm $A(-4, -3)$ và $B(1, 9)$, với đỉnh $C(1, -3)$. Các cạnh góc vuông là 5 và 12, và cạnh huyền là 13.
:::

Bây giờ câu hỏi của chương đã có câu trả lời. Với $H(-3, 1)$ và $S(9, 6)$, các hiệu là $9 - (-3) = 12$ và $6 - 1 = 5$. Vậy $HS = \sqrt{144 + 25} = \sqrt{169} = 13$, và ca nô đi 13 km.

::: pitfall pit:dist-signs (Bình phương của một hiệu âm)
Một bạn học sinh tìm khoảng cách giữa $(-2, 5)$ và $(3, -7)$ và viết $(3 - 2)^2 + (-7 - 5)^2$. Hiệu thứ nhất sai: $3 - (-2) = 5$, không phải 1. Hãy đặt mỗi tọa độ âm trong ngoặc trước khi trừ. Hiệu thứ hai là $-12$, và bình phương của nó là $(-12)^2 = 144$, không phải $-144$. Bình phương của một hiệu không bao giờ âm. Đáp số đúng là $\sqrt{25 + 144} = 13$.
:::

## Khoảng cách từ gốc tọa độ

Khi một trong hai điểm là gốc tọa độ $O(0, 0)$, công thức trở nên ngắn hơn. @fig:dist-origin vẽ điểm $P(x, y)$ và chân $F(x, 0)$ của nó trên trục $x$.

::: figure fig:dist-origin {fig=s12-dist-origin width=0.45}
Điểm $P(x, y)$, gốc tọa độ $O$ và chân $F(x, 0)$. Tam giác vuông $OFP$ có các cạnh góc vuông $|x|$ và $|y|$, nên $OP = \sqrt{x^2 + y^2}$.
:::

::: proposition prop:dist-origin (Khoảng cách từ gốc tọa độ)
Khoảng cách từ gốc tọa độ $O(0, 0)$ đến điểm $P(x, y)$ là
$$
OP = \sqrt{x^2 + y^2} .
$$
:::

::: proof
Đặt $A = O$ và $B = P$ trong @thm:dist-formula: $OP = \sqrt{(x - 0)^2 + (y - 0)^2} = \sqrt{x^2 + y^2}$.
:::

Chẳng hạn, điểm $(-5, 12)$ cách gốc tọa độ $\sqrt{25 + 144} = 13$. Điểm $(1, 1)$ cách gốc tọa độ $\sqrt{2}$, tức đường chéo của một hình vuông cạnh 1 từ Chương 8.

::: check chk:dist-two-points
1. Tìm khoảng cách giữa $(1, 2)$ và $(9, 17)$.
2. Tìm khoảng cách giữa $(-3, 4)$ và $(2, -8)$.
3. Tìm khoảng cách từ gốc tọa độ đến $(-6, -8)$ và đến $(2, 3)$. Viết đáp số chính xác.
4. Một bạn học sinh nói rằng khoảng cách giữa $(0, 0)$ và $(2, 2)$ là 4. Giải thích lỗi sai.
:::
