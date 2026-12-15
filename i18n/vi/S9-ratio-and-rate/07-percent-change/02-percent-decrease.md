---
title: "Phần trăm giảm"
source: content/S9-ratio-and-rate/07-percent-change/02-percent-decrease.md
source_hash: "26119364"
translator: agent
reviewed_by: ""
---

Một chiếc áo khoác có giá 80. Trong một đợt giảm giá, cửa hàng bớt 20 % giá tiền. Trong đợt giảm giá chiếc áo khoác có giá bao nhiêu? Ở đây giá cũ lại là tổng thể, và một phần của nó bị bớt đi. @fig:pch-decrease cho thấy sự thay đổi.

::: figure fig:pch-decrease {fig=s9-pch-decrease width=1}
80 giảm 20 %. Phần có nét đứt là 20 % của 80, tức là 16, và nó bị cắt đi. Phần còn lại là 80 % của thanh, tức là $80 - 16 = 64$.
:::

## Hệ số nhân của một lần giảm

::: definition def:pch-decrease (Phần trăm giảm) {lean="none: the name of a change; the proposition of this section states the fact about the numbers"}
Một đại lượng có **phần trăm giảm** là $p$ %, hay giảm $p$ %, khi lượng mà nó mất đi bằng $p$ % giá trị cũ của nó. Ở đây $p$ không lớn hơn 100.
:::

::: proposition prop:pch-decrease (Hệ số nhân của một lần giảm)
Một đại lượng $x$ giảm $p$ %. Khi đó giá trị mới của nó là $\left(1 - \tfrac{p}{100}\right) \times x$. Vậy hệ số nhân của một lần giảm $p$ % là $1 - \tfrac{p}{100}$.
:::

::: proof
Lượng mất đi là $\tfrac{p}{100} \times x$ theo @prop:pct-of. Giá trị mới là giá trị cũ bớt đi lượng mất đi: $x - \tfrac{p}{100} \times x = \left(1 - \tfrac{p}{100}\right) \times x$, theo tính chất phân phối.
:::

Vậy giá khuyến mãi của chiếc áo khoác là $0.8 \times 80 = 64$. Hệ số nhân của một lần giảm nhỏ hơn 1, và hệ số nhân của một lần tăng lớn hơn 1. @fig:pch-multipliers đặt hai loại thay đổi trên một trục phần trăm.

::: figure fig:pch-multipliers {fig=s9-pch-multipliers width=1}
Các sự thay đổi trên một trục phần trăm của giá trị cũ. Một lần giảm 20 % đi lùi từ 100 % về 80 %: hệ số nhân là 0.8. Một lần tăng 35 % đi tiếp từ 100 % đến 135 %: hệ số nhân là 1.35.
:::

Một lần giảm 100 % không để lại gì, vì hệ số nhân là $1 - 1 = 0$. Một lần giảm không thể lớn hơn 100 %, vì bạn không thể bớt đi nhiều hơn toàn bộ một đại lượng.

## Giảm giá

Một lần giảm giá là một lần giảm của một giá tiền. Một cửa hàng giảm giá 30 % trên giá 50 là bớt đi 30 % của 50. @fig:pch-discount cho thấy người mua trả bao nhiêu và tiết kiệm được bao nhiêu.

::: figure fig:pch-discount {fig=s9-pch-discount width=1}
Giảm giá 30 % trên giá 50. Người mua trả 70 % của giá, tức là 35. Phần từ 70 % đến 100 % là số tiền cô ấy tiết kiệm được, 15.
:::

Bằng hệ số nhân: cô ấy trả $0.7 \times 50 = 35$. Bằng hai bước: 30 % của 50 là 15, và $50 - 15 = 35$. Hệ số nhân cho ngay số tiền phải trả. Hai bước còn cho cả số tiền tiết kiệm được.

::: example ex:pch-sale (Đợt giảm giá ở một cửa hàng)
Một cửa hàng bớt 15 % mọi giá tiền. Một đôi giày có giá 60 và một cái túi có giá 40. Trong đợt giảm giá Mai trả bao nhiêu cho cả hai món?

Hệ số nhân là $1 - 0.15 = 0.85$. Đôi giày có giá $0.85 \times 60 = 51$ và cái túi có giá $0.85 \times 40 = 34$. Mai trả $51 + 34 = 85$. Một cách nhanh hơn là bớt 15 % của tổng: $0.85 \times 100 = 85$. Cách này đúng vì $0.85 \times 60 + 0.85 \times 40 = 0.85 \times (60 + 40)$.
:::

::: example ex:pch-water (Một cái ao vào mùa hè)
Một cái ao chứa $12{,}000$ L nước. Trong một tuần nóng nực, ao mất 8 % lượng nước. Còn lại bao nhiêu nước?

Hệ số nhân là $1 - 0.08 = 0.92$. Lượng nước còn lại là $0.92 \times 12{,}000 = 11{,}040$ L.
:::

::: pitfall pit:pch-subtract-percent (Đừng lấy giá tiền trừ đi số phần trăm)
Một chiếc áo sơ mi có giá 40, và mức giảm giá là 25 %. Leo viết $40 - 25 = 15$. Điều này sai, vì 25 % không phải là 25 của giá tiền. Nó là một phần tư của giá tiền, tức là 10. Giá khuyến mãi là $40 - 10 = 30$, hay $0.75 \times 40 = 30$.
:::

::: check chk:pch-decrease
1. Hãy giảm 360 đi 25 %, trong hai bước và trong một bước.
2. Hãy viết hệ số nhân của một lần giảm 5 %, 40 % và 62 %.
3. Một chiếc xe đạp có giá 300, và cửa hàng giảm 12 %. Giá khuyến mãi là bao nhiêu, và số tiền tiết kiệm được là bao nhiêu?
:::
