---
title: "Tam giác trong không gian và kích thước của Trái Đất"
source: content/S19-trigonometry/03-heights-distances/04-hgt-space.md
source_hash: "d35a5c4b"
translator: agent
reviewed_by: ""
---

Nhiều bài toán về chiều cao và khoảng cách không nằm trong một mặt phẳng. Một ngọn tháp được nhìn từ hai điểm theo những hướng khác nhau, hoặc một mái nhà dốc theo hai hướng. Phương pháp vẫn như cũ: tìm các tam giác vuông, lần lượt từng tam giác, mỗi tam giác trong mặt phẳng riêng của nó.

## Một đường thẳng và một mặt phẳng

Một ngọn tháp thẳng đứng đứng trên mặt đất bằng phẳng. Đường thẳng từ một điểm $A$ trên mặt đất tới đỉnh $P$ của ngọn tháp là một đường xiên. Chân $F$ của ngọn tháp là điểm của mặt đất ở ngay dưới $P$. Góc nâng của $P$ từ $A$ là góc $PAF$.

::: definition def:hgt-line-plane (Góc giữa một đường thẳng và một mặt phẳng)
Cho một đường thẳng cắt một mặt phẳng tại điểm $A$, và cho $P$ là một điểm khác của đường thẳng. Gọi $F$ là chân đường vuông góc hạ từ $P$ xuống mặt phẳng. Nếu $F \ne A$, góc $PAF$ là góc mà đường thẳng tạo với mặt phẳng, hay nói gọn là **góc với mặt phẳng** của nó. Nếu $F = A$, đường thẳng vuông góc với mặt phẳng, và góc đó bằng $90^\circ$.
:::

Góc này không phụ thuộc vào cách chọn $P$ trên đường thẳng. Một điểm $P'$ khác cho một chân $F'$ trên đường thẳng $AF$, và các tam giác vuông $AFP$ và $AF'P'$ đồng dạng. Vì vậy một góc nâng là góc giữa đường ngắm và mặt phẳng nằm ngang.

Đường vuông góc $PF$ vuông góc với mọi đường thẳng đi qua $F$ trong mặt phẳng. Vì vậy mỗi tam giác $PFX$, với $X$ trong mặt phẳng, có một góc vuông tại $F$. Điều này cho ta các tam giác vuông trong các ví dụ dưới đây.

## Một ngọn tháp nhìn từ hai hướng

Trong @fig:hgt-space, một ngọn tháp được nhìn từ một điểm ở phía nam của nó và từ một điểm ở phía đông của nó.

::: figure fig:hgt-space {fig=s19-hgt-space width=0.6}
Một ngọn tháp thẳng đứng $FP$ trên mặt đất bằng phẳng. Điểm $A$ ở ngay phía nam của $F$, và $B$ ở ngay phía đông của $F$. Các góc $AFP$, $BFP$ và $AFB$ là góc vuông.
:::

::: example ex:hgt-tower-space (Hai người quan sát)
Từ điểm $A$, cách chân $F$ của một ngọn tháp 50 m về phía nam, góc nâng của đỉnh $P$ là $38^\circ$. Từ một điểm $B$ ở ngay phía đông của $F$, góc nâng của $P$ là $26^\circ$. Tìm chiều cao của ngọn tháp và khoảng cách $AB$.

Xem @fig:hgt-space. Tam giác $AFP$ nằm trong một mặt phẳng thẳng đứng và có góc vuông tại $F$. Vậy chiều cao là $h = FP = 50 \tan 38^\circ \approx 39.06$ m. Tam giác $BFP$ nằm trong một mặt phẳng thẳng đứng khác, với góc vuông tại $F$. Vậy $FB = \frac{h}{\tan 26^\circ} \approx 80.09$ m. Tam giác thứ ba $AFB$ nằm trên mặt đất. Hướng nam và hướng đông tạo thành một góc vuông tại $F$, nên $AB = \sqrt{50^2 + 80.09^2} \approx 94.42$ m.
:::

Mỗi tam giác trong ba tam giác vuông nằm trong mặt phẳng riêng của nó. Hãy vẽ từng tam giác trên mặt giấy, bên cạnh hình vẽ trong không gian, và ghi các độ dài đã biết lên đó.

## Các mặt và các cạnh của một hình chóp

::: example ex:hgt-pyramid (Đại Kim tự tháp)
Một hình chóp có đáy là hình vuông cạnh 230 m, và đỉnh $P$ của nó cao 146 m so với tâm $O$ của đáy. Tìm góc giữa một mặt bên và đáy, và góc giữa một cạnh bên và đáy.

