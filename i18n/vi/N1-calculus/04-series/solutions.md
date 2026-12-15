---
title: Lời giải
source: content/N1-calculus/04-series/solutions.md
source_hash: "11072609"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ser-partial-sums
1. $s_1 = -\tfrac13$, $s_2 = -\tfrac29$, $s_3 = -\tfrac{7}{27}$, $s_4 = -\tfrac{20}{81}$. Chuỗi bằng $-\tfrac13$ nhân với chuỗi hình học có $r = -\tfrac13$, nên tổng của nó là $-\tfrac13 \cdot \frac{1}{1 + 1/3} = -\tfrac14$.
2. $0.\overline{7} = \tfrac{7}{10} \cdot \frac{1}{1 - 1/10} = \tfrac79$. $0.1\overline{2} = \tfrac{1}{10} + \tfrac{2}{100} \cdot \frac{1}{1 - 1/10} = \tfrac{1}{10} + \tfrac{2}{90} = \tfrac{11}{90}$.
3. $a_1 = s_1 = 1$. Với $n \ge 2$, $a_n = s_n - s_{n-1} = \frac{2}{n - 1} - \frac{2}{n} = \frac{2}{n(n - 1)}$. Tổng là $\lim s_n = 3$.
:::

::: answer chk:ser-terms-to-zero
1. Chuỗi thứ nhất: các số hạng của nó dần tới $\tfrac12$. Chuỗi thứ ba: các số hạng của nó lần lượt gần $1$ và $-1$, nên không dần tới 0. Với $\sum 1/\sqrt n$, các số hạng dần tới 0 và mệnh đề không cho biết gì (chuỗi phân kỳ theo @ex:ser-comparison).
2. $s_{2^k} \ge 1 + k/2 \ge 6$ với $k = 10$, nên $n = 1024$ thỏa mãn.
3. Khối có $n$ số hạng, mỗi số hạng nhiều nhất bằng $\frac{1}{n + 1} < \frac1n$, nên khối nhỏ hơn 1.
:::

::: answer chk:ser-nonnegative
1. $\frac{1}{n^2 + 5} \le \frac{1}{n^2}$: hội tụ. $\frac{n}{n^2 + 1} \ge \frac{n}{2n^2} = \frac{1}{2n}$: phân kỳ. $3^n - 2 \ge 3^{n-1}$ với $n \ge 1$, nên $\frac{1}{3^n - 2} \le \frac{1}{3^{n-1}}$: hội tụ.
2. $\sum_{j \ge 0} 2^j \cdot 2^{-3j/2} = \sum_{j \ge 0} (2^{-1/2})^j = \frac{1}{1 - 1/\sqrt2} = 2 + \sqrt 2$.
3. Với $p > 0$, tỉ số của $\frac{n}{n^p + 1}$ với $\frac{1}{n^{p-1}}$ là $\frac{n^p}{n^p + 1} \to 1$, nên chuỗi có dáng điệu như chuỗi $p$ với số mũ $p - 1$, và hội tụ khi và chỉ khi $p > 2$. Với $p \le 0$, các số hạng không dần tới 0.
:::

::: answer chk:ser-ratio-root
1. $\frac{(n + 1)^2/2^{n+1}}{n^2/2^n} = \frac12 (1 + \frac1n)^2 \to \tfrac12$: hội tụ. $\frac{3}{n + 1} \to 0$: hội tụ. $\frac{n + 1}{2} \to \infty$: phân kỳ.
2. $\frac{2n}{3n + 1} \to \tfrac23 < 1$: hội tụ.
3. Cận là $\frac{1/2^{n+1}}{1/2} = \frac{1}{2^n}$, và cận này lần đầu nhiều nhất bằng $10^{-3}$ khi $n = 10$.
:::

