---
title: Đếm tiền
source: content/S2-adding-and-subtracting/10-coins-and-notes/02-count-money.md
source_hash: "32511bf2"
translator: agent
reviewed_by: ""
---

Trong một cái ví có bao nhiêu tiền? Hãy lấy hết các đồng tiền ra. Đặt đồng tiền lớn nhất trước, rồi đến đồng lớn thứ hai, và cứ thế đến đồng nhỏ nhất. Sau đó đếm thêm, từng đồng một, như trong @fig:money-count.

::: figure fig:money-count {fig=s2-money-count width=1}
Đếm từ đồng tiền lớn nhất. Dưới mỗi đồng tiền là số tiền đếm được đến lúc đó: 50, 70, 80, 90, 95, 97, 98.
:::

Bắt đầu với tờ tiền 50. Đếm thêm 20: 70. Rồi đếm thêm cách mười: 80, 90. Rồi thêm 5: 95. Rồi thêm 2: 97. Rồi thêm 1: 98. Cái ví có 98.

::: proposition prop:money-biggest-first (Đếm từ đồng lớn nhất)
Số tiền là tổng các giá trị của tất cả các đồng tiền. Bạn có thể cộng các giá trị theo thứ tự bất kỳ. Nếu bạn bắt đầu với các đồng tiền lớn nhất, bạn đếm thêm những bước lớn trước, rồi đến những bước nhỏ.
:::

::: proof (Vì sao lại như vậy)
Số tiền là một tổng, chẳng hạn $50 + 20 + 10 + 10 + 5 + 2 + 1$. Bạn có thể cộng các số theo thứ tự bất kỳ mà vẫn được cùng một tổng, như bạn đã thấy ở quyển sách thứ nhất. Vậy bạn có thể chọn thứ tự. Với đồng lớn nhất trước, những bước đầu tiên là những bước cách mười, rất dễ, và những bước cuối cùng thì nhỏ.
:::

::: example ex:money-skip (Đếm các đồng xu giống nhau)
Lan có sáu đồng xu 5. Bạn ấy đếm cách năm: 5, 10, 15, 20, 25, 30. Bạn ấy có 30. Ben có bốn đồng xu 10 và ba đồng xu 2. Bạn ấy đếm cách mười rồi cách hai: 10, 20, 30, 40, rồi 42, 44, 46. Bạn ấy có 46.
:::

::: pitfall pit:money-mixed-order (Đừng đếm lộn xộn)
Kim đếm các đồng xu theo cách chúng nằm trên bàn: 2, rồi thêm 10 là 12, rồi thêm 5 là 17, rồi thêm 1 là 18, rồi thêm 10 là 28. Bạn ấy đúng, nhưng mỗi bước đều khó, và rất dễ nhầm. Hãy xếp các đồng tiền trước, từ lớn nhất đến nhỏ nhất. Sau đó đếm thêm.
:::

::: check chk:money-count
1. Đếm: 10, 10, 10, 5, 2.
2. Đếm: 50, 20, 20, 5, 1, 1.
3. Ben có một tờ tiền 100, một tờ tiền 20, và ba đồng xu 10. Bạn ấy có bao nhiêu tiền?
:::
