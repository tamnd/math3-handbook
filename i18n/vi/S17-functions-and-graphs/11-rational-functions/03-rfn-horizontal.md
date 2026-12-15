---
title: "Tiệm cận ngang"
source: content/S17-functions-and-graphs/11-rational-functions/03-rfn-horizontal.md
source_hash: "4673802a"
translator: agent
reviewed_by: ""
---

Nồng độ $c(t) = \frac{30t}{t + 20}$ ở đầu chương tiến gần tới 30 khi $t$ lớn. Trong mục này ta làm cho cụm từ “tiến gần” trở nên chính xác, và ta tìm con số đó từ các bậc và các hệ số cao nhất của tử số và mẫu số.

## Định nghĩa

::: definition def:rfn-horizontal (Tiệm cận ngang)
Cho $f$ là một hàm số xác định tại mọi $x > r$, với một số $r$ nào đó. Đường thẳng $y = c$ là một tiệm cận ngang của đồ thị của $f$ ở đầu phải khi với mọi số $\varepsilon > 0$ có một số $M$ sao cho
$$ |f(x) - c| < \varepsilon \quad \text{với mọi } x > M. $$
Ở đầu trái, định nghĩa cũng như vậy, với $x < -M$ thay cho $x > M$.
:::

Nói bằng lời: độ lệch giữa $f(x)$ và $c$ nhỏ bao nhiêu cũng được với mọi $x$ đủ xa về bên phải. Một **tiệm cận ngang** là một đường thẳng $y = c$ là đường tiệm cận ở đầu phải, ở đầu trái, hoặc ở cả hai đầu. Số $\varepsilon$ là độ lệch mà ta cho phép, còn $M$ cho biết ta phải đi bao xa về bên phải.

::: example ex:rfn-tank (Bao lâu thì nồng độ trong bể gần 30)
Chia $30t$ cho $t + 20$: $30t = 30(t + 20) - 600$, nên
$$ c(t) = 30 - \frac{600}{t + 20}, \qquad 30 - c(t) = \frac{600}{t + 20}. $$
Với $t > -20$, độ lệch dương, nên $c(t) < 30$: đồ thị nằm phía dưới đường thẳng $c = 30$. Độ lệch nhỏ hơn 1 khi $t + 20 > 600$, tức là khi $t > 580$. Nó nhỏ hơn $0.1$ khi $t > 5980$. Tổng quát, với độ lệch $\varepsilon$, số $M = \frac{600}{\varepsilon} - 20$ thỏa mãn. Vậy $c = 30$ là một tiệm cận ngang ở đầu phải.
:::

Sau khoảng 10 giờ, nồng độ chênh lệch với 30 gam trên lít ít hơn 1 gam trên lít. Sau khoảng 100 giờ, mức chênh lệch nhỏ hơn 0.1 gam trên lít.

## Ba trường hợp

::: theorem thm:rfn-horizontal (Tiệm cận ngang theo các bậc)
Cho $f(x) = \frac{p(x)}{q(x)}$, trong đó $p$ có bậc $m$ và hệ số cao nhất $a$, còn $q$ có bậc $n$ và hệ số cao nhất $b$.

1. Nếu $m < n$, đường thẳng $y = 0$ là một tiệm cận ngang ở cả hai đầu.
2. Nếu $m = n$, đường thẳng $y = \frac{a}{b}$ là một tiệm cận ngang ở cả hai đầu.
3. Nếu $m > n$, thì với mọi số $K > 0$ có một số $M$ sao cho $|f(x)| > K$ với mọi $x$ mà $|x| > M$. Đồ thị không có tiệm cận ngang.
:::

::: proof
Theo @prop:pdiv-fraction, $f(x) = s(x) + \frac{r(x)}{q(x)}$, trong đó $s$ và $r$ là thương và số dư khi chia $p$ cho $q$, và $\frac rq$ là phân thức thực sự. Theo @prop:pdiv-proper-small, có các số dương $C$ và $M_0$ sao cho $q(x) \ne 0$ và $\left|\frac{r(x)}{q(x)}\right| \le \frac{C}{|x|}$ với $|x| \ge M_0$.

