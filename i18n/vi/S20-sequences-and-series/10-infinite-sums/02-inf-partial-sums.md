---
title: "Tổng riêng và tổng của một chuỗi"
source: content/S20-sequences-and-series/10-infinite-sums/02-inf-partial-sums.md
source_hash: "14f2d124"
translator: agent
reviewed_by: ""
---

Mục này đưa ra một ý nghĩa cho một tổng không có điểm kết thúc. Ý tưởng đến từ @sec:inf-zeno: cộng $n$ số hạng đầu tiên, rồi hỏi các tổng này đi về đâu khi $n$ tăng.

## Chuỗi và tổng riêng

::: definition def:inf-series (Chuỗi vô hạn và tổng riêng)
Cho $a_1, a_2, a_3, \dots$ là một dãy số. Biểu thức $a_1 + a_2 + a_3 + \dots$, cũng được viết là $\sum_{k=1}^{\infty} a_k$, là một **chuỗi vô hạn**. **Tổng riêng** thứ $n$ của nó là tổng của $n$ số hạng đầu tiên của nó:
$$ S_n = a_1 + a_2 + \dots + a_n = \sum_{k=1}^{n} a_k. $$
:::

Ký hiệu $\infty$ ở trên dấu sigma nói rằng các số hạng tiếp tục mãi không dừng. Nó không phải là một số, và ta không bao giờ thay nó vào chỗ của $k$. Các tổng riêng $S_1, S_2, S_3, \dots$ tạo thành một dãy số mới. Mỗi tổng riêng là một tổng hữu hạn, nên các công cụ của Chương 3, Chương 5 và Chương 6 áp dụng được cho nó. Ta cũng có
$$ S_n = S_{n-1} + a_n \quad \text{với } n \ge 2, $$
vì tổng riêng thứ $n$ cộng thêm một số hạng vào tổng riêng đứng trước nó.

## Tổng của một chuỗi

::: definition def:inf-sum (Tổng của một chuỗi)
Một số $S$ là **tổng của chuỗi vô hạn** $a_1 + a_2 + a_3 + \dots$ nếu các tổng riêng của nó ổn định gần $S$: với mọi sai số cho phép $\varepsilon > 0$, có một số tự nhiên $N$ sao cho
$$ |S_n - S| < \varepsilon \quad \text{với mọi } n \ge N. $$
Khi đó ta nói rằng chuỗi có tổng, và ta viết $a_1 + a_2 + a_3 + \dots = S$ hoặc $\sum_{k=1}^{\infty} a_k = S$.
:::

Số $|S_n - S|$ là khoảng cách giữa $S_n$ và $S$ trên trục số. Vậy $|S_n - S| < \varepsilon$ nói rằng $S_n$ nằm trong dải từ $S - \varepsilon$ đến $S + \varepsilon$. Bạn có thể đọc định nghĩa này như một trò chơi. Bạn của bạn nêu ra một sai số cho phép $\varepsilon$, nhỏ đến mức bạn ấy muốn. Bạn phải tìm một vị trí $N$ mà từ đó mọi tổng riêng đều ở lại trong dải. Nếu bạn thắng được với mọi sai số cho phép, thì $S$ là tổng. Một sai số cho phép nhỏ hơn thường cần một $N$ lớn hơn.

Chương 1 đã mô tả bằng lời các dãy số ổn định gần một số. Định nghĩa ở trên nói cùng điều đó bằng ký hiệu, cho dãy các tổng riêng.

::: theorem thm:inf-halves (Chuỗi của Zeno)
$$ \frac12 + \frac14 + \frac18 + \dots = 1. $$
:::

::: proof
Theo @prop:dmn-halves, $S_n = 1 - \frac1{2^n}$, nên $|S_n - 1| = \frac1{2^n}$. Cho $\varepsilon > 0$ là một sai số cho phép, và chọn một số tự nhiên $N > \frac1\varepsilon$. Bằng quy nạp, $2^n \ge n + 1$ với mọi $n \ge 1$, vì $2^{n+1} = 2 \cdot 2^n \ge 2n + 2 \ge n + 2$. Vậy với mọi $n \ge N$,
$$ |S_n - 1| = \frac1{2^n} \le \frac1{2^N} < \frac1N < \varepsilon. $$
:::

@fig:inf-band cho thấy một lượt của trò chơi, với sai số cho phép $\varepsilon = 0.05$.

::: figure fig:inf-band {fig=s20-inf-band width=0.65}
Các tổng riêng $S_n = 1 - \frac1{2^n}$ của chuỗi của Zeno với $n = 1, \dots, 12$. Dải được tô màu chứa các số từ $0.95$ đến $1.05$, dải của sai số cho phép $\varepsilon = 0.05$. Từ $n = 5$ trở đi, mọi tổng riêng đều nằm trong dải.
:::

Chứng minh cho một $N$ dùng được, nhưng thường có một $N$ nhỏ hơn cũng dùng được. Với $\varepsilon = 0.05$, ta cần $\frac1{2^n} < 0.05$, nên $2^n > 20$, và $N = 5$ là lựa chọn nhỏ nhất (@fig:inf-band). Với $\varepsilon = 0.001$, ta cần $2^n > 1000$, nên $N = 10$.

::: example ex:inf-unit (Các phân số đơn vị thu gọn)
Chương 6 đã tìm được trong @ex:sig-unit-fractions rằng
$$ \frac1{1 \cdot 2} + \frac1{2 \cdot 3} + \dots + \frac1{n(n + 1)} = 1 - \frac1{n + 1}. $$
Vậy các tổng riêng của $\sum_{k=1}^{\infty} \frac{1}{k(k + 1)}$ là $S_n = 1 - \frac1{n + 1}$, và $|S_n - 1| = \frac1{n + 1}$. Với một sai số cho phép $\varepsilon$, chọn một số tự nhiên $N > \frac1\varepsilon$. Với $n \ge N$, $\frac1{n + 1} < \frac1N < \varepsilon$. Vậy chuỗi có tổng là 1. Với $\varepsilon = 0.01$, ta cần $n + 1 > 100$, nên các tổng riêng ở lại trong dải từ $n = 100$ trở đi. Chuỗi này đi vào dải muộn hơn nhiều so với chuỗi của Zeno.
:::

