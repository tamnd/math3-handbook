---
title: "Các hàng sau dấu chấm"
source: content/S6-decimals-and-percent/02-decimal-places/02-places-after-the-point.md
source_hash: "f1526498"
translator: agent
reviewed_by: ""
---

Ở S2 và S4, bạn đã dùng một bảng giá trị theo vị trí cho số tự nhiên: đơn vị, chục, trăm, nghìn và hơn nữa. Mỗi hàng có giá trị bằng 10 đơn vị của hàng ở bên phải nó. Bây giờ bảng tiếp tục qua khỏi dấu chấm.

## Bảng ở cả hai phía của dấu chấm

Hãy nhìn @fig:dpl-chart. Dấu chấm nằm sau hàng đơn vị. Ở bên phải nó là hàng phần mười, hàng phần trăm và hàng phần nghìn. Các mũi tên phía trên bảng cho biết mỗi hàng có giá trị bằng 10 đơn vị của hàng ở bên phải nó, ở cả hai phía của dấu chấm.

::: figure fig:dpl-chart {fig=s6-dpl-chart width=1}
Một bảng giá trị theo vị trí từ hàng trăm đến hàng phần nghìn, với một dấu chấm sau hàng đơn vị. Dòng thứ nhất chứa 2.345, và dòng thứ hai chứa 306.07. Các mũi tên cho biết mỗi hàng gấp 10 lần hàng ở bên phải nó.
:::

Ở dòng thứ nhất, số đó là 2.345. Chữ số 2 có giá trị 2 đơn vị. Chữ số 3 có giá trị 3 phần mười, chữ số 4 có giá trị 4 phần trăm và chữ số 5 có giá trị 5 phần nghìn. Ở dòng thứ hai, số đó là 306.07. Nó có 3 trăm, 0 chục, 6 đơn vị, 0 phần mười và 7 phần trăm.

Tên các hàng sau dấu chấm đều bắt đầu bằng “phần”: phần mười, phần trăm, phần nghìn. Tên các hàng trước dấu chấm không có “phần”: chục, trăm, nghìn. Hàng đơn vị nằm ở giữa. Không có hàng “phần đơn vị”.

::: proposition prop:dpl-place-worth (Giá trị của một hàng)
Trong một bảng giá trị theo vị trí, mỗi hàng có giá trị gấp 10 lần hàng ở bên phải nó, và bằng một phần mười hàng ở bên trái nó. Điều này đúng ở trước dấu chấm và cả ở sau dấu chấm.
:::

::: proof (Vì sao lại như vậy)
Ở trước dấu chấm, bạn đã biết điều này từ S2: 10 đơn vị làm thành một chục, 10 chục làm thành một trăm. Ở sau dấu chấm, đó là quy tắc của @prop:dpl-ten-of-each: 10 phần nghìn làm thành một phần trăm, 10 phần trăm làm thành một phần mười, và 10 phần mười làm thành một đơn vị. Vậy mỗi mũi tên trong @fig:dpl-chart nói “nhân 10”. Nếu ta đi theo chiều ngược lại, từ trái sang phải, mỗi hàng bằng một phần mười hàng đứng trước nó.
:::

## Chữ số thập phân

Một **chữ số thập phân** là một chữ số ở một hàng sau dấu chấm. Chữ số thập phân thứ nhất ở hàng phần mười, chữ số thứ hai ở hàng phần trăm và chữ số thứ ba ở hàng phần nghìn. Ta nói một số thập phân “có 2 chữ số thập phân” khi nó có 2 chữ số sau dấu chấm.

- 7.5 có 1 chữ số thập phân.
- 0.35 có 2 chữ số thập phân.
- 2.345 có 3 chữ số thập phân.
- 306.07 có 2 chữ số thập phân. Chữ số 0 sau dấu chấm cũng được tính: nó là một chữ số ở hàng phần mười.

Số chữ số thập phân cho bạn biết độ lớn của phần nhỏ nhất trong số đó. Một số có 2 chữ số thập phân đếm theo phần trăm. Một số có 3 chữ số thập phân đếm theo phần nghìn.

::: example ex:dpl-count-places (Đếm theo hàng nhỏ nhất)
2.345 có 3 chữ số thập phân, nên nó đếm theo phần nghìn. Một cái nguyên là 1000 phần nghìn, nên 2 cái nguyên là 2000 phần nghìn. Số đó là $2000 + 345 = 2345$ phần nghìn:
$$2.345 = \frac{2345}{1000}.$$
Tương tự, 306.07 có 2 chữ số thập phân, nên $306.07 = \frac{30607}{100}$.
:::

::: example ex:dpl-read-aloud (Hai cách đọc)
Ta đọc 4.08 là “bốn phẩy không tám”. Ta đọc riêng từng chữ số sau dấu chấm. Ta không đọc là “bốn phẩy tám” và cũng không đọc là “bốn phẩy không tám mươi”. Ta cũng có thể đọc nó là “bốn và tám phần trăm”. Cách thứ hai cho biết số đó là gì.
:::

::: pitfall pit:dpl-say-digits (Phẩy hai mươi lăm)
Đừng đọc 0.25 là “không phẩy hai mươi lăm”. “Hai mươi lăm” nghe như 2 chục và 5 đơn vị. Nhưng chữ số 2 là 2 phần mười, và chữ số 5 là 5 phần trăm. Hãy đọc “không phẩy hai năm”, hoặc “hai mươi lăm phần trăm”.
:::

::: check chk:dpl-places
1. Trong 51.763, chữ số 6 có giá trị bao nhiêu? Chữ số 3 có giá trị bao nhiêu?
2. Các số 8.04, 0.5 và 12.300 có bao nhiêu chữ số thập phân?
3. Hãy viết 7.026 thành phân số có mẫu số 1000.
:::
