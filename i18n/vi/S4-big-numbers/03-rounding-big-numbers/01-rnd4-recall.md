---
title: Số tròn chục gần nhất và số tròn trăm gần nhất
source: content/S4-big-numbers/03-rounding-big-numbers/01-rnd4-recall.md
source_hash: "64c998ef"
translator: agent
reviewed_by: ""
---

Ở S2, Chương 7, bạn đã học cách [[round|làm tròn]] một số đến số tròn chục gần nhất và số tròn trăm gần nhất. Ở đây chúng ta làm lại việc đó với các số có bốn chữ số.

## Làm tròn 4372

Hãy nhìn 4372 trên hai tia số của @fig:s4-rnd4-recall.

::: figure fig:s4-rnd4-recall {fig=s4-rnd4-recall width=1}
(a) 4372 nằm giữa 4370 và 4380. Nó cách 4370 là 2 và cách 4380 là 8. (b) 4372 nằm giữa 4300 và 4400. Nó cách 4300 là 72 và cách 4400 là 28. Các đường nét đứt đánh dấu các điểm giữa.
:::

Để làm tròn đến số tròn chục gần nhất, hãy tìm hai số tròn chục mà 4372 nằm giữa: 4370 và 4380. 4372 cách 4370 là 2 và cách 4380 là 8, như trong hình (a). Vậy 4370 là số tròn chục gần hơn, và 4372 được làm tròn thành 4370.

Để làm tròn đến số tròn trăm gần nhất, hãy tìm hai số tròn trăm mà 4372 nằm giữa: 4300 và 4400. 4372 cách 4300 là 72 và cách 4400 là 28, như trong hình (b). Vậy 4400 là số tròn trăm gần hơn. Làm tròn đến số tròn trăm gần nhất, 4372 thành 4400. Bạn cũng có thể thấy điều đó nhờ điểm giữa: điểm giữa của 4300 và 4400 là 4350, và 72 lớn hơn 50, nên 4372 đã vượt qua điểm giữa.

## Số ở giữa được làm tròn lên

Còn 4350 thì sao? Nó nằm ở giữa, cách 4300 là 50 và cách 4400 là 50. Hai số tròn trăm đều gần như nhau. Cũng như ở S2, mọi người thống nhất một quy tắc: một số ở giữa được làm tròn lên. Vậy 4350 được làm tròn thành 4400. Tương tự, làm tròn đến số tròn chục gần nhất, 4375 thành 4380.

::: example ex:rnd4-four-digits (Làm tròn một vài số)
Làm tròn 6819 và 2350 đến số tròn chục gần nhất và đến số tròn trăm gần nhất.

*Đáp án.* 6819 nằm giữa 6810 và 6820. Nó cách 6810 là 9 và cách 6820 là 1, nên làm tròn đến số tròn chục gần nhất thì được 6820. Nó nằm giữa 6800 và 6900, và chỉ vượt 6800 có 19, nên làm tròn đến số tròn trăm gần nhất thì được 6800. 2350 đã là một số tròn chục, nên làm tròn đến số tròn chục gần nhất thì nó vẫn là 2350. Nó là điểm giữa của 2300 và 2400, nên làm tròn đến số tròn trăm gần nhất thì được làm tròn lên thành 2400.
:::

::: pitfall pit:rnd4-cut-off (Làm tròn không phải là cắt bỏ)
Ben làm tròn 4372 đến số tròn trăm gần nhất. Bạn ấy giữ 43 trăm và viết 4300. Nhưng 4372 cách 4300 là 72 và chỉ cách 4400 là 28. Làm tròn không cắt bỏ các chữ số. Làm tròn là tìm số gần hơn trong hai số tròn trăm.
:::

::: check chk:rnd4-recall
1. Làm tròn 3846 đến số tròn chục gần nhất và đến số tròn trăm gần nhất.
2. Làm tròn 7250 đến số tròn trăm gần nhất.
3. 1608 nằm giữa hai số tròn trăm nào? Số nào gần hơn?
:::
