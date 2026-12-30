---
title: Chứng minh
source: content/S12-geometry-and-transformations/02-triangle-angle-sum/02-asum-proof.md
source_hash: "29c95d6e"
translator: agent
reviewed_by: ""
---

Trong mục này, ta chứng minh định lý về tổng các góc cho mọi tam giác, với một lý do cho mỗi bước. Sau đó ta rút ra từ nó năm kết quả ngắn.

## Tổng các góc của một tam giác

Một tam giác $ABC$ có ba góc: $\angle CAB$ tại $A$, $\angle ABC$ tại $B$ và $\angle BCA$ tại $C$. Khi trong hình không có góc nào khác tại một đỉnh, ta viết $\angle A$, $\angle B$ và $\angle C$ cho chúng.

::: definition def:asum-angle-sum (Tổng các góc của tam giác)
**Tổng các góc của tam giác** là tổng số đo của ba góc của nó.
:::

::: theorem thm:asum-triangle-sum (Tổng các góc của một tam giác)
Trong mọi tam giác $ABC$,
$$\angle A + \angle B + \angle C = 180^\circ.$$
:::

::: proof
Gọi các góc của tam giác là $a$ tại $A$, $b$ tại $B$ và $c$ tại $C$, như trong @fig:asum-proof. Điểm $C$ không nằm trên đường thẳng $AB$. Vì vậy theo @thm:apl-one-parallel có đúng một đường thẳng $l$ qua $C$ song song với $AB$. Chọn một điểm $D$ của $l$ ở phía của $C$ hướng về $A$, và một điểm $E$ của $l$ ở phía của $C$ hướng về $B$.

Đường thẳng $AC$ là một cát tuyến của hai đường thẳng song song $l$ và $AB$. Các góc $\angle DCA$ và $\angle CAB$ nằm giữa hai đường thẳng song song, ở hai phía khác nhau của $AC$. Vì vậy chúng là hai góc so le trong, và $\angle DCA = a$ theo @thm:apl-alternate.

Tương tự, $BC$ là một cát tuyến của $l$ và $AB$, và các góc $\angle ECB$ và $\angle CBA$ là hai góc so le trong. Vì vậy $\angle ECB = b$.

Tại $C$, ba góc $\angle DCA$, $\angle ACB$ và $\angle BCE$ nằm cạnh nhau trên đường thẳng $l$, và cùng nhau chúng lấp đầy góc bẹt $\angle DCE$. Vì vậy theo @prop:prot-on-a-line,
$$a + c + b = 180^\circ.$$
Ta không dùng số đo nào của tam giác này, nên chứng minh đúng với mọi tam giác.
:::

::: figure fig:asum-proof {fig=s12-asum-proof width=0.65}
Đường thẳng $l$ qua $C$ song song với $AB$. Góc $a$ tại $A$ so le trong với góc $a$ tại $C$, và góc $b$ tại $B$ so le trong với góc $b$ tại $C$. Tại $C$ các góc $a$, $c$ và $b$ lấp đầy một góc bẹt.
:::

Đường thẳng $l$ không phải là một phần của tam giác. Ta vẽ nó để chứng minh thực hiện được. Nó là một đường kẻ phụ, giống như đường thẳng $k$ trong @ex:apl-zigzag. Nhiều chứng minh trong hình học bắt đầu bằng một đường kẻ phụ tốt.

Hãy xem chứng minh đã dùng những gì: đường thẳng song song qua một điểm, các góc so le trong bằng nhau, và các góc trên một đường thẳng. Hai điều đầu được chứng minh ở Chương 1, và điều thứ ba ở S7. Chứng minh rằng các góc so le trong bằng nhau cần đến sự kiện cơ bản về đường thẳng song song. Vì vậy tổng các góc phụ thuộc vào sự kiện cơ bản đó. Đây là lý do nó sai trên quả cầu, nơi không có đường thẳng nào song song.

## Năm kết quả từ tổng các góc

Một kết quả suy ra từ một định lý chỉ trong vài dòng được gọi là một hệ quả.

::: corollary cor:asum-third-angle (Góc thứ ba)
Nếu hai góc của một tam giác là $x$ và $y$, thì góc thứ ba là $180^\circ - x - y$. Vì vậy nếu hai góc của một tam giác bằng hai góc của một tam giác thứ hai, thì các góc thứ ba cũng bằng nhau.
:::

::: proof
Ba góc có tổng bằng $180^\circ$, nên góc thứ ba là $180^\circ - x - y$. Trong cả hai tam giác, số này là như nhau.
:::

Chương 6 dùng câu thứ hai cho các tam giác cùng hình dạng.

::: corollary cor:asum-right-triangle (Các góc của một tam giác vuông)
Trong một tam giác vuông, hai góc không phải là góc vuông đều nhọn, và chúng phụ nhau.
:::

::: proof
Hai góc còn lại có tổng bằng $180^\circ - 90^\circ = 90^\circ$. Vì vậy chúng [[complementary-angles|phụ nhau]], và mỗi góc nhỏ hơn $90^\circ$.
:::

::: corollary cor:asum-one-large (Nhiều nhất một góc lớn)
Một tam giác có nhiều nhất một góc là góc vuông hoặc góc tù. Hai góc còn lại của nó là góc nhọn.
:::

