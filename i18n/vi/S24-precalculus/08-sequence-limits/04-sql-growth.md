---
title: "Tăng lên không ngừng, và dãy tăng"
source: content/S24-precalculus/08-sequence-limits/04-sql-growth.md
source_hash: "8abdd6e6"
translator: agent
reviewed_by: ""
---

Một số dãy không có giới hạn vì chúng tăng vượt mọi cận, như các lần bấm nút bình phương từ 1.1. Chúng vẫn đi về đâu đó, và ta có thể nói chúng đi về đâu. Sau đó ta so sánh các dãy tăng theo tốc độ, và ta chứng minh định lý giải quyết trò chơi với máy tính: một dãy tăng luôn nằm dưới một cận thì có giới hạn.

## Dần tới vô cực

::: definition def:sql-infinity (Dần tới vô cực)
Một dãy $a_n$ **dần tới vô cực** nếu với mọi mức $M$ có một số tự nhiên $N$ sao cho
$$ a_n > M \quad \text{với mọi } n \ge N. $$
Ta viết $a_n \to \infty$ hoặc $\lim_{n \to \infty} a_n = \infty$. Tương tự, $a_n \to -\infty$ nếu với mọi $M$ các số hạng nhỏ hơn $M$ từ một chỉ số nào đó trở đi.
:::

Một dãy dần tới vô cực vẫn là dãy phân kỳ: $\infty$ không phải là một số, và định nghĩa của @sec:sql-tends không áp dụng cho nó. Trò chơi vẫn như trước, với một mức thay cho một dải. Một người nêu một mức $M$, cao bao nhiêu tùy thích, và người kia phải trả lời bằng một $N$ mà từ đó mọi số hạng đều nằm trên mức ấy.

::: example ex:sql-sqrt-infinity (Căn, lũy thừa và lôgarit tăng lên không ngừng)
Với $a_n = \sqrt n$ và một mức $M > 0$, $\sqrt n > M$ đúng khi $n > M^2$. Vậy $N = M^2 + 1$ thỏa mãn khi $M$ là số nguyên, như trong @fig:sql-infinity. Với $a_n = \log_2 n$, $\log_2 n > M$ đúng khi $n > 2^M$, nên lôgarit cũng dần tới vô cực, dù nó chỉ đạt $M = 30$ sau một tỉ số hạng. Với $b > 1$, @thm:gsq-size của S20 nói rằng $b^n \to \infty$.
:::

::: figure fig:sql-infinity {fig=s24-sql-infinity width=0.9}
Các số hạng $\sqrt{n}$ và mức $M = 5$. Mọi số hạng từ $N = 26$ trở đi đều nằm trên mức ấy. Mức $M = 10$ cần $N = 101$.
:::

::: proposition prop:sql-reciprocal (Lớn và nhỏ)
Cho $a_n > 0$ với mọi $n$. Khi đó $a_n \to \infty$ đúng khi $\frac{1}{a_n} \to 0$.
:::

::: proof
Với $M > 0$ và $\varepsilon = \frac1M$, các bất đẳng thức $a_n > M$ và $\frac{1}{a_n} < \varepsilon$ nói cùng một điều. Vậy một $N$ thỏa mãn cho bất đẳng thức này thì cũng thỏa mãn cho bất đẳng thức kia.
:::

::: pitfall pit:sql-unbounded (Không bị chặn không giống với dần tới vô cực)
Dãy $0, 2, 0, 4, 0, 6, \dots$, với $a_n = n$ khi $n$ chẵn và $a_n = 0$ khi $n$ lẻ, không có cận trên. Nhưng nó không dần tới vô cực, vì nó cứ quay trở lại 0. Định nghĩa đòi hỏi mọi số hạng từ một chỉ số nào đó trở đi đều nằm trên mức, chứ không phải chỉ một số trong chúng.
:::

## Bậc thang tăng trưởng

