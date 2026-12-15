---
title: Dấu của một tích
source: content/S17-functions-and-graphs/12-sign-charts/01-sgn-chart.md
source_hash: "1b2b81bf"
translator: agent
reviewed_by: ""
---

Số $(-3) \cdot (-5) \cdot 7 \cdot (-2)$ dương hay âm? Ta không cần nhân ra mới biết. Ba trong bốn thừa số là số âm. Mỗi cặp thừa số âm cho một tích dương, nên còn thừa lại một thừa số âm, và tích là số âm. Trong mục này ta dùng quy tắc đó cho các biểu thức chứa $x$. Một nhân tử bậc nhất chỉ đổi dấu tại một điểm. Vì vậy một tích các nhân tử bậc nhất giữ nguyên dấu giữa các điểm đó, và một bảng ngắn cho biết dấu ở mọi nơi.

## Tích và thương

Mỗi số thực hoặc dương, hoặc âm, hoặc bằng 0. Ta gọi đó là dấu của nó. Dấu của 0 là 0.

::: proposition prop:sgn-product (Dấu của một tích)
Cho $a_1, a_2, \ldots, a_n$ là các số khác 0, và gọi $m$ là số các số âm trong chúng. Khi đó tích $a_1a_2\cdots a_n$ dương nếu $m$ chẵn, và âm nếu $m$ lẻ.
:::

::: proof
Theo @prop:abs-cases, $a_i = \lvert a_i \rvert$ nếu $a_i > 0$, và $a_i = -\lvert a_i \rvert$ nếu $a_i < 0$. Vậy
$$ a_1a_2\cdots a_n = (-1)^m \, \lvert a_1 \rvert \, \lvert a_2 \rvert \cdots \lvert a_n \rvert. $$
Các số $\lvert a_i \rvert$ đều dương, nên tích của chúng dương. Số $(-1)^m$ bằng 1 nếu $m$ chẵn và bằng $-1$ nếu $m$ lẻ. Vậy tích cùng dấu với $(-1)^m$.
:::

Nếu một thừa số bằng 0, thì tích bằng 0. Nếu không thừa số nào bằng 0, thì tích khác 0. Đó là tính chất tích bằng không của S15 (@thm:zp-zero-product). Một thương tuân theo cùng quy tắc như một tích.

::: proposition prop:sgn-quotient (Dấu của một thương)
Cho $a$ và $b$ là các số với $b \ne 0$. Khi đó $\frac{a}{b}$ và $ab$ cùng dấu. Nói riêng, $\frac{a}{b} > 0$ khi và chỉ khi $ab > 0$, và $\frac{a}{b} < 0$ khi và chỉ khi $ab < 0$.
:::

::: proof
Vì $b \ne 0$, số $b^2$ dương, và
$$ \frac{a}{b} = \frac{ab}{b^2}. $$
Chia cho một số dương không làm đổi chiều bất đẳng thức (@prop:ine-moves). Vậy $ab > 0$ cho $\frac{ab}{b^2} > 0$, và $ab < 0$ cho $\frac{ab}{b^2} < 0$. Nếu $ab = 0$, thì $\frac{a}{b} = 0$.
:::

Vậy để tìm dấu của một thương, ta đếm chung các thừa số âm ở tử số và ở mẫu số. Chẳng hạn, $\frac{(-2)(-7)}{(-3) \cdot 5}$ có ba thừa số âm, nên nó là số âm.

## Nhân tử bậc nhất

::: lemma lem:sgn-linear (Dấu của một nhân tử bậc nhất)
Cho các số $a \ne 0$ và $b$, và đặt $r = -\frac{b}{a}$. Khi đó $ax + b = a(x - r)$. Với $x > r$, số $ax + b$ cùng dấu với $a$. Với $x < r$, nó mang dấu ngược lại, và tại $x = r$ nó bằng 0.
:::

::: proof
Ta có $a(x - r) = ax + a \cdot \frac{b}{a} = ax + b$. Nếu $x > r$, thì $x - r > 0$, nên theo @prop:sgn-product, $a(x - r)$ cùng dấu với $a$. Nếu $x < r$, thì $x - r < 0$, và tích mang dấu ngược lại. Nếu $x = r$, thì $x - r = 0$.
:::

Chẳng hạn, $2x - 6 = 2(x - 3)$ âm khi $x < 3$ và dương khi $x > 3$. Nhưng $6 - 2x = -2(x - 3)$ dương khi $x < 3$ và âm khi $x > 3$, vì hệ số $-2$ của nó là số âm. @fig:sgn-factors cho thấy hai đường thẳng này.

