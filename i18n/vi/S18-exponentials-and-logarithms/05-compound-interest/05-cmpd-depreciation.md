---
title: "Giá trị giảm theo phần trăm"
source: content/S18-exponentials-and-logarithms/05-compound-interest/05-cmpd-depreciation.md
source_hash: "63a496b2"
translator: agent
reviewed_by: ""
---

Một chiếc ô tô mới giá 20 000. Sau một năm nó có giá trị thấp hơn, vì đã qua sử dụng. Một quy tắc thường dùng nói rằng ô tô mất cùng một phần trăm giá trị của nó mỗi năm. Đây là lãi kép với lãi suất âm, và hệ số tăng trở thành [[decay-factor|hệ số giảm]].

## Khấu hao

::: definition def:cmpd-depreciation (Khấu hao)
Sự mất giá trị của một vật khi nó cũ dần là **khấu hao** của vật đó. Với tỉ lệ khấu hao $d$ mỗi năm, $0 < d < 1$, vật mất $d$ lần giá trị của nó mỗi năm. Giá trị của nó sau $t$ năm là
$$ V = V_0 (1 - d)^t, $$
trong đó $V_0$ là giá trị khi còn mới.
:::

Công thức này là @prop:dbl-formula với hệ số giảm $1 - d$: mỗi năm giữ lại $1 - d$ của giá trị. Vậy khấu hao kiểu này là [[exponential-decay|suy giảm theo hàm mũ]]. Với chiếc ô tô có $d = 15$ %, giá trị sau 1, 2 và 5 năm là 17 000, 14 450 và khoảng 8874.

Một quy tắc khác trừ đi cùng một lượng mỗi năm: ô tô mất 2000 mỗi năm và không còn giá trị gì sau 10 năm. Đây là khấu hao tuyến tính. @fig:cmpd-car so sánh hai quy tắc. Quy tắc phần trăm trừ đi những lượng lớn lúc đầu, khi giá trị còn lớn, và càng về sau càng ít.

::: figure fig:cmpd-car {fig=s18-cmpd-car width=0.9}
Một chiếc ô tô giá 20 000 trong 12 năm. Các điểm $20\,000 \cdot 0.85^t$ giảm 15 % giá trị mỗi năm và không bao giờ chạm 0. Đường thẳng giảm 2000 mỗi năm và chạm 0 sau 10 năm. Hai quy tắc cho giá trị bằng nhau tại $t = 0$ và một lần nữa giữa năm 6 và năm 7.
:::

::: proposition prop:cmpd-loss (Khoản mất trong mỗi năm)
Với khấu hao theo tỉ lệ $d$, khoản mất trong năm $t + 1$ là $d V_0 (1 - d)^t$. Các khoản mất này giảm dần từ năm này sang năm khác, và tổng của chúng trong $n$ năm đầu là $V_0 - V_0(1 - d)^n$.
:::

::: proof
Giá trị giảm từ $V_0(1 - d)^t$ xuống $V_0(1 - d)^{t+1}$, nên khoản mất là $V_0(1 - d)^t\big(1 - (1 - d)\big) = d V_0 (1 - d)^t$. Mỗi khoản mất bằng $1 - d < 1$ lần khoản mất trước nó, nên các khoản mất giảm dần. Các khoản mất của $n$ năm đầu gộp lại là mức giảm từ $V_0$ xuống $V_0(1 - d)^n$.
:::

::: example ex:cmpd-find-rate (Tìm tỉ lệ)
Một chiếc máy giá 20 000 và sau 3 năm có giá trị 11 000. Tìm tỉ lệ khấu hao, nếu chiếc máy mất cùng một phần trăm mỗi năm.

Ta cần $(1 - d)^3 = \frac{11\,000}{20\,000} = 0.55$. Vậy $1 - d = 0.55^{1/3} \approx 0.8193$, và $d \approx 0.181$. Chiếc máy mất khoảng 18,1 % giá trị mỗi năm.
:::

