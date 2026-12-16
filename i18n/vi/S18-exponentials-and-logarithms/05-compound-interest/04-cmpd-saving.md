---
title: "Tiết kiệm và vay với những khoản trả bằng nhau"
source: content/S18-exponentials-and-logarithms/05-compound-interest/04-cmpd-saving.md
source_hash: "83215cc4"
translator: agent
reviewed_by: ""
---

Ít người gửi tiết kiệm một khoản rồi chờ đợi. Phần lớn mọi người gửi một ít mỗi năm hay mỗi tháng. Mai gửi 1000 vào một tài khoản ở cuối mỗi năm, với lãi suất 5 % một năm. Sau 10 năm cô có bao nhiêu? Mỗi lần gửi được hưởng lãi trong một số năm khác nhau, nên ta cần tổng của nhiều lũy thừa.

## Nhiều lần gửi

@fig:cmpd-deposits cho thấy bốn lần gửi 1000 trên một trục thời gian. Lần gửi ở cuối năm 1 được hưởng lãi trong 3 năm và tăng lên $1000 \cdot 1.05^3$. Lần gửi của năm 2 tăng lên $1000 \cdot 1.05^2$, lần gửi của năm 3 tăng lên $1000 \cdot 1.05$, và lần gửi cuối cùng không có thời gian để sinh lãi.

::: figure fig:cmpd-deposits {fig=s18-cmpd-deposits width=0.95}
Bốn lần gửi 1000 ở cuối các năm 1 đến 4, với lãi suất 5 % một năm. Mỗi mũi tên mang một lần gửi tới cuối năm 4, ở đó nó có giá trị $1000 \cdot 1.05^k$ với $k$ là số năm còn lại. Bốn giá trị cộng lại được 4310.13.
:::

Vậy số tiền sau 4 năm là $1000\left(1 + 1.05 + 1.05^2 + 1.05^3\right)$. Trong Chương 1 bạn đã tính tổng các lũy thừa của 2 bằng cách nhân đôi tổng (@prop:dbl-sum). Cùng ý đó dùng được cho mọi hệ số.

::: proposition prop:cmpd-sum (Tổng các lũy thừa)
Cho $m \ne 1$ và cho $n \ge 1$ là một số tự nhiên. Khi đó
$$ 1 + m + m^2 + \dots + m^{n-1} = \frac{m^n - 1}{m - 1}. $$
:::

::: proof
Gọi tổng là $S$. Khi đó $mS = m + m^2 + \dots + m^{n-1} + m^n$. Hai tổng có chung các số hạng $m, m^2, \dots, m^{n-1}$, nên chúng triệt tiêu khi ta trừ:
$$ mS - S = m^n - 1. $$
Vậy $(m - 1)S = m^n - 1$. Vì $m \ne 1$, ta có thể chia cho $m - 1$.
:::

Với $m = 2$, đây là tổng nhân đôi $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ của Chương 1.

::: proposition prop:cmpd-savings (Một kế hoạch tiết kiệm)
Một khoản $D$ được gửi vào ở cuối mỗi năm trong $n$ năm, với lãi suất $r > 0$ một năm. Ngay sau lần gửi cuối cùng, tài khoản có
$$ S = D \cdot \frac{(1 + r)^n - 1}{r}. $$
:::

::: proof
Lần gửi của năm $k$ được hưởng lãi trong $n - k$ năm, nên cuối cùng nó có giá trị $D(1 + r)^{n-k}$, theo @prop:cmpd-yearly. Khi $k$ chạy từ $n$ xuống 1, số mũ chạy từ 0 đến $n - 1$. Vậy $S = D\left(1 + m + \dots + m^{n-1}\right)$ với $m = 1 + r$. Theo @prop:cmpd-sum, $S = D \cdot \frac{m^n - 1}{m - 1}$, và $m - 1 = r$.
:::

Với Mai, $S = 1000 \cdot \frac{1.05^{10} - 1}{0.05} \approx 12\,577.89$. Cô đã gửi vào 10 000, nên 2577.89 là tiền lãi. Sau 20 năm, cô đã gửi vào 20 000 và có khoảng 33 065.95. @fig:cmpd-savings cho thấy tiền lãi chiếm phần lớn hơn sau mỗi năm như thế nào.

