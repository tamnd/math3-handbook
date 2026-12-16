---
title: "Tiền lãi mỗi năm một lần"
source: content/S18-exponentials-and-logarithms/05-compound-interest/01-cmpd-yearly.md
source_hash: "75a8c9e5"
translator: agent
reviewed_by: ""
---

Trong S9 bạn đã gửi tiết kiệm 10 000 với lãi suất 10 % một năm, và ngân hàng cộng [[interest|tiền lãi]] vào [[principal|tiền gốc]] ở cuối mỗi năm. Sau ba năm bạn có $10\,000 \cdot 1.1^3 = 13\,310$. Theo ngôn ngữ của Chương 1, số tiền tăng theo một hệ số cố định. Trong mục này ta dùng cách nhìn đó để trả lời những câu hỏi mới: bây giờ cần gửi bao nhiêu, và lãi suất nào biến một số tiền thành một số tiền khác.

## Lãi kép là sự tăng theo một hệ số

Từ nay ta viết một [[interest-rate|lãi suất]] dưới dạng số thập phân: 5 % là $r = 0.05$. Trong một năm, số tiền tăng thêm $r$ lần chính nó, nên nó được nhân với $1 + r$.

::: proposition prop:cmpd-yearly (Tiền lãi mỗi năm một lần)
Một khoản tiền gốc $P$ được hưởng lãi kép với lãi suất $r$ một năm, cộng vào ở cuối mỗi năm. Sau $t$ năm tròn, số tiền là
$$ A = P (1 + r)^t. $$
:::

::: proof
Mỗi năm nhân số tiền với $1 + r$. Vậy số tiền tăng theo hệ số cố định $1 + r$, với giá trị ban đầu $P$, và @prop:dbl-formula cho $A = P(1 + r)^t$ sau $t$ bước.
:::

Vậy tiền gốc là [[initial-value|giá trị ban đầu]] và $1 + r$ là [[growth-factor|hệ số tăng]]. Lãi kép là [[exponential-growth|tăng trưởng theo hàm mũ]] với mỗi năm một bước. @fig:cmpd-ladder cho thấy các bước với 1000 ở lãi suất 5 %.

::: figure fig:cmpd-ladder {fig=s18-cmpd-ladder width=0.95}
1000 với lãi suất 5 % một năm. (a) Tiến theo thời gian: mỗi năm nhân số tiền với 1.05. (b) Lùi theo thời gian: mỗi năm lùi lại chia cho 1.05. Số tiền 1000 bây giờ có giá trị 952.38 một năm trước đó và 907.03 hai năm trước đó.
:::

## Lãi đơn và lãi kép trong thời gian dài

Với lãi đơn ở lãi suất $r$, tiền gốc sinh ra $Pr$ mỗi năm, và số tiền sau $t$ năm là $P(1 + rt)$. Đây là một quy tắc bậc nhất. Với lãi kép, số tiền là $P(1 + r)^t$. Trong Chương 1 bạn đã chứng minh bất đẳng thức Bernoulli, $(1 + r)^t \ge 1 + rt$. Nó nói rằng lãi kép không bao giờ trả ít hơn lãi đơn. Chứng minh của nó cho ta nhiều hơn thế.

::: proposition prop:cmpd-beats-simple (Lãi kép trả nhiều hơn)
Cho $P > 0$ và $r > 0$. Với mọi số tự nhiên $t \ge 2$,
$$ P(1 + r)^t > P(1 + rt). $$
Với $t = 0$ và $t = 1$, hai số tiền bằng nhau.
:::

::: proof
Với $t = 0$, cả hai vế đều là $P$, và với $t = 1$, cả hai vế đều là $P(1 + r)$. Với $t = 2$, $(1 + r)^2 = 1 + 2r + r^2 > 1 + 2r$, vì $r^2 > 0$. Giả sử $(1 + r)^t > 1 + rt$ với một số $t \ge 2$ nào đó. Nhân với số dương $1 + r$:
$$ (1 + r)^{t+1} > (1 + rt)(1 + r) = 1 + r(t + 1) + r^2 t > 1 + r(t + 1). $$
Vậy bất đẳng thức truyền từ mỗi $t$ sang $t + 1$, và nó đúng với mọi $t \ge 2$. Nhân với $P > 0$.
:::

Khoảng chênh lệch nhỏ lúc đầu và lớn về sau. @fig:cmpd-race cho thấy 1000 với lãi suất 6 % trong 30 năm. Với lãi đơn, số tiền đạt 2800. Với lãi kép, nó đạt $1000 \cdot 1.06^{30} \approx 5743.49$, hơn gấp đôi.

