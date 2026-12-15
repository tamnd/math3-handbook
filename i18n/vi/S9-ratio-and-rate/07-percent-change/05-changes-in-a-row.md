---
title: "Các thay đổi liên tiếp"
source: content/S9-ratio-and-rate/07-percent-change/05-changes-in-a-row.md
source_hash: "f10bc93d"
translator: agent
reviewed_by: ""
---

Một chiếc áo khoác có giá 200. Cửa hàng tăng giá 10 %. Một tháng sau cửa hàng bớt 10 % của giá mới. Chiếc áo khoác có trở về giá 200 không? Nhiều người nghĩ là có. @fig:pch-row cho thấy hai sự thay đổi.

::: figure fig:pch-row {fig=s9-pch-row width=1}
Tăng 10 % rồi giảm 10 %. Sự thay đổi thứ nhất là 10 % của 200, tức là 20, nên giá lên 220. Sự thay đổi thứ hai là 10 % của 220, tức là 22, nên giá xuống 198. Tổng thể thứ hai lớn hơn, nên sự thay đổi thứ hai lớn hơn.
:::

Giá tăng lên $1.1 \times 200 = 220$. Rồi nó giảm đi 10 % của 220, tức là 22, xuống $220 - 22 = 198$. Hai sự thay đổi có cùng phần trăm, nhưng chúng không có cùng tổng thể. Vậy chúng không triệt tiêu nhau.

## Các hệ số nhân được nhân với nhau

::: proposition prop:pch-row (Hai sự thay đổi liên tiếp)
Một đại lượng thay đổi với hệ số nhân $m$, rồi giá trị mới thay đổi với hệ số nhân $n$. Khi đó hai sự thay đổi gộp lại có hệ số nhân $m \times n$.
:::

::: proof
Gọi $x$ là giá trị đầu tiên. Sau sự thay đổi thứ nhất, giá trị là $m \times x$. Sau sự thay đổi thứ hai, nó là $n \times (m \times x)$. Theo các tính chất của phép nhân, $n \times (m \times x) = (m \times n) \times x$.
:::

Với chiếc áo khoác, hệ số nhân của hai sự thay đổi là $1.1 \times 0.9 = 0.99$. Vậy giá cuối cùng là 99 % của giá đầu tiên, $0.99 \times 200 = 198$. Hai sự thay đổi gộp lại là một lần giảm 1 %.

::: example ex:pch-two-rises (Hai lần tăng)
Tiền thuê một căn hộ là 800. Nó tăng 5 % trong một năm và tăng 10 % trong năm tiếp theo. Bây giờ tiền thuê là bao nhiêu, và phần trăm thay đổi qua hai năm là bao nhiêu?

Hệ số nhân là $1.05 \times 1.1 = 1.155$. Bây giờ tiền thuê là $1.155 \times 800 = 924$. Phần trăm thay đổi là $1.155 - 1 = 0.155$, nên 15.5 %. Số này lớn hơn $5 + 10 = 15$ %, vì lần tăng thứ hai là 10 % của một tiền thuê lớn hơn.
:::

Vậy bạn không thể cộng các phần trăm của những sự thay đổi liên tiếp. Mỗi sự thay đổi có tổng thể riêng của nó, là giá trị ngay trước nó. Tích của các hệ số nhân dùng đúng tổng thể cho mỗi sự thay đổi.

## Tăng và giảm cùng một phần trăm

::: proposition prop:pch-up-down (Tăng rồi giảm cùng một phần trăm)
Một đại lượng tăng $p$ % rồi giảm $p$ %, với $p$ không lớn hơn 100. Khi đó hai sự thay đổi gộp lại là một lần giảm $\tfrac{p^2}{100}$ %. Điều này cũng đúng khi lần giảm đến trước.
:::

::: proof
Đặt $r = \tfrac{p}{100}$. Các hệ số nhân là $1 + r$ và $1 - r$. Theo @prop:pch-row, hai sự thay đổi có hệ số nhân $(1 + r) \times (1 - r) = 1 - r + r - r^2 = 1 - r^2$. Vậy giá trị giảm đi phần $r^2 = \tfrac{p^2}{100^2}$ của chính nó, tức là $\tfrac{p^2}{100}$ %. Tích $(1 - r) \times (1 + r)$ là cùng số đó, nên thứ tự không quan trọng.
:::

Với $p = 10$, phần mất đi là $\tfrac{100}{100} = 1$ %, như với chiếc áo khoác. Với $p = 50$, phần mất đi là $\tfrac{2500}{100} = 25$ %: một giá 100 tăng lên 150 rồi giảm xuống 75. @fig:pch-square cho thấy tích $(1 + r) \times (1 - r)$ dưới dạng một diện tích.

::: figure fig:pch-square {fig=s9-pch-square width=1}
Hình diện tích của $(1 + r) \times (1 - r)$. Một hình vuông đơn vị mất một dải rộng $r$ và được thêm một dải rộng $r$ ở phía bên kia. Dải mới ngắn hơn, $1 - r$ chứ không phải 1, nên hình chữ nhật thiếu hình vuông ở góc $r \times r = r^2$.
:::

## Thứ tự không quan trọng

Tích $m \times n$ bằng $n \times m$. Vậy hai sự thay đổi liên tiếp cho cùng một kết quả theo thứ tự nào cũng được. @fig:pch-order cho thấy một giá 100 tăng 20 % và giảm 50 %, theo cả hai thứ tự.

::: figure fig:pch-order {fig=s9-pch-order width=1}
Hai sự thay đổi theo hai thứ tự. Trên: tăng 20 % lên 120, rồi giảm 50 % xuống 60. Dưới: giảm 50 % xuống 50, rồi tăng 20 % lên 60. Cả hai đều kết thúc ở 60, vì $1.2 \times 0.5 = 0.5 \times 1.2 = 0.6$.
:::

::: example ex:pch-sale-tax (Một lần giảm giá và một khoản thuế)
Một cửa hàng bớt 20 % của giá 150, rồi cộng thêm một khoản thuế 10 %. Một người mua đề nghị tính thuế trước và giảm giá sau. Cô ấy có trả ít hơn không?

Không. Hệ số nhân là $0.8 \times 1.1 = 0.88$ theo thứ tự này và $1.1 \times 0.8 = 0.88$ theo thứ tự kia. Cô ấy trả $0.88 \times 150 = 132$ theo cách nào cũng vậy.
:::

::: pitfall pit:pch-add-percents (Đừng cộng các phần trăm của một chuỗi thay đổi)
Một giá tiền giảm 30 % rồi giảm thêm 20 % nữa. Leo nói rằng tổng cộng nó đã giảm 50 %. Nhưng hệ số nhân là $0.7 \times 0.8 = 0.56$, nên giá tiền đã giảm 44 %. Lần giảm giá thứ hai là 20 % của một giá nhỏ hơn.
:::

::: check chk:pch-row
1. Một giá 500 tăng 20 % rồi giảm 20 %. Hãy tìm giá cuối cùng và phần trăm thay đổi tổng cộng.
2. Hãy tìm một hệ số nhân cho một lần tăng 10 % rồi một lần tăng 10 % nữa. Phần trăm thay đổi tổng cộng là bao nhiêu?
3. Một cửa hàng giảm 10 % rồi lại giảm 10 % nữa. Điều đó có giống như giảm 20 % không? Hãy đưa ra một lý do.
:::
