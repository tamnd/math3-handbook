---
title: "Cắt hình tròn thành các hình quạt"
source: content/S7-shapes-area-and-volume/09-area-of-a-circle/02-disc-cut-and-move.md
source_hash: "49862bc4"
translator: agent
reviewed_by: ""
---


Đếm ô vuông cho một ước lượng, nhưng không cho một quy tắc. Ở Chương 7, bạn đã tìm ra các quy tắc bằng cách cắt một hình và di chuyển các mảnh. Bây giờ bạn làm điều tương tự với một hình tròn.

## Hình quạt

Cắt một chiếc bánh tròn từ tâm ra mép, hết lần này tới lần khác, và bạn được các miếng bánh. Một **hình quạt** là một phần của hình tròn nằm giữa hai đường thẳng đi từ tâm ra mép. Hai cạnh thẳng của nó là các bán kính của hình tròn, và cạnh thứ ba của nó là một phần của đường tròn.

Ở @fig:disc-sectors (a), một hình tròn được cắt thành 8 hình quạt giống hệt nhau. Một trong số chúng được viền đậm. Mỗi hình quạt có một góc $360^\circ \div 8 = 45^\circ$ ở tâm. Ở (b), hình tròn được cắt thành 16 hình quạt, mỗi hình quạt có một góc $22.5^\circ$.

::: figure fig:disc-sectors {fig=s7-disc-sectors width=0.75}
(a) Một hình tròn được cắt thành 8 hình quạt, với một hình quạt được viền đậm. (b) Cùng hình tròn đó được cắt thành 16 hình quạt. Nửa trên màu sẫm và nửa dưới màu nhạt.
:::

## Xếp các hình quạt cạnh nhau

Bây giờ hãy cắt rời 8 hình quạt và xếp chúng thành một hàng. Đặt một hình quạt màu nhạt với mũi hướng lên và cạnh cong ở dưới. Cạnh nó, đặt một hình quạt màu sẫm với mũi hướng xuống và cạnh cong ở trên. Cứ tiếp tục như vậy, nhạt và sẫm xen kẽ nhau. Các cạnh thẳng của hai hình quạt kề nhau khớp với nhau, vì mọi cạnh thẳng đều là bán kính, và mọi bán kính của một hình tròn đều dài bằng nhau. Hãy nhìn hàng thứ nhất của @fig:disc-rearrange.

::: figure fig:disc-rearrange {fig=s7-disc-rearrange width=0.75}
Các hình quạt của một hình tròn được xếp cạnh nhau, với mũi lần lượt hướng lên và hướng xuống. Hàng trên: 8 hình quạt. Hàng giữa: 16 hình quạt. Hàng dưới: 32 hình quạt.
:::

Hình mới có cùng diện tích với hình tròn, vì ta chỉ cắt và di chuyển các mảnh. Với 8 hình quạt, cạnh trên và cạnh dưới của nó lượn sóng. Bạn cắt càng nhiều hình quạt, hình đó càng gần với một hình bình hành.

::: example ex:disc-paper (Làm bằng giấy)
Vẽ một hình tròn có bán kính 6 cm trên giấy cứng. Dùng thước đo góc (Chương 2) vẽ 8 đường thẳng đi qua tâm, cách nhau $22.5^\circ$. Chúng cắt hình tròn thành 16 hình quạt. Tô màu nửa trên, cắt rời các hình quạt và dán chúng lên một tờ giấy thành một hàng, mũi lần lượt hướng lên và hướng xuống. Đo hàng đó. Đáy của nó dài gần 19 cm, chưa tới 19 cm một chút, và nó cao gần 6 cm.
:::

## Các cạnh của hình mới

Đáy của hình mới dài bao nhiêu? Hãy nhìn cạnh dưới của một hàng ở @fig:disc-rearrange. Nó gồm các cạnh cong của những hình quạt màu nhạt. Các cạnh này đến từ nửa dưới của hình tròn. Vậy đáy bằng một nửa chu vi hình tròn. Cạnh trên gồm các cạnh cong của những hình quạt màu sẫm, tức nửa trên của hình tròn, nên nó là nửa còn lại của chu vi hình tròn.