::: answer chk:ser-alternating
1. Có. Các số hạng giảm: $\frac{n + 1}{(n + 1)^2 + 1} \le \frac{n}{n^2 + 1}$ tương đương với $(n + 1)(n^2 + 1) \le n(n^2 + 2n + 2)$, tức là $1 \le n^2 + n$. Chúng dần tới 0, nên tiêu chuẩn áp dụng được.
2. Ta cần $\frac{1}{n + 1} \le 5 \times 10^{-3}$, nên $n = 199$. Vì $n$ lẻ nên $s_{199}$ lớn hơn $\ln 2$: các tổng lẻ giảm tới tổng của chuỗi.
3. Có, các dấu xen kẽ. Nhưng độ lớn $\frac{n + 1}{n}$ dần tới 1, nên chuỗi phân kỳ theo @prop:ser-terms-to-zero.
:::

::: answer chk:ser-absolute
1. $\sum \frac{(-1)^n}{n^{3/2}}$ hội tụ tuyệt đối ($p = \tfrac32$). $\sum \frac{(-1)^n}{2n + 1}$ bán hội tụ: tiêu chuẩn Leibniz áp dụng được, và $\sum \frac{1}{2n + 1}$ phân kỳ theo tiêu chuẩn so sánh dạng giới hạn với $\sum \frac1n$. $\sum \frac{(-1)^n n}{n + 1}$ phân kỳ, vì các số hạng của nó không dần tới 0.
2. Các nhóm ba số hạng là $(1, -\tfrac12, -\tfrac14)$, $(\tfrac13, -\tfrac16, -\tfrac18)$, $(\tfrac15, -\tfrac1{10}, -\tfrac1{12})$, và vị trí 10 là số hạng đầu tiên của nhóm thứ tư, $\tfrac17$.
3. Không. Chuỗi hội tụ tuyệt đối, nên theo @prop:ser-rearrange-absolute, mọi chuỗi sắp xếp lại của nó có cùng tổng với nó. Theo @thm:alternating-series-test, tổng đó nằm giữa $s_1 = -1$ và $s_2 = -\tfrac34$, nên không bằng 5.
:::

::: answer chk:ser-cauchy-product
1. $c_0 = a_0 b_0$, $c_1 = a_0 b_1 + a_1 b_0$, $c_2 = a_0 b_2 + a_1 b_1 + a_2 b_0$, $c_3 = a_0 b_3 + a_1 b_2 + a_2 b_1 + a_3 b_0$.
2. $c_n = \sum_{k=0}^n x^k (-x)^{n-k} = x^n \sum_{k=0}^n (-1)^{n-k}$, bằng $x^n$ khi $n$ chẵn và bằng 0 khi $n$ lẻ. Vậy tích là $1 + x^2 + x^4 + \cdots = \frac{1}{1 - x^2}$, và đại lượng này bằng $\frac{1}{1 - x} \cdot \frac{1}{1 + x}$.
3. Đó là các tích với $i, j \le 4$ và $i + j \ge 5$: hình vuông có 25 điểm và tam giác có 15 điểm, nên có 10 tích như vậy.
:::

## Bài tập

::: solution exr:ser-first-partial-sums
$s_1 = 0.75$, $s_2 = 0.9375$, $s_3 = 0.984375$, $s_4 = 0.99609375$. Theo @prop:ser-geometric, $s_n = \frac34 \cdot \frac{1 - (1/4)^n}{1 - 1/4} = 1 - \frac{1}{4^n}$, và tổng bằng 1. $s_n > 0.999$ nghĩa là $4^n > 1000$, nên $n \ge 5$.
:::

::: solution exr:ser-decide-basic
1. Phân kỳ: các số hạng dần tới $\tfrac13$ (@prop:ser-terms-to-zero).
2. Hội tụ: $\frac{1}{n^2 + n + 1} \le \frac{1}{n^2}$ (@thm:comparison-test).
3. Hội tụ: chuỗi hình học với $r = \tfrac12$; tổng bằng 5.
4. Phân kỳ: chuỗi $p$ với $p = \tfrac13 \le 1$ (@prop:p-series).
5. Hội tụ: $\frac{n + 1}{n^3} \big/ \frac{1}{n^2} = \frac{n + 1}{n} \to 1$, nên dùng tiêu chuẩn so sánh dạng giới hạn với $\sum \frac1{n^2}$.
:::