::: proof
Giả sử hai góc của một tam giác, mỗi góc bằng $90^\circ$ hoặc lớn hơn. Hai góc này có tổng bằng $180^\circ$ hoặc lớn hơn. Khi đó góc thứ ba bằng $0^\circ$ hoặc nhỏ hơn, mà một tam giác không có góc như vậy. Vì vậy nhiều nhất một góc bằng $90^\circ$ hoặc lớn hơn, và hai góc còn lại nhỏ hơn $90^\circ$.
:::

::: corollary cor:asum-sixty (Ba góc bằng nhau)
Nếu ba góc của một tam giác bằng nhau, thì mỗi góc bằng $60^\circ$. Nói riêng, mỗi góc của một tam giác đều bằng $60^\circ$.
:::

::: proof
Ba góc bằng nhau $x$ có tổng $3x = 180^\circ$, nên $x = 60^\circ$. Ở S7, việc gấp một tam giác cân cho thấy hai góc ở đáy của nó bằng nhau (@prop:shp-iso-base). Một tam giác đều là tam giác cân theo hai cách, nên ba góc của nó bằng nhau.
:::

Việc gấp giấy ở S7 là một hình ảnh, không phải một chứng minh. Chương 5 chứng minh rằng hai góc ở đáy của một tam giác cân bằng nhau bằng các tam giác bằng nhau (@thm:cng-base-angles). Sau đó, câu thứ hai của @cor:asum-sixty chỉ dựa trên các chứng minh.

::: corollary cor:asum-one-perpendicular (Một đường vuông góc từ một điểm)
Cho $l$ là một đường thẳng và $P$ là một điểm không nằm trên $l$. Khi đó chỉ có một đường thẳng qua $P$ vuông góc với $l$.
:::

::: proof
Giả sử hai đường thẳng khác nhau qua $P$ cùng vuông góc với $l$, và cắt $l$ tại $A$ và $B$, như trong @fig:asum-one-perp. Khi đó $A$ và $B$ là hai điểm khác nhau, vì hai đường thẳng chỉ gặp nhau tại $P$, và $P$ không nằm trên $l$. Vì vậy $PAB$ là một tam giác có một góc vuông tại $A$ và một góc vuông tại $B$. Theo @cor:asum-one-large, điều này không thể xảy ra. Vì vậy chỉ có một đường vuông góc.
:::

::: figure fig:asum-one-perp {fig=s12-asum-one-perp width=0.5}
Nếu hai đường thẳng qua $P$ cùng vuông góc với $l$, thì tam giác $PAB$ sẽ có hai góc vuông. Hình vẽ cho thấy một trường hợp không thể xảy ra.
:::

Chương 1 đã chứng minh cùng sự kiện này ở @prop:apl-one-perpendicular-through, bằng các đường thẳng song song. Chứng minh mới ngắn hơn, nhưng nó không cơ bản hơn: tổng các góc cũng dựa trên sự kiện cơ bản về đường thẳng song song.

## Tìm góc bằng phương trình

::: example ex:asum-equations (Các góc chưa biết trong một tam giác)
Hãy tìm các góc của mỗi tam giác.

(a) Các góc là $x$, $2x$ và $3x$. Theo @thm:asum-triangle-sum, $x + 2x + 3x = 180$, nên $6x = 180$ và $x = 30$. Các góc là $30^\circ$, $60^\circ$ và $90^\circ$. Đây là hình dạng của một trong hai chiếc ê ke trong hộp đồ dùng học tập.

(b) Các góc là $(x + 10)^\circ$, $(2x - 5)^\circ$ và $(x + 15)^\circ$. Khi đó $(x + 10) + (2x - 5) + (x + 15) = 180$, nên $4x + 20 = 180$, $4x = 160$ và $x = 40$. Các góc là $50^\circ$, $75^\circ$ và $55^\circ$. Kiểm tra: $50 + 75 + 55 = 180$.

(c) Một tam giác cân có góc $40^\circ$ nằm giữa hai cạnh bằng nhau. Hai góc ở đáy của nó bằng nhau, gọi là $y$. Khi đó $40 + 2y = 180$, nên $2y = 140$ và $y = 70$. Các góc ở đáy bằng $70^\circ$.
:::

::: pitfall pit:asum-big-triangle (Tam giác lớn hơn có góc lớn hơn)
Kim nói: “Tam giác của mình có các cạnh dài gấp đôi tam giác của Ben, nên các góc của nó có tổng bằng $360^\circ$.” Chứng minh của @thm:asum-triangle-sum không dùng độ dài nào. Một tam giác lớn và một tam giác nhỏ đều có tổng các góc bằng $180^\circ$. Khi các cạnh của một tam giác tăng gấp đôi, các góc của nó vẫn giữ nguyên.
:::

::: check chk:asum-proof
1. Hai góc của một tam giác là $38^\circ$ và $97^\circ$. Hãy tìm góc thứ ba.
2. Một tam giác có thể có các góc $91^\circ$, $90^\circ$ và $-1^\circ$ không? Hệ quả nào cho bạn biết ngay?
3. Một góc nhọn của một tam giác vuông bằng $27^\circ$. Hãy tìm góc kia.
4. Các góc của một tam giác là $(3x)^\circ$, $(x + 20)^\circ$ và $(2x - 20)^\circ$. Hãy tìm $x$ và ba góc.
5. Trong chứng minh của @thm:asum-triangle-sum, những góc nào là so le trong đối với cát tuyến $BC$?
:::
