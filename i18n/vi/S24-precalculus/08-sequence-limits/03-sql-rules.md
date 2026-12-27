---
title: "Các quy tắc tính giới hạn"
source: content/S24-precalculus/08-sequence-limits/03-sql-rules.md
source_hash: "fc252bbd"
translator: agent
reviewed_by: ""
---

Tìm một $N$ cho mỗi $\varepsilon$ thì làm được, nhưng chậm. Trong mục này ta chứng minh một vài quy tắc một lần cho mãi mãi. Khi đó giới hạn của tổng, tích và thương suy ra từ giới hạn của các phần của chúng, và hầu hết các giới hạn không cần đến $\varepsilon$ nữa.

## Tổng, tích và thương

::: theorem thm:sql-rules (Các quy tắc tính giới hạn)
Cho $a_n \to A$ và $b_n \to B$, và cho $c$ là một số. Khi đó

1. $a_n + b_n \to A + B$ và $a_n - b_n \to A - B$;
2. $c\,a_n \to cA$;
3. $a_n b_n \to AB$;
4. nếu $B \ne 0$ thì $b_n \ne 0$ từ một chỉ số nào đó trở đi, và $\frac{a_n}{b_n} \to \frac{A}{B}$.
:::

::: proof
1. Cho $\varepsilon > 0$. Có một $N_1$ với $|a_n - A| < \frac{\varepsilon}{2}$ khi $n \ge N_1$, và một $N_2$ với $|b_n - B| < \frac{\varepsilon}{2}$ khi $n \ge N_2$. Gọi $N$ là số lớn hơn trong hai số đó. Với $n \ge N$, @thm:ieq-triangle cho
$$ |(a_n + b_n) - (A + B)| \le |a_n - A| + |b_n - B| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon. $$
Hiệu cũng vậy với $-b_n \to -B$, là phần 2 với $c = -1$.

2. Đây là phần 3 với dãy hằng $a_n = c$.

3. Viết
$$ a_n b_n - AB = a_n(b_n - B) + B(a_n - A). $$
Theo @prop:sql-bounded có một $K > 0$ với $|a_n| \le K$ cho mọi $n$. Cho $\varepsilon > 0$. Từ một chỉ số nào đó trở đi, $|b_n - B| < \frac{\varepsilon}{2K}$ và $|a_n - A| < \frac{\varepsilon}{2(|B| + 1)}$. Khi đó
$$ |a_n b_n - AB| \le K \cdot \frac{\varepsilon}{2K} + |B| \cdot \frac{\varepsilon}{2(|B| + 1)} < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon. $$

4. Từ một chỉ số nào đó trở đi, $|b_n - B| < \frac{|B|}{2}$, và khi đó $|b_n| \ge |B| - |B - b_n| > \frac{|B|}{2} > 0$. Với những $n$ này,
$$ \left|\frac{1}{b_n} - \frac{1}{B}\right| = \frac{|B - b_n|}{|b_n|\,|B|} < \frac{2}{B^2}\,|b_n - B|. $$
Cho $\varepsilon > 0$, từ một chỉ số nào đó trở đi $|b_n - B| < \frac{B^2 \varepsilon}{2}$, và khi đó vế trái nhỏ hơn $\varepsilon$. Vậy $\frac{1}{b_n} \to \frac1B$. Phần 3 với $a_n$ và $\frac{1}{b_n}$ cho $\frac{a_n}{b_n} \to \frac{A}{B}$.
:::

Với $\frac1n \to 0$ và phần 3, ta được $\frac{1}{n^2} = \frac1n \cdot \frac1n \to 0$, và bằng quy nạp $\frac{1}{n^k} \to 0$ với mọi số tự nhiên $k \ge 1$.

::: example ex:sql-divide (Chia cho lũy thừa cao nhất)
Tìm giới hạn của $a_n = \frac{3n^2 + 1}{n^2 - 5n}$ với $n \ge 6$.

Các quy tắc không áp dụng được cho tử số và mẫu số, vì chúng không có giới hạn. Chia cả hai cho $n^2$, lũy thừa cao nhất của $n$ ở mẫu số:
$$ a_n = \frac{3 + \frac{1}{n^2}}{1 - \frac{5}{n}}. $$
Bây giờ tử số dần tới $3 + 0 = 3$ và mẫu số dần tới $1 - 0 = 1 \ne 0$. Theo phần 4, $a_n \to 3$.
:::

