---
title: Phân loại hình tam giác theo góc
source: content/S7-shapes-area-and-volume/03-family-of-shapes/03-shp-triangles-by-angles.md
source_hash: "b168afaa"
translator: agent
reviewed_by: ""
---

Ở Mục 2, bạn đã phân loại các hình tam giác theo cạnh. Bây giờ bạn phân loại chúng theo góc. Hãy dùng ê ke giấy của bạn từ Chương 1, hoặc một thước đo góc.

## Ba loại hình tam giác

Hãy nhìn góc lớn nhất của một hình tam giác. Góc đó quyết định loại của hình tam giác.

- Một **tam giác vuông** có một [[right-angle|góc vuông]].
- Một **tam giác nhọn** có ba [[acute-angle|góc nhọn]].
- Một **tam giác tù** có một [[obtuse-angle|góc tù]].

@fig:shp-by-angles cho thấy mỗi loại một hình tam giác. Hình vuông nhỏ đánh dấu góc vuông. Các cung đánh dấu các góc nhọn ở (b) và góc tù ở (c).

::: figure fig:shp-by-angles {fig=s7-shp-by-angles width=0.75}
Các hình tam giác được phân loại theo góc: một tam giác vuông, một tam giác nhọn và một tam giác tù.
:::

Trong một tam giác vuông, hai cạnh tạo nên góc vuông thì [[perpendicular|vuông góc]] với nhau. Một góc của trang giấy được cắt theo một đường thẳng từ mép này sang mép kia cho ta một tam giác vuông. Một cái ê ke cũng vậy.

## Chỉ một góc lớn

Các nghĩa ở trên nói “một góc vuông” và “một góc tù”. Một hình tam giác có thể có hai góc vuông, hoặc một góc vuông và một góc tù được không? Hãy thử xem. Vẽ một cạnh AB. Tại A và tại B, vẽ hai cạnh kia sao cho chúng tạo với AB các góc vuông. @fig:shp-two-right (a) cho thấy điều gì xảy ra.

::: figure fig:shp-two-right {fig=s7-shp-two-right width=0.65}
(a) Với các góc vuông tại A và tại B, hai cạnh đi lên song song cạnh nhau và không bao giờ gặp nhau. (b) Với các góc tù tại A và tại B, chúng ngả ra xa nhau.
:::

Hai cạnh đều vuông góc với AB, nên chúng [[parallel|song song]], và chúng không bao giờ gặp nhau. Không có đỉnh thứ ba, nên không có hình tam giác. Ở (b), các cạnh ngả ra xa nhau, và chúng lại càng không gặp nhau.

::: proposition prop:shp-one-large (Nhiều nhất một góc lớn)
Một hình tam giác có nhiều nhất một góc là góc vuông hoặc góc tù. Hai góc còn lại của nó là góc nhọn.
:::

::: proof (Vì sao lại như vậy)
Một góc vuông là $90^\circ$, và một góc tù lớn hơn $90^\circ$. Giả sử một hình tam giác có hai góc từ $90^\circ$ trở lên. Hai góc này cộng lại sẽ được $90 + 90 = 180$ độ hoặc hơn. Nhưng cả ba góc của một hình tam giác cộng lại được đúng $180^\circ$ (@prop:prot-triangle-sum). Khi đó không còn gì cho góc thứ ba, mà một hình tam giác có ba góc. Vậy nhiều nhất một góc từ $90^\circ$ trở lên, và hai góc kia nhỏ hơn $90^\circ$: chúng là góc nhọn.
:::

Vậy mọi hình tam giác đều có ít nhất hai góc nhọn. Để phân loại một hình tam giác theo góc, bạn chỉ cần nhìn góc lớn nhất của nó. Nếu góc đó nhọn, thì cả ba góc đều nhọn.

::: example ex:shp-third-angle (Tìm loại từ hai góc)
Một hình tam giác có các góc $50^\circ$ và $60^\circ$. Góc thứ ba là $180 - 50 - 60 = 70$ độ. Góc lớn nhất là $70^\circ$, nên hình tam giác là tam giác nhọn. Một hình tam giác có các góc $35^\circ$ và $55^\circ$ có góc thứ ba là $180 - 35 - 55 = 90$ độ, nên nó là một tam giác vuông. Một hình tam giác có các góc $20^\circ$ và $40^\circ$ có góc thứ ba là $120^\circ$, nên nó là tam giác tù.
:::

## Phân loại theo hai cách cùng lúc

Mỗi hình tam giác có một loại theo cạnh và một loại theo góc. Ta có thể ghép hai cách đó vào một bảng có ba hàng và ba cột, như trong @fig:shp-sort-table.

::: figure fig:shp-sort-table {fig=s7-shp-sort-table width=0.7}
Các hình tam giác được phân loại theo cạnh (các hàng) và theo góc (các cột). Hai ô để trống.
:::

Bảy trong chín ô có một hình tam giác. Hai ô có dấu gạch chéo để trống. Mỗi góc của một tam giác đều bằng $60^\circ$ (@prop:shp-equi-angles), nên một tam giác đều luôn là tam giác nhọn. Nó không bao giờ là tam giác vuông và không bao giờ là tam giác tù.

::: example ex:shp-set-squares (Hai cái ê ke)
Một hộp đồ dùng học tập thường có hai cái ê ke. Cả hai đều là tam giác vuông. Ở cái thứ nhất, hai cạnh ở góc vuông bằng nhau. Vậy nó là một tam giác vuông cân. Hai góc ở đáy của nó bằng nhau theo @prop:shp-iso-base, và chúng cộng lại được $90^\circ$, nên mỗi góc là $45^\circ$. Cái ê ke thứ hai có các góc $30^\circ$, $60^\circ$ và $90^\circ$. Ba góc của nó khác nhau. Nếu hai cạnh của nó bằng nhau, thì hai góc của nó sẽ bằng nhau theo @prop:shp-iso-base. Vậy không có hai cạnh nào bằng nhau, và nó là một tam giác vuông thường.
:::

::: check chk:shp-angles
1. Một hình tam giác có các góc $45^\circ$ và $45^\circ$. Hãy tìm góc thứ ba. Phân loại hình tam giác theo góc và theo cạnh.
2. Một hình tam giác có thể có các góc $100^\circ$ và $85^\circ$ được không? Hãy nói vì sao.
3. Một tam giác cân có thể là tam giác tù được không? Hãy vẽ một hình như vậy hoặc nói vì sao không.
:::
