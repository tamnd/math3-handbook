---
title: Các phần của hình tròn
source: content/S7-shapes-area-and-volume/08-around-a-circle/01-circum-parts.md
source_hash: "550629dc"
translator: agent
reviewed_by: ""
---

Bạn đã gặp [[circle|hình tròn]] ở S1. Đường bao của nó là một đường cong tròn, và mọi điểm trên đường cong đó cách đều một điểm ở chính giữa. Trong mục này, bạn đặt tên cho điểm đó và khoảng cách đó, và bạn học hai cách vẽ một hình tròn.

## Tâm, bán kính và đường kính

Hãy nhìn @fig:circum-parts (a). Điểm O ở chính giữa là **tâm** của hình tròn. Mọi điểm trên đường tròn đều cách O một khoảng như nhau. Một [[line-segment|đoạn thẳng]] đi từ tâm tới một điểm trên đường tròn là một **bán kính** của hình tròn. Một hình tròn có nhiều **bán kính**. Mọi bán kính của một hình tròn đều dài bằng nhau, và ta cũng gọi độ dài này là bán kính. Ta viết $r$ cho nó.

::: figure fig:circum-parts {fig=s7-circum-parts width=0.9}
(a) Tâm O và bốn bán kính. Mọi bán kính đều dài bằng nhau. (b) Một đường kính BC đi từ một phía của hình tròn sang phía bên kia qua tâm. Nó gồm hai bán kính.
:::

Bây giờ hãy nhìn @fig:circum-parts (b). Đoạn thẳng BC đi từ một điểm trên đường tròn, qua tâm, sang phía bên kia. Nó là một **đường kính** của hình tròn. Ta cũng gọi độ dài của nó là đường kính, và ta viết $d$ cho nó. Đường kính là độ dài bề ngang của hình tròn ở chỗ rộng nhất. Một cái đĩa “có bề ngang 24 cm” có đường kính 24 cm.

Đường kính BC gồm hai bán kính, OB và OC. Các dấu trên chúng cho thấy chúng dài bằng nhau. Điều này cho quy tắc đầu tiên của chương.

::: proposition prop:circum-diameter (Đường kính và bán kính)
Đường kính của một hình tròn bằng hai lần bán kính của nó, và bán kính bằng một nửa đường kính:
$$d = 2 \times r, \qquad r = d \div 2.$$
:::

::: proof (Vì sao lại như vậy)
Một đường kính đi qua tâm O, nên O chia nó thành hai phần. Mỗi phần đi từ tâm tới một điểm trên đường tròn, nên mỗi phần là một bán kính. Hai bán kính có cùng độ dài $r$, nên đường kính là $r + r = 2 \times r$.
:::

::: example ex:circum-d-and-r (Từ cái này sang cái kia)
Một đồng xu có bán kính 1.25 cm. Đường kính của nó là $2 \times 1.25 = 2.5$ cm. Một cái bàn tròn có bề ngang 1.2 m. Đó là đường kính của nó, nên bán kính của nó là $1.2 \div 2 = 0.6$ m, tức 60 cm.
:::

## Vẽ một hình tròn

Một cái compa có hai chân: một chân có đầu nhọn, và chân kia giữ một cây bút chì. Hãy nhìn @fig:circum-draw (a). Để vẽ một hình tròn có bán kính 3 cm, hãy mở compa sao cho đầu nhọn và đầu bút chì cách nhau 3 cm trên thước. Đặt đầu nhọn lên giấy ở tâm. Rồi xoay compa bằng phần đầu và để bút chì đi trọn một vòng. Đừng thay đổi độ mở trong khi xoay.

::: figure fig:circum-draw {fig=s7-circum-draw width=0.9}
(a) Một cái compa mở 3 cm. Đầu nhọn đứng yên ở tâm, và bút chì đi một vòng. (b) Một cái ghim, một vòng dây và một cây bút chì làm cùng việc đó cho một hình tròn lớn.
:::

Compa vẽ được vì khoảng cách từ đầu nhọn tới bút chì không thay đổi. Vậy mọi điểm mà bút chì vẽ đều cách tâm 3 cm, và đó chính là một hình tròn.

Với một hình tròn lớn, như một bồn hoa trong vườn, compa quá nhỏ. Hãy nhìn @fig:circum-draw (b). Cắm một cái ghim hay một cái que ở tâm. Buộc một sợi dây vào đó, và buộc một cây bút chì hay một cái que vào đầu kia. Giữ dây căng và đi trọn một vòng. Độ dài của sợi dây từ cái ghim tới bút chì là bán kính.

## Tìm tâm

Một hình tròn bằng giấy không có dấu ở tâm. Bạn có thể tìm tâm bằng cách gấp. Ở Chương 4, bạn đã thấy rằng mọi đường thẳng đi qua tâm của hình tròn đều là một trục đối xứng. Vậy nếu bạn gấp đôi một hình tròn sao cho hai nửa trùng khít nhau, nếp gấp đi qua tâm. Nếp gấp là một đường kính. Hãy nhìn @fig:circum-fold-centre.

::: figure fig:circum-fold-centre {fig=s7-circum-fold-centre width=0.7}
(a) Gấp đôi hình tròn: nếp gấp là một đường kính. (b) Gấp nó lần nữa theo một hướng khác. Hai nếp gấp cắt nhau tại tâm.
:::

Gấp đôi hình tròn một lần rồi mở ra. Rồi gấp đôi nó theo một hướng khác và lại mở ra. Mỗi nếp gấp là một đường kính, và mỗi đường kính đi qua tâm. Hai đường kính khác nhau cắt nhau tại một điểm, nên điểm đó là tâm.

::: pitfall pit:circum-r-or-d (Bán kính hay đường kính?)
Hãy đọc kỹ từng câu hỏi. Một bánh xe “có bề ngang 6 cm” có đường kính 6 cm và bán kính 3 cm. Một cái compa “mở 6 cm” vẽ một hình tròn có bán kính 6 cm, và đường kính của nó là 12 cm. Đường kính là đoạn dài: nó đi hết bề ngang.
:::

::: check chk:circum-parts
1. Một hình tròn có bán kính 4.5 cm. Đường kính của nó là bao nhiêu?
2. Một cái ao tròn có bề ngang 7 m. Bán kính của nó là bao nhiêu?
3. Bạn phải mở compa rộng bao nhiêu để vẽ một hình tròn có đường kính 10 cm?
4. Kim vẽ một hình tròn bằng một sợi dây dài 2.5 m, tính từ cái cọc tới cái que. Hình tròn của bạn ấy có bề ngang bao nhiêu?
:::
