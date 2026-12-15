---
title: "Đặt các dấu thập phân thẳng hàng"
source: content/S6-decimals-and-percent/04-adding-subtracting-decimals/02-dadd-line-up.md
source_hash: "fb069839"
translator: agent
reviewed_by: ""
---

Với các số tự nhiên, ta viết các số thành cột: đơn vị dưới đơn vị, chục dưới chục. Với số thập phân ta làm giống như vậy. Đơn vị đặt dưới đơn vị, phần mười dưới phần mười và phần trăm dưới phần trăm. Khi đó các dấu thập phân cũng thẳng hàng với nhau.

## Dùng bảng giá trị theo vị trí

Gia đình Lan lái xe 2.35 km đến cửa hàng và 1.4 km đến bể bơi. Họ lái xe bao xa? Hãy đặt cả hai số vào một bảng giá trị theo vị trí, như ở @fig:dadd-place-chart. Chữ số 2 của 2.35 và chữ số 1 của 1.4 vào cột đơn vị. Chữ số 3 và chữ số 4 vào cột phần mười. Chữ số 5 vào cột phần trăm. Số 1.4 không có phần trăm, vậy ô phần trăm của nó để trống.

::: figure fig:dadd-place-chart {fig=s6-dadd-place-chart width=0.6}
Một bảng giá trị theo vị trí với các cột đơn vị, phần mười và phần trăm. Các dòng biểu diễn 2.35 và 1.4. Dưới một đường kẻ đậm là tổng 3.75. Một dấu chấm nằm sau hàng đơn vị ở mỗi dòng.
:::

Bây giờ hãy cộng từng cột. Hàng phần trăm: 5 và không có gì là 5. Hàng phần mười: $3 + 4 = 7$. Hàng đơn vị: $2 + 1 = 3$. Vậy $2.35 + 1.4 = 3.75$ km.

## Viết các số thành cột

Trên giấy ta bỏ cái bảng đi, nhưng ta giữ các cột của nó. @fig:dadd-line-up cho thấy hai cách viết $2.35 + 1.4$. Ở (a), các chữ số cuối cùng thẳng hàng với nhau, như Ben đã làm với các dải ruy băng. Ở (b), các dấu thập phân thẳng hàng với nhau.

::: figure fig:dadd-line-up {fig=s6-dadd-line-up width=0.75}
Hai cách viết 2.35 + 1.4 thành cột. (a) Các chữ số cuối cùng thẳng hàng với nhau, và tổng là 2.49. Cách này sai. (b) Các dấu thập phân thẳng hàng với nhau, 1.4 được viết là 1.40, và tổng là 3.75.
:::

Ở (a), 4 phần mười của 1.4 nằm dưới 5 phần trăm của 2.35, và 1 đơn vị nằm dưới 3 phần mười. Đây là các phần có cỡ khác nhau, vậy tổng 2.49 sai. Ở (b), mỗi chữ số nằm dưới một chữ số cùng hàng, và tổng 3.75 đúng.

::: proposition prop:dadd-line-up (Đặt các dấu thập phân thẳng hàng)
Để cộng hoặc trừ hai số thập phân theo cột, hãy viết chúng sao cho các dấu thập phân thẳng hàng với nhau. Khi đó mỗi cột chứa các chữ số của một hàng, và ta cộng hoặc trừ các cột như với các số tự nhiên. Dấu thập phân của kết quả đặt dưới các dấu thập phân kia.
:::

::: proof (Vì sao lại như vậy)
Khi các dấu thập phân thẳng hàng với nhau, các đơn vị nằm dưới các đơn vị, vì chữ số hàng đơn vị là chữ số ở bên trái dấu thập phân. Chữ số hàng phần mười là chữ số thứ nhất ở bên phải dấu thập phân, vậy các phần mười cũng nằm dưới các phần mười. Cũng như vậy, mỗi hàng nằm dưới cùng hàng đó. Theo quy tắc của @prop:dadd-same-place, phần mười cộng với phần mười và phần trăm cộng với phần trăm. Vậy mỗi cột cho đúng số phần của nó, như trong bảng giá trị theo vị trí của @fig:dadd-place-chart.
:::

## Điền chữ số 0 vào các hàng trống

Ở @fig:dadd-line-up (b), 1.4 được viết là 1.40. Chữ số 0 cho ta biết 1.4 không có phần trăm. Nó không làm thay đổi số: 4 phần mười là 40 phần trăm, vì $\frac{4}{10} = \frac{40}{100}$. Bạn đã thấy điều này ở Chương 3. Chữ số 0 làm các cột dễ đọc, và nó giúp ích nhiều nhất với phép trừ.

Một số tự nhiên cũng có dấu thập phân. Ta không viết nó ra, nhưng nó nằm sau hàng đơn vị. Vậy 7 cũng là 7.0 và 7.00.

::: example ex:dadd-whole-plus-decimal (Một số tự nhiên và một số thập phân)
Hãy tìm $7 + 0.35$. Viết 7 thành 7.00, với dấu thập phân sau chữ số 7. Rồi đặt các dấu thập phân thẳng hàng:
$$7.00 + 0.35 = 7.35.$$
7 đơn vị vẫn là 7 đơn vị, và 35 phần trăm vẫn là 35 phần trăm.
:::

::: example ex:dadd-three-numbers (Ba độ dài)
Con chó của Kim có ba sợi dây dắt, dài 1.2 m, 0.75 m và 2.03 m. Kim buộc chúng nối tiếp nhau. Hãy viết $1.20 + 0.75 + 2.03$ với các dấu thập phân thẳng hàng. Hàng phần trăm: $0 + 5 + 3 = 8$. Hàng phần mười: $2 + 7 + 0 = 9$. Hàng đơn vị: $1 + 0 + 2 = 3$. Ba sợi dây dài 3.98 m.
:::

::: pitfall pit:dadd-right-edge (Các chữ số cuối cùng không phải lúc nào cũng cùng một hàng)
Với các số tự nhiên, các chữ số cuối cùng luôn là hàng đơn vị, vậy ta đặt các mép bên phải thẳng hàng. Với số thập phân, chữ số cuối cùng có thể là phần mười ở số này và phần trăm ở số kia. Vậy ta không đặt các mép bên phải thẳng hàng. Ta đặt các dấu thập phân thẳng hàng.
:::

::: check chk:dadd-line-up
1. Hãy viết $3.6 + 2.15$ thành cột với các dấu thập phân thẳng hàng, và tìm tổng.
2. Hãy tìm $5 + 1.25$ và $0.8 + 0.08$.
3. Ben viết $4.5 + 1.25 = 1.70$. Hãy tìm lỗi của bạn ấy, và tìm tổng đúng.
:::