Các dãy $\log_2 n$, $n^2$, $2^n$ và $n!$ đều dần tới vô cực, nhưng với tốc độ khác nhau. Tại $n = 20$, chúng xấp xỉ 4.3, 400, một triệu và $2.4 \cdot 10^{18}$. Ta nói $b_n$ *tăng nhanh hơn* $a_n$ khi $\frac{a_n}{b_n} \to 0$. Để chứng minh những khẳng định như vậy, ta dùng thương của hai số hạng liền nhau.

::: proposition prop:sql-ratio (Tiêu chuẩn tỉ số cho dãy số)
Cho $a_n > 0$ với mọi $n$, và giả sử $\frac{a_{n+1}}{a_n} \to \rho$ với $\rho < 1$. Khi đó $a_n \to 0$.
:::

::: proof
Đặt $q = \frac{1 + \rho}{2}$, để $\rho < q < 1$. Với dung sai $q - \rho$, có một $m$ sao cho $\frac{a_{n+1}}{a_n} < q$ với mọi $n \ge m$. Khi đó $a_{m+1} < q\,a_m$, $a_{m+2} < q^2 a_m$, và bằng quy nạp $0 < a_n < a_m q^{n-m}$ khi $n > m$. Vế phải là một hằng số nhân với $q^n$, dần tới 0. Định lý kẹp @thm:sql-squeeze cho $a_n \to 0$.
:::

Tiêu chuẩn này so sánh dãy với một cấp số nhân. Nó không nói gì khi $\rho = 1$: các tỉ số của $\frac1n$ và của $1$ đều dần tới 1, và chỉ dãy thứ nhất dần tới 0.

::: proposition prop:sql-ladder (Bậc thang tăng trưởng)
Cho $k \ge 1$ là một số tự nhiên và $b > 1$. Khi đó
$$ \frac{\log_2 n}{n} \to 0, \qquad \frac{n^k}{b^n} \to 0, \qquad \frac{b^n}{n!} \to 0, \qquad \frac{n!}{n^n} \to 0. $$
Vậy mỗi dãy $\log_2 n$, $n^k$, $b^n$, $n!$ và $n^n$ tăng nhanh hơn dãy đứng trước nó.
:::

::: proof
Với $a_n = \frac{n^k}{b^n}$, tỉ số là $\frac{a_{n+1}}{a_n} = \frac{1}{b}\left(1 + \frac1n\right)^k$. Theo các quy tắc, $\left(1 + \frac1n\right)^k \to 1$, nên tỉ số dần tới $\frac1b < 1$, và @prop:sql-ratio áp dụng được.

Với $a_n = \frac{b^n}{n!}$, tỉ số là $\frac{b}{n + 1}$, dần tới $0 < 1$.

Với $a_n = \frac{n!}{n^n}$, tỉ số là
$$ \frac{(n + 1)!}{(n + 1)^{n+1}} \cdot \frac{n^n}{n!} = \frac{n^n}{(n + 1)^n} = \frac{1}{\left(1 + \frac1n\right)^n} \le \frac12, $$
vì $\left(1 + \frac1n\right)^n \ge 1 + n \cdot \frac1n = 2$ theo @prop:dbl-bernoulli. Vậy $a_{n+1} \le \frac12 a_n$, và $0 < a_n \le \left(\frac12\right)^{n-1} a_1$ dần tới 0.

Với lôgarit, gọi $k$ là số tự nhiên với $2^k \le n < 2^{k+1}$. Khi đó $k \le \log_2 n < k + 1$, nên
$$ 0 \le \frac{\log_2 n}{n} < \frac{k + 1}{2^k} = 2 \cdot \frac{k + 1}{2^{k+1}}. $$
Theo giới hạn thứ hai với $b = 2$, vế phải nhỏ hơn mọi $\varepsilon$ cho trước khi $k$ đủ lớn, chẳng hạn $k \ge K$. Mọi $n \ge 2^K$ đều có $k \ge K$, nên $\frac{\log_2 n}{n} < \varepsilon$ với những $n$ này.
:::

