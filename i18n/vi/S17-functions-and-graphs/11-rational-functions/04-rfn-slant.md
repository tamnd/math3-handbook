---
title: "Tiệm cận xiên"
source: content/S17-functions-and-graphs/11-rational-functions/04-rfn-slant.md
source_hash: "0e826ab1"
translator: agent
reviewed_by: ""
---

Khi tử số có bậc cao hơn mẫu số, đồ thị ra khỏi mọi dải nằm ngang. Nếu bậc cao hơn đúng 1, đồ thị vẫn tiến gần tới một đường thẳng, nhưng đường thẳng này nằm xiên. Chương 7 đã gặp điều này: đồ thị của $\frac{x^2 + 1}{x - 1}$ tiến gần tới đường thẳng $y = x + 1$ (@fig:pdiv-fraction-graphs).

## Định nghĩa

::: definition def:rfn-slant (Tiệm cận xiên)
Cho $f$ là một hàm số xác định tại mọi $x > r$, với một số $r$ nào đó, và cho $m \ne 0$ và $c$ là các số. Đường thẳng $y = mx + c$ là một tiệm cận xiên của đồ thị của $f$ ở đầu phải khi với mọi số $\varepsilon > 0$ có một số $M$ sao cho
$$ |f(x) - (mx + c)| < \varepsilon \quad \text{với mọi } x > M. $$
Ở đầu trái, định nghĩa cũng như vậy, với $x < -M$.
:::

Một **tiệm cận xiên** có cùng ý tưởng với một tiệm cận ngang, với một đường thẳng có hệ số góc $m \ne 0$ thay cho một đường thẳng nằm ngang. Độ lệch được đo theo phương thẳng đứng, từ điểm $(x, f(x))$ tới điểm $(x, mx + c)$ của đường thẳng, chứ không đo vuông góc với đường thẳng.

::: theorem thm:rfn-slant (Tiệm cận xiên từ phép chia)
Cho $f(x) = \frac{p(x)}{q(x)}$, trong đó bậc của $p$ lớn hơn bậc của $q$ một đơn vị. Cho $mx + c$ là thương và $r$ là số dư khi chia $p$ cho $q$. Khi đó $m \ne 0$, và đường thẳng $y = mx + c$ là một tiệm cận xiên của đồ thị của $f$ ở cả hai đầu. Hệ số góc $m$ là thương của các hệ số cao nhất của $p$ và $q$.
:::

::: proof
Theo @prop:pdiv-quotient-degree, thương có bậc 1 và hệ số cao nhất $m = \frac ab$, trong đó $a$ và $b$ là các hệ số cao nhất của $p$ và $q$. Vậy $m \ne 0$. Theo @prop:pdiv-fraction,
$$ f(x) - (mx + c) = \frac{r(x)}{q(x)}, $$
và $\frac rq$ là phân thức thực sự. Theo @prop:pdiv-proper-small, có các số dương $C$ và $M_0$ với $\left|\frac{r(x)}{q(x)}\right| \le \frac{C}{|x|}$ khi $|x| \ge M_0$. Cho $\varepsilon > 0$, số lớn hơn trong hai số $M_0$ và $\frac{C}{\varepsilon}$ dùng được làm $M$, ở cả hai đầu.
:::

Cũng như với tiệm cận ngang, dấu của độ lệch $\frac{r(x)}{q(x)}$ cho biết đồ thị nằm ở phía nào của đường thẳng, và các nghiệm của $r$ cho biết đồ thị gặp đường thẳng ở đâu. Chứng minh của @prop:rfn-side vẫn đúng mà không cần thay đổi gì.

::: example ex:rfn-slant-find (Tìm đường tiệm cận bằng phép chia theo cột)
Cho $f(x) = \frac{x^2 + 1}{x - 1}$. Phép chia cho $x^2 + 1 = (x - 1)(x + 1) + 2$, nên
$$ f(x) = x + 1 + \frac{2}{x - 1}. $$
Đường thẳng $x = 1$ là một tiệm cận đứng, vì tử số bằng 2 tại 1. Đường thẳng $y = x + 1$ là một tiệm cận xiên. Độ lệch $\frac{2}{x - 1}$ dương với $x > 1$ và âm với $x < 1$, nên đồ thị nằm phía trên đường thẳng xiên ở bên phải 1 và nằm phía dưới nó ở bên trái. Đồ thị không bao giờ gặp đường thẳng, vì số dư 2 không bao giờ bằng 0 (@fig:rfn-slant).
:::

::: figure fig:rfn-slant {fig=s17-rfn-slant width=1}
(a) Đồ thị của $y = \frac{x^2 + 1}{x - 1}$ với các đường tiệm cận $x = 1$ và $y = x + 1$, vẽ nét chấm. (b) Đồ thị của $y = x + \frac1x$ với các đường tiệm cận $x = 0$ và $y = x$. Điểm thấp nhất của nó trên nhánh phải là $(1, 2)$, và điểm cao nhất của nó trên nhánh trái là $(-1, -2)$.
:::

