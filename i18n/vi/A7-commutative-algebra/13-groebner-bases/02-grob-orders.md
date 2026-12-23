---
title: "Thứ tự đơn thức"
source: content/A7-commutative-algebra/13-groebner-bases/02-grob-orders.md
source_hash: "cf6a1df3"
translator: agent
reviewed_by: ""
---

Phép chia cần biết hạng tử nào đứng trước. Với nhiều biến, ta có quyền chọn.

::: definition def:grob-monomial-order (Thứ tự đơn thức)
Một **thứ tự đơn thức** trên $P$ là một thứ tự toàn phần trên các đơn thức của $P$ có hai tính chất sau.

1. Nếu $x^\alpha > x^\beta$, thì $x^\alpha x^\gamma > x^\beta x^\gamma$ với mọi đơn thức $x^\gamma$.
2. Ta có $x^\alpha \ge 1$ với mọi đơn thức $x^\alpha$.
:::

::: lean def:grob-monomial-order
:::

Nếu $x^\beta$ chia hết $x^\alpha$, thì $x^\alpha \ge x^\beta$: hãy nhân $x^{\alpha - \beta} \ge 1$ với $x^\beta$. Với $n = 1$ chỉ có một thứ tự đơn thức, $1 < x < x^2 < \cdots$. Với $n \ge 2$ ta dùng ba thứ tự. Cho $\alpha \ne \beta$, và gọi $|\alpha| = \alpha_1 + \dots + \alpha_n$ là bậc của $x^\alpha$.

- *Thứ tự từ điển* (lex): $x^\alpha > x^\beta$ khi thành phần khác không đầu tiên của $\alpha - \beta$ là số dương. Đây là thứ tự của A4, Chương 11.
- *Thứ tự từ điển phân bậc* (grlex): $x^\alpha > x^\beta$ khi $|\alpha| > |\beta|$, hoặc $|\alpha| = |\beta|$ và $x^\alpha > x^\beta$ theo lex.
- *Thứ tự từ điển ngược phân bậc* (grevlex): $x^\alpha > x^\beta$ khi $|\alpha| > |\beta|$, hoặc $|\alpha| = |\beta|$ và thành phần khác không cuối cùng của $\alpha - \beta$ là số âm.

Mỗi quy tắc chỉ dựa vào $\alpha - \beta$ và dấu của một số, và dấu này đổi theo dấu của $\alpha - \beta$. Quan hệ này có tính bắc cầu, vì tập các $\alpha - \beta$ với $x^\alpha > x^\beta$ đóng với phép cộng. Để thấy điều này với lex, lấy $u$ và $v$ trong tập đó. Thành phần khác không đầu tiên của $u + v$ ở vị trí nhỏ hơn trong hai vị trí mà $u$ và $v$ có thành phần như vậy, và nó dương. Với grlex và grevlex, các bậc cộng lại. Nếu cả hai bậc bằng $0$, grlex trở về trường hợp của lex. Trong grevlex, khi ấy thành phần khác không cuối cùng của $u + v$ ở vị trí lớn hơn trong hai vị trí, và nó âm. Tính chất 1 đúng vì $\gamma$ triệt tiêu, và tính chất 2 đúng vì $\alpha - 0$ không có thành phần âm. Trong cả ba thứ tự, $x_1 > x_2 > \dots > x_n$.

Theo lex, $x > y^{100}$. Một thứ tự phân bậc so sánh bậc trước, nên theo thứ tự ấy $y^{100} > x$. Với hai biến, grlex và grevlex trùng nhau: khi hai bậc bằng nhau, các thành phần của $\alpha - \beta$ là $a, -a$, và cả hai quy tắc đều hỏi xem $a > 0$ hay không. Từ ba biến trở lên, chúng khác nhau. Theo grlex, $xz > y^2$, vì $xz$ có lũy thừa của $x$ lớn hơn. Theo grevlex, $y^2 > xz$, vì $y^2$ có lũy thừa của $z$ nhỏ hơn. @fig:grob-orders cho thấy điều này.

::: figure fig:grob-orders {fig=a7-grob-orders width=0.95}
Đơn thức $x^ay^b$ được vẽ tại $(a, b)$ trong (a) và (b), và các số đếm từ đơn thức nhỏ nhất trở lên. (a) Lex trên mười đơn thức có bậc không quá $3$ theo $x$ và $y$. (b) Grlex trên cùng các đơn thức ấy, ở đó nó trùng với grevlex. (c) và (d) Sáu đơn thức bậc $2$ theo $x, y, z$, theo grlex và theo grevlex. Màu nhấn đánh dấu $xz$ và $y^2$, hai đơn thức đổi chỗ cho nhau.
:::

