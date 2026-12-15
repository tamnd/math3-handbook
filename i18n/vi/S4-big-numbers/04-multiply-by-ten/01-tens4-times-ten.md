---
title: Nhân với 10
source: content/S4-big-numbers/04-multiply-by-ten/01-tens4-times-ten.md
source_hash: "b9852d76"
translator: agent
reviewed_by: ""
---

Ở S3 bạn đã học bảng nhân 10: muốn nhân một số với 10, hãy viết thêm một chữ số 0 vào sau số đó. Trong mục này bạn tìm hiểu vì sao cách đó đúng, với các số lớn bao nhiêu cũng được.

## Mười lần mỗi khối

Hãy nhìn @fig:tens4-blocks (a). Hình cho thấy 36 bằng các khối: 3 thanh và 6 khối nhỏ. Để được gấp mười lần, hãy lấy 10 lần mỗi khối.

::: figure fig:tens4-blocks {fig=s4-tens4-blocks width=0.95}
(a) 36: 3 thanh và 6 khối nhỏ. (b) Gấp mười lần: 10 khối nhỏ làm thành một thanh, nên 6 khối nhỏ biến thành 6 thanh; 10 thanh làm thành một tấm, nên 3 thanh biến thành 3 tấm. Đó là 360.
:::

Mười khối nhỏ làm thành một thanh. Vậy 10 lần 6 khối nhỏ là 6 thanh. Mười thanh làm thành một tấm. Vậy 10 lần 3 thanh là 3 tấm. Trong @fig:tens4-blocks (b) bạn thấy 3 tấm và 6 thanh, và không có khối nhỏ nào. Đó là 360. Vậy $36 \times 10 = 360$.

Mỗi khối đã biến thành khối lớn hơn liền sau nó. Chữ số 3 từng là 3 chục, và bây giờ nó là 3 trăm. Chữ số 6 từng là 6 đơn vị, và bây giờ nó là 6 chục.

## Các mũi tên trên bảng giá trị theo hàng

Một bảng giá trị theo hàng cho thấy cùng điều đó mà không cần các khối. Hãy nhìn @fig:tens4-chart-ten. Mỗi chữ số dời sang trái một hàng. Hàng đơn vị bây giờ trống, nên một chữ số 0 điền vào đó.

::: figure fig:tens4-chart-ten {fig=s4-tens4-chart-ten width=0.95}
Các bảng giá trị theo hàng. (a) Các chữ số của 36 dời sang trái một hàng: 360. (b) Các chữ số của 245 dời sang trái một hàng: 2450. Chữ số 0 điền vào hàng đơn vị được tô màu.
:::

::: proposition prop:tens4-times-ten (Nhân với 10 dời mỗi chữ số đi một hàng)
Khi bạn nhân một số tự nhiên với 10, mỗi chữ số dời sang trái một hàng. Khi đó hàng đơn vị trống, nên nó nhận một chữ số 0. Ví dụ, $245 \times 10 = 2450$.
:::

::: proof (Vì sao lại như vậy)
Mỗi hàng có giá trị gấp 10 lần hàng ở bên phải nó. Vậy 10 lần một chữ số ở một hàng là chính chữ số đó ở hàng liền bên trái. Trong 245, mười lần 5 đơn vị là 5 chục, mười lần 4 chục là 4 trăm, và mười lần 2 trăm là 2 nghìn. Không còn gì ở hàng đơn vị, nên hàng đó có một chữ số 0: $2450$.
:::

Đây là lý do quy tắc “viết thêm một chữ số 0 vào sau số đó” cho đáp án đúng. Tự chữ số 0 không làm số lớn lên. Số lớn lên vì mỗi chữ số dời đến một hàng lớn hơn.

::: example ex:tens4-ten-times (Nhân với 10)
Tính (a) $72 \times 10$, (b) $407 \times 10$ và (c) $1250 \times 10$.

*Đáp án.* (a) 7 chục thành 7 trăm và 2 đơn vị thành 2 chục: 720. (b) Mỗi chữ số dời sang trái một hàng, cả chữ số 0 cũng vậy: 4 nghìn, 0 trăm, 7 chục và 0 đơn vị, tức là 4070. (c) Các chữ số 1, 2, 5 và 0 dời sang trái một hàng, và một chữ số 0 mới điền vào hàng đơn vị: $12\,500$.
:::

::: pitfall pit:tens4-zero-inside (Chữ số 0 mới đứng ở cuối)
Ben viết $407 \times 10 = 4700$. Bạn ấy đặt chữ số 0 mới sai chỗ, và chữ số 0 của 407 bị dời đi. Mọi chữ số đều dời đi một hàng, nên thứ tự của các chữ số vẫn giữ nguyên: 4, 0, 7. Chữ số 0 mới đứng ở hàng đơn vị: 4070.
:::

Bây giờ câu hỏi ở đầu chương thật dễ. 36 hộp 10 chiếc bút chì là $36 \times 10 = 360$ chiếc bút chì.

::: check chk:tens4-times-ten
1. Tính $58 \times 10$ và $10 \times 703$.
2. Trong $64 \times 10$, chữ số 6 trở thành có giá trị bao nhiêu?
3. Một túi đựng 10 viên bi. 125 túi có bao nhiêu viên bi?
:::