## Một đáy được tìm chính xác

Ở Chương 10, nghiệm kép đã giúp ta tìm các đỉnh và đáy của đồ thị đa thức (@prop:pgr-level-touch). Ý tưởng đó cũng dùng được cho hàm phân thức.

::: example ex:rfn-x-plus (Tổng của một số và số nghịch đảo của nó)
Cho $f(x) = x + \frac1x$ với $x \ne 0$. Nó là hàm số lẻ, có tiệm cận đứng $x = 0$, và theo @thm:rfn-slant nó có tiệm cận xiên $y = x$, vì $f(x) = \frac{x^2 + 1}{x}$. Với $x > 0$,
$$ f(x) - 2 = \frac{x^2 - 2x + 1}{x} = \frac{(x - 1)^2}{x} \ge 0, $$
và dấu bằng chỉ xảy ra tại $x = 1$. Vậy $(1, 2)$ là điểm thấp nhất của nhánh phải. Vì $f$ là hàm số lẻ, $(-1, -2)$ là điểm cao nhất của nhánh trái. Một số dương cộng với số nghịch đảo của nó thì lớn hơn hoặc bằng 2. @exr:rfn-x-plus-a dùng cùng ý tưởng này để tìm hàng rào ngắn nhất bao quanh một hình chữ nhật.
:::

## Chỉ một đường thẳng ở mỗi đầu

Một hàm số không thể tiến gần tới hai đường thẳng khác nhau ở cùng một đầu. Vậy ở mỗi đầu, đồ thị có nhiều nhất một tiệm cận ngang hoặc tiệm cận xiên.

::: proposition prop:rfn-unique-line (Đường tiệm cận là duy nhất)
Nếu các đường thẳng $y = m_1 x + c_1$ và $y = m_2 x + c_2$ đều là đường tiệm cận của đồ thị của $f$ ở đầu phải, trong đó $m_1$ và $m_2$ được phép bằng 0, thì $m_1 = m_2$ và $c_1 = c_2$. Điều tương tự đúng ở đầu trái.
:::

::: proof
Cho $\varepsilon > 0$. Với $x$ lớn hơn cả hai số $M$ của hai định nghĩa, $|f(x) - (m_1 x + c_1)| < \varepsilon$ và $|f(x) - (m_2 x + c_2)| < \varepsilon$, nên
$$ |(m_1 - m_2)x + (c_1 - c_2)| < 2\varepsilon. $$
Giả sử $m_1 \ne m_2$. Khi đó vế trái là giá trị tuyệt đối của một hàm số bậc nhất có hệ số góc khác 0, và nó lớn hơn 1 với mọi $x$ lớn. Điều này sai với $\varepsilon = \frac12$. Vậy $m_1 = m_2$, và khi đó $|c_1 - c_2| < 2\varepsilon$ với mọi $\varepsilon > 0$. Một số có giá trị tuyệt đối nhỏ hơn mọi số dương thì bằng 0, nên $c_1 = c_2$.
:::

Với $m \ge n + 2$, hoàn toàn không có đường tiệm cận nào là đường thẳng: thương $s$ có bậc $m - n \ge 2$, và thay vào đó đồ thị tiến gần tới đường cong $y = s(x)$. Chẳng hạn, $\frac{x^3 + 1}{x} = x^2 + \frac1x$, và đồ thị của nó tiến gần tới parabol $y = x^2$.

::: pitfall pit:rfn-leading-only (Các hạng tử cao nhất chỉ cho hệ số góc)
Với $x$ lớn, $\frac{x^2 + 1}{x - 1}$ gần với $\frac{x^2}{x} = x$ theo nghĩa thương của hai biểu thức gần bằng 1. Nhưng độ lệch giữa $\frac{x^2 + 1}{x - 1}$ và $x$ tiến gần tới 1, chứ không tiến gần tới 0. Tiệm cận xiên là $y = x + 1$, không phải $y = x$. Các hạng tử cao nhất cho hệ số góc; hệ số tự do của đường thẳng cần phép chia đầy đủ.
:::

::: check chk:rfn-slant
1. Tìm tiệm cận xiên của $\frac{x^2 - 3x + 1}{x - 2}$, của $\frac{2x^3 + x}{x^2 - 1}$ và của $\frac{x^3 + 1}{x^2 + x + 1}$.
2. Với $x$ dương lớn, đồ thị của $\frac{x^2 - 3x + 1}{x - 2}$ nằm phía trên hay phía dưới tiệm cận xiên của nó? Với $x$ âm lớn thì sao?
3. Giải thích vì sao đồ thị của một hàm phân thức không thể có cả tiệm cận ngang lẫn tiệm cận xiên ở cùng một đầu.
:::
