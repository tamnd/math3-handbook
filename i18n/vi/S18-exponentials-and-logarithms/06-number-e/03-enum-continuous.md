---
title: "Tiền lãi ở mọi thời điểm"
source: content/S18-exponentials-and-logarithms/06-number-e/03-enum-continuous.md
source_hash: "d34c8ea0"
translator: agent
reviewed_by: ""
---

Một ngân hàng cộng tiền lãi mỗi giây vẫn cộng nó theo từng bậc. Ta có thể nghĩ tới điểm cuối của quá trình này: tiền lãi được cộng ở mọi thời điểm, để số tiền tăng mà không có bậc nào cả. Mục này tìm số tiền với tiền lãi như vậy.

## Từ 100 % tới lãi suất bất kỳ

Với lãi suất $r$ một năm và $n$ phần, một đồng tăng trong một năm thành $\left(1 + \frac{r}{n}\right)^n$. Lấy $r = 0.05$, và đặt $m = 20n$. Khi đó $\frac{r}{n} = \frac{0.05}{n} = \frac{1}{20n} = \frac1m$, và $n = 0.05m$. Theo quy tắc lũy thừa của một lũy thừa,
$$ \left(1 + \frac{0.05}{n}\right)^n = \left(1 + \frac1m\right)^{0.05m} = \left(\left(1 + \frac1m\right)^m\right)^{0.05} = a_m^{0.05}. $$
Vậy số tiền với lãi suất 5 % và $n$ phần là số tiền với lãi suất 100 % và $m = 20n$ phần, nâng lên lũy thừa $0.05$. Khi $n$ lớn dần, $a_m$ đến gần $e$, và số tiền đến gần $e^{0.05}$.

::: proposition prop:enum-any-rate (Số tiền với lãi suất r)
Cho $r > 0$, và cho $m \ge 1$ là một số tự nhiên. Khi đó
$$ a_m^r < e^r < b_m^r, \qquad \text{và} \qquad \frac{b_m^r}{a_m^r} = \left(1 + \frac1m\right)^r. $$
:::

::: proof
Theo @def:enum-e, $a_m < e < b_m$. Cả ba số đều dương và $r > 0$, nên quy tắc “cơ số lớn hơn, lũy thừa lớn hơn” (@prop:rexp-base-order) cho $a_m^r < e^r < b_m^r$. Với tỉ số, $b_m = a_m \left(1 + \frac1m\right)$, và quy tắc lũy thừa của một tích cho $b_m^r = a_m^r \left(1 + \frac1m\right)^r$.
:::

Tỉ số $\left(1 + \frac1m\right)^r$ đến gần 1 khi $m$ lớn dần (@exr:enum-ratio-one). Vậy $e^r$ bị bắt giữa hai số tiền khép lại, giống như $e$. Với $r = 0.05$:

| $m$ | 10 | 100 | 1000 |
|---|---|---|---|
| $a_m^{0.05}$ | 1,048 81 | 1,051 01 | 1,051 24 |
| $b_m^{0.05}$ | 1,053 82 | 1,051 53 | 1,051 30 |

và $e^{0.05} = 1.051\,27\ldots$ Khi $r = \frac1k$ với một số tự nhiên $k$, cùng các bước với $m = kn$ dùng được với mọi $n$. Với các lãi suất khác, chứng minh cần các công cụ của N1 Giải tích, và ta thừa nhận kết quả.

## Ghép lãi liên tục

::: definition def:enum-continuous (Ghép lãi liên tục)
Tiền lãi với lãi suất $r$ một năm được **ghép lãi liên tục** khi nó được cộng ở mọi thời điểm. Khi đó một đồng tăng thành $e^r$ trong một năm, số mà các số tiền $\left(1 + \frac{r}{n}\right)^n$ tiến tới khi $n$ lớn dần.
:::

Sau $t$ năm, mỗi năm đồng tiền được nhân với $e^r$, nên theo quy tắc lũy thừa của một lũy thừa nó trở thành $\left(e^r\right)^t = e^{rt}$. Một khoản tiền gốc $P$ trở thành
$$ A = P e^{rt}. $$

::: example ex:enum-ten-years (Mười năm với 5 %)
Một khoản tiền 1000 được hưởng lãi 5 % một năm trong 10 năm. So sánh ghép lãi hằng năm, hằng tháng và liên tục.

Hằng năm: $1000 \cdot 1.05^{10} \approx 1628.89$. Hằng tháng: $1000 \cdot \left(1 + \frac{0.05}{12}\right)^{120} \approx 1647.01$. Liên tục: $1000 \cdot e^{0.5} \approx 1648.72$. Tiền lãi hằng tháng đã gần với tiền lãi liên tục, và tiền lãi liên tục là mức cao nhất mà việc trả lãi dày hơn có thể đem lại (@fig:enum-continuous).
:::

::: figure fig:enum-continuous {fig=s18-enum-continuous width=0.85}
Một khoản tiền 1000 với lãi suất 5 % một năm trong 10 năm. Ghép lãi hằng năm cho các điểm; ghép lãi liên tục cho đường cong $y = 1000 e^{0.05t}$, nằm phía trên các điểm. Sau 10 năm khoảng cách là khoảng 20.
:::

Trong một năm, tiền lãi liên tục với lãi suất 5 % nhân số tiền với $e^{0.05} \approx 1.051\,27$. Vậy nó có cùng tác dụng như lãi suất 5,127 % cộng một lần mỗi năm. @fig:enum-rates so sánh mức tăng trong một năm với lãi suất 5 % và các số phần khác nhau.

::: figure fig:enum-rates {fig=s18-enum-rates width=0.85}
Mức tăng trong một năm, tính theo phần trăm, của một khoản tiền với lãi suất 5 % một năm, khi tiền lãi được cộng một lần, hai lần, 4 lần, 12 lần, 365 lần và liên tục. Các cột tăng từ 5 % về phía 5,127 % và không bao giờ vượt quá mức đó.
:::

::: example ex:enum-backwards (Phải gửi bao nhiêu ngay bây giờ?)
Mai phải gửi bao nhiêu ngay bây giờ, với lãi suất 4 % một năm ghép lãi liên tục, để có 10 000 sau 5 năm?

Ta cần $P e^{0.04 \cdot 5} = 10\,000$, nên $P = 10\,000 \cdot e^{-0.2} \approx 8187.31$. Số mũ âm cho sự tăng trưởng chạy ngược lại, như trong Chương 1.
:::

::: check chk:enum-continuous
1. Tính $2000 e^{0.03 \cdot 4}$, số tiền sau 4 năm với lãi suất 3 % ghép lãi liên tục.
2. Với lãi suất nào, cộng một lần mỗi năm, một khoản tiền tăng nhiều bằng khi hưởng 10 % ghép lãi liên tục?
3. Viết $\left(1 + \frac{0.5}{n}\right)^n$ thành một lũy thừa của $a_m$, với $m = 2n$.
4. Cách nào cho nhiều hơn: 6 % ghép lãi mỗi tháng, hay 5,9 % ghép lãi liên tục?
:::
