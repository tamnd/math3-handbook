---
title: "Bao lâu, và lời mời nào?"
source: content/S20-sequences-and-series/05-geometric-sums/05-gsm-how-long.md
source_hash: "e3de0a44"
translator: agent
reviewed_by: ""
---

Cho đến giờ, ta đã biết số khoản và tìm số tiền hoặc khoản trả. Thường thì câu hỏi đi theo chiều ngược lại. Tôi phải tiết kiệm bao nhiêu tháng để đạt một mục tiêu? Mất bao lâu để trả hết một khoản nợ với khoản trả mà tôi có thể chi trả? Khi đó ẩn $n$ là một số mũ, và ta cần [[logarithm]].

## Số khoản

::: example ex:gsm-months-goal (Số tháng để đạt một mục tiêu)
Sara tiết kiệm 200 ở cuối mỗi tháng với lãi suất 0,3 % một tháng. Khi nào cô có 20 000 lần đầu tiên?

Theo @thm:gsm-annuity, sau $n$ tháng cô có $200 \cdot \frac{1.003^n - 1}{0.003}$. Cho biểu thức này bằng 20 000 và giải để tìm lũy thừa:
$$ 1.003^n - 1 = \frac{20\,000 \cdot 0.003}{200} = 0.3, \qquad 1.003^n = 1.3. $$
Lấy lôgarit, như trong S18 (@thm:xeq-solve): $n = \frac{\log 1.3}{\log 1.003} \approx 87.6$. Sau 87 tháng cô có 19 848,03, và sau 88 tháng cô có 20 107,58. Vậy cô đạt mục tiêu với khoản gửi thứ 88, sau 7 năm 4 tháng.
:::

Các bước như vậy cũng dùng được cho một khoản vay. Nếu biết khoản trả $P$, @thm:gsm-present cho một phương trình đối với $n$.

::: proposition prop:gsm-how-many (Bao nhiêu khoản trả thì hết nợ)
Một khoản nợ $L$ với lãi suất $i > 0$ cho một kỳ được trả lại bằng các khoản $P$ ở cuối các kỳ.

1. Nếu $P \le iL$ thì khoản nợ không bao giờ giảm xuống dưới $L$.
2. Nếu $P > iL$ thì $n$ khoản bằng nhau trả hết nợ khi và chỉ khi
$$ n = -\frac{\log\left(1 - \frac{iL}{P}\right)}{\log(1 + i)}. $$
:::

::: proof
1. Trong mỗi kỳ, trước hết khoản nợ tăng thêm $i$ lần chính nó. Nếu khoản nợ ít nhất bằng $L$ thì tiền lãi này ít nhất bằng $iL \ge P$, nên khoản trả không đưa khoản nợ xuống dưới mức cũ. Vậy khoản nợ luôn bằng $L$ hoặc lớn hơn.
2. Theo @thm:gsm-present, $n$ khoản trả trả hết nợ khi và chỉ khi $P \cdot \frac{1 - (1 + i)^{-n}}{i} = L$. Điều này cho $(1 + i)^{-n} = 1 - \frac{iL}{P}$. Vế phải nằm giữa 0 và 1 vì $0 < iL < P$, nên nó có lôgarit. Lấy lôgarit: $-n \log(1 + i) = \log\left(1 - \frac{iL}{P}\right)$, rồi chia cho $-\log(1 + i)$.
:::

Giá trị $n$ của công thức hiếm khi là một số tự nhiên. Hãy làm tròn lên: khi đó khoản trả cuối cùng nhỏ hơn các khoản khác, và nó trả phần nợ còn lại.

::: example ex:gsm-card (Một khoản nợ thẻ)
Tom nợ 3000 trên một chiếc thẻ tính lãi 1,5 % một tháng. Tiền lãi của tháng thứ nhất là $0.015 \cdot 3000 = 45$.

Nếu Tom trả 100 mỗi tháng thì $1 - \frac{45}{100} = 0.55$, và $n = -\frac{\log 0.55}{\log 1.015} \approx 40.2$. Vậy Tom cần 41 khoản trả: 40 khoản 100, và một khoản cuối khoảng 15,49. Nếu Tom trả 60 mỗi tháng thì $n \approx 93.1$, nên cần 94 khoản trả, gần 8 năm. Nếu Tom trả 45 mỗi tháng hoặc ít hơn thì không bao giờ trả hết nợ.
:::

