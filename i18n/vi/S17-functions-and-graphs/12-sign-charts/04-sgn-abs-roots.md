---
title: Giá trị tuyệt đối và căn bậc hai
source: content/S17-functions-and-graphs/12-sign-charts/04-sgn-abs-roots.md
source_hash: "742851e5"
translator: agent
reviewed_by: ""
---

Giải $\lvert 2x - 3 \rvert < x$ và $\sqrt{x + 2} > x$. Không bất phương trình nào trong hai bất phương trình này là bất phương trình đa thức hay bất phương trình phân thức. Ta có hai công cụ để giải chúng. Công cụ thứ nhất là chia trường hợp, theo dấu của biểu thức trong dấu giá trị tuyệt đối. Công cụ thứ hai là bình phương hai vế, để bỏ dấu giá trị tuyệt đối và dấu căn. Bình phương chỉ an toàn khi cả hai vế đều không âm. Trong mục này ta chứng minh khi nào việc đó là an toàn.

## Bất phương trình tương đương

::: definition def:sgn-equivalent (Bất phương trình tương đương)
Cho $D$ là một tập các số thực. Hai bất phương trình theo $x$ được gọi là các **bất phương trình tương đương** trên $D$ khi chúng có cùng tập nghiệm trong $D$: mỗi số thuộc $D$ làm một bất phương trình đúng thì cũng làm bất phương trình kia đúng.
:::

Chẳng hạn, theo @prop:ine-moves, $x + 3 > 5$ và $x > 2$ tương đương trên cả trục số. Ở Mục 3, $\frac{x}{x^2 + 1} \le \frac{1}{2}$ và $2x \le x^2 + 1$ tương đương, vì ta đã nhân với số dương $2(x^2 + 1)$. Nhưng $\frac{6}{x} > x - 1$ và $6 > x^2 - x$ không tương đương trên tập mọi $x \ne 0$: số $-1$ là một nghiệm của bất phương trình thứ hai, nhưng không phải của bất phương trình thứ nhất (@pit:sgn-multiply).

## Bình phương hai vế

::: proposition prop:sgn-square (Bình phương hai vế)
Cho $u \ge 0$ và $v \ge 0$. Khi đó $u < v$ khi và chỉ khi $u^2 < v^2$, và $u \le v$ khi và chỉ khi $u^2 \le v^2$.
:::

::: proof
Ta có $v^2 - u^2 = (v - u)(v + u)$. Trước hết giả sử $u + v > 0$. Khi đó theo @prop:sgn-product, $v^2 - u^2$ cùng dấu với $v - u$. Vậy $v - u > 0$ khi và chỉ khi $v^2 - u^2 > 0$, và $v - u \ge 0$ khi và chỉ khi $v^2 - u^2 \ge 0$. Bây giờ giả sử $u + v = 0$. Vì $u \ge 0$ và $v \ge 0$, điều này cho $u = v = 0$. Khi đó $u < v$ và $u^2 < v^2$ cùng sai, còn $u \le v$ và $u^2 \le v^2$ cùng đúng.
:::

Vậy trên một tập $D$ mà ở đó cả hai vế đều không âm, bình phương hai vế cho một bất phương trình tương đương. Vì $\lvert a \rvert^2 = a^2$, điều này áp dụng cho mọi bất phương trình giữa hai giá trị tuyệt đối: $\lvert a \rvert < \lvert b \rvert$ khi và chỉ khi $a^2 < b^2$.

::: example ex:sgn-abs-square (Hai giá trị tuyệt đối)
Giải $\lvert x - 1 \rvert < \lvert x + 3 \rvert$.

Cả hai vế đều không âm, nên theo @prop:sgn-square bất phương trình tương đương với $(x - 1)^2 < (x + 3)^2$ trên cả trục số. Bất phương trình này là $x^2 - 2x + 1 < x^2 + 6x + 9$, tức là $-8 < 8x$, nên $x > -1$. Theo @prop:abs-distance, bất phương trình nói rằng $x$ gần 1 hơn là gần $-3$. Trung điểm của 1 và $-3$ là $-1$, và những điểm gần 1 hơn nằm ở bên phải nó.
:::