::: figure fig:cmpd-savings {fig=s18-cmpd-savings width=0.9}
Tài khoản của Mai ở cuối mỗi năm trong 20 năm, với 1000 gửi vào mỗi năm với lãi suất 5 %. Phần nhạt của mỗi cột là tổng các lần gửi, và phần đậm là tiền lãi. Sau 20 năm, tiền lãi là 13 065.95, gần hai phần ba tổng các lần gửi.
:::

## Trả một khoản vay

Một khoản vay đi theo chiều ngược lại. Leo vay 10 000 với lãi suất 8 % một năm. Anh trả lại cùng một khoản $R$ ở cuối mỗi năm trong 5 năm. Mỗi năm, khoản nợ trước hết tăng 8 %, rồi khoản trả của anh làm nó giảm xuống. Khoản trả $R$ nào làm hết nợ sau lần trả thứ năm?

::: proposition prop:cmpd-loan (Dư nợ của một khoản vay)
Một khoản vay $L$ với lãi suất $r > 0$ một năm được trả lại bằng $R$ ở cuối mỗi năm. Đặt $m = 1 + r$. Ngay sau lần trả thứ $k$, khoản nợ là
$$ B_k = L m^k - R \cdot \frac{m^k - 1}{m - 1}. $$
Khoản nợ bằng không sau $n$ lần trả khi $R = \dfrac{L r m^n}{m^n - 1}$.
:::

::: proof
Trong năm $k + 1$, khoản nợ tăng lên $m B_k$, rồi khoản trả lấy đi $R$, nên $B_{k+1} = m B_k - R$. Công thức đúng với $k = 0$, vì $B_0 = L$ và phân số bằng 0. Giả sử nó đúng với một $k$ nào đó. Khi đó
$$ B_{k+1} = m\left(L m^k - R \cdot \frac{m^k - 1}{m - 1}\right) - R = L m^{k+1} - R \cdot \frac{m^{k+1} - m + (m - 1)}{m - 1}, $$
đây là công thức với $k + 1$. Vậy nó đúng với mọi $k$. Cuối cùng, $B_n = 0$ có nghĩa là $L m^n = R \cdot \frac{m^n - 1}{r}$, và ta giải để tìm $R$.
:::

Với Leo, $R = \frac{10\,000 \cdot 0.08 \cdot 1.08^5}{1.08^5 - 1} \approx 2504.56$. Trong 5 năm anh trả $5 \cdot 2504.56 = 12\,522.80$, nên khoản vay làm anh tốn 2522.80 tiền lãi. @fig:cmpd-loan cho thấy khoản nợ. Nó đi lên vì tiền lãi và đi xuống sau mỗi lần trả, và các lần trả thắng.

::: figure fig:cmpd-loan {fig=s18-cmpd-loan width=0.9}
Khoản nợ của Leo trong 5 năm. Mỗi năm tiền lãi nâng khoản nợ lên 8 %, và khoản trả 2504.56 hạ nó xuống. Ngay sau các lần trả, khoản nợ là 8295.44, 6454.51, 4466.30, 2319.04 và 0.
:::

::: example ex:cmpd-target (Tiết kiệm cho một mục tiêu)
Kim muốn có 20 000 sau 8 năm. Cô có thể gửi cùng một khoản ở cuối mỗi năm với lãi suất 4 %. Mỗi năm cô phải gửi bao nhiêu?

Theo @prop:cmpd-savings, $D \cdot \frac{1.04^8 - 1}{0.04} = 20\,000$. Phân số khoảng 9.2142, nên $D \approx \frac{20\,000}{9.2142} \approx 2170.56$.
:::

::: check chk:cmpd-saving
1. Tính $1 + 3 + 9 + \dots + 3^7$ bằng @prop:cmpd-sum.
2. Tìm giá trị của một kế hoạch gửi 500 ở cuối mỗi năm trong 6 năm, với lãi suất 3 % một năm.
3. Một khoản vay 4000 với lãi suất 6 % một năm được trả lại bằng 3 khoản bằng nhau mỗi năm. Tìm khoản trả đó.
4. Trong @fig:cmpd-loan, vì sao khoản nợ giảm nhiều hơn sau mỗi năm, dù khoản trả vẫn như cũ?
:::