::: solution exr:ser-ratio-basic
$\frac{(n + 1)^3 / 3^{n+1}}{n^3 / 3^n} = \frac13 \bigl(1 + \frac1n\bigr)^3 \to \tfrac13$: hội tụ. $\frac{4^{n+1}/(n + 1)!}{4^n/n!} = \frac{4}{n + 1} \to 0$: hội tụ. $\frac{(n + 1)!/10^{n+1}}{n!/10^n} = \frac{n + 1}{10} \to \infty$: phân kỳ. Tiêu chuẩn kết luận được cho cả ba chuỗi.
:::

::: solution exr:ser-alternating-basic
Các số hạng $a_n = \frac{1}{2n - 1}$ giảm và dần tới 0, nên chuỗi hội tụ theo @thm:alternating-series-test. Sai số sau $n$ số hạng nhiều nhất bằng $\frac{1}{2n + 1}$, và giá trị này nhiều nhất bằng $10^{-2}$ khi $2n + 1 \ge 100$, tức là $n \ge 50$. Vậy 50 số hạng là đủ.
:::

::: solution exr:ser-abs-cond
1. Bán hội tụ: tiêu chuẩn Leibniz áp dụng được, và $\sum \frac{1}{\sqrt n}$ phân kỳ.
2. Hội tụ tuyệt đối: $\sum \frac{1}{n^3}$ hội tụ.
3. Bán hội tụ. Các độ lớn $\frac{n}{n^2 + 1}$ giảm (@chk:ser-alternating) và dần tới 0, và $\sum \frac{n}{n^2 + 1}$ phân kỳ theo tiêu chuẩn so sánh dạng giới hạn với $\sum \frac1n$.
4. Phân kỳ: $\frac{2^n}{n^2} \to \infty$ (tỉ số là $2\bigl(\frac{n}{n + 1}\bigr)^2 \to 2$), nên các số hạng không dần tới 0.
:::

::: solution exr:ser-telescoping-two
$\frac{1}{n(n + 2)} = \frac12\bigl(\frac1n - \frac1{n + 2}\bigr)$, nên $A = \tfrac12$ và $B = -\tfrac12$. Trong tổng riêng, mỗi $-\frac{1}{k}$ với $k \ge 3$ triệt tiêu với số hạng $+\frac1k$ đứng trước nó hai vị trí, và
$$ s_n = \frac12\Bigl(1 + \frac12 - \frac{1}{n + 1} - \frac{1}{n + 2}\Bigr) \to \frac34 . $$
:::

::: solution exr:ser-nth-root-n
Vì $n \ge 1$ nên $\sqrt[n]{n} \ge 1$, do đó $h_n \ge 0$. Mọi số hạng của khai triển nhị thức đều không âm, nên với $n \ge 2$
$$ n = (1 + h_n)^n \ge \binom{n}{2} h_n^2 = \frac{n(n - 1)}{2} h_n^2 . $$
Vậy $h_n^2 \le \frac{2}{n - 1}$. Cho $\varepsilon > 0$, lấy $N > 1 + 2/\varepsilon^2$; với $n \ge N$, ta có $h_n^2 < \varepsilon^2$, nên $0 \le h_n < \varepsilon$. Vậy $h_n \to 0$ và $\sqrt[n]{n} \to 1$.
:::

::: solution exr:ser-limit-comparison
1. Phân kỳ. Chuỗi là chuỗi rút gọn: $s_n = \sqrt{n + 1} - 1 \to \infty$.
2. Hội tụ. $\sqrt{n + 1} - \sqrt n = \frac{1}{\sqrt{n + 1} + \sqrt n} \le \frac{1}{2\sqrt n}$, nên các số hạng nhiều nhất bằng $\frac{1}{2n^{3/2}}$, và $p = \tfrac32 > 1$.
3. Phân kỳ. $\frac{1}{n^{1 + 1/n}} \big/ \frac1n = \frac{1}{\sqrt[n]{n}} \to 1$ theo @exr:ser-nth-root-n, nên áp dụng được tiêu chuẩn so sánh dạng giới hạn với chuỗi điều hòa. Các số mũ $1 + 1/n$ lớn hơn 1, nhưng chúng tới quá gần 1.
:::