::: example ex:sgn-square-non (Không phải ví dụ: một vế âm)
Ta có $-3 < 2$, nhưng $(-3)^2 = 9$ và $2^2 = 4$, nên $9 > 4$. Bình phương đã làm đổi chiều bất đẳng thức, vì có một vế âm. Vậy $u < v$ và $u^2 < v^2$ không tương đương trên cả trục số. Điều kiện $u \ge 0$ và $v \ge 0$ trong @prop:sgn-square là cần thiết.
:::

## Chia trường hợp với giá trị tuyệt đối

Khi chỉ một vế có giá trị tuyệt đối, ta có thể chia trường hợp. Theo @prop:abs-cases, $\lvert A \rvert = A$ khi $A \ge 0$, và $\lvert A \rvert = -A$ khi $A < 0$. Trong mỗi trường hợp, dấu giá trị tuyệt đối biến mất. Tập nghiệm là hợp các tập nghiệm của hai trường hợp.

::: example ex:sgn-abs-cases (Một giá trị tuyệt đối và một đường thẳng)
Giải $\lvert 2x - 3 \rvert < x$.

Trường hợp $x \ge \frac{3}{2}$. Khi đó $2x - 3 \ge 0$, và bất phương trình là $2x - 3 < x$, tức là $x < 3$. Trường hợp này cho $\frac{3}{2} \le x < 3$.

Trường hợp $x < \frac{3}{2}$. Khi đó $2x - 3 < 0$, và bất phương trình là $-(2x - 3) < x$, tức là $3 < 3x$, nên $x > 1$. Trường hợp này cho $1 < x < \frac{3}{2}$.

Tập nghiệm là hợp của hai trường hợp, $(1, 3)$. @fig:sgn-abs cho thấy đồ thị của $y = \lvert 2x - 3 \rvert$ nằm dưới đường thẳng $y = x$ đúng trên khoảng này.
:::

::: figure fig:sgn-abs {fig=s17-sgn-abs width=0.75}
Đồ thị của $y = \lvert 2x - 3 \rvert$ và đường thẳng $y = x$. Chúng gặp nhau tại $x = 1$ và $x = 3$. Giữa hai điểm này, đồ thị của hàm giá trị tuyệt đối nằm dưới đường thẳng.
:::

Ta cũng có thể giải @ex:sgn-abs-cases bằng @prop:abs-basic. Với $x > 0$, bất phương trình $\lvert 2x - 3 \rvert < x$ nói rằng $-x < 2x - 3 < x$. Với $x \le 0$ thì vô nghiệm, vì $\lvert 2x - 3 \rvert$ không bao giờ nhỏ hơn một số $x \le 0$.

## Căn bậc hai

Một căn bậc hai $\sqrt{A}$ chỉ có giá trị khi $A \ge 0$, và khi đó $\sqrt{A} \ge 0$. Vì vậy tập xác định tự nhiên của một bất phương trình chứa $\sqrt{A}$ là một phần của tập mà ở đó $A \ge 0$ (@def:dom-natural).

::: proposition prop:sgn-sqrt (Bất phương trình chứa căn bậc hai)
Cho $A$ và $B$ là các số.

1. $\sqrt{A} < B$ khi và chỉ khi $A \ge 0$, $B > 0$ và $A < B^2$.
2. $\sqrt{A} > B$ khi và chỉ khi $B < 0$ và $A \ge 0$, hoặc $B \ge 0$ và $A > B^2$.
:::

::: proof
Phần 1. Giả sử $\sqrt{A} < B$. Khi đó $\sqrt{A}$ có giá trị, nên $A \ge 0$, và $B > \sqrt{A} \ge 0$. Cả $\sqrt{A}$ và $B$ đều không âm, nên theo @prop:sgn-square, $A = (\sqrt{A})^2 < B^2$. Ngược lại, giả sử $A \ge 0$, $B > 0$ và $A < B^2$. Khi đó $(\sqrt{A})^2 < B^2$ với cả hai số đều không âm, và @prop:sgn-square cho $\sqrt{A} < B$.