Hình đó cao bao nhiêu? Mỗi hình quạt đứng từ mũi của nó tới cạnh cong, nên chiều cao gần bằng bán kính $r$. Với nhiều hình quạt hơn, các cạnh cong phẳng hơn, và chiều cao càng gần $r$. @fig:disc-limit cho thấy hình đó trở thành gì khi có càng lúc càng nhiều hình quạt: một hình chữ nhật, với bán kính là chiều cao và một nửa chu vi hình tròn là chiều dài.

::: figure fig:disc-limit {fig=s7-disc-limit width=0.85}
(a) Một hình tròn bán kính $r$. Nửa trên của mép màu sẫm, và nửa dưới màu xám. (b) Với càng lúc càng nhiều hình quạt, hình đó trở thành một hình chữ nhật có chiều cao $r$. Cạnh trên của nó là nửa mép màu sẫm và cạnh dưới là nửa mép màu xám.
:::

Ở Chương 8, bạn đã học rằng chu vi hình tròn là $2 \times \pi \times r$. Một nửa của nó là $\pi \times r$. Vậy hình chữ nhật dài $\pi \times r$ và cao $r$, và diện tích của nó là $\pi \times r \times r$. Với 3.14 cho $\pi$, diện tích đó vào khoảng $3.14 \times r \times r$.

::: proposition prop:disc-area (Diện tích hình tròn)
Diện tích của một hình tròn có bán kính $r$ là
$$\text{diện tích} = \pi \times r \times r.$$
Với 3.14 cho $\pi$, diện tích vào khoảng $3.14 \times r \times r$.
:::

::: proof (Vì sao lại như vậy)
Cắt hình tròn thành nhiều hình quạt giống hệt nhau, rồi xếp chúng cạnh nhau với mũi lần lượt hướng lên và hướng xuống. Các mảnh giữ nguyên diện tích, nên hình mới có diện tích của hình tròn. Đáy của nó là một nửa chu vi hình tròn, tức $\pi \times r$, và chiều cao của nó gần bằng $r$. Ta cắt càng nhiều hình quạt, hình đó càng gần một hình bình hành có đáy này và chiều cao này. Vậy diện tích của hình tròn gần với đáy nhân chiều cao, $\pi \times r \times r$, gần bao nhiêu tùy ý (Chương 7). Diện tích không thể lớn hơn hay nhỏ hơn số này, nên nó bằng số này.
:::

Quy tắc nói rằng một hình tròn phủ khoảng 3.14 hình vuông bán kính, như ở @fig:disc-radius-squares (b).

::: example ex:disc-check-count (Kiểm tra phép đếm)
Hình tròn ở @fig:disc-grid có bán kính 5 cm. Theo quy tắc, diện tích của nó là $3.14 \times 5 \times 5 = 3.14 \times 25 = 78.5\ \text{cm}^2$. Phép đếm ô vuông cho khoảng 80. Quy tắc khớp với phép đếm, và nó chính xác hơn. Nó cũng khớp với @prop:disc-trap, vì 78.5 nằm giữa 50 và 100.
:::

::: note {for=history}
Nhà khoa học Hy Lạp Archimedes đã chứng minh một quy tắc giống quy tắc này khoảng 2200 năm trước. Ông chỉ ra rằng một hình tròn có cùng diện tích với một tam giác vuông có một cạnh dài bằng bán kính và cạnh kia dài bằng chu vi hình tròn [@heath1897]. Tam giác đó có diện tích $r \times \text{chu vi hình tròn} \div 2$, chính là diện tích của hình chữ nhật của chúng ta.
:::

::: check chk:disc-cut
1. Một hình tròn được cắt thành 12 hình quạt giống hệt nhau. Góc ở tâm của mỗi hình quạt là bao nhiêu?
2. Một hình tròn có bán kính 10 cm, và chu vi hình tròn của nó là 62.8 cm. Các hình quạt được xếp cạnh nhau. Hình mới dài khoảng bao nhiêu và cao khoảng bao nhiêu? Diện tích của nó là bao nhiêu?
3. Vì sao các cạnh thẳng của hai hình quạt kề nhau khớp với nhau?
:::