::: figure fig:sgn-factors {fig=s17-sgn-factors width=0.8}
Các đường thẳng $y = 2x - 6$ và $y = 6 - 2x$. Cả hai cắt trục $x$ tại 3. Đường thứ nhất nằm dưới trục ở bên trái 3 và nằm trên trục ở bên phải. Đường thứ hai thì ngược lại.
:::

## Dấu không đổi giữa các nghiệm

Định lý sau là nền tảng của cả chương. Các nghiệm trong định lý có thể trùng nhau.

::: theorem thm:sgn-constant (Một tích giữ nguyên dấu giữa các nghiệm)
Cho
$$ f(x) = c(x - r_1)(x - r_2)\cdots(x - r_n), $$
trong đó $c \ne 0$ và $r_1 \le r_2 \le \cdots \le r_n$. Đặt $r_0 = -\infty$ và $r_{n+1} = \infty$. Khi đó với mỗi $k$ từ 0 đến $n$, tại mọi điểm của khoảng $(r_k, r_{k+1})$, số $f(x)$ cùng dấu với $(-1)^{n-k}c$. Nói riêng, $f(x)$ cùng dấu với $c$ trên $(r_n, \infty)$.
:::

::: proof
Lấy $x$ là một số thuộc $(r_k, r_{k+1})$, tức là $r_k < x < r_{k+1}$. Với $i \le k$ ta có $r_i \le r_k < x$, nên $x - r_i > 0$. Với $i \ge k + 1$ ta có $x < r_{k+1} \le r_i$, nên $x - r_i < 0$. Vậy có đúng $n - k$ thừa số trong $x - r_1, \ldots, x - r_n$ là số âm, và không thừa số nào bằng 0. Theo @prop:sgn-product, tích của chúng cùng dấu với $(-1)^{n-k}$. Khi đó $f(x)$, là tích này nhân với $c$, cùng dấu với $(-1)^{n-k}c$. Với $k = n$ số mũ bằng 0, và dấu là dấu của $c$.
:::

Nếu hai nghiệm bằng nhau, chẳng hạn $r_k = r_{k+1}$, thì khoảng $(r_k, r_{k+1})$ là rỗng, và định lý không nói gì về nó. Mục 2 xét những nghiệm lặp lại như vậy.

::: corollary cor:sgn-alternate (Dấu đan xen tại các nghiệm đơn)
Nếu các nghiệm trong @thm:sgn-constant đôi một khác nhau, $r_1 < r_2 < \cdots < r_n$, thì $f$ cùng dấu với $c$ trên $(r_n, \infty)$, và dấu của nó đổi tại mỗi nghiệm.
:::

::: proof
Khi đi từ khoảng $(r_k, r_{k+1})$ sang khoảng $(r_{k-1}, r_k)$ ở bên trái nó, số mũ $n - k$ tăng thêm 1. Vậy dấu của $(-1)^{n-k}c$ thay đổi.
:::

Vậy để biết dấu của một tích các nhân tử bậc nhất, ta không cần thử một giá trị nào cả. Dấu trên mỗi khoảng có được nhờ đếm các nhân tử.

## Bảng xét dấu

::: definition def:sgn-chart (Bảng xét dấu)
Cho một biểu thức là tích hoặc thương của những nhân tử mà ta biết dấu. Một **bảng xét dấu** của biểu thức là một bảng. Hàng trên cùng liệt kê, theo thứ tự tăng dần, các điểm mà tại đó một nhân tử bằng 0, cùng các khoảng mở giữa những điểm này. Mỗi hàng tiếp theo cho dấu của một nhân tử trên mỗi khoảng và tại mỗi điểm. Hàng cuối cùng cho dấu của cả biểu thức.
:::

Tại một điểm mà một nhân tử của mẫu số bằng 0, hàng cuối ghi “không xác định”, vì biểu thức không có giá trị ở đó. Để giải một bất phương trình, ta đọc bảng: nghiệm của $f(x) > 0$ là các khoảng có dấu $+$ ở hàng cuối, còn nghiệm của $f(x) \ge 0$ gồm thêm các điểm có 0.

::: example ex:sgn-chart-cubic (Bảng xét dấu của bài toán mở đầu)
Giải $(x + 2)(x - 1)(x - 3) > 0$ và $(x + 2)(x - 1)(x - 3) \le 0$.