1. Nếu $m < n$ thì $s = 0$ theo @prop:pdiv-quotient-degree, nên $f(x) = \frac{r(x)}{q(x)}$. Cho $\varepsilon > 0$, gọi $M$ là số lớn hơn trong hai số $M_0$ và $\frac{C}{\varepsilon}$. Với $|x| > M$ ta được $|f(x)| \le \frac{C}{|x|} < \frac{C}{C/\varepsilon} = \varepsilon$. Điều này đúng ở cả hai đầu.

2. Nếu $m = n$ thì $s$ có bậc 0 và hệ số cao nhất $\frac ab$, nên $s$ là số $\frac ab$. Khi đó $f(x) - \frac ab = \frac{r(x)}{q(x)}$, và cùng số $M$ như ở phần 1 thỏa mãn.

3. Nếu $m > n$ thì $s$ có bậc $m - n \ge 1$ và hệ số cao nhất $\frac ab$. Theo @lem:pgr-tail, có một số $R \ge 1$ sao cho $|s(x)| \ge \frac12 \left|\frac ab\right| |x|^{m - n} \ge \frac12 \left|\frac ab\right| |x|$ với $|x| \ge R$. Với $|x| \ge C$ ta cũng có $\frac{C}{|x|} \le 1$. Vậy với $|x|$ lớn hơn $R$, $M_0$ và $C$,
$$ |f(x)| \ge |s(x)| - \left|\frac{r(x)}{q(x)}\right| \ge \tfrac12 \left|\tfrac ab\right| |x| - 1. $$
Số này lớn hơn $K$ khi $|x| > \frac{2(K + 1)}{|a/b|}$. Gọi $M$ là số lớn nhất trong bốn số này.

Nếu $y = c$ là một tiệm cận ngang ở đầu phải, ta có thể lấy $\varepsilon = 1$ và được $|f(x)| < |c| + 1$ với mọi $x$ lớn. Điều này sai với $K = |c| + 1$. Ở đầu trái cũng vậy.
:::

@fig:rfn-horizontal cho thấy ba trường hợp.

::: figure fig:rfn-horizontal {fig=s17-rfn-horizontal width=1}
(a) $y = \frac{2x}{x^2 + 1}$: bậc của tử số thấp hơn, và đồ thị tiến gần tới trục $x$ ở cả hai đầu. (b) $y = \frac{2x^2}{x^2 + 1}$: các bậc bằng nhau, và đồ thị tiến gần tới đường thẳng nét chấm $y = 2$. (c) $y = \frac{x^3}{x^2 + 1}$: bậc của tử số cao hơn, và đồ thị ra khỏi mọi dải nằm ngang.
:::

::: example ex:rfn-horizontal-find (Đọc các bậc)
(a) $\frac{3x^2 - 1}{2x^2 + x}$: các bậc bằng nhau và bằng 2, nên tiệm cận ngang là $y = \frac32$.

(b) $\frac{5x + 1}{x^3 - 2}$: các bậc là 1 và 3, nên đường tiệm cận là $y = 0$.

(c) $\frac{x^2 + 1}{x - 3}$: các bậc là 2 và 1, nên không có tiệm cận ngang. Thay vào đó, Mục 4 tìm được một đường thẳng xiên.

(d) $\frac{(1 - 2x)^2}{(x + 1)(3 - x)}$: ta không cần nhân ra. Các hạng tử cao nhất là $(-2x)^2 = 4x^2$ và $x \cdot (-x) = -x^2$, nên đường tiệm cận là $y = \frac{4}{-1} = -4$.
:::

## Phía trên hay phía dưới đường tiệm cận

Ở phần 2, độ lệch là $f(x) - \frac ab = \frac{r(x)}{q(x)}$. Dấu của nó cho biết đồ thị nằm ở phía nào của đường tiệm cận, và các nghiệm của nó cho biết đồ thị gặp đường tiệm cận ở đâu.