Cùng bước đó giải quyết mọi thương của hai đa thức theo $n$. Nếu tử số có bậc thấp hơn, thương dần tới 0. Nếu hai bậc bằng nhau, nó dần tới thương của các hệ số cao nhất. Nếu tử số có bậc cao hơn, thương không có giới hạn, và @sec:sql-growth cho biết nó tăng như thế nào.

::: pitfall pit:sql-rules-exist (Các quy tắc cần các giới hạn tồn tại)
Các quy tắc bắt đầu từ $a_n \to A$ và $b_n \to B$. Thiếu những điều này, chúng không nói gì cả. Các dãy $(-1)^n$ và $-(-1)^n$ không có giới hạn, nhưng tổng của chúng bằng $0$ với mọi $n$. Dãy $n$ không có giới hạn, nhưng $n \cdot \frac1n = 1$ với mọi $n$, trong khi $n \cdot \frac{1}{n^2} \to 0$ và $n^2 \cdot \frac1n$ không có giới hạn. Tích của một dãy tăng lên và một dãy co lại có thể làm bất cứ điều gì, nên “vô cực nhân không” không phải là một quy tắc.
:::

## Định lý kẹp

::: theorem thm:sql-squeeze (Định lý kẹp)
Giả sử $a_n \le c_n \le b_n$ từ một chỉ số nào đó trở đi, và $a_n \to L$ và $b_n \to L$. Khi đó $c_n \to L$.
:::

::: proof
Cho $\varepsilon > 0$. Từ một chỉ số nào đó trở đi, $|a_n - L| < \varepsilon$, $|b_n - L| < \varepsilon$ và $a_n \le c_n \le b_n$. Khi đó $L - \varepsilon < a_n \le c_n \le b_n < L + \varepsilon$, nên $|c_n - L| < \varepsilon$.
:::

::: example ex:sql-sin-n (Dãy sin n chia n)
Với mọi $n$, $-1 \le \sin n \le 1$, nên $-\frac1n \le \frac{\sin n}{n} \le \frac1n$. Cả hai cận đều dần tới 0, nên $\frac{\sin n}{n} \to 0$ theo định lý kẹp (@fig:sql-squeeze). Tử số $\sin n$ không có giới hạn, nên quy tắc thương không giúp được ở đây.
:::

::: figure fig:sql-squeeze {fig=s24-sql-squeeze width=0.9}
Các số hạng $\frac{\sin n}{n}$, với $n$ tính bằng radian, nằm giữa $-\frac1n$ và $\frac1n$. Cả hai cận đều dần tới 0, nên các số hạng nằm giữa chúng cũng bị kẹp về 0.
:::

Định lý kẹp cũng chứng minh rằng một dãy dần tới 0 khi giá trị tuyệt đối của nó dần tới 0: $-|a_n| \le a_n \le |a_n|$. Theo cách này, @thm:gsq-size của S20 nói rằng $r^n \to 0$ mỗi khi $|r| < 1$.

::: proposition prop:sql-root (Căn của một số cố định)
Với mọi số $b > 0$, $b^{1/n} \to 1$.
:::

::: proof
Cho $b > 1$. Khi đó $b^{1/n} > 1$, nên $b^{1/n} = 1 + d_n$ với $d_n > 0$. Theo bất đẳng thức Bernoulli, @prop:dbl-bernoulli,
$$ b = (1 + d_n)^n \ge 1 + n d_n, \qquad \text{nên} \qquad 0 < d_n \le \frac{b - 1}{n}. $$
Định lý kẹp cho $d_n \to 0$, nên $b^{1/n} \to 1$. Với $b = 1$ không có gì phải chứng minh. Với $0 < b < 1$, $b^{1/n} = \frac{1}{(1/b)^{1/n}}$ dần tới $\frac11 = 1$ theo phần 4 của @thm:sql-rules.
:::

## Giới hạn bên trong hàm số

Để kết thúc trò chơi với máy tính, ta cần thêm một quy tắc thuộc loại khác: nếu các đầu vào dần tới $L$ thì các giá trị của $\cos$ dần tới $\cos L$.

