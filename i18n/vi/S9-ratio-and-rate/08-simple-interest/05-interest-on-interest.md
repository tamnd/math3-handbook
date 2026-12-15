---
title: "Lãi trên lãi"
source: content/S9-ratio-and-rate/08-simple-interest/05-interest-on-interest.md
source_hash: "86b7c205"
translator: agent
reviewed_by: ""
---

Nhiều ngân hàng trả tiền lãi theo một cách khác. Cuối mỗi năm, họ cộng tiền lãi vào tiền gốc. Năm tiếp theo, lãi suất được tính trên số tiền mới, lớn hơn. Vậy tiền lãi của năm thứ nhất cũng sinh ra tiền lãi.

::: definition def:sint-compound (Lãi kép) {lean="none: the name of a kind of interest; the proposition of this section states the formula"}
**Lãi kép** là tiền lãi được cộng vào tiền gốc vào cuối mỗi năm, để tiền lãi của năm sau được tính trên tiền gốc và trên tiền lãi đã có.
:::

## Qua từng năm

Mai gửi tiết kiệm $10{,}000$ với 10 % một năm, theo lãi kép. Trong năm thứ nhất tiền lãi là 10 % của $10{,}000$, tức là 1000, và bạn ấy có $11{,}000$. Trong năm thứ hai tiền lãi là 10 % của $11{,}000$, tức là 1100, và bạn ấy có $12{,}100$. Trong năm thứ ba tiền lãi là 10 % của $12{,}100$, tức là 1210, và bạn ấy có $13{,}310$. @fig:sint-compound so sánh điều này với lãi đơn.

::: figure fig:sint-compound {fig=s9-sint-compound width=1}
$10{,}000$ với 10 % một năm trong 3 năm. Lãi đơn (Đ) cộng thêm 1000 mỗi năm. Lãi kép (K) cộng thêm cùng số 1000 trên tiền gốc và thêm 10 % của tiền lãi đã có: 100 trong năm 2 và 210 trong năm 3. Khối đậm là lãi trên lãi.
:::

Mỗi năm, số tiền tăng 10 %. Vậy mỗi năm là một lần [[percent-increase|phần trăm tăng]] với hệ số nhân 1.1 (@prop:pch-increase), và các năm là các thay đổi liên tiếp (@prop:pch-row).

::: proposition prop:sint-compound (Lãi kép)
Một khoản tiền gốc $P$ sinh ra lãi kép với $r$ % một năm. Đặt $m = 1 + \tfrac{r}{100}$. Khi đó tổng số tiền sau $t$ năm tròn là
$$A = P \times \underbrace{m \times m \times \cdots \times m}_{t \text{ thừa số}},$$
và được viết gọn là $P \times m^t$.
:::

::: proof
Trong mỗi năm số tiền tăng $r$ % của chính nó. Theo @prop:pch-increase, số tiền vào cuối năm gấp $m$ lần số tiền vào đầu năm. Vậy sau 1 năm tổng số tiền là $P \times m$, sau 2 năm là $P \times m \times m$, và mỗi năm tiếp theo thêm một thừa số $m$ nữa. Sau $t$ năm có $t$ thừa số.
:::

Với Mai: $10{,}000 \times 1.1 \times 1.1 \times 1.1 = 10{,}000 \times 1.331 = 13{,}310$. Tiền lãi kép là $13{,}310 - 10{,}000 = 3310$. Với lãi đơn nó sẽ là $3 \times 1000 = 3000$.

::: example ex:sint-compound-small (Ba năm với 5 %)
Leo gửi tiết kiệm 8000 với 5 % một năm trong 3 năm. Hãy so sánh lãi kép với lãi đơn.

Hệ số nhân là 1.05. Lãi kép: $8000 \times 1.05 = 8400$, rồi $8400 \times 1.05 = 8820$, rồi $8820 \times 1.05 = 9261$. Lãi đơn: tiền lãi là 400 mỗi năm, nên $8000 + 3 \times 400 = 9200$. Lãi kép trả nhiều hơn $9261 - 9200 = 61$.
:::

## Vì sao lãi kép sinh ra nhiều hơn

Trong năm thứ nhất, hai loại tiền lãi như nhau. Từ năm thứ hai trở đi, lãi kép còn trả trên tiền lãi đã có. @fig:sint-square cho thấy hai năm dưới dạng một diện tích.

::: figure fig:sint-square {fig=s9-sint-square width=1}
Hai năm lãi kép dưới dạng một diện tích, với $r$ thay cho $\tfrac{r}{100}$ của tiền gốc. Hình vuông cạnh $1 + r$ gồm tiền gốc 1, hai dải $r$ (tiền lãi trên tiền gốc trong mỗi năm) và một hình vuông nhỏ $r \times r$ (tiền lãi trên tiền lãi của năm 1).
:::

::: proposition prop:sint-two-years (Hai năm lãi kép)
Một khoản tiền gốc $P$ sinh lãi $r$ % một năm trong 2 năm. Khi đó lãi kép nhiều hơn lãi đơn $P \times \left(\tfrac{r}{100}\right)^2$.
:::

::: proof
Đặt $s = \tfrac{r}{100}$. Theo @prop:sint-compound, tổng số tiền theo lãi kép là $P \times (1 + s) \times (1 + s)$. Theo tính chất phân phối, $(1 + s) \times (1 + s) = 1 + s + s + s \times s = 1 + 2 \times s + s^2$. Theo @prop:sint-formula, tổng số tiền theo lãi đơn là $P \times (1 + 2 \times s)$. Hiệu của chúng là $P \times s^2$.
:::

Với Mai, $P \times s^2 = 10{,}000 \times 0.1 \times 0.1 = 100$: khối đậm của năm 2 trong @fig:sint-compound. Qua nhiều năm hơn, khoảng cách tăng nhanh hơn. @fig:sint-compare cho thấy 1000 với 10 % trong 10 năm.

::: figure fig:sint-compare {fig=s9-sint-compare width=1}
1000 với 10 % một năm trong 10 năm. Với lãi đơn, các điểm nằm trên một đường thẳng, từ 1000 đến 2000. Với lãi kép, mỗi điểm gấp 1.1 lần điểm trước nó, nên các điểm cong lên. Sau 10 năm tổng số tiền khoảng 2594.
:::

Với lãi đơn, 1000 tăng cùng một số 100 mỗi năm. Với lãi kép, nó tăng cùng một phần trăm mỗi năm, nên mỗi năm nó tăng nhiều hơn. Lãi đơn làm 1000 gấp đôi trong 10 năm với 10 %. Với lãi kép, tổng số tiền khoảng 1949 sau 7 năm và khoảng 2144 sau 8 năm, nên nó gấp đôi trong năm thứ tám.

::: pitfall pit:sint-compound-add (Đừng cộng các lãi suất)
Leo nói rằng 3 năm lãi kép 10 % cho 30 %. Đó là lãi đơn. Các hệ số nhân được nhân với nhau: $1.1 \times 1.1 \times 1.1 = 1.331$, nên tiền lãi kép là 33.1 % của tiền gốc.
:::

::: check chk:sint-compound
1. Hãy tìm tổng số tiền sau 2 năm trên 5000 với 4 % một năm, theo lãi kép và theo lãi đơn.
2. Hãy dùng @prop:sint-two-years để tìm hiệu ở câu 1 mà không cần các tổng số tiền.
3. Với cùng tiền gốc, lãi suất và thời gian, lãi kép có bao giờ ít hơn lãi đơn không? Hãy đưa ra một lí do.
:::
