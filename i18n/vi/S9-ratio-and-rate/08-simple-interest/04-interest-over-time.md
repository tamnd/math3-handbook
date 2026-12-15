---
title: "Tiền lãi theo thời gian"
source: content/S9-ratio-and-rate/08-simple-interest/04-interest-over-time.md
source_hash: "c0bf9535"
translator: agent
reviewed_by: ""
---

Không phải khoản vay nào cũng kéo dài một số năm tròn. Một cửa hàng có thể cho vay trong 6 tháng, và một ngân hàng có thể trả tiền lãi cho 3 tháng. Lãi suất vẫn là lãi suất cho một năm. Vậy bạn viết thời gian dưới dạng một phần của một năm.

## Tháng

Một năm có 12 tháng. Vậy 6 tháng là $\tfrac{6}{12} = \tfrac{1}{2}$ năm, và 3 tháng là $\tfrac{3}{12} = \tfrac{1}{4}$ năm. @fig:sint-months cho thấy tiền lãi trên 1200 với 10 % một năm, qua từng tháng.

::: figure fig:sint-months {fig=s9-sint-months width=1}
Tiền lãi trên 1200 với 10 % một năm. 12 tháng sinh ra 120, nên 1 tháng sinh ra 10 và 6 tháng sinh ra 60.
:::

Tiền lãi cho 12 tháng là 10 % của 1200, tức là 120. Tiền lãi tỉ lệ thuận với thời gian (@prop:sint-proportional). Vậy 1 tháng sinh ra $120 \div 12 = 10$, và 6 tháng sinh ra $6 \times 10 = 60$.

::: proposition prop:sint-months (Tiền lãi cho một số tháng)
Lãi đơn trên một khoản tiền gốc $P$ với $r$ % một năm trong $m$ tháng là $P \times \tfrac{r}{100} \times \tfrac{m}{12}$.
:::

::: proof
$m$ tháng là $\tfrac{m}{12}$ năm. Thay $t = \tfrac{m}{12}$ vào @prop:sint-formula.
:::

::: example ex:sint-three-months (Một khoản vay ngắn hạn)
Một cửa hàng cho vay 3000 với 4 % một năm trong 3 tháng. Tiền lãi là bao nhiêu?

$I = 3000 \times \tfrac{4}{100} \times \tfrac{3}{12} = 120 \times \tfrac{1}{4} = 30$.
:::

::: pitfall pit:sint-months-as-years (Tháng không phải là năm)
Leo tìm tiền lãi trên 3000 với 4 % trong 3 tháng là $3000 \times \tfrac{4}{100} \times 3 = 360$. Bạn ấy đã dùng 3 làm thời gian, nhưng thời gian là 3 tháng, không phải 3 năm. Tiền lãi đúng là 30. Một phép kiểm tra độ lớn giúp ích: một khoản vay ngắn hơn một năm tốn ít hơn tiền lãi cho một năm, tức là 120.
:::

## Đồ thị của lãi đơn

@fig:sint-graph cho thấy 2000 của Mai với 5 % một năm trong 5 năm, trên hai đồ thị. Đồ thị thứ nhất cho thấy tiền lãi. Đồ thị thứ hai cho thấy tổng số tiền trong ngân hàng.

::: figure fig:sint-graph {fig=s9-sint-graph width=1}
2000 với 5 % một năm. (a) Tiền lãi theo thời gian: các điểm nằm trên một đường thẳng đi qua 0, và mỗi năm cộng thêm 100. (b) Tổng số tiền theo thời gian: các điểm nằm trên một đường thẳng bắt đầu ở 2000, không phải ở 0.
:::

Tiền lãi là $100 \times t$, nên nó tỉ lệ thuận với thời gian. Các điểm của nó nằm trên một đường thẳng đi qua 0. Tổng số tiền là $2000 + 100 \times t$. Các điểm của nó cũng nằm trên một đường thẳng, vì mỗi năm cộng thêm cùng một số 100. Nhưng đường thẳng bắt đầu ở 2000. Tổng số tiền không tỉ lệ thuận với thời gian: sau 2 năm tổng số tiền là 2200, không phải gấp đôi tổng số tiền sau 1 năm.

::: example ex:sint-two-savers (Hai người gửi tiết kiệm trên một đồ thị)
Mai gửi tiết kiệm 2000 với 5 % một năm. Leo gửi tiết kiệm 1500 với 10 % một năm. Sau bao nhiêu năm thì hai bạn có tổng số tiền bằng nhau?

Tổng số tiền của Mai tăng 100 mỗi năm, và của Leo tăng 150 mỗi năm. Leo bắt đầu kém 500 và mỗi năm đuổi kịp $150 - 100 = 50$. Vậy tổng số tiền của hai bạn bằng nhau sau $500 \div 50 = 10$ năm. Khi đó mỗi bạn có $2000 + 10 \times 100 = 3000$.
:::

::: check chk:sint-time
1. Hãy tìm lãi đơn trên 2400 với 5 % một năm trong 6 tháng.
2. Hãy tìm lãi đơn trên 6000 với 3 % một năm trong 8 tháng.
3. Một số tiền 1000 với 6 % một năm sinh ra lãi đơn. Hãy viết tổng số tiền sau 1, 2, 3 và 4 năm. Tổng số tiền có tỉ lệ thuận với thời gian không?
:::