Phần 2. Giả sử $\sqrt{A} > B$. Khi đó $A \ge 0$. Nếu $B < 0$, ta ở trường hợp thứ nhất. Nếu $B \ge 0$, thì cả hai vế đều không âm, và @prop:sgn-square cho $A > B^2$. Bây giờ đến chiều ngược lại. Nếu $B < 0$ và $A \ge 0$, thì $\sqrt{A} \ge 0 > B$. Nếu $B \ge 0$ và $A > B^2$, thì $A > 0$, và $B^2 < (\sqrt{A})^2$ với $B \ge 0$ và $\sqrt{A} \ge 0$. Theo @prop:sgn-square, $B < \sqrt{A}$.
:::

::: example ex:sgn-sqrt-greater (Căn nằm trên một đường thẳng)
Giải $\sqrt{x + 2} > x$.

Ta dùng phần 2 của @prop:sgn-sqrt với $A = x + 2$ và $B = x$.

Trường hợp $x < 0$. Ta cần $x + 2 \ge 0$, nên trường hợp này cho $-2 \le x < 0$.

Trường hợp $x \ge 0$. Ta cần $x + 2 > x^2$, tức là $x^2 - x - 2 < 0$, hay $(x - 2)(x + 1) < 0$. Theo @prop:dom-two-factors điều này nghĩa là $-1 < x < 2$. Kết hợp với $x \ge 0$, trường hợp này cho $0 \le x < 2$.

Tập nghiệm là hợp của hai trường hợp, $[-2, 2)$. @fig:sgn-sqrt cho thấy hai đồ thị.
:::

::: figure fig:sgn-sqrt {fig=s17-sgn-sqrt width=0.75}
Đồ thị của $y = \sqrt{x + 2}$ bắt đầu tại $(-2, 0)$ và nằm trên đường thẳng $y = x$ trên $[-2, 2)$. Chúng gặp nhau tại $(2, 2)$. Trên $[-2, -1]$ đường thẳng nằm dưới trục $x$, và phần nghiệm này bị mất nếu ta bình phương hai vế ngay từ đầu.
:::

::: example ex:sgn-sqrt-less (Căn nằm dưới một đường thẳng)
Giải $\sqrt{6 - x} < x$.

Ta dùng phần 1 của @prop:sgn-sqrt với $A = 6 - x$ và $B = x$. Ta cần $6 - x \ge 0$, nên $x \le 6$, và $x > 0$. Ta cũng cần $6 - x < x^2$, tức là $x^2 + x - 6 > 0$, hay $(x + 3)(x - 2) > 0$. Điều này nghĩa là $x < -3$ hoặc $x > 2$. Gộp cả ba điều kiện ta được $2 < x \le 6$. Để thử lại, tại $x = 6$ ta có $\sqrt{0} = 0 < 6$, là đúng.
:::

::: pitfall pit:sgn-squaring (Bình phương một vế có thể âm)
Nếu ta bình phương ngay hai vế của $\sqrt{x + 2} > x$, ta được $x + 2 > x^2$, với tập nghiệm $(-1, 2)$. Cách này làm mất các nghiệm trong $[-2, -1]$, chẳng hạn $x = -2$, tại đó $\sqrt{0} = 0 > -2$. Ở đó không được phép bình phương, vì vế phải $x$ là số âm (@ex:sgn-square-non). Cùng lỗi đó xảy ra theo chiều ngược lại khi đi từ $x^2 > 4$ tới $x > 2$, làm mất $x = -3$. Bước đúng là $\lvert x \rvert > 2$, nên $x < -2$ hoặc $x > 2$.
:::

::: check chk:sgn-abs-roots
1. Giải $\lvert x - 2 \rvert \le \lvert x + 4 \rvert$.
2. Giải $\lvert x + 1 \rvert > 2x$.
3. Giải $\sqrt{2x + 3} < x$.
:::