Gọi $M$ là trung điểm của một cạnh đáy. Khi đó $OM = 115$ m. Đường thẳng $PM$ đi thẳng lên trên mặt bên, vuông góc với cạnh đáy, và nó là đường dốc nhất trên mặt bên. Ta lấy góc giữa đường này và đáy làm góc giữa mặt bên và đáy. Đó là góc $PMO$, trong tam giác vuông $POM$. Vậy $\tan \angle PMO = \frac{146}{115}$, và góc đó khoảng $51.77^\circ$.

Gọi $C$ là một đỉnh của đáy. Khoảng cách $OC$ bằng nửa đường chéo của hình vuông, $115\sqrt2 \approx 162.63$ m. Góc giữa cạnh bên $PC$ và đáy là góc $PCO$, với $\tan \angle PCO = \frac{146}{162.63}$. Vậy góc này khoảng $41.91^\circ$.
:::

Cạnh bên ít dốc hơn mặt bên, vì $OC > OM$. Một người leo dọc theo một cạnh bên lên cao chậm hơn một người leo thẳng lên giữa một mặt bên.

## Đường chân trời xa bao nhiêu

Bề mặt Trái Đất gần như là một mặt cầu với bán kính $R \approx 6371$ km. Một người trên bờ biển nhìn thấy mặt biển tới tận đường chân trời. Đường ngắm tới đường chân trời tiếp xúc với mặt cầu, như trong @fig:hgt-horizon.

::: figure fig:hgt-horizon {fig=s19-hgt-horizon width=0.55}
Một mặt cắt qua tâm $O$ của Trái Đất. Điểm $M$ ở độ cao $h$ so với bề mặt. Đường thẳng $MH$ tiếp xúc với đường tròn tại $H$, nên $OH \perp MH$. Góc hạ $\theta$ của đường chân trời từ $M$ bằng góc $MOH$.
:::

::: example ex:hgt-horizon (Khoảng cách tới đường chân trời)
Mắt của một người ở độ cao $h$ so với mặt biển. Trong @fig:hgt-horizon, tiếp tuyến $MH$ vuông góc với bán kính $OH$ (@thm:cir-tangent-radius). Định lý Pythagore trong tam giác $OHM$ cho
$$ MH^2 = (R + h)^2 - R^2 = 2Rh + h^2 . $$
Khi $h$ nhỏ so với $R$, số hạng $h^2$ rất bé, và $MH \approx \sqrt{2Rh}$. Với con mắt ở độ cao 1,7 m so với mặt biển, $h = 0.0017$ km, và $MH \approx \sqrt{2 \cdot 6371 \cdot 0.0017} \approx 4.65$ km.
:::

## Đo Trái Đất

Đường chân trời cũng cho ta một cách để đo Trái Đất. Từ đỉnh $M$ của một ngọn núi, đường chân trời ở thấp hơn phương nằm ngang một chút. Góc $\theta$ này là góc hạ của đường chân trời.

::: example ex:hgt-earth (Bán kính Trái Đất từ một ngọn núi)
Đường nằm ngang tại $M$ vuông góc với $OM$, và $MH$ vuông góc với $OH$. Vì vậy góc giữa hai đường thẳng tại $M$ bằng góc $MOH$ ở tâm: cả hai đều bằng $90^\circ - \angle OMH$. Trong tam giác vuông $OHM$,
$$ \cos \theta = \frac{OH}{OM} = \frac{R}{R + h} . $$
Ta giải theo $R$: $R \cos \theta + h \cos \theta = R$, nên
$$ R = \frac{h \cos \theta}{1 - \cos \theta} . $$
Với một ngọn núi có $h = 1$ km và góc hạ $\theta = 1.00^\circ$, công thức này cho $R \approx 6565$ km.
:::

Phương pháp này nhạy với góc đo được. Với $\theta = 1.01^\circ$, công thức cho $R \approx 6435$ km, và với $\theta = 0.99^\circ$, nó cho $R \approx 6698$ km. Một sai số một phần trăm độ làm $R$ thay đổi 2 %. Lý do lại là một hiệu nhỏ: $1 - \cos \theta$ gần bằng 0. Không khí cũng làm ánh sáng bị bẻ cong gần mặt đất, và điều này làm thay đổi góc hạ. Vì vậy phương pháp này cho ta kích thước của Trái Đất, nhưng không chính xác tới nhiều chữ số.

::: check chk:hgt-space
1. Trong @ex:hgt-tower-space, tìm góc nâng của đỉnh ngọn tháp từ trung điểm của $AB$.
2. Một hình lập phương có cạnh bằng 1. Tìm góc giữa một đường chéo của hình lập phương và đáy của nó.
3. Từ đỉnh của một ngọn tháp cao 100 m so với mặt biển, một người có thể nhìn xa bao nhiêu?
:::
