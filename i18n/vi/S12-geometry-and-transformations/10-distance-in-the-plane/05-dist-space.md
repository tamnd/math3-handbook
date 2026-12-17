---
title: Khoảng cách trong một cái hộp
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/05-dist-space.md
source_hash: "b69c7a65"
translator: agent
reviewed_by: ""
---

Những căn phòng, những cái hộp và những chiếc hộp đựng quanh ta không phẳng. Trong mục này, định lý Pythagore đi từ mặt phẳng vào không gian, qua hai bước.

## Đường chéo của một cái hộp

Một [[cuboid|hình hộp chữ nhật]] có 8 đỉnh. Hai đỉnh không cùng nằm trên một mặt là hai đỉnh đối nhau. Một **đường chéo của hình hộp** là đoạn thẳng nối hai đỉnh đối nhau. Nó đi qua bên trong hình hộp. Một hình hộp có bốn đường chéo như vậy. Trong @exr:pyth-box của Chương 9, bạn đã tìm độ dài của một đường chéo như vậy, cho một hình hộp. Bây giờ ta làm điều đó cho mọi hình hộp. @fig:dist-box vẽ một hình hộp có các cạnh $a$, $b$ và $c$.

::: figure fig:dist-box {fig=s12-dist-box width=0.5}
Một hình hộp có các cạnh $a$, $b$ và $c$. Đường chéo $AE$ của mặt đáy và cạnh thẳng đứng $EG$ tạo thành một góc vuông tại $E$. Đường chéo $AG$ của hình hộp là cạnh huyền của tam giác $AEG$.
:::

::: theorem thm:dist-space-diagonal (Đường chéo của hình hộp)
Một hình hộp có các cạnh $a$, $b$ và $c$ có đường chéo
$$
d = \sqrt{a^2 + b^2 + c^2} .
$$
:::

::: proof
Hình hộp có mặt đáy $a$ nhân $b$ và chiều cao $c$. Bước 1: mặt đáy là một hình chữ nhật, và $AE$ là đường chéo của nó. Đường chéo chia mặt đáy thành hai tam giác vuông có các cạnh góc vuông $a$ và $b$, nên $AE^2 = a^2 + b^2$ theo @thm:pyth-theorem.

Bước 2: cạnh $EG$ thẳng đứng, nên nó vuông góc với mọi đường thẳng trên mặt đáy đi qua $E$, kể cả $AE$. Vậy tam giác $AEG$ có một góc vuông tại $E$, với các cạnh góc vuông $AE$ và $EG = c$. Lại theo @thm:pyth-theorem,
$$
AG^2 = AE^2 + c^2 = a^2 + b^2 + c^2 .
$$
Vậy $AG = \sqrt{a^2 + b^2 + c^2}$. Ba đường chéo còn lại của hình hộp có cùng độ dài, theo cùng các bước.
:::

::: example ex:dist-pencil (Chiếc bút chì dài nhất)
Một hộp bút dài 8 cm, rộng 4 cm và cao 1 cm. Một chiếc bút chì mảnh có thể dài bao nhiêu, nếu nó phải vừa trong hộp?

Lời giải. Đoạn thẳng dài nhất trong hình hộp là một đường chéo của hình hộp. Độ dài của nó là
$$
\sqrt{8^2 + 4^2 + 1^2} = \sqrt{64 + 16 + 1} = \sqrt{81} = 9 \text{ cm}.
$$
Một chiếc bút chì mảnh dài tới 9 cm thì vừa. Đường chéo của mặt đáy chỉ dài $\sqrt{80} \approx 8.94$ cm, nên bút chì phải đặt nghiêng.
:::

::: example ex:dist-room (Một sợi dây trong căn phòng)
Một căn phòng dài 5 m, rộng 4 m và cao 2.5 m. Một sợi dây căng thẳng từ một góc của sàn nhà đến góc đối diện của trần nhà. Sợi dây dài bao nhiêu?

Lời giải. Sợi dây là một đường chéo của hình hộp, nên độ dài của nó là
$$
\sqrt{5^2 + 4^2 + 2.5^2} = \sqrt{25 + 16 + 6.25} = \sqrt{47.25} \approx 6.87 \text{ m}.
$$
:::

Một hình lập phương cạnh $s$ có đường chéo $\sqrt{s^2 + s^2 + s^2} = \sqrt{3s^2} = s\sqrt{3}$. Chẳng hạn, một hình lập phương cạnh 10 cm có đường chéo $10\sqrt{3} \approx 17.3$ cm.

::: pitfall pit:dist-face-diagonal (Đường chéo của một mặt không phải là đường chéo của hình hộp)
Một bạn học sinh tìm đường chéo của một hình hộp 8 cm nhân 4 cm nhân 1 cm là $\sqrt{8^2 + 4^2} \approx 8.94$ cm. Đây là đường chéo của một mặt. Nó dùng hai cạnh. Đường chéo của hình hộp dùng cả ba cạnh, và nó dài hơn.
:::

## Các điểm có ba tọa độ

Để cho biết vị trí của một điểm trong không gian, ta dùng ba trục đi qua gốc tọa độ $O$, mỗi trục vuông góc với hai trục kia. Một điểm có ba tọa độ $(x, y, z)$: hai tọa độ đầu cho vị trí trên mặt sàn, và tọa độ thứ ba cho độ cao. @fig:dist-space vẽ điểm $P(2, 3, 6)$ là một đỉnh của một hình hộp có các cạnh 2, 3 và 6 dọc theo các trục.

::: figure fig:dist-space {fig=s12-dist-space width=0.4}
Các trục $x$, $y$ và $z$ dọc theo ba cạnh của một hình hộp. Đỉnh $P$ có tọa độ $(2, 3, 6)$, và đường chéo $OP$ của hình hộp có độ dài 7.
:::

Đoạn thẳng $OP$ là một đường chéo của hình hộp này, nên @thm:dist-space-diagonal cho
$$
OP = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7 .
$$
Tương tự, điểm $P(x, y, z)$ cách gốc tọa độ một khoảng $\sqrt{x^2 + y^2 + z^2}$. Đây là @prop:dist-origin với thêm một bình phương. Khoảng cách giữa hai điểm trong không gian cũng có ba bình phương: trừ các tọa độ theo từng cặp, bình phương, cộng lại và lấy căn.

::: check chk:dist-space
1. Tìm đường chéo của một hình hộp có các cạnh 2 cm, 6 cm và 9 cm.
2. Tìm đường chéo của một hình lập phương cạnh 4 cm. Viết đáp số chính xác.
3. Tìm khoảng cách từ gốc tọa độ đến điểm $(2, -10, 11)$.
:::
