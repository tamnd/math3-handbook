---
title: Các góc trên một đường thẳng và quanh một điểm
source: content/S7-shapes-area-and-volume/02-measuring-angles/04-prot-angles-on-a-line.md
source_hash: "eb7f6ef7"
translator: agent
reviewed_by: ""
---

Đôi khi bạn tìm được một góc mà không cần thước đo góc. Bạn dùng các góc mà bạn đã biết, rồi cộng hoặc trừ. Trong bài này, bạn tìm ra ba sự thật giúp bạn làm điều đó.

## Các góc trên một đường thẳng

Hãy nhìn @fig:prot-on-a-line (a). Một tia bắt đầu ở một điểm của một đường thẳng. Nó cắt góc bẹt thành hai góc, $50^\circ$ và $130^\circ$. Cùng nhau chúng được $50 + 130 = 180$ độ.

::: figure fig:prot-on-a-line {fig=s7-prot-on-a-line width=1}
(a) Một tia đi ra từ một điểm của một đường thẳng tạo thành hai góc, và $50^\circ + 130^\circ = 180^\circ$. (b) Hai tia tạo thành ba góc: $40^\circ$, $75^\circ$ và một góc chưa biết.
:::

::: proposition prop:prot-on-a-line (Các góc trên một đường thẳng)
Một số tia bắt đầu ở cùng một điểm của một đường thẳng, và tất cả nằm về cùng một phía. Các góc giữa chúng lấp đầy góc bẹt. Khi đó các góc này cộng lại được $180^\circ$.
:::

::: proof (Vì sao lại như vậy)
Các góc lấp đầy góc bẹt, không có chỗ hở và không chồng lên nhau. Vậy cùng nhau chúng tạo thành cùng một lượng quay như góc bẹt. Một góc bẹt là nửa vòng, và nửa vòng là $180^\circ$.
:::

::: example ex:prot-third-angle (Góc thứ ba trên một đường thẳng)
Trong @fig:prot-on-a-line (b), hai trong ba góc là $40^\circ$ và $75^\circ$. Cùng nhau chúng được $40 + 75 = 115$ độ. Ba góc cộng lại được $180^\circ$, nên góc thứ ba là $180 - 115 = 65$ độ. Hãy kiểm tra bằng thước đo góc: bạn cũng đọc được $65^\circ$.
:::

## Các góc quanh một điểm

Bây giờ hãy vẽ một số tia đi ra từ một điểm theo mọi hướng, như trong @fig:prot-around. Các góc giữa chúng đi trọn một vòng.

::: figure fig:prot-around {fig=s7-prot-around width=0.55}
Bốn tia đi ra từ một điểm tạo thành bốn góc: $100^\circ$, $70^\circ$, $80^\circ$ và một góc chưa biết.
:::

::: proposition prop:prot-around-point (Các góc quanh một điểm)
Một số tia bắt đầu ở cùng một điểm. Các góc giữa chúng, góc này tiếp góc kia, đi trọn một vòng. Khi đó các góc này cộng lại được $360^\circ$.
:::

::: proof (Vì sao lại như vậy)
Các góc lấp đầy một vòng, không có chỗ hở và không chồng lên nhau. Một vòng là $360^\circ$.
:::

::: example ex:prot-around (Góc thứ tư)
Trong @fig:prot-around, ba góc là $100^\circ$, $70^\circ$ và $80^\circ$. Chúng được $100 + 70 + 80 = 250$ độ. Vậy góc thứ tư là $360 - 250 = 110$ độ. Nó là góc tù, và trong hình nó trông giống góc tù, nên đáp án hợp lý.
:::

::: pitfall pit:prot-180-or-360 (180 hay 360?)
Ben dùng 180 cho các góc quanh một điểm và được góc thứ tư là $180 - 250$, một số nhỏ hơn 0. Hãy hỏi trước: các góc lấp đầy nửa vòng hay một vòng? Các góc ở một phía của một đường thẳng lấp đầy nửa vòng, $180^\circ$. Các góc đi trọn một vòng quanh một điểm lấp đầy một vòng, $360^\circ$.
:::

## Các góc đối đỉnh

Hãy mở một cái kéo. Hai lưỡi kéo cắt nhau như hai đường thẳng, và chúng tạo thành bốn góc ở con ốc. @fig:prot-opposite cho thấy hai đường thẳng cắt nhau. Các góc a và c đối diện nhau. Các góc b và d cũng vậy. Hai góc đối diện nhau như thế được gọi là hai góc đối đỉnh.

::: figure fig:prot-opposite {fig=s7-prot-opposite width=0.6}
Hai đường thẳng cắt nhau tạo thành bốn góc a, b, c và d. Góc a đối diện với c, và b đối diện với d.
:::

::: proposition prop:prot-opposite (Hai góc đối đỉnh thì bằng nhau)
Hai đường thẳng cắt nhau tại một điểm. Khi đó các góc đối đỉnh bằng nhau: $a = c$ và $b = d$.
:::

::: proof (Vì sao lại như vậy)
Các góc a và b nằm cạnh nhau trên một đường thẳng, nên $a + b = 180^\circ$. Các góc b và c nằm cạnh nhau trên đường thẳng kia, nên $b + c = 180^\circ$. Vậy a và c đều là phần mà b cần thêm để được $180^\circ$. Cả hai đều bằng $180^\circ - b$, nên $a = c$. Cũng như vậy, $b$ và $d$ đều bằng $180^\circ - c$, nên $b = d$.
:::

::: example ex:prot-scissors (Cái kéo)
Lan mở cái kéo sao cho hai lưỡi kéo tạo thành một góc $40^\circ$. Khi đó góc đối đỉnh, giữa hai tay cầm, cũng là $40^\circ$. Mỗi góc trong hai góc còn lại là $180 - 40 = 140$ độ. Kiểm tra: $40 + 140 + 40 + 140 = 360$, đúng như các góc quanh một điểm phải cộng lại được.
:::

::: check chk:prot-line
1. Hai góc nằm cạnh nhau trên một đường thẳng. Một góc là $72^\circ$. Góc kia lớn bao nhiêu?
2. Ba góc quanh một điểm là $90^\circ$, $90^\circ$ và $135^\circ$. Góc thứ tư lớn bao nhiêu?
3. Hai đường thẳng cắt nhau. Một trong bốn góc là $25^\circ$. Ba góc còn lại lớn bao nhiêu?
:::