::: pitfall pit:cmpd-up-down (Giảm rồi tăng lại)
Một cổ phiếu giảm 20 % trong một năm và tăng 20 % vào năm sau. Nó không trở về giá trị ban đầu: các hệ số cho $0.8 \cdot 1.2 = 0.96$, tức là mất 4 %. Để bù lại một lần giảm 20 %, cổ phiếu phải tăng 25 %, vì $0.8 \cdot 1.25 = 1$.
:::

## Lạm phát

Giá cả cũng thay đổi theo phần trăm. Nếu giá cả tăng 3 % một năm, một giỏ hàng hóa bây giờ giá 100 sẽ giá $100 \cdot 1.03^t$ sau $t$ năm. Sự tăng giá này là lạm phát. Hãy đảo câu hỏi lại: 100 mua được gì trong tương lai? Cùng số tiền đó mua được $\frac{1}{1.03^t} = \left(\frac{1}{1.03}\right)^t$ của giỏ hàng, nên giá trị của tiền giảm theo hệ số $\frac{1}{1.03} \approx 0.971$ mỗi năm (@fig:cmpd-inflation).

::: figure fig:cmpd-inflation {fig=s18-cmpd-inflation width=0.85}
Giá trị của 100 tính theo hàng hóa của hôm nay, khi giá cả tăng 3 % một năm. Các điểm $100 \cdot 1.03^{-t}$ giảm xuống 74,4 sau 10 năm; 55,4 sau 20 năm và 41,2 sau 30 năm.
:::

Vậy tiền tiết kiệm với lãi suất 2 % một năm mất giá trị khi giá cả tăng 3 % một năm. Sau một năm, 100 đã tăng thành 102, nhưng giỏ hàng giá 103. Hệ số tăng thực là $\frac{1.02}{1.03} \approx 0.990$, tức là mất khoảng 1 % một năm.

## Một câu hỏi cho chương sau

Hãy quay lại @fig:cmpd-often. Lấy những số đơn giản nhất: 1 với lãi suất 100 % một năm, nên $r = 1$. Cộng lãi mỗi năm một lần, nó cho 2. Cộng lãi $n$ lần một năm, nó cho $\left(1 + \frac{1}{n}\right)^n$.

| $n$ | 1 | 2 | 4 | 12 | 365 | 1000 |
|---|---|---|---|---|---|---|
| $\left(1 + \frac1n\right)^n$ | 2 | 2,25 | 2,4414 | 2,6130 | 2,7146 | 2,7169 |

Theo @prop:cmpd-split các số này tăng khi $n$ được nhân với một số tự nhiên. Chúng có tăng mãi không, để một ngân hàng cộng lãi mỗi giây sẽ trả bất kỳ số tiền nào bạn muốn? Hay chúng dừng lại dưới một mức trần nào đó? @fig:cmpd-question cho thấy các giá trị đầu tiên. Jacob Bernoulli đã đặt câu hỏi này năm 1683 [@maor1994], và Chương 6 trả lời nó.

::: figure fig:cmpd-question {fig=s18-cmpd-question width=0.85}
Các điểm $\left(n, \left(1 + \frac1n\right)^n\right)$ với $n = 1, 2, \dots, 40$. Chúng bắt đầu ở 2 và 2,25, tăng ngày càng chậm, và luôn ở dưới 2,72.
:::

::: check chk:cmpd-depreciation
1. Một chiếc điện thoại giá 600 và mất 25 % giá trị mỗi năm. Tìm giá trị của nó sau 3 năm.
2. Một chiếc ô tô mất 12 % giá trị mỗi năm. Sau 5 năm còn lại bao nhiêu phần trăm giá trị ban đầu?
3. Giá cả tăng 2 % một năm. Sau 10 năm, 1000 của hôm nay mua được bao nhiêu, tính theo tiền của hôm nay?
4. Tính $\left(1 + \frac{1}{10}\right)^{10}$ đến bốn chữ số thập phân. Nó có nằm giữa các giá trị ứng với $n = 4$ và $n = 12$ trong bảng không?
:::