::: example ex:inf-thirds (Một số thập phân vô hạn tuần hoàn)
Số thập phân $0.333\dots$ là chuỗi $0.3 + 0.03 + 0.003 + \dots$. Các tổng riêng của nó là các tổng của cấp số nhân với $a = 0.3$ và $r = 0.1$, nên theo @thm:gsm-sum
$$ S_n = 0.3 \cdot \frac{1 - 0.1^n}{1 - 0.1} = \frac13\left(1 - \frac1{10^n}\right). $$
Vậy $\left|S_n - \frac13\right| = \frac1{3 \cdot 10^n} < \frac1{10^n}$, và số này nhỏ hơn $\varepsilon$ khi $10^n > \frac1\varepsilon$. Tổng là $\frac13$.
:::

## Các quy tắc cho tổng

Một chuỗi có thể có hai tổng không? Câu trả lời là không, và chứng minh dùng hai dải không giao nhau.

::: proposition prop:inf-unique (Nhiều nhất một tổng)
Một chuỗi có nhiều nhất một tổng.
:::

::: proof
Giả sử các số $S$ và $T$ đều là tổng của chuỗi, với $S < T$. Cho $\varepsilon = \frac{T - S}{2}$ và cho $m = \frac{S + T}{2}$, trung điểm của $S$ và $T$. Có một $N_1$ sao cho $|S_n - S| < \varepsilon$ với $n \ge N_1$, và có một $N_2$ sao cho $|S_n - T| < \varepsilon$ với $n \ge N_2$. Cho $n$ lớn hơn $N_1$ và $N_2$. Khi đó $S_n < S + \varepsilon = m$ và $S_n > T - \varepsilon = m$. Không có số nào vừa nhỏ hơn $m$ vừa lớn hơn $m$, nên điều này không thể xảy ra.
:::

Tổng của các chuỗi tuân theo các quy tắc của Chương 6 cho tổng hữu hạn.

::: proposition prop:inf-rules (Tổng và thừa số)
Cho $\sum_{k=1}^{\infty} a_k = A$ và $\sum_{k=1}^{\infty} b_k = B$, và cho $c$ là một số. Khi đó
$$ \sum_{k=1}^{\infty} (a_k + b_k) = A + B \quad \text{và} \quad \sum_{k=1}^{\infty} c\,a_k = cA. $$
:::

::: proof
Gọi $S_n$ và $T_n$ là các tổng riêng của hai chuỗi. Theo @prop:sig-add, các tổng riêng của $\sum (a_k + b_k)$ là $S_n + T_n$. Cho $\varepsilon > 0$. Chọn $N$ đủ lớn để $|S_n - A| < \frac\varepsilon2$ và $|T_n - B| < \frac\varepsilon2$ với mọi $n \ge N$. Khoảng cách từ $S_n + T_n$ đến $A + B$ không vượt quá tổng của hai khoảng cách, nên với $n \ge N$
$$ |(S_n + T_n) - (A + B)| \le |S_n - A| + |T_n - B| < \frac\varepsilon2 + \frac\varepsilon2 = \varepsilon. $$
Theo @prop:sig-factor, các tổng riêng của $\sum c\,a_k$ là $c S_n$. Nếu $c = 0$, chúng đều bằng 0. Nếu $c \ne 0$, chọn $N$ sao cho $|S_n - A| < \frac{\varepsilon}{|c|}$ với $n \ge N$. Khi đó $|cS_n - cA| = |c| \cdot |S_n - A| < \varepsilon$.
:::

Ví dụ, $\frac32 + \frac34 + \frac38 + \dots = 3 \cdot 1 = 3$, và
$$ \sum_{k=1}^{\infty} \left(\frac1{2^k} + \frac1{k(k + 1)}\right) = 1 + 1 = 2. $$

::: pitfall pit:inf-reach (Tổng không phải là một tổng riêng)
Tom nói: “$0.999\dots$ nhỏ hơn 1 một chút. Các số $0.9$, $0.99$, $0.999$ và tất cả các số khác đều nhỏ hơn 1.” Mỗi tổng riêng đều nhỏ hơn 1, nhưng tổng không phải là một trong các tổng riêng. Tổng là số mà các tổng riêng ổn định gần. Theo @thm:gsm-sum, các tổng riêng của $0.9 + 0.09 + 0.009 + \dots$ là $1 - \frac1{10^n}$, và chúng ổn định gần 1. Vậy $0.999\dots = 1$. Bạn cũng có thể nhân $0.333\dots = \frac13$ với 3 bằng @prop:inf-rules.
:::

::: check chk:inf-partial-sums
1. Viết bốn tổng riêng đầu tiên của $\sum_{k=1}^{\infty} \frac{1}{k(k + 1)}$ dưới dạng phân số.
2. Với chuỗi $\sum_{k=1}^{\infty} \frac{1}{k(k + 1)}$ và sai số cho phép $\varepsilon = 0.001$, tìm $N$ nhỏ nhất dùng được trong @def:inf-sum.
3. Dùng @prop:inf-rules để tìm tổng của $\frac52 + \frac54 + \frac58 + \dots$
4. Viết $0.777\dots$ thành một chuỗi. Tìm một công thức cho các tổng riêng của nó bằng @thm:gsm-sum, và tìm tổng của nó.
:::