::: proposition prop:sql-inside (Giới hạn bên trong côsin, sin và căn bậc hai)
Cho $a_n \to L$. Khi đó $\cos a_n \to \cos L$ và $\sin a_n \to \sin L$. Nếu mọi $a_n \ge 0$ thì $\sqrt{a_n} \to \sqrt{L}$.
:::

::: proof
Trước hết, $|\sin u| \le |u|$ với mọi $u$. Với $0 < |u| < \frac{\pi}{2}$ đây là @thm:nfo-sinc, và với $|u| \ge \frac{\pi}{2} > 1$ nó đúng vì $|\sin u| \le 1$. Các công thức cộng cho $\cos(p + q) - \cos(p - q) = -2\sin p \sin q$. Với $p = \frac{a + b}{2}$ và $q = \frac{a - b}{2}$, công thức này thành
$$ |\cos a - \cos b| = 2\left|\sin\frac{a + b}{2}\right|\left|\sin\frac{a - b}{2}\right| \le 2 \cdot 1 \cdot \frac{|a - b|}{2} = |a - b|. $$
Vậy $|\cos a_n - \cos L| \le |a_n - L|$, và định lý kẹp cho $\cos a_n \to \cos L$. Với sin cũng vậy, dùng $\sin(p + q) - \sin(p - q) = 2\cos p \sin q$.

Với căn bậc hai, $L \ge 0$, vì giới hạn của các số $a_n \ge 0$ không thể âm (@exr:sql-sign). Nếu $L > 0$ thì
$$ \left|\sqrt{a_n} - \sqrt{L}\right| = \frac{|a_n - L|}{\sqrt{a_n} + \sqrt{L}} \le \frac{|a_n - L|}{\sqrt{L}}, $$
và biểu thức này dần tới 0. Nếu $L = 0$ thì $\sqrt{a_n} < \varepsilon$ ngay khi $a_n < \varepsilon^2$.
:::

Mệnh đề này giải thích các số hạng của một công thức truy hồi có thể đi về đâu. Cho $x_{n+1} = g(x_n)$, với $g$ là một trong các hàm số của mệnh đề hoặc được xây dựng từ chúng bằng các quy tắc, và cho $x_n \to L$. Khi đó dãy $x_{n+1}$ cũng dần tới $L$, vì nó chính là dãy cũ chậm đi một bước. Nhưng nó cũng dần tới $g(L)$. Theo @prop:sql-unique, $g(L) = L$.

::: example ex:sql-fixed (Giới hạn của một căn lồng nhau)
Giả sử dãy $x_0 = 0$ và $x_{n+1} = \sqrt{2 + x_n}$ có một giới hạn $L$. Khi đó $L = \sqrt{2 + L}$, nên $L^2 = L + 2$ và $(L - 2)(L + 1) = 0$. Vì $L \ge 0$ nên $L = 2$. Tương tự, nếu công thức Heron có một giới hạn $L > 0$ thì $L = \frac12\left(L + \frac2L\right)$, nên $L^2 = 2$ và $L = \sqrt2$.
:::

::: pitfall pit:sql-fixed (Trước hết hãy chỉ ra rằng giới hạn tồn tại)
Phương trình $g(L) = L$ chỉ tìm được giới hạn nếu giới hạn tồn tại. Với $x_0 = 1$ và $x_{n+1} = 2x_n$, phương trình $L = 2L$ cho $L = 0$, nhưng các số hạng $1, 2, 4, 8, \dots$ không có giới hạn. @sec:sql-growth đưa ra một cách chứng minh rằng giới hạn tồn tại.
:::

::: check chk:sql-rules
1. Tìm $\lim_{n \to \infty} \frac{5n^3 - n}{2n^3 + 7}$ và $\lim_{n \to \infty} \frac{4n + 1}{n^2 + 1}$.
2. Chỉ ra rằng $\frac{\cos(n^2)}{\sqrt n} \to 0$.
3. Chỉ ra rằng $\sqrt{n + 1} - \sqrt{n} \to 0$. Nhân và chia cho $\sqrt{n + 1} + \sqrt{n}$.
4. Giả sử $x_{n+1} = \frac{x_n}{2} + 3$ có giới hạn. Giới hạn đó phải là số nào?
:::
