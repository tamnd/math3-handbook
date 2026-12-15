---
title: Các góc của một hình tam giác
source: content/S7-shapes-area-and-volume/02-measuring-angles/05-prot-triangle-sum.md
source_hash: "9847e3a1"
translator: agent
reviewed_by: ""
---

Hãy vẽ một hình tam giác bất kỳ, to hay nhỏ, gầy hay béo. Đo ba góc của nó và cộng chúng lại. Trong bài này, bạn tìm ra mình được kết quả gì, và vì sao lần nào bạn cũng được kết quả đó.

## Đo và cộng

Lan, Ben và Kim mỗi bạn vẽ một hình tam giác và đo các góc của nó.

| Bạn | Các góc | Tổng |
| --- | --- | --- |
| Lan | $40^\circ$, $62^\circ$, $76^\circ$ | $178^\circ$ |
| Ben | $90^\circ$, $35^\circ$, $56^\circ$ | $181^\circ$ |
| Kim | $105^\circ$, $30^\circ$, $45^\circ$ | $180^\circ$ |

Ba hình tam giác trông khác nhau, nhưng ba tổng đều gần $180^\circ$. Mỗi số đọc có thể sai một độ, nên Lan và Ben có thể đã mắc các lỗi nhỏ. Tổng có luôn là $180^\circ$ không? Đo thật nhiều hình tam giác cũng không cho ta biết chắc điều đó. Ta cần một lý do.

## Xé các góc ra

Hãy cắt một hình tam giác ra từ giấy. Tô màu ba góc của nó. Rồi xé ba góc ra và đặt chúng cạnh nhau, với các đỉnh của chúng chụm ở một điểm, như trong @fig:prot-tear.

::: figure fig:prot-tear {fig=s7-prot-tear width=1}
(a) Một hình tam giác bằng giấy có các góc $50^\circ$, $60^\circ$ và $70^\circ$. (b) Ba góc đã xé ra xếp vừa cạnh nhau trên một đường thẳng: $50^\circ + 70^\circ + 60^\circ = 180^\circ$.
:::

Ba góc xếp khít với nhau trên một đường thẳng. Chúng lấp đầy một góc bẹt, nên chúng được $180^\circ$. Hãy thử với một hình tam giác khác. Lần nào bạn cũng được một đường thẳng. Đây là một phép thử tốt, nhưng nó chưa phải là một lý do. Tiếp theo là lý do.

## Vì sao tổng luôn là 180 độ

Trước hết ta cần một sự thật về các đường thẳng song song. Hãy vẽ hai đường thẳng song song và một đường thẳng thứ ba cắt cả hai, sao cho bạn thấy chữ Z. Hai góc nằm ở hai chỗ gấp của chữ Z bằng nhau. Để thấy điều này, hãy cắt hình chữ Z ra và quay nó nửa vòng quanh điểm giữa của nét xiên. Chữ Z nằm chồng khít lên chính nó, và mỗi góc ở chỗ gấp nằm chồng lên góc kia.

::: proposition prop:prot-triangle-sum (Các góc của một hình tam giác)
Trong mọi hình tam giác, ba góc cộng lại được $180^\circ$.
:::

::: proof (Vì sao lại như vậy)
Lấy một hình tam giác ABC, như trong @fig:prot-parallel. Gọi các góc của nó là a tại A, b tại B và c tại C. Vẽ đường thẳng đi qua C và song song với cạnh AB. Cạnh CA và hai đường thẳng song song tạo thành một chữ Z, nên góc giữa đường thẳng mới và CA, ở bên trái C, bằng a. Cũng như vậy, cạnh CB tạo thành một chữ Z thứ hai, nên góc ở bên phải C bằng b. Tại C, ba góc a, c và b nằm cạnh nhau trên đường thẳng mới. Theo @prop:prot-on-a-line, chúng cộng lại được $180^\circ$. Vậy $a + b + c = 180^\circ$. Ta không dùng số đo nào của hình tam giác này, nên chứng minh đúng với mọi hình tam giác.
:::

::: figure fig:prot-parallel {fig=s7-prot-parallel width=0.6}
Một hình tam giác ABC với đường thẳng đi qua C song song với AB. Các dấu mũi tên chỉ hai đường thẳng song song. Góc a tại A xuất hiện lại tại C ở bên trái, và góc b tại B xuất hiện lại tại C ở bên phải.
:::

::: example ex:prot-missing-triangle (Góc còn thiếu)
Hai góc của một hình tam giác là $48^\circ$ và $67^\circ$. Cùng nhau chúng được $48 + 67 = 115$ độ. Vậy góc thứ ba là $180 - 115 = 65$ độ.
:::

::: example ex:prot-right-triangle (Một hình tam giác có một góc vuông)
Một góc của một hình tam giác là góc vuông và một góc thứ hai là $34^\circ$. Hai góc còn lại cùng nhau được $180 - 90 = 90$ độ. Vậy góc thứ ba là $90 - 34 = 56$ độ.
:::

::: pitfall pit:prot-two-obtuse (Hai góc lớn không vừa)
Ben thử vẽ một hình tam giác có hai góc tù, $100^\circ$ và $95^\circ$. Bạn ấy không vẽ được: hai góc đó được $195^\circ$, lớn hơn cả ba góc cộng lại. Một hình tam giác có nhiều nhất một góc vuông hoặc góc tù. Hai góc còn lại luôn là góc nhọn.
:::

## Bốn cạnh và nhiều hơn

Một hình bốn cạnh có bốn góc. Hãy vẽ một đoạn thẳng từ một góc đến góc đối diện, như trong @fig:prot-polygons (a). Đoạn thẳng này là một đường chéo. Nó cắt hình thành hai hình tam giác.

::: figure fig:prot-polygons {fig=s7-prot-polygons width=0.95}
(a) Một đường chéo cắt một hình bốn cạnh thành hai hình tam giác, nên các góc của nó cộng lại được $2 \times 180^\circ = 360^\circ$. (b) Hai đường chéo từ một góc cắt một hình năm cạnh thành ba hình tam giác, nên các góc của nó cộng lại được $3 \times 180^\circ = 540^\circ$.
:::

::: proposition prop:prot-four-sides (Các góc của một hình bốn cạnh)
Trong một hình bốn cạnh không có góc nào lõm vào trong, bốn góc cộng lại được $360^\circ$.
:::

::: proof (Vì sao lại như vậy)
Đường chéo cắt hình thành hai hình tam giác. Các góc của hai hình tam giác gộp lại thành bốn góc của hình: hai góc của hình bị đường chéo cắt thành hai phần, và hai phần đó thuộc hai hình tam giác khác nhau. Mỗi hình tam giác cho $180^\circ$, nên bốn góc được $180 + 180 = 360$ độ.
:::

Hình chữ nhật khớp với quy tắc: nó có bốn góc vuông, và $4 \times 90 = 360$. Cũng như vậy, một hình năm cạnh là ba hình tam giác, nên các góc của nó cộng lại được $3 \times 180 = 540$ độ.

::: check chk:prot-triangle
1. Hai góc của một hình tam giác là $70^\circ$ và $50^\circ$. Góc thứ ba lớn bao nhiêu?
2. Một hình tam giác có thể có các góc $90^\circ$, $60^\circ$ và $40^\circ$ không? Hãy nói vì sao.
3. Ba góc của một hình bốn cạnh là $90^\circ$, $90^\circ$ và $70^\circ$. Góc thứ tư lớn bao nhiêu?
:::
