---
title: Bội
source: content/S4-big-numbers/08-factors-and-multiples/01-fmul-multiples.md
source_hash: "11b51fce"
translator: agent
reviewed_by: ""
---

Đếm cách 6 từ 6: 6, 12, 18, 24, 30, và cứ thế tiếp tục. Trong mục này bạn đặt tên cho các số này, và bạn học cách nhận biết một số có phải là một trong các số đó hay không.

## Các bước nhảy 6

Ben bắt đầu ở số 0 trên tia số và nhảy các bước 6. @fig:s4-fmul-hops cho thấy bạn ấy dừng ở đâu.

::: figure fig:s4-fmul-hops {fig=s4-fmul-hops width=0.9}
Các bước nhảy 6 từ 0. Chúng dừng ở 6, 12, 18, 24, 30 và 36.
:::

Ben dừng ở $1 \times 6 = 6$, $2 \times 6 = 12$, $3 \times 6 = 18$, $4 \times 6 = 24$ và $5 \times 6 = 30$. Các số này là các **bội** của 6. Một bội của 6 là 6 nhân với một số tự nhiên. Năm bội đầu tiên của 6 là 6, 12, 18, 24 và 30. Danh sách này không dừng lại: Ben luôn có thể nhảy thêm một bước nữa.

Các bội của 2 là 2, 4, 6, 8, 10, và cứ thế tiếp tục. Bạn biết chúng là các số chẵn. Các bội của 10 là 10, 20, 30, 40, và cứ thế tiếp tục.

## Có phải là bội không?

@fig:s4-fmul-rows cho thấy 3 hàng, mỗi hàng 6 chấm tròn. Có 18 chấm tròn, nên 18 là 3 lần 6. Điều này cho bạn biết 18 là một bội của 6. Nó cũng cho bạn biết 18 là một bội của 3, vì 18 là 6 lần 3.

::: figure fig:s4-fmul-rows {fig=s4-fmul-rows width=0.6}
3 hàng, mỗi hàng 6 chấm tròn, tạo thành 18. Vậy 18 là một bội của 6 và là một bội của 3.
:::

20 có phải là một bội của 6 không? Hãy chia: $20 \div 6 = 3$ dư 2. Ba bước nhảy 6 dừng ở 18, và bước nhảy tiếp theo nhảy qua 20 đến 24. Vậy 20 không phải là một bội của 6. Một số là bội của 6 khi bạn chia nó cho 6 và số dư là 0.

::: example ex:fmul-is-multiple (Có phải là bội không?)
42 có phải là một bội của 7 không? 50 có phải là một bội của 8 không?

*Đáp án.* $6 \times 7 = 42$, nên 42 là một bội của 7. Với 50, $6 \times 8 = 48$ và $7 \times 8 = 56$. Số 50 nằm giữa hai số đó, và $50 \div 8 = 6$ dư 2. Vậy 50 không phải là một bội của 8.
:::

## Hai bội gộp lại

Kim có 12 hình dán và Lan có 18 hình dán. Cả hai số đều là bội của 6. Gộp lại hai bạn có 30 hình dán, và 30 cũng là một bội của 6. Điều này luôn đúng.

::: proposition prop:fmul-add-multiples (Cộng hai bội)
Nếu bạn cộng hai bội của một số, tổng cũng là một bội của số đó.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn @fig:s4-fmul-sum. 12 là 2 hàng, mỗi hàng 6, và 18 là 3 hàng, mỗi hàng 6. Hãy ghép các hàng lại với nhau. Bạn được $2 + 3 = 5$ hàng, mỗi hàng 6, tức là $5 \times 6 = 30$. Cũng như vậy, một số hàng 6 bất kỳ gộp với một số hàng 6 bất kỳ khác vẫn tạo thành các hàng 6.
:::

::: figure fig:s4-fmul-sum {fig=s4-fmul-sum width=0.6}
2 hàng, mỗi hàng 6 (12 chấm tô kín), và 3 hàng, mỗi hàng 6 (18 vòng tròn rỗng), gộp lại thành 5 hàng, mỗi hàng 6, tức là 30.
:::

::: pitfall pit:fmul-smaller (Bội không nhỏ hơn)
Ben nói rằng 2 và 3 là bội của 6, vì $6 \div 3 = 2$. Nhưng các bội của 6 là các số mà các bước nhảy 6 dừng ở đó: 6, 12, 18, và cứ thế tiếp tục. Không có bội nào của 6 nhỏ hơn 6. Bội nhỏ nhất của 6 chính là 6, vì $1 \times 6 = 6$.
:::

::: check chk:fmul-multiples
1. Viết năm bội đầu tiên của 7.
2. 45 có phải là một bội của 5 không? Nó có phải là một bội của 6 không?
3. Kim có 24 tấm thẻ và Lan có 16 tấm thẻ. Cả hai số đều là bội của 8. Không cần cộng, hãy nói tổng số thẻ của hai bạn có phải là một bội của 8 không.
:::
