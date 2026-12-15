---
title: "Công thức tính tiền lãi"
source: content/S9-ratio-and-rate/08-simple-interest/02-interest-formula.md
source_hash: "220960ef"
translator: agent
reviewed_by: ""
---

Mai để 2000 của bạn ấy trong ngân hàng 4 năm với 5 % một năm. Mỗi năm ngân hàng trả cho bạn ấy 100. Trong 4 năm ngân hàng trả cho bạn ấy $4 \times 100 = 400$. Loại tiền lãi này có một tên gọi.

::: definition def:sint-simple (Lãi đơn) {lean="none: the name of a kind of interest; the proposition of this section states the formula"}
**Lãi đơn** là tiền lãi chỉ được trả trên tiền gốc. Mỗi năm tiền lãi đều như nhau: lãi suất tính trên tiền gốc.
:::

## Hai bước

@fig:sint-chain cho thấy hai bước. Trước tiên hãy tìm tiền lãi cho một năm. Rồi nhân nó với số năm.

::: figure fig:sint-chain {fig=s9-sint-chain width=1}
Lãi đơn trong hai bước. Tiền gốc 2000 nhân $\tfrac{5}{100}$ là 100, tiền lãi cho 1 năm. Số đó nhân 4 là 400, tiền lãi cho 4 năm.
:::

Khi bạn viết hai bước bằng chữ cái, bạn được một công thức. Gọi $P$ là tiền gốc, $r$ % là lãi suất cho mỗi năm, và $t$ là thời gian tính bằng năm.

::: proposition prop:sint-formula (Lãi đơn)
Một khoản tiền gốc $P$ được cho vay theo lãi đơn với lãi suất $r$ % một năm trong $t$ năm. Khi đó tiền lãi là
$$I = P \times \frac{r}{100} \times t.$$
Tổng số tiền lúc cuối, gồm tiền gốc và tiền lãi, là $A = P + I$.
:::

::: proof
Tiền lãi cho một năm là $r$ % của $P$, tức là $P \times \tfrac{r}{100}$ theo @prop:pct-of. Lãi đơn mỗi năm đều như nhau, nên tiền lãi cho $t$ năm gấp $t$ lần số đó: $P \times \tfrac{r}{100} \times t$. Lúc cuối, người vay trả lại tiền gốc và tiền lãi, nên tổng số tiền là $P + I$.
:::

Với Mai: $I = 2000 \times \tfrac{5}{100} \times 4 = 400$, và $A = 2000 + 400 = 2400$, cột cuối cùng của @fig:sint-opening.

::: example ex:sint-leo (Leo trả khoản vay)
Leo vay 500 với 8 % một năm trong 3 năm, theo lãi đơn. Tổng cộng bạn ấy trả lại bao nhiêu?

Tiền lãi là $I = 500 \times \tfrac{8}{100} \times 3 = 40 \times 3 = 120$. Bạn ấy trả lại $A = 500 + 120 = 620$.
:::

::: example ex:sint-half-rate (Một lãi suất có nửa phần trăm)
Một câu lạc bộ gửi tiết kiệm 4000 với 2.5 % một năm trong 6 năm. Lãi đơn là bao nhiêu?

Tiền lãi cho một năm là $4000 \times \tfrac{2.5}{100} = 100$. Cho 6 năm nó là $6 \times 100 = 600$.
:::

## Tỉ lệ thuận với thời gian và với tiền gốc

Công thức là một tích. Vậy nếu thời gian gấp đôi và các số còn lại giữ nguyên, thì tiền lãi gấp đôi. Nếu tiền gốc lớn gấp 3 lần, thì tiền lãi lớn gấp 3 lần.

::: proposition prop:sint-proportional (Tiền lãi tỉ lệ thuận với thời gian)
Với tiền gốc cố định và lãi suất cố định, lãi đơn cho $t$ năm là $k \times t$, trong đó $k = P \times \tfrac{r}{100}$ là tiền lãi cho một năm. Vậy tiền lãi cho hai khoảng thời gian bất kì có cùng [[ratio|tỉ số]] với hai khoảng thời gian đó.
:::

::: proof
Theo @prop:sint-formula, $I = \left(P \times \tfrac{r}{100}\right) \times t = k \times t$. Với hai khoảng thời gian $t_1$ và $t_2$, tiền lãi là $k \times t_1$ và $k \times t_2$. Tỉ số $k \times t_1 : k \times t_2$ của chúng là tỉ số $t_1 : t_2$, vì một tỉ số không đổi khi bạn chia cả hai số hạng cho $k$.
:::

Cách chứng minh này cũng đúng cho tiền gốc, với $\tfrac{r}{100} \times t$ thay cho $k$, và cho lãi suất. Vậy một bảng tỉ số hay một [[double-number-line|trục số kép]] có thể tìm lãi đơn, như ở Chương 2 và Chương 5.

::: example ex:sint-table (Tiền lãi từ một trường hợp đã biết)
Một số tiền sinh ra 150 tiền lãi đơn trong 2 năm. Với cùng lãi suất, nó sinh ra bao nhiêu trong 5 năm?

Trong 1 năm nó sinh ra $150 \div 2 = 75$. Trong 5 năm nó sinh ra $5 \times 75 = 375$.
:::

::: pitfall pit:sint-amount-or-interest (Tiền lãi hay tổng số tiền?)
Một bài toán có thể hỏi tiền lãi hay hỏi tổng số tiền. Leo tìm tiền lãi trên 500 với 8 % trong 3 năm, được 120. Câu hỏi hỏi tổng cộng bạn ấy trả lại bao nhiêu, và bạn ấy trả lời 120. Nhưng bạn ấy cũng trả lại tiền gốc: $500 + 120 = 620$. Hãy đọc lại câu hỏi trước khi đưa ra câu trả lời.
:::

::: check chk:sint-formula
1. Hãy tìm lãi đơn trên 1500 với 4 % một năm trong 5 năm, và tổng số tiền lúc cuối.
2. Một khoản vay 2400 với 6 % một năm kéo dài 2 năm. Tổng cộng phải trả lại bao nhiêu?
3. 800 sinh ra 96 tiền lãi đơn trong 3 năm. Với cùng lãi suất, nó sinh ra bao nhiêu trong 7 năm?
:::