@fig:sql-growth vẽ bậc thang với $n \le 20$. Thứ tự chỉ đúng từ một chỉ số nào đó trở đi: $n^{10}$ lớn hơn $2^n$ với mọi $n$ từ 2 đến 58, và $2^n$ vượt hẳn nó chỉ từ $n = 59$. Ta lại gặp cạm bẫy @pit:sql-table ở đây. Dãy $\frac{1000^n}{n!}$ của cạm bẫy đó dần tới 0 nhờ tỉ số $\frac{1000}{n + 1}$, nhưng tỉ số của nó chỉ xuống dưới 1 tại $n = 1000$.

::: figure fig:sql-growth {fig=s24-sql-growth width=0.9}
Bậc thang tăng trưởng trên thang lôgarit, với $n = 1, \dots, 20$. Một cấp số nhân như $2^n$ là một đường thẳng trên thang này. Các lũy thừa của $n$ cong xuống bên dưới nó, còn $n!$ cong lên bên trên nó.
:::

## Dãy tăng có cận

Nhiều dãy số không đi kèm công thức nào cho giới hạn của chúng. Với những dãy này, ta cần một cách chứng minh giới hạn tồn tại mà không cần gọi tên nó. Định lý sau là định lý hữu ích nhất. Một dãy là *dãy tăng* nếu $a_n \le a_{n+1}$ với mọi $n$, như trong S20, và nó *bị chặn trên* nếu có một số $B$ với $a_n \le B$ cho mọi $n$.

::: theorem thm:sql-monotone (Tăng và bị chặn)
Một dãy tăng và bị chặn trên thì có giới hạn. Một dãy giảm và bị chặn dưới thì có giới hạn.
:::

::: proof
Cho $a_n$ là dãy tăng với $a_n \le B$ cho mọi $n$. Ta xây dựng các đoạn bằng cách chia đôi, như trong @fig:sql-bisection. Bắt đầu với $[l_0, u_0] = [a_1, B]$. Mỗi đoạn sẽ có hai tính chất: có một số hạng ít nhất bằng đầu mút trái của nó, và không số hạng nào lớn hơn đầu mút phải của nó. Đoạn đầu tiên có hai tính chất này, nhờ $a_1$ và $B$.

Cho trước $[l_k, u_k]$, gọi $m$ là trung điểm của nó. Nếu có một số hạng ít nhất bằng $m$, lấy $[l_{k+1}, u_{k+1}] = [m, u_k]$. Nếu không, lấy $[l_k, m]$. Trong cả hai trường hợp, đoạn mới giữ được hai tính chất. Mỗi đoạn nằm trong đoạn trước nó, và đoạn thứ $k$ có độ dài $\frac{B - a_1}{2^k}$, dần tới 0. Theo tính đầy đủ của tập số thực, @rem:rexp-complete, có đúng một số $L$ nằm trong tất cả các đoạn đó.

Ta chứng minh $a_n \to L$. Cho $\varepsilon > 0$, và chọn $k$ với $\frac{B - a_1}{2^k} < \varepsilon$. Có một số hạng $a_M$ ít nhất bằng $l_k$. Vì dãy tăng, $a_n \ge a_M \ge l_k$ với mọi $n \ge M$, và $a_n \le u_k$ theo tính chất thứ hai. Vậy cả $a_n$ và $L$ đều nằm trong $[l_k, u_k]$, và $|a_n - L| \le u_k - l_k < \varepsilon$ khi $n \ge M$.

Nếu $a_n$ giảm và bị chặn dưới thì $-a_n$ tăng và bị chặn trên. Nó có giới hạn, và theo phần 2 của @thm:sql-rules, $a_n$ cũng vậy.
:::

::: figure fig:sql-bisection {fig=s24-sql-bisection width=0.9}
Chứng minh với $a_n = 2 - \frac1n$ và cận $B = 3$. Không số hạng nào đạt 2, nên các đoạn được giữ lại là $[1, 3]$, $[1, 2]$, $[1.5, 2]$, $[1.75, 2]$ và $[1.875, 2]$. Chúng tiến sát về giới hạn 2.
:::

