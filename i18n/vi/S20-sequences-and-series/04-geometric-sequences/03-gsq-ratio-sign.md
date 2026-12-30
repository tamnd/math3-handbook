---
title: "Công bội cho ta biết điều gì"
source: content/S20-sequences-and-series/04-geometric-sequences/03-gsq-ratio-sign.md
source_hash: "8a664aed"
translator: agent
reviewed_by: ""
---

Một cấp số cộng đi lên, đi xuống hoặc không đổi. Một cấp số nhân có nhiều cách thay đổi hơn, vì công bội của nó có thể dương hoặc âm, và có độ lớn lớn hơn hoặc nhỏ hơn 1. @fig:gsq-six-cases biểu diễn sáu trường hợp, tất cả đều có số hạng đầu là 1.

::: figure fig:gsq-six-cases {fig=s20-gsq-six-cases width=0.9}
Các số hạng đầu của $a_n = r^{n-1}$ với sáu công bội. (a) $r = 1.5$: đi lên, ngày càng nhanh. (b) $r = 1$: không đổi. (c) $r = 0.6$: đi xuống về phía 0. (d) $r = -0.6$: dấu thay đổi, độ lớn giảm dần. (e) $r = -1$: lần lượt các số hạng 1 và $-1$. (f) $r = -1.5$: dấu thay đổi, độ lớn tăng dần.
:::

## Đi lên hay đi xuống

::: proposition prop:gsq-monotone (Đi lên hay đi xuống)
Cho $a_n$ là một cấp số nhân với $a_1 > 0$ và công bội $r$.

1. Nếu $r > 1$ thì dãy số tăng.
2. Nếu $0 < r < 1$ thì dãy số giảm.
3. Nếu $r = 1$ thì dãy số không đổi.
4. Nếu $r < 0$ thì các số hạng lần lượt dương và âm, nên dãy số không tăng cũng không giảm.

Với $a_1 < 0$, điều tương tự đúng khi đổi chỗ “tăng” và “giảm”.
:::

::: proof
Theo @thm:gsq-nth, $a_{n+1} - a_n = a_1 r^{n} - a_1 r^{n-1} = a_1 r^{n-1}(r - 1)$. Nếu $r > 0$ thì $r^{n-1} > 0$, nên hiệu cùng dấu với $a_1(r - 1)$ với mọi $n$. Với $a_1 > 0$, hiệu dương khi $r > 1$, âm khi $r < 1$ và bằng 0 khi $r = 1$. Nếu $r < 0$ thì $r^{n-1}$ dương với $n$ lẻ và âm với $n$ chẵn, nên các số hạng $a_1 r^{n-1}$ đổi dấu ở mỗi bước, và lần lượt đi lên và đi xuống. Với $a_1 < 0$, mọi dấu của $a_1(r - 1)$ đều đổi ngược lại.
:::

## Lớn đến đâu, nhỏ đến đâu

Độ lớn của một số hạng là $|a_n| = |a_1| \cdot |r|^{n-1}$, nên $|r|$ quyết định các số hạng lớn dần hay nhỏ dần. S18 đã dùng bất đẳng thức Bernoulli để chỉ ra rằng mọi sự suy giảm đều xuống dưới bất kỳ mức nào (@prop:dbl-decay-small). Cùng công cụ đó cho bức tranh đầy đủ.

::: theorem thm:gsq-size (Số hạng lớn và số hạng nhỏ)
Cho $a_n$ là một cấp số nhân với công bội $r$.

1. Nếu $|r| > 1$ thì với mọi số $L$ có một $N$ sao cho $|a_n| > L$ với mọi $n \ge N$.
2. Nếu $|r| < 1$ thì với mọi số $\varepsilon > 0$ có một $N$ sao cho $|a_n| < \varepsilon$ với mọi $n \ge N$.
:::