::: figure fig:cmpd-race {fig=s18-cmpd-race width=0.85}
1000 với lãi suất 6 % một năm trong 30 năm. Lãi đơn cho đường thẳng $1000(1 + 0.06t)$, và lãi kép cho các điểm $1000 \cdot 1.06^t$. Khoảng tô màu là tiền lãi sinh ra từ tiền lãi. Sau 30 năm, nó là 2943.49.
:::

## Giá trị hiện tại

Bạn phải gửi bao nhiêu hôm nay để có 10 000 sau 5 năm, với lãi suất 5 % một năm? Ta cần $P$ sao cho $P \cdot 1.05^5 = 10\,000$. Ta chia:
$$ P = \frac{10\,000}{1.05^5} = 10\,000 \cdot 1.05^{-5} \approx 7835.26. $$
Số $P$ là giá trị hiện tại của 10 000 sau 5 năm. Tổng quát, giá trị hiện tại của một số tiền $A$ sau $t$ năm là $P = A(1 + r)^{-t}$. Số mũ âm cho đồng hồ chạy ngược, như trong @sec:dbl-back-in-time.

::: example ex:cmpd-present (Món quà nào có giá trị hơn?)
Lan có thể nhận 5000 bây giờ hoặc 6000 sau 4 năm. Ngân hàng trả lãi suất 4 % một năm. Món quà nào có giá trị hơn?

Giá trị hiện tại của 6000 sau 4 năm là $6000 \cdot 1.04^{-4} \approx 5128.83$. Số này lớn hơn 5000, nên món quà sau có giá trị hơn. Nói cách khác, 5000 gửi bây giờ chỉ tăng lên $5000 \cdot 1.04^4 \approx 5849.29$ sau 4 năm.
:::

## Lãi suất nào?

Lãi suất hằng năm nào làm một khoản tiền tăng gấp đôi trong 10 năm? Ta cần $(1 + r)^{10} = 2$. Số $1 + r$ dương, nên nó là căn bậc mười dương của 2, mà Chương 2 viết thành một lũy thừa:
$$ 1 + r = 2^{1/10} \approx 1.0718, \qquad r \approx 0.0718. $$
Một lãi suất khoảng 7.18 % làm số tiền tăng gấp đôi trong 10 năm. Cũng như vậy, nếu $P$ tăng thành $A$ trong $t$ năm, thì $1 + r = \left(\frac{A}{P}\right)^{1/t}$.

::: example ex:cmpd-house (Sự tăng của một giá nhà)
Một căn hộ có giá 80 000 năm 2010 và 125 000 năm 2022. Giả sử giá tăng cùng một phần trăm mỗi năm. Hãy tìm phần trăm đó.

Có 12 năm, nên $(1 + r)^{12} = \frac{125\,000}{80\,000} = 1.5625$. Khi đó $1 + r = 1.5625^{1/12} \approx 1.0379$. Giá đã tăng khoảng 3.8 % mỗi năm.
:::

::: pitfall pit:cmpd-divide-growth (Đừng chia mức tăng cho số năm)
“Giá đã tăng 56.25 % trong 12 năm, nên mỗi năm nó tăng $\frac{56.25}{12} \approx 4.69$ %.” Đây là quy tắc của lãi đơn. Hãy kiểm tra: $1.0469^{12} \approx 1.73$, chứ không phải $1.5625$. Các hệ số hằng năm nhân với nhau, nên ta lấy căn, chứ không lấy thương.
:::

Câu hỏi “sau bao nhiêu năm thì số tiền tăng gấp đôi?” khó hơn. Ta cần $t$ trong $1.05^t = 2$, và ẩn số nằm ở số mũ. Hiện giờ ta chỉ có thể thử các giá trị: $1.05^{14} \approx 1.98$ và $1.05^{15} \approx 2.08$, nên số tiền tăng gấp đôi trong năm thứ mười lăm. Chương 9 giải những phương trình như vậy bằng lôgarit.

::: check chk:cmpd-yearly
1. Tìm số tiền sau 8 năm của 2500 với lãi suất 3 % một năm.
2. Tìm giá trị hiện tại của 20 000 sau 6 năm với lãi suất 5 % một năm.
3. Một khoản tiền tăng từ 4000 lên 5000 trong 5 năm. Tìm lãi suất hằng năm, làm tròn đến hai chữ số thập phân của phần trăm.
4. Dùng @prop:cmpd-beats-simple để giải thích vì sao khoảng chênh lệch trong @fig:cmpd-race tăng lên mỗi năm.
:::
