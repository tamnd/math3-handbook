---
title: Số tròn chục gần nhất
source: content/S2-adding-and-subtracting/07-check-and-estimate/02-nearest-ten.md
source_hash: "6858ca6d"
translator: agent
reviewed_by: ""
---

Lan có 47 viên bi. Bạn của Lan hỏi Lan có bao nhiêu viên, và Lan nói “khoảng 50”. Vì sao là 50, mà không phải 40? Hãy nhìn tia số trong @fig:est-round-ten. 47 nằm giữa 40 và 50. Từ 47 đến 50 là 3 bước. Từ 47 lùi về 40 là 7 bước. Vậy 50 là số tròn chục gần hơn.

::: figure fig:est-round-ten {fig=s2-est-round-ten width=0.8}
Các số từ 40 đến 50. 43 gần 40 hơn, và 47 gần 50 hơn. Đường nét đứt đánh dấu 45, ở giữa.
:::

Khi bạn thay một số bằng số tròn chục gần nhất, bạn **làm tròn** số đó đến số tròn chục gần nhất. Vậy 47 được làm tròn thành 50. Và 43 được làm tròn thành 40, vì 43 cách 40 là 3 bước và cách 50 là 7 bước.

Còn 45 thì sao? Nó nằm ở giữa: cách 40 là 5 bước và cách 50 là 5 bước. Hai số tròn chục đều cách 45 như nhau. Vì vậy, mọi người thống nhất một quy tắc: một số ở giữa được làm tròn lên. 45 được làm tròn thành 50.

::: proposition prop:est-round-ten (Làm tròn đến số tròn chục gần nhất)
Để làm tròn một số đến số tròn chục gần nhất, hãy nhìn chữ số hàng đơn vị của nó. Nếu đó là 0, 1, 2, 3 hoặc 4, hãy làm tròn xuống: giữ nguyên số chục, và đổi chữ số hàng đơn vị thành 0. Nếu đó là 5, 6, 7, 8 hoặc 9, hãy làm tròn lên: thêm một chục, và đổi chữ số hàng đơn vị thành 0.
:::

::: proof (Vì sao lại như vậy)
Giả sử chữ số hàng đơn vị là $d$. Khi đó số tròn chục ở dưới cách $d$ bước về phía sau, và số tròn chục ở trên cách $10 - d$ bước về phía trước. Khi $d$ là 0, 1, 2, 3 hoặc 4, $d$ nhỏ hơn $10 - d$, nên số tròn chục ở dưới gần hơn. Khi $d$ là 6, 7, 8 hoặc 9, số tròn chục ở trên gần hơn. Khi $d$ là 5, cả hai đều cách 5 bước, và quy tắc nói là làm tròn lên.
:::

::: example ex:est-round-tens (Làm tròn một vài số)
Làm tròn đến số tròn chục gần nhất. 62 có 2 đơn vị, nên được làm tròn xuống thành 60. 85 có 5 đơn vị, nên được làm tròn lên thành 90. 96 có 6 đơn vị, nên được làm tròn lên thành 100: chín chục và thêm một chục nữa làm thành mười chục. 368 được làm tròn lên thành 370, và 203 được làm tròn xuống thành 200. Một số có tận cùng là 0, như 70, đã là một số tròn chục, nên nó vẫn là 70.
:::

::: pitfall pit:est-tens-digit-only (Nhìn hàng đơn vị, không chỉ nhìn hàng chục)
Ben làm tròn 38 thành 30, vì “38 có 3 chục”. Nhưng 38 cách 40 là 2 bước và cách 30 là 8 bước. Số tròn chục gần nhất là 40. Làm tròn không phải là bỏ đi hàng đơn vị. Hãy nhìn chữ số hàng đơn vị để chọn giữa số tròn chục ở dưới và số tròn chục ở trên.
:::

::: check chk:est-round-ten
1. Làm tròn đến số tròn chục gần nhất: 23, 58, 71, 95.
2. Những số nào từ 30 đến 40 được làm tròn thành 40?
3. Làm tròn 245 và 504 đến số tròn chục gần nhất.
:::