@fig:gsm-months biểu diễn số tháng ứng với mỗi khoản trả. Gần 45, số tháng vọt lên, và một thay đổi nhỏ của khoản trả gây ra một thay đổi lớn của thời gian. Mỗi khoản trả lớn hơn tiền lãi đều trả bớt nợ, và phần trả bớt nợ tăng theo thừa số $1 + i$ (@prop:gsm-principal). Vậy một khoản trả chỉ hơi lớn hơn tiền lãi vẫn trả hết nợ, nhưng chỉ sau một thời gian dài.

::: figure fig:gsm-months {fig=s20-gsm-months width=0.9}
Số tháng để trả hết một khoản nợ 3000 với lãi suất 1,5 % một tháng, với các khoản trả hằng tháng từ 50 đến 200. Đường nét đứt nằm ở mức tiền lãi của một tháng, 45. Với khoản trả 100 thì mất 41 tháng, với 60 thì mất 94 tháng, và với 50 thì mất 155 tháng.
:::

::: pitfall pit:gsm-rate (Lãi suất cho sai kỳ)
Một khoản vay 6000 được trả lại bằng 12 khoản hằng tháng, với lãi suất 12 % một năm, cộng lãi hằng tháng. Minh thay $i = 0.12$ và $n = 12$ vào @prop:gsm-payment, và được khoản trả 968,62. Nhưng trong công thức, $i$ là lãi suất cho một kỳ. Ở đây kỳ là một tháng, nên $i = \frac{0.12}{12} = 0.01$, và khoản trả là $\frac{6000 \cdot 0.01}{1 - 1.01^{-12}} \approx 533.09$. Hãy kiểm tra độ lớn: 12 khoản 968,62 sẽ gần gấp đôi khoản vay. Với lãi cộng hằng tháng, [[effective-rate|lãi suất thực tế hằng năm]] là $1.01^{12} - 1 \approx 12.68$ %, lớn hơn 12 %.
:::

## So sánh các lời mời

Một lời mời trả sau phải được so sánh với một lời mời trả ngay. Dời mọi khoản tiền về cùng một thời điểm, rồi so sánh các tổng. Giá trị hiện tại làm được việc này.

::: example ex:gsm-offers (Trả ngay hay trả sau?)
Một chiếc xe giá 18 000. Lời mời A: trả 18 000 ngay bây giờ. Lời mời B: trả 5000 ngay bây giờ và 4700 ở cuối mỗi năm trong 3 năm tiếp theo. Kim có thể gửi tiết kiệm hoặc vay với lãi suất 5 % một năm. Lời mời nào rẻ hơn với cô?

Giá trị hiện tại của lời mời B là $5000 + 4700 \cdot \frac{1 - 1.05^{-3}}{0.05} \approx 5000 + 12\,799.27 = 17\,799.27$. Số này nhỏ hơn 18 000, nên lời mời B rẻ hơn với lãi suất 5 %, dù tổng cộng nó trả $5000 + 3 \cdot 4700 = 19\,100$.

Với lãi suất 3 % một năm, giá trị hiện tại của lời mời B khoảng 18 294,47, nên lời mời A rẻ hơn. Câu trả lời phụ thuộc vào lãi suất.
:::

@fig:gsm-offers biểu diễn giá trị hiện tại của lời mời B với lãi suất từ 0 đến 10 %. Ở 0 %, nó là 19 100, tức là tổng đơn thuần. Khi lãi suất tăng, các khoản trả về sau có giá trị hiện tại nhỏ hơn, và đường cong đi xuống. Nó cắt mức 18 000 gần 4,17 %. Dưới lãi suất đó hãy trả ngay, và trên lãi suất đó hãy trả sau.

::: figure fig:gsm-offers {fig=s20-gsm-offers width=0.9}
Giá trị hiện tại của lời mời B, 5000 ngay bây giờ và 4700 ở cuối mỗi năm trong 3 năm, khi lãi suất đi từ 0 đến 10 % một năm. Đường nét đứt là lời mời A, 18 000 ngay bây giờ. Đường cong cắt nó ở lãi suất khoảng 4,17 %.
:::

::: check chk:gsm-how-long
1. Một khoản nợ 5000 với lãi suất 1 % một tháng được trả lại bằng 150 mỗi tháng. Cần bao nhiêu khoản trả?
2. Một khoản nợ 8000 với lãi suất 2 % một tháng được trả lại bằng 150 mỗi tháng. Điều gì xảy ra?
3. Lời mời A là 10 000 ngay bây giờ. Lời mời B là 3600 ở cuối mỗi năm trong 3 năm tiếp theo. Với lãi suất 4 % một năm, lời mời nào rẻ hơn?
:::
