---
title: "Lãi suất, thời gian và tiền gốc"
source: content/S9-ratio-and-rate/08-simple-interest/03-rate-time-principal.md
source_hash: "8447bbd3"
translator: agent
reviewed_by: ""
---

Công thức $I = P \times \tfrac{r}{100} \times t$ nối bốn số: tiền lãi, tiền gốc, lãi suất và thời gian. Nếu bạn biết ba số trong đó, bạn có thể tìm số thứ tư. Mỗi bài toán của mục này hỏi một trong các số đó.

## Tìm lãi suất

Một ngân hàng trả 90 tiền lãi trong một năm trên 1500. Lãi suất là bao nhiêu? Lãi suất là phần trăm mà 90 chiếm trong 1500. @fig:sint-find-rate tìm nó trên một trục số kép.

::: figure fig:sint-find-rate {fig=s9-sint-find-rate width=1}
Tìm lãi suất. 1 % của 1500 là 15. Tiền lãi 90 là 6 bước 15, nên nó là 6 % của tiền gốc.
:::

Với @prop:pct-what: $\tfrac{90}{1500} \times 100 = 6$, nên lãi suất là 6 % một năm. Khi thời gian nhiều hơn một năm, trước tiên hãy chia tiền lãi cho thời gian để được tiền lãi cho một năm.

::: proposition prop:sint-unknowns (Lãi suất, thời gian và tiền gốc)
Gọi $I$ là lãi đơn trên một khoản tiền gốc $P$ với $r$ % một năm trong $t$ năm, với $P$, $r$ và $t$ khác 0. Khi đó
$$r = \frac{100 \times I}{P \times t}, \qquad t = \frac{100 \times I}{P \times r}, \qquad P = \frac{100 \times I}{r \times t}.$$
:::

::: proof
Theo @prop:sint-formula, $I = P \times \tfrac{r}{100} \times t$. Nhân cả hai vế với 100: $100 \times I = P \times r \times t$. Để tìm $r$, chia cả hai vế cho $P \times t$. Để tìm $t$, chia cả hai vế cho $P \times r$. Để tìm $P$, chia cả hai vế cho $r \times t$.
:::

Bạn không cần học thuộc ba dạng này. Hãy bắt đầu từ $100 \times I = P \times r \times t$ và chia cho hai số mà bạn biết.

::: example ex:sint-find-rate (Lãi suất của một khoản vay)
Một khoản vay 2000 trong 3 năm tốn 360 tiền lãi đơn. Lãi suất là bao nhiêu?

Tiền lãi cho một năm là $360 \div 3 = 120$. Và $\tfrac{120}{2000} \times 100 = 6$. Lãi suất là 6 % một năm. Với dạng của @prop:sint-unknowns: $r = \tfrac{100 \times 360}{2000 \times 3} = \tfrac{36{,}000}{6000} = 6$.
:::

## Tìm thời gian

Mai gửi tiết kiệm 800 với 5 % một năm. Cần bao nhiêu năm để số tiền tăng lên 1000? Tiền lãi cho một năm là 5 % của 800, tức là 40. Bạn ấy cần $1000 - 800 = 200$ tiền lãi. @fig:sint-find-time đếm số năm.

::: figure fig:sint-find-time {fig=s9-sint-find-time width=1}
Tìm thời gian. Mỗi năm cộng thêm 40. Từ 800 đến 1000 có 5 bước 40, nên cần 5 năm.
:::

Trong một bước: $t = \tfrac{100 \times 200}{800 \times 5} = \tfrac{20{,}000}{4000} = 5$ năm.

::: example ex:sint-double (Bao lâu thì gấp đôi)
Với lãi đơn 4 % một năm, một số tiền cần bao nhiêu năm để gấp đôi?

Để gấp đôi, số tiền cần tiền lãi bằng tiền gốc: $I = P$. Mỗi năm cộng thêm 4 % của $P$. Vậy nó cần $100 \div 4 = 25$ năm. Câu trả lời không phụ thuộc vào tiền gốc.
:::

## Tìm tiền gốc

Leo muốn có 150 tiền lãi trong 3 năm với 5 % một năm. Bạn ấy phải gửi tiết kiệm bao nhiêu? Tiền lãi cho một năm là $150 \div 3 = 50$. Và 50 là 5 % của tiền gốc. Theo @prop:pct-whole, tiền gốc là $50 \times \tfrac{100}{5} = 1000$.

::: example ex:sint-find-principal (Cần gửi tiết kiệm bao nhiêu)
Một gia đình muốn có 600 tiền lãi mỗi năm từ một ngân hàng trả 3 % một năm. Gia đình phải gửi tiết kiệm bao nhiêu?

600 là 3 % của tiền gốc. 1 % là $600 \div 3 = 200$, nên 100 % là $100 \times 200 = 20{,}000$. Gia đình phải gửi tiết kiệm $20{,}000$.
:::

::: pitfall pit:sint-time-first (Hãy dùng tiền lãi cho một năm)
Một khoản vay 1000 tốn 240 tiền lãi trong 4 năm. Leo nói rằng lãi suất là $\tfrac{240}{1000} \times 100 = 24$ %. Nhưng 240 là tiền lãi cho 4 năm, còn lãi suất là cho một năm. Tiền lãi cho một năm là $240 \div 4 = 60$, nên lãi suất là 6 % một năm.
:::

::: check chk:sint-unknowns
1. 2500 sinh ra 300 tiền lãi đơn trong 4 năm. Hãy tìm lãi suất.
2. 1200 với 5 % một năm cần bao nhiêu năm để sinh ra 240 tiền lãi đơn?
3. Tiền gốc nào sinh ra 90 tiền lãi đơn trong 2 năm với 3 % một năm?
:::
