---
title: Tạo ra một số tiền
source: content/S2-adding-and-subtracting/10-coins-and-notes/03-make-an-amount.md
source_hash: "f73b3220"
translator: agent
reviewed_by: ""
---

Có nhiều cách để trả cùng một giá tiền. @fig:money-ways cho thấy ba cách tạo ra 25.

::: figure fig:money-ways {fig=s2-money-ways width=1}
Ba cách tạo ra 25: (a) 10, 10 và 5; (b) 20 và 5; (c) năm đồng xu 5. Cách (b) dùng ít đồng tiền nhất.
:::

Cả ba cách đều tạo ra 25. Cách (b) chỉ dùng 2 đồng tiền. Người bán hàng thích ít đồng tiền, vì đếm chúng nhanh. Làm thế nào để tìm cách dùng ít đồng tiền nhất?

::: proposition prop:money-fewest (Ít đồng tiền nhất)
Để tạo ra một số tiền với ít đồng tiền nhất, hãy lấy đồng tiền lớn nhất không vượt quá số tiền đó. Bớt nó ra khỏi số tiền, và làm tương tự với phần còn lại. Dừng lại khi không còn gì.
:::

::: proof (Vì sao lại như vậy)
Một đồng tiền lớn làm được việc của hai hay nhiều đồng tiền nhỏ. Một đồng xu 10 làm được việc của hai đồng xu 5, và một tờ tiền 20 làm được việc của hai đồng xu 10. Vậy mỗi lần bạn lấy một đồng tiền lớn thay cho các đồng tiền nhỏ, bạn tiết kiệm được đồng tiền. Đồng tiền lớn nhất vừa vặn tiết kiệm được nhiều nhất. Với các đồng xu và tờ tiền của sách này, cách này luôn cho ít đồng tiền nhất. Một người lớn có thể kiểm tra điều đó cho mọi số tiền đến 100.
:::

::: example ex:money-make-87 (Tạo ra 87)
Tạo ra 87 với ít đồng tiền nhất. Đồng tiền lớn nhất vừa vặn là 50, và còn lại $87 - 50 = 37$. Rồi 20, và còn lại 17. Rồi 10, và còn lại 7. Rồi 5, và còn lại 2. Rồi 2, và không còn gì. Vậy $87 = 50 + 20 + 10 + 5 + 2$: năm đồng tiền.
:::

::: pitfall pit:money-too-big (Một đồng tiền quá lớn)
Ben muốn tạo ra 40 với ít đồng tiền nhất. Bạn ấy bắt đầu với một tờ tiền 50. Nhưng 50 lớn hơn 40: bạn ấy trả quá nhiều. Hãy lấy đồng tiền lớn nhất không vượt quá số tiền. Với 40, đó là 20, rồi lại 20: $40 = 20 + 20$.
:::

::: check chk:money-make
1. Tạo ra 30 theo hai cách khác nhau.
2. Tạo ra 64 với ít đồng tiền nhất.
3. Lan nói: “Tớ có thể tạo ra 9 bằng ba đồng xu.” Đó là ba đồng xu nào?
:::