::: solution exr:ser-condensation-log
Các số hạng $a_n = \frac{1}{n \ln n}$ với $n \ge 2$ dương và giảm, vì $n \ln n$ tăng. Tiêu chuẩn cô đặc cần một chuỗi bắt đầu từ $n = 1$; đặt $a_1 = a_2$, điều này không làm thay đổi tính hội tụ (@prop:ser-tail) và cũng không làm mất tính giảm. Các số hạng cô đặc là $2^k a_{2^k} = \frac{2^k}{2^k \cdot k \ln 2} = \frac{1}{\ln 2} \cdot \frac1k$ với $k \ge 1$, một bội của chuỗi điều hòa, nên phân kỳ. Với $a_n = \frac{1}{n (\ln n)^2}$, các số hạng cô đặc là $\frac{1}{(\ln 2)^2} \cdot \frac{1}{k^2}$, và $\sum \frac{1}{k^2}$ hội tụ. Vậy chuỗi thứ nhất phân kỳ và chuỗi thứ hai hội tụ.
:::

::: solution exr:ser-brackets
Các tổng riêng của $\sum b_k$ là $B_k = b_1 + \dots + b_k = s_{n_k}$. Vậy $(B_k)$ là một dãy con (@def:subsequence) của $(s_n)$, và một dãy con của một dãy hội tụ có cùng giới hạn. Vậy $B_k \to L$. Chiều đảo không đúng: $(1 - 1) + (1 - 1) + \cdots$ có mọi số hạng bằng 0 và tổng bằng 0, nhưng $1 - 1 + 1 - \cdots$ phân kỳ (@ex:ser-grandi).
:::

::: solution exr:ser-error-compute
1. Các số hạng là $a(k) = \frac{1}{2k - 1}$, và chương trình dừng tại $n$ đầu tiên có $\frac{1}{2n + 1} \le$ tol.

| dung sai | $n$ | $s_n$ | cận | sai số thật |
|---|---|---|---|---|
| $10^{-2}$ | 50 | 0.78039866 | $9.9 \times 10^{-3}$ | $5.0 \times 10^{-3}$ |
| $10^{-4}$ | 5000 | 0.78534816 | $1.0 \times 10^{-4}$ | $5.0 \times 10^{-5}$ |
| $10^{-6}$ | 500000 | 0.78539766 | $1.0 \times 10^{-6}$ | $5.0 \times 10^{-7}$ |

Cũng như với $\ln 2$, sai số thật bằng khoảng một nửa cận, và mỗi chữ số thập phân mới tốn gấp mười lần số số hạng.

2. Với $a_n = \frac{1}{n^2 2^n}$, $\frac{a_{n+1}}{a_n} = \frac12 \bigl(\frac{n}{n + 1}\bigr)^2 \le \frac12$ với mọi $n \ge 1$, nên $q = \tfrac12$ và $m = 1$ hợp lệ. Chương trình dừng tại $n = 24$ với $s = 0.582240526376$ và cận $9.5 \times 10^{-11}$. (Tổng là $0.5822405264650\ldots$, nên sai số thật là $8.9 \times 10^{-11}$; ở đây cận khá sát, vì các tỉ số gần $\tfrac12$.)
:::

::: solution exr:ser-mertens-check
$c_n = \sum_{k=0}^n \frac{(-1)^k}{k + 1} \cdot \frac{1}{2^{n-k}}$. Các số hạng đầu là $c_0 = 1$, $c_1 = 0$, $c_2 = \tfrac13$, $c_3 = -\tfrac1{12}$. Một chương trình cho $C_{10} = 1.413832$, $C_{100} = 1.389568$ và $C_{1000} = 1.386627$, các giá trị này tiến gần tới $2 \ln 2 = 1.386294$. Các số hạng $c_n$ chỉ nhỏ dần như một hằng số nhân $\frac1n$ (chẳng hạn $c_{1000} \approx 0.00067$), nên sự hội tụ chậm. @thm:cauchy-product không áp dụng được, vì $\sum a_n$ chỉ bán hội tụ. Định lý Mertens (@rem:ser-mertens) áp dụng được, vì $\sum b_n$ hội tụ tuyệt đối.
:::