::: proposition prop:rfn-side (Phía của đường tiệm cận)
Cho $f = \frac pq$ với các bậc bằng nhau, và cho $f(x) = c + \frac{r(x)}{q(x)}$ với $c = \frac ab$ và $\frac rq$ là phân thức thực sự. Khi đó đồ thị của $f$ gặp đường thẳng $y = c$ đúng tại các số $x$ thuộc tập xác định mà $r(x) = 0$. Đồ thị nằm phía trên đường thẳng tại nơi $\frac{r(x)}{q(x)} > 0$ và nằm phía dưới nó tại nơi $\frac{r(x)}{q(x)} < 0$. Nếu $r \ne 0$ thì với $|x|$ lớn, dấu này là dấu của thương các hạng tử cao nhất của $r$ và $q$.
:::

::: proof
$f(x) = c$ khi và chỉ khi $\frac{r(x)}{q(x)} = 0$, tức là khi $r(x) = 0$. Cho $r$ có bậc $k$ và hệ số cao nhất $e$. Theo @lem:pgr-tail, với $|x|$ lớn, đa thức $r(x)$ cùng dấu với $e x^k$ và $q(x)$ cùng dấu với $b x^n$. Vậy $\frac{r(x)}{q(x)}$ cùng dấu với $\frac{e x^k}{b x^n}$.
:::

::: example ex:rfn-cross (Một đồ thị cắt đường tiệm cận của nó)
Cho $f(x) = \frac{2x^2 + x}{x^2 + 1}$. Các bậc bằng nhau, và $2x^2 + x = 2(x^2 + 1) + x - 2$. Vậy
$$ f(x) = 2 + \frac{x - 2}{x^2 + 1}. $$
Đường thẳng $y = 2$ là tiệm cận ngang. Đồ thị gặp nó tại $x = 2$, nơi $f(2) = \frac{10}{5} = 2$. Với $x > 2$, độ lệch $\frac{x - 2}{x^2 + 1}$ dương, nên đồ thị nằm phía trên đường thẳng. Với $x < 2$, độ lệch âm, nên đồ thị nằm phía dưới đường thẳng, và ở rất xa bên trái nó tiến lên gần đường thẳng từ phía dưới (@fig:rfn-cross).
:::

::: figure fig:rfn-cross {fig=s17-rfn-cross width=0.7}
Đồ thị của $y = \frac{2x^2 + x}{x^2 + 1}$ và tiệm cận ngang $y = 2$ của nó, vẽ nét chấm. Đồ thị cắt đường tiệm cận tại $(2, 2)$, nằm phía trên nó ở bên phải 2, và tiến gần tới nó từ phía trên ở đầu phải và từ phía dưới ở đầu trái.
:::

::: pitfall pit:rfn-never-cross (Đồ thị có thể cắt đường tiệm cận của nó)
Đường tiệm cận không phải là một hàng rào. Định nghĩa chỉ đòi hỏi độ lệch trở nên nhỏ ở xa; nó không nói gì về phần giữa của đồ thị. Trong @ex:rfn-cross, đồ thị cắt tiệm cận ngang của nó tại $(2, 2)$. Đồ thị không thể cắt một tiệm cận đứng $x = a$, nhưng chỉ vì $a$ không thuộc tập xác định.
:::

::: check chk:rfn-horizontal
1. Tìm các tiệm cận ngang của $\frac{4x - 3}{2x + 7}$, của $\frac{x^2 - 1}{x^3 + x}$ và của $\frac{x^3}{1 - x^2}$.
2. Đồ thị của $\frac{x^2 + 3x}{x^2 + 1}$ gặp tiệm cận ngang của nó ở đâu? Với $x$ dương lớn, đồ thị nằm phía trên hay phía dưới đường tiệm cận?
3. Với những $t > 0$ nào thì nồng độ $c(t) = \frac{30t}{t + 20}$ ít nhất là 29 gam trên lít?
:::