::: proposition prop:grob-well-ordered (Một thứ tự đơn thức là một thứ tự tốt)
Cố định một thứ tự đơn thức trên $P$. Mọi tập khác rỗng các đơn thức đều có một phần tử nhỏ nhất. Vậy không có dãy vô hạn $x^{\alpha(1)} > x^{\alpha(2)} > \cdots$ nào.
:::

::: proof
Cho $M$ là một tập khác rỗng các đơn thức. Theo bổ đề Dickson (A4, @thm:noeth-dickson), có hữu hạn phần tử $m_1, \dots, m_s$ của $M$ sinh ra iđêan $(M)$. Mọi $m \in M$ là bội của một $m_i$ nào đó (A4, @lem:noeth-monomial-membership), nên $m \ge m_i$. Do đó phần tử nhỏ nhất trong $m_1, \dots, m_s$ là phần tử nhỏ nhất của $M$. Một dãy giảm vô hạn sẽ là một tập không có phần tử nhỏ nhất.
:::

::: lean prop:grob-well-ordered
:::

Theo lex trên $k[x, y]$, có vô hạn đơn thức nhỏ hơn $x$, đó là mọi lũy thừa của $y$. Mệnh đề vẫn nói rằng mọi dãy giảm đều dừng, nhưng nó không cho cận nào cho số bước. Tính chất 2 là cần thiết: nếu $1 > x$, thì $1 > x > x^2 > \cdots$ không bao giờ kết thúc.

## Hạng tử cao nhất

::: definition def:grob-leading-term (Hạng tử cao nhất)
Cố định một thứ tự đơn thức, và cho $f \in P$ khác không. **Hạng tử cao nhất của đa thức** $f$ là hạng tử của nó có đơn thức lớn nhất. Ta viết nó là $\mathrm{LT}(f) = \mathrm{LC}(f)\,\mathrm{LM}(f)$, trong đó *đơn thức cao nhất* $\mathrm{LM}(f)$ có hệ số $1$ và *hệ số cao nhất* $\mathrm{LC}(f) \in k$ khác không.
:::

::: lean def:grob-leading-term
:::

Vậy $\mathrm{LT}(f)$ bao gồm cả hệ số. Đa thức không thì không có hạng tử cao nhất. Với $f = 2xz - 3y^2$, hạng tử cao nhất là $2xz$ theo lex và grlex, và là $-3y^2$ theo grevlex.

Với $f, g$ khác không, tính chất 1 cho $\mathrm{LT}(fg) = \mathrm{LT}(f)\,\mathrm{LT}(g)$: tích của hai đơn thức lớn nhất lớn hơn mọi tích khác. Nếu $f + g \ne 0$, thì $\mathrm{LM}(f + g)$ không vượt quá đơn thức lớn hơn trong $\mathrm{LM}(f)$ và $\mathrm{LM}(g)$. Nó nhỏ hơn thực sự đúng khi các hạng tử cao nhất triệt tiêu nhau.

::: definition def:grob-initial-ideal (Iđêan khởi đầu)
Cố định một thứ tự đơn thức, và cho $I$ là một iđêan của $P$. **Iđêan khởi đầu** $\operatorname{in}(I)$ là iđêan đơn thức sinh bởi các đơn thức $\mathrm{LM}(f)$ với $f \in I$ khác không.
:::

::: lean def:grob-initial-ideal
:::

A4 viết $\mathrm{LM}(I)$ cho iđêan khởi đầu theo lex. Iđêan khởi đầu phụ thuộc vào thứ tự. Ta có $\operatorname{in}((0)) = (0)$, và $\operatorname{in}(I) = P$ đúng khi $I = P$. Mọi đơn thức $m \in \operatorname{in}(I)$ là đơn thức cao nhất của một phần tử của $I$. Thật vậy, có một $\mathrm{LM}(f)$ chia hết $m$, và $m = \mathrm{LM}((m/\mathrm{LM}(f))\, f)$.

Các đơn thức cao nhất của các phần tử sinh không nhất thiết sinh ra $\operatorname{in}(I)$. Với $I = (xy - 1, y^2 - 1)$, đơn thức $x$ nằm trong $\operatorname{in}(I)$ theo @eq:grob-hidden, nhưng không nằm trong $(xy, y^2)$.

::: check chk:grob-orders
1. Viết $x^3$, $xyz$, $y^4$, $xz^2$, $y^2z$ từ lớn nhất đến nhỏ nhất theo lex, grlex và grevlex.
2. Tìm $\mathrm{LT}(f)$ với $f = 3x^2z^2 - 5xy^3 + 7x^3$ theo ba thứ tự.
3. Trên các đơn thức của $k[x, y]$, gọi $x^\alpha$ là lớn hơn $x^\beta$ khi bậc của nó nhỏ hơn, và dùng lex để quyết định khi hai bậc bằng nhau. Tính chất nào của @def:grob-monomial-order không đúng?
:::
