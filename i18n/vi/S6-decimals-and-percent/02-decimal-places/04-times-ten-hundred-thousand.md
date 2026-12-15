---
title: "Nhân với 10, 100 và 1000"
source: content/S6-decimals-and-percent/02-decimal-places/04-times-ten-hundred-thousand.md
source_hash: "935ef705"
translator: agent
reviewed_by: ""
---

Ở đầu chương, Lan đã hỏi một chồng 10 tờ giấy cao bao nhiêu, khi một tờ dày 0.1 mm. Bây giờ ta trả lời câu hỏi của bạn ấy cho mọi số thập phân.

## Mười bản của một phần

$10 \times 0.04$ bằng bao nhiêu? Hãy nhìn @fig:dpl-ten-copies. Ở (a), mỗi cột trong 10 cột có 4 ô được tô màu. Một cột là một phần mười, và 4 ô của nó là 0.04, nên hình vuông cho thấy 10 bản của 0.04. Ở (b), cùng 40 ô đó lấp đầy 4 cột. 4 cột là 4 phần mười.

::: figure fig:dpl-ten-copies {fig=s6-dpl-ten-copies width=0.8}
Vì sao $10 \times 0.04 = 0.4$. (a) Mười bản của 4 phần trăm, mỗi cột 4 ô. (b) Cùng 40 ô đó lấp đầy 4 cột, tức là 4 phần mười.
:::

Vậy $10 \times 0.04 = 0.4$. Chữ số 4 ở hàng phần trăm, và bây giờ nó ở hàng phần mười. Nó đã chuyển sang trái một hàng. Đây là điều mà @prop:dpl-ten-of-each nói: 10 phần trăm làm thành 1 phần mười, nên 10 lần 4 phần trăm làm thành 4 phần mười.

## Các chữ số di chuyển, dấu chấm đứng yên

Bây giờ hãy nhìn @fig:dpl-times-chart. Mỗi dòng bằng 10 lần dòng ở trên. Mỗi chữ số chuyển sang trái một hàng, và dấu chấm không di chuyển.

::: figure fig:dpl-times-chart {fig=s6-dpl-times-chart width=1}
Một bảng giá trị theo vị trí với các dòng 0.347, 3.47, 34.7 và 347. Mỗi dòng bằng 10 lần dòng ở trên. Các mũi tên nối mỗi chữ số với cùng chữ số đó ở hàng bên trái.
:::

::: proposition prop:dpl-times-power (Nhân với 10, 100 và 1000)
Để nhân một số thập phân với 10, hãy chuyển mỗi chữ số sang trái một hàng. Để nhân với 100, hãy chuyển mỗi chữ số sang trái hai hàng. Để nhân với 1000, hãy chuyển mỗi chữ số sang trái ba hàng. Dấu chấm đứng yên ở chỗ của nó.
:::

::: proof (Vì sao lại như vậy)
Theo @prop:dpl-place-worth, mỗi hàng có giá trị gấp 10 lần hàng ở bên phải nó. Khi ta nhân với 10, mỗi phần của số đó trở nên lớn gấp 10 lần. Vậy 3 phần mười trở thành 3 đơn vị, 4 phần trăm trở thành 4 phần mười, và cứ thế: mỗi chữ số chuyển sang hàng ở bên trái nó. Nhân với 100 là nhân với 10 rồi nhân với 10 lần nữa, nên mỗi chữ số chuyển đi hai hàng. Nhân với 1000 là nhân với 10 ba lần, nên mỗi chữ số chuyển đi ba hàng.
:::

Nhiều người hay nói “dấu chấm dời sang phải”. Kết quả vẫn như nhau, nhưng thật ra chính các chữ số đổi chỗ. Dấu chấm luôn nằm sau hàng đơn vị.

::: example ex:dpl-paper-stack (Các chồng giấy của Lan)
Một tờ giấy dày 0.1 mm.

- 10 tờ: $10 \times 0.1 = 1$. Chữ số 1 chuyển từ hàng phần mười sang hàng đơn vị. Chồng giấy cao 1 mm.
- 100 tờ: $100 \times 0.1 = 10$. Chữ số 1 chuyển đi hai hàng, sang hàng chục. Chồng giấy cao 10 mm.
- 1000 tờ: $1000 \times 0.1 = 100$. Chữ số 1 chuyển đi ba hàng, sang hàng trăm. Chồng giấy cao 100 mm.

Đây là điều mà @fig:dpl-opening cho thấy.
:::

::: example ex:dpl-fill-zeros (Hàng trống thì viết chữ số 0)
Hãy tính $1000 \times 0.52$. Chữ số 5 ở hàng phần mười và chữ số 2 ở hàng phần trăm. Hãy chuyển mỗi chữ số sang trái ba hàng: chữ số 5 sang hàng trăm và chữ số 2 sang hàng chục. Hàng đơn vị trống, nên ta viết một chữ số 0 ở đó: $1000 \times 0.52 = 520$.
:::

::: example ex:dpl-times-hundred (Một số thập phân nhân với 100)
Hãy tính $100 \times 0.026$. Chữ số 2 chuyển từ hàng phần trăm sang hàng đơn vị, và chữ số 6 chuyển từ hàng phần nghìn sang hàng phần mười. Vậy $100 \times 0.026 = 2.6$. Kiểm tra bằng phân số: $100 \times \frac{26}{1000} = \frac{2600}{1000} = \frac{26}{10} = 2.6$.
:::

::: pitfall pit:dpl-add-zero (Thêm một chữ số 0)
Với số tự nhiên, bạn biết một cách nhanh: $25 \times 10 = 250$, nên “thêm một chữ số 0”. Cách này không dùng được cho số thập phân. Kim viết $2.5 \times 10 = 2.50$. Nhưng 2.50 là cùng một số với 2.5. Đáp số đúng là 25: chữ số 2 chuyển sang hàng chục và chữ số 5 chuyển sang hàng đơn vị. Hãy chuyển các chữ số, đừng thêm chữ số 0.
:::

::: check chk:dpl-times
1. Hãy tính $10 \times 6.3$, $100 \times 6.3$ và $1000 \times 6.3$.
2. Hãy tính $100 \times 0.007$.
3. Một đồng xu dày 1.85 mm. Một chồng 100 đồng xu như thế cao bao nhiêu?
:::