Định lý thừa nhận tính đầy đủ của tập số thực, như S18 đã làm. Trong tập số hữu tỉ nó sai: các số hạng của công thức Heron là phân số, chúng giảm từ $x_1$ trở đi, và chúng luôn lớn hơn 1, nhưng không phân số nào là giới hạn của chúng.

## Lời giải cho trò chơi với máy tính

::: proposition prop:sql-cos (Nút côsin)
Cho $x_0$ là một số thực bất kỳ và $x_{n+1} = \cos x_n$. Khi đó dãy dần tới số duy nhất $L$ có $\cos L = L$, và $L = 0.739\,085\ldots$
:::

::: proof
Với $a$ và $b$ thuộc $[0, 1]$, chứng minh của @prop:sql-inside cho
$$ |\cos a - \cos b| = 2\left|\sin\frac{a + b}{2}\right|\left|\sin\frac{a - b}{2}\right| \le \sin 1 \cdot |a - b|, $$
vì $\frac{a + b}{2}$ nằm trong $[0, 1]$, nơi sin tăng và không vượt quá $\sin 1 = 0.841\ldots$ Hơn nữa, côsin giảm trên $[0, 1]$ và biến nó vào $[\cos 1, 1] = [0.540\ldots, 1]$.

Trước hết cho $x_0 = 1$. Khi đó mọi số hạng đều nằm trong $[0, 1]$. Vì $x_2 = 0.857\ldots < x_0$, côsin cho $x_3 > x_1$, và thêm một lần nữa $x_4 < x_2$. Bằng quy nạp, các số hạng có chỉ số chẵn giảm và các số hạng có chỉ số lẻ tăng. Theo @thm:sql-monotone chúng có các giới hạn $A$ và $B$. Theo @prop:sql-inside, $B = \cos A$ và $A = \cos B$. Khi đó $|A - B| \le \sin 1 \cdot |A - B|$ với $\sin 1 < 1$, nên $A = B$. Gọi số đó là $L$. Khi đó $\cos L = L$, và mọi số hạng đều dần tới $L$.

Bây giờ cho $x_0$ là một số bất kỳ. Khi đó $x_1$ nằm trong $[-1, 1]$ và $x_2 = \cos x_1$ nằm trong $[\cos 1, 1]$. Từ $n = 2$ trở đi, mọi số hạng đều nằm trong $[0, 1]$, và
$$ |x_{n+1} - L| = |\cos x_n - \cos L| \le \sin 1 \cdot |x_n - L|. $$
Vậy $|x_n - L| \le (\sin 1)^{n-2}\,|x_2 - L|$, dần tới 0. Nếu cũng có $\cos L' = L'$, thì điểm xuất phát $x_0 = L'$ cho dãy hằng $L'$, dãy này phải dần tới $L$, nên $L' = L$.
:::

Chứng minh cũng giải thích tốc độ của máy tính. Ở gần $L$, sai số co lại theo hệ số khoảng $\sin L = 0.67$ sau mỗi lần bấm, nên mười lần bấm chỉ thêm được khoảng hai chữ số. Công thức Heron, với số chữ số tăng gấp đôi, nhanh hơn nhiều.

::: check chk:sql-growth
1. Với $a_n = n^2 - 10n$, tìm một $N$ sao cho $a_n > 1000$ với mọi $n \ge N$.
2. Dùng tiêu chuẩn tỉ số để chỉ ra rằng $\frac{n^3}{3^n} \to 0$.
3. Dãy nào tăng nhanh hơn, $n^{100}$ hay $1.01^n$? Dãy nào lớn hơn tại $n = 100$?
4. Dãy $a_1 = 1$, $a_{n+1} = \sqrt{2 + a_n}$ tăng và luôn nhỏ hơn 2. @thm:sql-monotone nói gì về nó, và giới hạn là bao nhiêu?
:::