::: hint exr:ser-root-stronger
1. $\frac{a_{n+1}}{a_n} = 2^{-1 - 2(-1)^n}$, bằng $\tfrac18$ khi $n$ chẵn và bằng $2$ khi $n$ lẻ. Căn là $2^{-1 + (-1)^n/n}$. Chuỗi hội tụ, chẳng hạn nhờ so sánh với $\sum 2 \cdot 2^{-n}$. 2. Với $0 < \varepsilon < q$, có một $N$ sao cho $q - \varepsilon < a_{k+1}/a_k < q + \varepsilon$ với $k \ge N$, nên $a_N (q - \varepsilon)^{n-N} < a_n < a_N (q + \varepsilon)^{n-N}$ với $n > N$. Lấy căn bậc $n$, và dùng sự kiện $\sqrt[n]{c} \to 1$ với mọi $c > 0$.
:::

::: hint exr:ser-rearrange-infinity
Lấy các số hạng dương $1, \tfrac13, \tfrac15, \dots$ cho tới khi tổng vượt 1, rồi lấy một số hạng âm, rồi lấy các số hạng dương cho tới khi tổng vượt 2, rồi lấy số hạng âm kế tiếp, và cứ thế tiếp tục. Mỗi giai đoạn đều kết thúc vì $\sum \frac{1}{2k - 1} = \infty$. Sau khi tổng đã vượt $k$, nó không bao giờ giảm xuống dưới $k - \tfrac12$.
:::

::: hint exr:ser-pos-neg-parts
$0 \le a_n^{\pm} \le |a_n|$ cho một chiều nhờ so sánh, và $|a_n| = a_n^+ + a_n^-$ cho chiều kia. Với phần cuối, $a_n^+ = a_n + a_n^-$ và $a_n^- = a_n^+ - a_n$; nếu một trong hai chuỗi hội tụ thì chuỗi kia cũng hội tụ, và khi đó $\sum |a_n|$ sẽ hội tụ.
:::

::: hint exr:ser-sqrt-terms
Với $x, y$ thực, $xy \le \frac12 (x^2 + y^2)$, vì $(x - y)^2 \ge 0$. Áp dụng với $x = \sqrt{a_n}$ và $y = \frac1n$. Để có ví dụ, lấy $a_n = \frac{1}{n^2}$.
:::

::: hint exr:ser-n-an
Với khối các số hạng từ $\lfloor n/2 \rfloor + 1$ đến $n$, dùng sự kiện mỗi số hạng ít nhất bằng $a_n$, nên khối ít nhất bằng $\frac{n}{2} a_n$. Theo @prop:ser-cauchy, khối dần tới 0. Để có ví dụ, đặt $a_n = \frac1n$ khi $n$ là số chính phương và $a_n = \frac{1}{n^2}$ trong các trường hợp còn lại.
:::

::: hint exr:ser-primes
1. Có nhiều nhất $N/p$ số trong các số $1, \dots, N$ là bội của $p$, nên có nhiều nhất $\sum_{i > k} N/p_i < N/2$ số có ước nguyên tố lớn. 2. Số $m \le \sqrt N$ có nhiều nhất $\sqrt N$ cách chọn, và $r$ được xác định bởi việc nó chứa những số nguyên tố nào trong $k$ số nguyên tố nhỏ, nên có $2^k$ cách chọn. 3. Lấy $N = 2^{2k + 2}$. Khi đó $2^k \sqrt N = N/2$, và phần 1 và phần 2 đếm được tổng cộng ít hơn $N$ số, nhưng mọi số từ 1 đến $N$ đều được đếm.
:::
