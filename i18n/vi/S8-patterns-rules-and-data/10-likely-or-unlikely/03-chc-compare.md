---
title: Túi nào tốt hơn?
source: content/S8-patterns-rules-and-data/10-likely-or-unlikely/03-chc-compare.md
source_hash: "5e9656f5"
translator: agent
reviewed_by: ""
---

Kim và Ben chơi một trò chơi mới. Bạn lấy một thẻ đếm từ một cái túi mà không nhìn, và bạn thắng nếu nó màu đỏ. @fig:chc-bags cho thấy hai cái túi. Túi nào cho bạn khả năng tốt hơn?

::: figure fig:chc-bags {fig=s8-chc-bags width=0.8}
Hai túi thẻ đếm. (a) Túi A có 2 thẻ đỏ và 3 thẻ xanh lam. (b) Túi B có 3 thẻ đỏ và 7 thẻ xanh lam.
:::

Ben chọn túi B, vì nó có nhiều thẻ đỏ hơn. Nhưng túi B cũng có nhiều thẻ xanh lam hơn hẳn. Mỗi thẻ đếm là một cách, và tất cả các cách đều có khả năng như nhau. Ở túi A, khả năng ra màu đỏ là 2 trên 5, còn ở túi B là 3 trên 10.

Để so sánh $\frac{2}{5}$ và $\frac{3}{10}$, hãy viết chúng với cùng một mẫu số, như ở @sec:common-denominator: $\frac{2}{5} = \frac{4}{10}$. Bây giờ $\frac{4}{10}$ lớn hơn $\frac{3}{10}$, nên túi A cho khả năng tốt hơn.

::: pitfall pit:chc-more-red (Nhiều thẻ đỏ hơn không phải lúc nào cũng tốt hơn)
Số thẻ đếm màu đỏ không cho bạn biết khả năng. Bạn cũng cần số của tất cả các thẻ đếm. Một túi chỉ có 1 thẻ đỏ ở trong thì chắc chắn thắng. Một túi có 50 thẻ đỏ và 50 thẻ xanh lam chỉ cho một khả năng ngang bằng.
:::

::: example ex:chc-not-red (Khả năng việc đó không xảy ra)
Ở túi A, khả năng lấy được một thẻ đếm không phải màu đỏ là bao nhiêu? Các thẻ không phải màu đỏ là 3 thẻ xanh lam, nên khả năng là 3 trên 5. Khả năng ra màu đỏ, 2 trên 5, và khả năng không ra màu đỏ, 3 trên 5, cộng lại được 5 trên 5, tức là 1. Một việc hoặc xảy ra hoặc không xảy ra, nên hai khả năng này luôn cộng lại bằng 1.
:::

::: check chk:chc-compare
1. Túi C có 1 thẻ đỏ và 3 thẻ xanh lam. Túi D có 2 thẻ đỏ và 4 thẻ xanh lam. Túi nào cho khả năng ra màu đỏ tốt hơn?
2. Khả năng ngày mai có mưa là $\frac{3}{10}$. Khả năng ngày mai không mưa là bao nhiêu?
3. Phải thêm bao nhiêu thẻ xanh lam vào một túi có 4 thẻ đỏ để khả năng ra màu đỏ là khả năng ngang bằng?
:::
