---
title: "Phương vị"
source: content/S19-trigonometry/03-heights-distances/03-hgt-bearings.md
source_hash: "aa9dc327"
translator: agent
reviewed_by: ""
---

Trên bản đồ hoặc trên biển, một hướng được cho bởi một góc tính từ hướng bắc. Người đi biển, phi công và người đi bộ có la bàn dùng cách này, và nó dẫn tới các tam giác vuông có một cạnh hướng về phía bắc và một cạnh hướng về phía đông.

## Hướng là góc tính từ hướng bắc

::: definition def:hgt-bearing (Phương vị)
**Phương vị** của một điểm $B$ từ một điểm $A$ là góc từ hướng bắc tại $A$ tới tia $AB$, đo theo chiều kim đồng hồ. Nó được viết bằng ba chữ số, từ $000^\circ$ tới $360^\circ$ nhưng không kể $360^\circ$.
:::

Như vậy hướng đông có phương vị $090^\circ$, hướng nam có phương vị $180^\circ$ và hướng tây có phương vị $270^\circ$. @fig:hgt-bearing cho thấy các phương vị $060^\circ$ và $300^\circ$. Ba chữ số giúp tránh nhầm lẫn khi một số được đọc qua vô tuyến: “không sáu không” không thể bị nghe thành “sáu trăm”.

::: figure fig:hgt-bearing {fig=s19-hgt-bearing width=0.85}
(a) Tia $AB$ được quay $60^\circ$ theo chiều kim đồng hồ từ hướng bắc: phương vị của $B$ từ $A$ là $060^\circ$. (b) Phương vị $300^\circ$ chỉ về phía giữa hướng tây và hướng tây bắc, lệch $60^\circ$ về phía tây so với hướng bắc.
:::

::: pitfall pit:hgt-clockwise (Phương vị và góc trong mặt phẳng)
Trong toán học, ta đo góc ngược chiều kim đồng hồ từ chiều dương của trục $x$, chỉ về hướng đông. Phương vị được đo theo chiều kim đồng hồ từ hướng bắc. Vì vậy phương vị $060^\circ$ là hướng lệch $30^\circ$ lên trên trục $x$, không phải $60^\circ$. Mỗi lần hãy vẽ đường chỉ hướng bắc, và đánh dấu góc tính từ đường đó.
:::

## Phần đi về phía đông và phần đi về phía bắc của một hành trình

Cho $B$ cách $A$ một khoảng $d$ theo phương vị $b$. Hạ đường vuông góc từ $B$ xuống đường bắc nam đi qua $A$. Ta được một tam giác vuông có cạnh huyền $d$. Các cạnh góc vuông của nó cho biết $B$ ở xa $A$ bao nhiêu về phía đông hoặc phía tây, và bao nhiêu về phía bắc hoặc phía nam.

::: proposition prop:hgt-components (Phần đi về phía đông và phần đi về phía bắc)
Cho $B$ cách $A$ một khoảng $d$ theo phương vị $b$ với $0^\circ < b < 90^\circ$. Khi đó $B$ ở về phía đông của $A$ một khoảng $d \sin b$ và ở về phía bắc của $A$ một khoảng $d \cos b$.
:::

::: proof
Gọi $K$ là chân đường vuông góc hạ từ $B$ xuống đường chỉ hướng bắc tại $A$. Tam giác $AKB$ có góc vuông tại $K$, cạnh huyền $AB = d$ và góc $b$ tại $A$. Cạnh đối của góc $b$ là $KB$, khoảng cách về phía đông, nên $KB = d \sin b$. Cạnh kề là $AK$, khoảng cách về phía bắc, nên $AK = d \cos b$.
:::

Với các hướng khác, hãy dùng góc nhọn giữa tia $AB$ và đường bắc nam:

| phương vị $b$ | góc nhọn | đông hoặc tây | bắc hoặc nam |
|---|---|---|---|
| $0^\circ < b < 90^\circ$ | $b$ | $d \sin b$ về phía đông | $d \cos b$ về phía bắc |
| $90^\circ < b < 180^\circ$ | $180^\circ - b$ | $d \sin(180^\circ - b)$ về phía đông | $d \cos(180^\circ - b)$ về phía nam |
| $180^\circ < b < 270^\circ$ | $b - 180^\circ$ | $d \sin(b - 180^\circ)$ về phía tây | $d \cos(b - 180^\circ)$ về phía nam |
| $270^\circ < b < 360^\circ$ | $360^\circ - b$ | $d \sin(360^\circ - b)$ về phía tây | $d \cos(360^\circ - b)$ về phía bắc |

