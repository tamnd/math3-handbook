---
title: "So sánh các lời mời: lãi suất thực tế"
source: content/S18-exponentials-and-logarithms/05-compound-interest/03-cmpd-effective.md
source_hash: "0a6fe876"
translator: agent
reviewed_by: ""
---

Ba ngân hàng đưa ra lời mời cho một tài khoản tiết kiệm. Ngân hàng A trả 6 % một năm, cộng hằng tháng. Ngân hàng B trả 6,1 % một năm, cộng mỗi năm một lần. Ngân hàng C trả 6,05 % một năm, cộng hằng quý. Các lãi suất danh nghĩa khác nhau, và các kỳ cũng khác nhau, nên ta không thể so sánh các lời mời bằng lãi suất của chúng. Ta cần một con số cho mỗi lời mời, nói rõ nó trả bao nhiêu trong cả một năm.

## Lãi suất thực tế hằng năm

::: definition def:cmpd-effective (Lãi suất thực tế hằng năm)
**Lãi suất thực tế hằng năm** của một lời mời là lãi suất $i$ mà, với tiền lãi cộng mỗi năm một lần, cho cùng số tiền sau một năm như lời mời đó. Với lãi suất năm $r$ cộng $n$ lần một năm,
$$ i = \left(1 + \frac{r}{n}\right)^n - 1. $$
:::

Công thức này suy ra từ @prop:cmpd-periods với $t = 1$: lời mời biến $P$ thành $P\left(1 + \frac{r}{n}\right)^n$, và lãi suất $i$ mỗi năm một lần biến $P$ thành $P(1 + i)$. Hai số tiền bằng nhau với giá trị của $i$ trong định nghĩa. Với $n = 1$, lãi suất thực tế là lãi suất danh nghĩa. Với $n \ge 2$, nó lớn hơn, theo @prop:cmpd-split.

Lãi suất thực tế không chỉ mô tả một năm. Nó mô tả mọi số năm tròn.

::: proposition prop:cmpd-effective-years (Một lãi suất cho mọi năm)
Cho $i$ là lãi suất thực tế hằng năm của lãi suất năm $r$ cộng $n$ lần một năm. Sau $t$ năm tròn, lời mời biến $P$ thành $P(1 + i)^t$.
:::

::: proof
Theo @prop:cmpd-periods và quy tắc lũy thừa của một lũy thừa, số tiền sau $t$ năm là
$$ P\left(1 + \frac{r}{n}\right)^{nt} = P\left(\left(1 + \frac{r}{n}\right)^{n}\right)^{t} = P(1 + i)^t. $$
:::

Vậy hai lời mời có cùng lãi suất thực tế cho cùng số tiền sau mỗi năm tròn. Để so sánh các lời mời, ta so sánh lãi suất thực tế của chúng.

::: example ex:cmpd-three-banks (Ba ngân hàng)
Tìm lãi suất thực tế của ba lời mời ở đầu mục, và chọn lời mời tốt nhất.

Ngân hàng A: $i = 1.005^{12} - 1 \approx 0.06168$, tức 6,168 %. Ngân hàng B: $i = 0.061$, tức 6,1 %. Ngân hàng C: $i = \left(1 + \frac{0.0605}{4}\right)^4 - 1 \approx 0.06189$, tức 6,189 %. Ngân hàng C tốt nhất, rồi đến ngân hàng A, rồi đến ngân hàng B. Lãi suất danh nghĩa cao nhất, ở ngân hàng B, lại là lời mời tệ nhất. @fig:cmpd-offers cho thấy ba lãi suất này.
:::

::: figure fig:cmpd-offers {fig=s18-cmpd-offers width=0.9}
Ba lời mời của @ex:cmpd-three-banks. Mỗi cặp cột cho thấy lãi suất danh nghĩa (màu nhạt) và lãi suất thực tế hằng năm (màu đậm), tính theo phần trăm. Trục đứng bắt đầu từ 5,9 % để thấy rõ những chênh lệch nhỏ.
:::

Các chênh lệch trông có vẻ nhỏ: với 1000 trong một năm, ngân hàng C trả nhiều hơn ngân hàng B khoảng 0,89. Với những khoản tiền lớn hơn và qua nhiều năm, chúng lớn lên. Với 50 000 trong 20 năm, số tiền là $50\,000 \cdot \left(1 + \frac{0.0605}{4}\right)^{80} \approx 166\,162$ ở ngân hàng C và $50\,000 \cdot 1.061^{20} \approx 163\,410$ ở ngân hàng B.

## Khoản vay và thẻ

Cùng một lãi suất đó chống lại bạn khi bạn đi vay. Một thẻ mua sắm tính 2 % một tháng trên số tiền bạn còn nợ. Lãi suất danh nghĩa của nó là $12 \cdot 2 = 24$ % một năm. Lãi suất thực tế của nó là
$$ i = 1.02^{12} - 1 \approx 0.2682, $$
tức khoảng 26,8 %. Một khoản nợ 1000 mà bạn không trả sẽ tăng lên khoảng 1268 trong một năm. @fig:cmpd-card cho thấy khoản nợ qua từng tháng.

::: figure fig:cmpd-card {fig=s18-cmpd-card width=0.85}
Một khoản nợ 1000 trên một thẻ với lãi suất 2 % một tháng, trong 24 tháng. Các điểm là $1000 \cdot 1.02^m$ sau $m$ tháng. Đường nét đứt là khoản nợ với lãi đơn 24 % một năm. Sau 24 tháng, khoản nợ khoảng 1608, so với 1480 khi tính lãi đơn.
:::

::: pitfall pit:cmpd-months-add (Lãi suất các tháng không cộng lại được)
“1 % một tháng là 12 % một năm.” Các tháng nhân với nhau, nên 1 % một tháng là $1.01^{12} - 1 \approx 12.68$ % một năm. Theo chiều ngược lại, một lãi suất thực tế 12 % một năm không phải là 1 % một tháng. Nó là $1.12^{1/12} - 1 \approx 0.949$ % một tháng, ít hơn một chút.
:::

## Từ lãi suất năm sang lãi suất tháng

Đôi khi một ngân hàng phải trả tiền lãi cho một phần của năm, theo một lãi suất thực tế $i$ mà nó công bố. Với mỗi tháng, nó dùng lãi suất $j$ sao cho $(1 + j)^{12} = 1 + i$, để mười hai tháng cho một năm. Với [[rational-exponent|số mũ hữu tỉ]] $\frac{1}{12}$,
$$ j = (1 + i)^{1/12} - 1. $$
Với $i = 5$ %, $j = 1.05^{1/12} - 1 \approx 0.4074$ %. Khi đó hệ số cho $t$ năm là $(1 + i)^t$ ngay cả khi $t$ là một phân số như $\frac{7}{12}$: bảy tháng cho $(1 + j)^7 = (1 + i)^{7/12}$. Cũng như vậy, một [[real-exponent|số mũ thực]] $t$ cho mô hình $P(1 + i)^t$ với mọi thời điểm $t \ge 0$.

::: check chk:cmpd-effective
1. Tìm lãi suất thực tế hằng năm của 8 % một năm, cộng hằng quý.
2. Lời mời nào tốt hơn, 4,9 % cộng hằng tháng hay 5 % cộng mỗi năm một lần?
3. Một khoản vay có giá 1,5 % một tháng. Tìm lãi suất thực tế hằng năm của nó.
4. Một tài khoản có lãi suất thực tế 6 % một năm. Tìm số tiền sau 9 tháng của 2000.
:::
