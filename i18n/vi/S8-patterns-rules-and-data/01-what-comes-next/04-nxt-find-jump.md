---
title: Tìm bước nhảy và các số còn thiếu
source: content/S8-patterns-rules-and-data/01-what-comes-next/04-nxt-find-jump.md
source_hash: "db245fa3"
translator: agent
reviewed_by: ""
---

Ben thấy một dãy số trên một trang giấy rách: 12, 19, 26, 33. Quy tắc là gì? Hãy nhìn khoảng cách giữa hai số liền nhau, như trong @fig:nxt-gaps. Từ 12 đến 19 là 7. Từ 19 đến 26 là 7, và từ 26 đến 33 cũng là 7. Mọi khoảng cách đều bằng nhau, nên dãy nhảy theo bước 7. Quy tắc bước là “bắt đầu ở 12 và mỗi lần cộng 7”.

::: figure fig:nxt-gaps {fig=s8-nxt-gaps width=1}
Hai dãy số, với khoảng cách giữa hai số liền nhau được viết bên dưới. (a) Các khoảng cách của 12, 19, 26, 33 đều là 7. (b) Các khoảng cách của 1, 3, 6, 10, 15 là 2, 3, 4 và 5, nên chúng lớn dần.
:::

::: proposition prop:nxt-gaps (Các khoảng cách bằng nhau)
Một dãy tuân theo một quy tắc bước khi mọi khoảng cách giữa hai số liền nhau đều bằng nhau. Bước nhảy là độ lớn của khoảng cách đó.
:::

::: proof (Vì sao lại như vậy)
Một quy tắc bước cộng cùng một số để có mỗi số mới. Vậy mỗi khoảng cách là số đó. Và khi mọi khoảng cách đều là cùng một số, mỗi số mới bằng số đứng trước nó cộng với khoảng cách đó.
:::

Để kiểm tra một dãy, hãy nhìn mọi khoảng cách, không chỉ khoảng cách đầu tiên. Dãy trong @fig:nxt-gaps (b) bắt đầu với khoảng cách 2, nhưng khoảng cách tiếp theo là 3. Các khoảng cách của nó lớn dần, nên nó không có quy tắc bước. Nó vẫn có một quy tắc: cộng 2, rồi 3, rồi 4, rồi 5. Bạn sẽ gặp lại các số này ở Chương 2.

Đôi khi một số ở giữa dãy bị thiếu. Khi đó hãy dùng bước nhảy để điền vào chỗ trống.

::: example ex:nxt-missing-one (Một số còn thiếu)
Điền vào chỗ trống: 6, 10, $\square$, 18, 22. Các khoảng cách mà bạn thấy là 4, nên bước nhảy là 4. Số còn thiếu là $10 + 4 = 14$. Kiểm tra: $14 + 4 = 18$.
:::

::: example ex:nxt-missing-two (Hai bước nhảy trong một khoảng)
Điền vào các chỗ trống: 15, $\square$, 29, $\square$, 43. Từ 15 đến 29 có hai bước nhảy. $29 - 15 = 14$, và $14 \div 2 = 7$. Vậy bước nhảy là 7. Các số còn thiếu là $15 + 7 = 22$ và $29 + 7 = 36$. Kiểm tra: $36 + 7 = 43$.
:::

::: pitfall pit:nxt-one-gap (Hai bước nhảy không phải là một)
Kim điền 15, $\square$, 29 bằng $15 + 14 = 29$. Bạn ấy nói bước nhảy là 14. Nhưng từ 15 đến 29 có hai bước nhảy, một bước tới ô trống và một bước từ ô trống. Hãy đếm số bước nhảy trước khi chia khoảng cách.
:::

::: check chk:nxt-find-jump
1. Tìm bước nhảy và hai số tiếp theo: 9, 17, 25, 33.
2. Điền vào các chỗ trống: 40, 34, $\square$, 22, $\square$.
3. Điền vào các chỗ trống: 8, $\square$, $\square$, 32. (Gợi ý: từ 8 đến 32 có bao nhiêu bước nhảy?)
:::