Chương 5 định nghĩa sin và côsin của mọi góc. Khi đó một quy tắc bao gồm cả bốn dòng: $B$ ở về phía đông một khoảng $d \sin b$ và về phía bắc một khoảng $d \cos b$, trong đó một số âm có nghĩa là về phía tây hoặc phía nam.

## Đường quay về

::: proposition prop:hgt-back (Phương vị quay về)
Nếu phương vị của $B$ từ $A$ là $b$, thì phương vị của $A$ từ $B$ là $b + 180^\circ$ khi $b < 180^\circ$, và là $b - 180^\circ$ khi $b \ge 180^\circ$.
:::

::: proof
Phần đi về phía đông và phần đi về phía bắc của đường từ $B$ tới $A$ là các phần của đường từ $A$ tới $B$ với dấu đổi ngược: đông thành tây và bắc thành nam. Trong bảng trên, điều này dời một dòng lên hoặc xuống hai vị trí, và góc nhọn vẫn giữ nguyên. Các phương vị trong dòng mới khác $b$ một lượng $180^\circ$.
:::

Chẳng hạn, phương vị của $A$ từ $B$ trong @fig:hgt-bearing (a) là $240^\circ$.

## Một hành trình có hai phần

Trong @fig:hgt-ship, một con tàu đổi hướng đi một lần, và hai hướng đi tạo thành một góc vuông.

::: figure fig:hgt-ship {fig=s19-hgt-ship width=0.55}
Một con tàu đi 12 km từ $S$ theo phương vị $060^\circ$ tới $T$, rồi đi 8 km theo phương vị $150^\circ$ tới $E$. Hai hướng đi chênh nhau $90^\circ$, nên góc tại $T$ là góc vuông.
:::

::: example ex:hgt-ship (Rẽ một góc vuông)
Một con tàu đi 12 km theo phương vị $060^\circ$, rồi đi 8 km theo phương vị $150^\circ$. Nó cách điểm xuất phát bao xa, và nó phải đi theo phương vị nào để quay về?

Hai phương vị chênh nhau $90^\circ$, nên hướng đi rẽ một góc vuông tại $T$ (@fig:hgt-ship). Định lý Pythagore cho $SE = \sqrt{12^2 + 8^2} = \sqrt{208} \approx 14.42$ km. Trong tam giác vuông $STE$, $\tan \angle TSE = \frac{8}{12}$, nên $\angle TSE \approx 33.69^\circ$. Phương vị của $E$ từ $S$ là $60^\circ + 33.69^\circ \approx 093.7^\circ$. Theo @prop:hgt-back, con tàu phải đi theo phương vị $273.7^\circ$ để quay về.
:::

Khi chỗ rẽ không phải là góc vuông, hãy cộng các phần đi về phía đông và các phần đi về phía bắc của hai hướng đi.

::: example ex:hgt-two-legs (Cộng các phần)
Một người đi bộ đi 10 km theo phương vị $030^\circ$ rồi đi 6 km theo phương vị $110^\circ$. Tìm khoảng cách và phương vị từ điểm xuất phát.

Phần thứ nhất đi $10 \sin 30^\circ = 5$ km về phía đông và $10 \cos 30^\circ \approx 8.660$ km về phía bắc. Phần thứ hai tạo với đường chỉ hướng nam góc nhọn $180^\circ - 110^\circ = 70^\circ$. Nó đi $6 \sin 70^\circ \approx 5.638$ km về phía đông và $6 \cos 70^\circ \approx 2.052$ km về phía nam. Tổng cộng, người đi bộ ở về phía đông của điểm xuất phát $5 + 5.638 = 10.638$ km và về phía bắc $8.660 - 2.052 = 6.608$ km. Vậy khoảng cách là $\sqrt{10.638^2 + 6.608^2} \approx 12.52$ km. Phương vị $b$ có $\tan b = \frac{10.638}{6.608}$, nên $b \approx 058.2^\circ$.
:::

Chương 4 giải cùng bài toán này bằng định lý côsin, trong một tam giác.

::: check chk:hgt-bearings
1. Cho biết phương vị của hướng đông bắc, đông nam và tây nam.
2. Phương vị của $Q$ từ $P$ là $215^\circ$. Phương vị của $P$ từ $Q$ là bao nhiêu?
3. Một máy bay bay 300 km theo phương vị $250^\circ$. Nó ở về phía tây và về phía nam của điểm xuất phát bao xa?
:::