Các nhân tử bằng 0 tại $-2$, 1 và 3. Theo @lem:sgn-linear, mỗi nhân tử âm ở bên trái nghiệm của nó và dương ở bên phải. @fig:sgn-chart cho thấy bảng xét dấu. Hàng cuối có các dấu $-$, $+$, $-$, $+$ từ trái sang phải, đúng như @cor:sgn-alternate nói. Vậy tập nghiệm của bất phương trình thứ nhất là
$$ (-2, 1) \cup (3, \infty). $$
Bất phương trình thứ hai đòi dấu $-$ hoặc 0, nên tập nghiệm của nó là $(-\infty, -2] \cup [1, 3]$. Các nghiệm của đa thức thuộc tập này, vì $\le$ cho phép giá trị 0.
:::

::: figure fig:sgn-chart {fig=s17-sgn-chart width=0.85}
Bảng xét dấu của $(x + 2)(x - 1)(x - 3)$. Các đường nét đứt nằm tại các nghiệm $-2$, 1 và 3. Mỗi hàng cho dấu của một nhân tử. Ở hàng cuối, mỗi khoảng có $+$ hoặc $-$, và mỗi nghiệm có 0.
:::

::: example ex:sgn-chart-constant (Một hằng số âm)
Giải $-2x(x + 1)(x - 4) \ge 0$.

Các nghiệm là $-1$, 0 và 4, và hằng số là $c = -2$. Đây là bảng xét dấu.

| | $(-\infty, -1)$ | $-1$ | $(-1, 0)$ | $0$ | $(0, 4)$ | $4$ | $(4, \infty)$ |
|---|---|---|---|---|---|---|---|
| $-2$ | $-$ | $-$ | $-$ | $-$ | $-$ | $-$ | $-$ |
| $x$ | $-$ | $-$ | $-$ | $0$ | $+$ | $+$ | $+$ |
| $x + 1$ | $-$ | $0$ | $+$ | $+$ | $+$ | $+$ | $+$ |
| $x - 4$ | $-$ | $-$ | $-$ | $-$ | $-$ | $0$ | $+$ |
| tích | $+$ | $0$ | $-$ | $0$ | $+$ | $0$ | $-$ |

Trên $(4, \infty)$ dấu là dấu của $c$, tức là $-$, và các dấu đan xen khi đi sang trái. Tập nghiệm là $(-\infty, -1] \cup [0, 4]$. Để thử lại, tại $x = 1$ giá trị là $-2 \cdot 1 \cdot 2 \cdot (-3) = 12 > 0$.
:::

::: example ex:sgn-chart-sum (Không phải ví dụ: một tổng không phải là một tích)
Cho $g(x) = x(x - 2) + 1$. Một bảng xét dấu của các nhân tử $x$ và $x - 2$ cho dấu của $x(x - 2)$: nó âm trên $(0, 2)$. Nhưng bảng không nói gì về $g$, vì $g$ là một tổng chứ không phải một tích. Thật ra $g(1) = -1 + 1 = 0$, và
$$ g(x) = x^2 - 2x + 1 = (x - 1)^2 \ge 0 $$
với mọi $x$. Trước khi lập bảng xét dấu, ta phải viết cả biểu thức thành một tích hoặc một thương.
:::

::: pitfall pit:sgn-reversed-factor (Nhân tử dạng $r - x$)
Trong bảng xét dấu của $(3 - x)(x + 2)$, một lỗi thường gặp là ghi $-$ ở bên trái 3 và $+$ ở bên phải 3 trong hàng của $3 - x$, giống như với $x - 3$. Nhưng $3 - x$ dương khi $x < 3$ và âm khi $x > 3$, như trong @fig:sgn-factors. Hãy dùng @lem:sgn-linear với $a = -1$. Hoặc viết $3 - x = -(x - 3)$, rồi chuyển dấu trừ vào hằng số: $(3 - x)(x + 2) = -(x - 3)(x + 2)$. Khi đó dấu trên $(3, \infty)$ là dấu của $-1$.
:::

::: check chk:sgn-chart
1. Không tính toán, hãy tìm dấu của $\frac{(-2)^3 \cdot 5 \cdot (-4)}{-7}$.
2. Lập bảng xét dấu của $(x + 3)(x - 2)(x - 5)$, và giải $(x + 3)(x - 2)(x - 5) < 0$.
3. Giải $x(5 - x) \ge 0$.
:::