::: proof
1. Viết $|r| = 1 + h$ với $h > 0$. Theo @prop:dbl-bernoulli, $|r|^{n-1} \ge 1 + (n - 1)h > (n - 1)h$. Vậy $|a_n| > |a_1|(n - 1)h$. Chọn một số tự nhiên $N$ với $N - 1 > \frac{L}{|a_1| h}$. Với mọi $n \ge N$, ta được $|a_n| > |a_1|(N - 1)h > L$.

2. Viết $\frac{1}{|r|} = 1 + h$ với $h > 0$. Theo @prop:dbl-bernoulli, $\frac{1}{|r|^{n-1}} \ge 1 + (n - 1)h > (n - 1)h$, nên $|a_n| < \frac{|a_1|}{(n - 1)h}$ với $n \ge 2$. Chọn một số tự nhiên $N \ge 2$ với $N - 1 > \frac{|a_1|}{h \varepsilon}$. Với mọi $n \ge N$, ta được $|a_n| < \frac{|a_1|}{(N - 1)h} < \varepsilon$.
:::

Phần thứ hai nói rằng các số hạng tiến gần tới 0 bao nhiêu tùy ý và vẫn gần như vậy, dù không có số hạng nào bằng 0. @fig:gsq-hops cho thấy điều này với $r = -\frac12$.

::: figure fig:gsq-hops {fig=s20-gsq-hops width=1}
Dãy số $16, -8, 4, -2, 1, -\frac12, \frac14, \dots$ với $r = -\frac12$ trên một trục số. Mỗi cung đi sang phía bên kia của 0, và các số hạng dồn về 0 từ cả hai phía.
:::

## Lại là quả bóng nảy

Quả bóng mở đầu có bao giờ dừng lại không? Trong mô hình, các độ cao $2 \cdot 0.75^k$ không bao giờ bằng 0, nên nó nảy mãi mãi, dù theo @thm:gsq-size các lần nảy sớm trở nên nhỏ hơn một hạt cát. Một quả bóng thật dừng lại vì mô hình không còn đúng với các lần nảy rất nhỏ. Vậy quả bóng có đi một quãng đường vô tận không? Không: Chương 11 chỉ ra rằng quãng đường đó là 14 m.

## Thừa số thắng bước

S18 đã chứng minh rằng sự tăng theo một thừa số vượt mọi quy tắc bậc nhất (@prop:dbl-wins). Nói theo ngôn ngữ dãy số: nếu $a_n$ là cấp số nhân với $a_1 > 0$ và $r > 1$, và $b_n$ là một cấp số cộng bất kỳ, thì $a_n > b_n$ với mọi $n$ từ một $N$ nào đó trở đi.

::: example ex:gsq-race (Một cuộc đua)
Sara tiết kiệm 1000 mỗi năm. Tom có 1 sau năm đầu tiên, rồi mỗi năm nhân đôi tiền tiết kiệm. Sau $n$ năm, Sara có $1000n$ và Tom có $2^{n-1}$. Ai có nhiều hơn sau 10 năm, và sau 15 năm?

Sau 10 năm, Sara có $10\,000$ và Tom có $2^9 = 512$. Sau 15 năm, Sara có $15\,000$ và Tom có $2^{14} = 16\,384$. Tom vượt Sara vào năm thứ 15. Kiểm tra: vào năm thứ 14, Sara có $14\,000$ và Tom chỉ có $2^{13} = 8192$.
:::

::: check chk:gsq-ratio-sign
1. Dãy số $a_n = -3 \cdot 2^n$ tăng hay giảm?
2. Mô tả các số hạng của $a_n = 5 \cdot (-1.2)^n$ và của $b_n = 5 \cdot (-0.9)^n$.
3. Dùng lôgarit: từ $n$ nào trở đi thì $0.95^n < 0.01$?
4. Một cấp số nhân có $a_1 = 4$ và $a_2 = 3$. $a_{100}$ lớn hơn hay nhỏ hơn 0,0001?
:::
