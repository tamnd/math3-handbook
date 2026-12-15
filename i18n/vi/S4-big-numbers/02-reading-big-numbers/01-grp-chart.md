---
title: Bảng giá trị theo hàng
source: content/S4-big-numbers/02-reading-big-numbers/01-grp-chart.md
source_hash: "80ea4578"
translator: agent
reviewed_by: ""
---

Mỗi chữ số của một số nằm ở một hàng, và hàng đó cho bạn biết chữ số có giá trị bao nhiêu. Ở S2 bạn đã dùng một [[place-value-chart|bảng giá trị theo hàng]] có ba hàng: trăm, chục và đơn vị. Bây giờ bảng mở rộng sang bên trái.

## Một chữ số có giá trị bao nhiêu?

Hãy nhìn số 4752 trong @fig:s4-grp-chart-4752 (a). Số đó có bốn chữ số, nên bảng cần bốn hàng: nghìn, trăm, chục và đơn vị.

::: figure fig:s4-grp-chart-4752 {fig=s4-grp-chart-4752 width=1}
(a) Số 4752 trong một bảng giá trị theo hàng. Dưới mỗi chữ số là giá trị của nó: 4000, 700, 50 và 2. (b) Chữ số 7 ở hàng trăm, nên nó thay cho 7 tấm 100.
:::

Chữ số 7 ở hàng trăm, nên nó thay cho 7 trăm. Hình (b) vẽ 7 tấm 100. Vậy chữ số 7 có giá trị $7 \times 100 = 700$.

Cũng như vậy, chữ số 4 ở hàng nghìn, nên nó có giá trị 4 nghìn, tức là 4000. Chữ số 5 có giá trị 5 chục, tức là 50. Chữ số 2 có giá trị 2 đơn vị, tức là 2.

::: proposition prop:grp-digit-value (Một chữ số có giá trị bao nhiêu)
Giá trị của một chữ số bằng chữ số đó nhân với giá trị của hàng của nó. Số đó là tổng các giá trị của các chữ số. Ví dụ, trong 4752 chữ số 7 có giá trị $7 \times 100 = 700$, và
$$4752 = 4000 + 700 + 50 + 2.$$
:::

::: proof (Vì sao lại như vậy)
Mỗi hàng đếm những thứ có cùng một cỡ. Hàng nghìn đếm các khối lập phương lớn 1000, hàng trăm đếm các tấm 100, hàng chục đếm các thanh 10, và hàng đơn vị đếm các khối nhỏ. Chữ số 7 ở hàng trăm có nghĩa là 7 tấm, và 7 tấm 100 là $7 \times 100$, như trong @fig:s4-grp-chart-4752 (b). Số đó là tất cả các khối gộp lại, nên nó là tổng các giá trị của các chữ số.
:::

::: example ex:grp-what-worth (Mỗi chữ số có giá trị bao nhiêu?)
Chữ số 3 có giá trị bao nhiêu trong 3510? Trong 1350? Trong 5103?

*Đáp án.* Trong 3510, chữ số 3 ở hàng nghìn, nên nó có giá trị 3000. Trong 1350, chữ số 3 ở hàng trăm, nên nó có giá trị 300. Trong 5103, chữ số 3 ở hàng đơn vị, nên nó có giá trị 3. Chữ số thì giống nhau, nhưng hàng của nó thì không. Vậy giá trị của nó không giống nhau.
:::

::: pitfall pit:grp-digit-or-value (Chữ số và giá trị của nó)
Ben nói: “Chữ số 7 trong 4752 có giá trị 7.” Nhưng chữ số 7 không ở hàng đơn vị. Nó ở hàng trăm, nên nó có giá trị 7 trăm, tức là 700. Luôn nhìn hàng của một chữ số trước khi nói nó có giá trị bao nhiêu.
:::

## Thêm các hàng ở bên trái

Mỗi hàng có giá trị bằng 10 lần hàng ở bên phải nó. Mười đơn vị làm thành một chục, mười chục làm thành một trăm, và mười trăm làm thành một nghìn. Ở Chương 1 bạn đã đi tiếp: mười nghìn làm thành một chục nghìn, mười chục nghìn làm thành một trăm nghìn, và mười trăm nghìn làm thành [[million|một triệu]]. @fig:s4-grp-places vẽ các hàng từ hàng đơn vị đến hàng triệu.

::: figure fig:s4-grp-places {fig=s4-grp-places width=1}
Các hàng từ hàng triệu đến hàng đơn vị. Mỗi bước nhảy sang trái là nhân với 10. Ba bước nhảy là nhân với 1000: một nghìn là 1000 đơn vị, và một triệu là 1000 nghìn.
:::

Vậy bảng có thể mở rộng sang trái xa bao nhiêu tùy ý. Một chữ số ở hàng chục nghìn có giá trị bằng bấy nhiêu chục nghìn.

::: example ex:grp-big-worth (Các chữ số trong một số lớn)
Trong $5\,384\,926$, các chữ số 5, 3 và 8 có giá trị bao nhiêu?

*Đáp án.* Số đó có bảy chữ số. Đếm các hàng từ bên phải: đơn vị, chục, trăm, nghìn, chục nghìn, trăm nghìn, triệu. Chữ số 5 ở hàng triệu, nên nó có giá trị $5\,000\,000$. Chữ số 3 ở hàng trăm nghìn, nên nó có giá trị $300\,000$. Chữ số 8 ở hàng chục nghìn, nên nó có giá trị $80\,000$.
:::

::: check chk:grp-chart
1. Trong 4752, chữ số 5 có giá trị bao nhiêu? Chữ số 4 có giá trị bao nhiêu?
2. Viết giá trị của chữ số 6 trong 6081, trong $16\,200$ và trong $604\,300$.
3. Số nào có chữ số 9 với giá trị 9000: 1940, $19\,400$ hay $94\,000$?
:::
