---
title: Cộng theo cột
source: content/S2-adding-and-subtracting/06-columns/02-add-in-columns.md
source_hash: "64080be8"
translator: agent
reviewed_by: ""
---

Bây giờ Lan và Ben tìm $468 + 357$, số vé của hội chợ. Hai bạn viết 357 dưới 468, với đơn vị thẳng dưới đơn vị. Sau đó hai bạn cộng từng hàng một, từ bên phải, như trong @fig:col-add-steps.

::: figure fig:col-add-steps {fig=s2-col-add-steps width=0.85}
$468 + 357$, từng hàng một. Cột được tô màu là hàng mà bạn đang tính. (a) Đơn vị: $8 + 7 = 15$. (b) Chục: $1 + 6 + 5 = 12$. (c) Trăm: $1 + 4 + 3 = 8$.
:::

Đơn vị: $8 + 7 = 15$. Đó là 1 chục và 5 đơn vị. Viết 5 ở hàng đơn vị, và viết một số 1 nhỏ ở trên hàng chục. Chục: $1 + 6 + 5 = 12$. Đó là 1 trăm và 2 chục. Viết 2 ở hàng chục, và viết một số 1 nhỏ ở trên hàng trăm. Trăm: $1 + 4 + 3 = 8$. Vậy $468 + 357 = 825$, và hội chợ bán được 825 vé.

Cách cộng này được gọi là **cộng theo cột**. Bạn đã làm từng bước của nó trong Chương 4. Bây giờ bạn có thể làm tất cả các bước cùng một lúc.

::: proposition prop:col-add-steps (Cộng theo cột)
Viết các số với đơn vị thẳng dưới đơn vị. Bắt đầu từ hàng đơn vị, và đi sang trái từng hàng một. Ở mỗi hàng, cộng các chữ số và số 1 được nhớ, nếu có. Nếu tổng là 9 hoặc ít hơn, hãy viết nó. Nếu tổng từ 10 trở lên, hãy viết chữ số hàng đơn vị của nó và nhớ 1 sang hàng tiếp theo. Ở cuối, viết số nhớ cuối cùng thành một chữ số mới.
:::

::: proof (Vì sao lại như vậy)
Mỗi hàng được cộng riêng, nên tổng là tổng các phần của cả hai số (@prop:carry-place-by-place). Một lần nhớ đổi mười cái của một hàng lấy một cái của hàng tiếp theo, và việc đổi không làm thay đổi tổng (@prop:carry-next-place). Sau hàng cuối cùng, mỗi chữ số là 9 hoặc ít hơn, nên các chữ số đó là kết quả.
:::

::: example ex:col-three-carries (Lên đến một nghìn)
$574 + 426$ bằng bao nhiêu? Đơn vị: $4 + 6 = 10$. Viết 0, nhớ 1. Chục: $1 + 7 + 2 = 10$. Viết 0, nhớ 1. Trăm: $1 + 5 + 4 = 10$. Viết 0, và nhớ 1 sang hàng nghìn. Vậy $574 + 426 = 1000$.
:::

::: example ex:col-no-carry-tens (Một lần nhớ rồi không nhớ nữa)
$239 + 145$ bằng bao nhiêu? Đơn vị: $9 + 5 = 14$. Viết 4, nhớ 1. Chục: $1 + 3 + 4 = 8$. Không nhớ. Trăm: $2 + 1 = 3$. Vậy $239 + 145 = 384$.
:::

::: pitfall pit:col-start-left (Bắt đầu từ hàng đơn vị)
Ben bắt đầu từ bên trái với $468 + 357$. Bạn ấy viết $4 + 3 = 7$ ở hàng trăm và $6 + 5 = 11$ ở hàng chục. Bây giờ bạn ấy không còn chỗ cho trăm được nhớ, vì số 7 đã được viết rồi. Nếu bạn bắt đầu từ hàng đơn vị, mỗi số nhớ đi đến một hàng mà bạn chưa tính. Vì thế cộng theo cột đi từ phải sang trái.
:::

::: check chk:col-add-steps
1. Tính $356 + 279$.
2. Tính $608 + 195$.
3. Một cửa hàng bán được 287 quả táo vào thứ Hai và 348 quả vào thứ Ba. Trong hai ngày, cửa hàng bán được bao nhiêu quả táo?
:::
