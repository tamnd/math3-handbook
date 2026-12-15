---
title: "Phần trăm tăng"
source: content/S9-ratio-and-rate/07-percent-change/01-percent-increase.md
source_hash: "0ef1d189"
translator: agent
reviewed_by: ""
---

Một thị trấn có 6000 người. Mười năm sau nó có nhiều hơn 15 % số người. Bây giờ thị trấn có bao nhiêu người? Số cũ là tổng thể, 100 %. Phần tăng là 15 % của số đó, và số mới là số cũ cộng với phần tăng.

## Hai bước

::: definition def:pch-increase (Phần trăm tăng) {lean="none: the name of a change; the proposition of this section states the fact about the numbers"}
Một đại lượng có **phần trăm tăng** là $p$ %, hay tăng $p$ %, khi lượng mà nó tăng thêm bằng $p$ % giá trị cũ của nó. Giá trị cũ là tổng thể của sự thay đổi.
:::

Vậy hai bước là: tìm $p$ % của giá trị cũ, và cộng nó vào giá trị cũ. Với thị trấn, 15 % của 6000 là $0.15 \times 6000 = 900$, và bây giờ thị trấn có $6000 + 900 = 6900$ người.

@fig:pch-increase cho thấy một lần tăng khác, 60 tăng 15 %, theo hai cách.

::: figure fig:pch-increase {fig=s9-pch-increase width=1}
60 tăng 15 %. (a) Hai bước: phần tăng là 15 % của 60, tức là 9, và giá trị mới là $60 + 9 = 69$. Thanh lớn lên từ 100 % đến 115 %. (b) Một bước: trên một trục số kép, 100 % nằm trên 60, nên 115 % nằm trên $1.15 \times 60 = 69$.
:::

## Một bước với một hệ số nhân

Hình (b) của @fig:pch-increase cho thấy giá trị mới bằng 115 % giá trị cũ. Vậy bạn có thể tìm nó bằng một phép nhân.

::: definition def:pch-multiplier (Hệ số nhân) {lean="none: the name of a number in a computation; the proposition states the fact"}
**Hệ số nhân** của một sự thay đổi là số mà bạn nhân giá trị cũ với nó để được giá trị mới.
:::

::: proposition prop:pch-increase (Hệ số nhân của một lần tăng)
Một đại lượng $x$ tăng $p$ %. Khi đó giá trị mới của nó là $\left(1 + \tfrac{p}{100}\right) \times x$. Vậy hệ số nhân của một lần tăng $p$ % là $1 + \tfrac{p}{100}$.
:::

::: proof
Phần tăng là $p$ % của $x$, tức là $\tfrac{p}{100} \times x$ theo @prop:pct-of. Giá trị mới là giá trị cũ cộng với phần tăng: $x + \tfrac{p}{100} \times x$. Theo tính chất phân phối, $1 \times x + \tfrac{p}{100} \times x = \left(1 + \tfrac{p}{100}\right) \times x$.
:::

Hệ số nhân của một lần tăng 15 % là $1 + 0.15 = 1.15$. Hệ số nhân của một lần tăng 25 % là 1.25, và của 100 % là 2: một đại lượng tăng 100 % thì gấp đôi. Một lần tăng có thể lớn hơn 100 %. Một cái cây lớn từ 4 cm lên 14 cm đã tăng 250 %, với hệ số nhân 3.5.

::: example ex:pch-salary (Một khoản lương tăng lên)
Mai kiếm được 1500 trong một tháng. Lương của Mai tăng 4 %. Lương mới của Mai là bao nhiêu?

Hệ số nhân là $1 + 0.04 = 1.04$. Lương mới của Mai là $1.04 \times 1500 = 1560$. Kiểm tra bằng hai bước: 4 % của 1500 là 60, và $1500 + 60 = 1560$.
:::

::: example ex:pch-train (Một đoàn tàu dài hơn)
Một đoàn tàu có 8 toa, mỗi toa dài 25 m. Công ty làm cho đoàn tàu dài hơn 50 %. Đoàn tàu mới dài bao nhiêu?

Đoàn tàu cũ dài $8 \times 25 = 200$ m. Hệ số nhân là 1.5, nên đoàn tàu mới dài $1.5 \times 200 = 300$ m. Đó là thêm 4 toa 25 m.
:::

::: pitfall pit:pch-multiplier-p (Hệ số nhân không phải là $\tfrac{p}{100}$)
Leo muốn tăng 60 thêm 15 %, và Leo tính $0.15 \times 60 = 9$. Leo dừng ở đó và nói rằng giá trị mới là 9. Nhưng 9 là phần tăng, không phải giá trị mới. Hệ số $0.15$ cho phần được cộng thêm. Hệ số nhân $1.15$ cho toàn bộ giá trị mới. Một phép kiểm tra độ lớn giúp ích: sau một lần tăng, giá trị mới phải lớn hơn giá trị cũ.
:::

::: check chk:pch-increase
1. Hãy tăng 250 thêm 12 %, trong hai bước và trong một bước.
2. Hãy viết hệ số nhân của một lần tăng 8 %, 40 % và 150 %.
3. Một trường học có 640 học sinh, và số học sinh tăng 5 %. Bây giờ trường có bao nhiêu học sinh?
:::
