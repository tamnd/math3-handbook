---
title: Các phép toán trên giới hạn
source: content/N1-calculus/05-continuity/03-cont-limit-algebra.md
source_hash: "33edcb37"
translator: agent
reviewed_by: ""
---

Ở phổ thông, ta tính $\lim_{x \to 2} (x^2 + 3x)$ là $4 + 6 = 10$, bằng cách lấy giới hạn của từng phần. Nếu chứng minh từ đầu bằng định nghĩa, ta sẽ cần một $\delta$ mới cho mỗi công thức mới. Các quy tắc của mục này làm việc đó một lần cho tất cả. Chúng là các quy tắc cho dãy của Chương 2 (@thm:limit-algebra), được chuyển sang hàm số nhờ tiêu chuẩn dãy.

::: proposition prop:cont-limit-algebra (Giới hạn của tổng, tích và thương)
Cho $f$ và $g$ là các hàm trên $D$, cho $a$ như trong @def:function-limit, và giả sử $\lim_{x \to a} f(x) = L$ và $\lim_{x \to a} g(x) = M$. Khi đó:

1. $\lim_{x \to a} \big(f(x) + g(x)\big) = L + M$ và $\lim_{x \to a} c f(x) = cL$ với mỗi số $c$;
2. $\lim_{x \to a} f(x) g(x) = LM$;
3. nếu $M \ne 0$ thì $\lim_{x \to a} f(x)/g(x) = L/M$, trong đó $f/g$ xác định trên tập các $x \in D$ mà $g(x) \ne 0$.
:::

::: proof
Cho $(x_n)$ là một dãy trong $D$ với $x_n \ne a$ và $x_n \to a$. Theo @thm:sequential-criterion, $f(x_n) \to L$ và $g(x_n) \to M$. Theo @thm:limit-algebra, $f(x_n) + g(x_n) \to L + M$, $c f(x_n) \to cL$ và $f(x_n) g(x_n) \to LM$. Điều này đúng với mọi dãy như vậy, nên @thm:sequential-criterion theo chiều ngược lại cho phần 1 và phần 2.

Với phần 3, trước hết ta kiểm tra rằng thương có các điểm gần $a$. Lấy $\varepsilon = |M|/2$ trong giới hạn của $g$: có một $\delta_0 > 0$ sao cho $|g(x) - M| < |M|/2$, và do đó $|g(x)| > |M|/2 > 0$, với $x \in D$ mà $0 < |x - a| < \delta_0$. Vậy $g(x) \ne 0$ tại mọi điểm của $D$ gần $a$, và $a$ thỏa mãn điều kiện của @def:function-limit đối với miền xác định của $f/g$. Bây giờ cho $(x_n)$ là một dãy trong miền này với $x_n \ne a$ và $x_n \to a$. Khi đó $g(x_n) \to M \ne 0$, và @thm:limit-algebra cho $f(x_n)/g(x_n) \to L/M$.
:::

::: lean prop:cont-limit-algebra
:::

Các quy tắc này áp dụng cho giới hạn một phía và giới hạn tại vô cùng với cùng chứng minh, theo @rem:cont-sequential-variants. Định lý kẹp cũng chuyển sang theo cùng cách đó.

::: proposition prop:cont-squeeze (Định lý kẹp cho hàm số)
Cho $f$, $g$ và $h$ là các hàm trên $D$ với $f(x) \le g(x) \le h(x)$ với mọi $x \in D$ gần $a$, $x \ne a$. Nếu $\lim_{x \to a} f(x) = \lim_{x \to a} h(x) = L$ thì $\lim_{x \to a} g(x) = L$.
:::

::: proof
Với một dãy $x_n \to a$ trong $D$ có $x_n \ne a$, các số hạng $x_n$ ở gần $a$ khi $n$ lớn, nên $f(x_n) \le g(x_n) \le h(x_n)$ khi $n$ lớn. Cả hai dãy ở hai bên đều dần tới $L$, và @thm:squeeze cho $g(x_n) \to L$. Sau đó @thm:sequential-criterion cho giới hạn của $g$.
:::

::: lean prop:cont-squeeze
:::

Theo cùng cách đó, @prop:limit-preserves-le cho ta: nếu $f(x) \le g(x)$ với $x$ gần $a$ và cả hai giới hạn tồn tại thì $\lim_{x \to a} f(x) \le \lim_{x \to a} g(x)$.

::: example ex:cont-limit-algebra (Tính giới hạn bằng các quy tắc)
1. Một đa thức. Từ $\lim_{x \to a} x = a$ (lấy $\delta = \varepsilon$) và $\lim_{x \to a} c = c$, quy tắc tích cho $\lim_{x \to a} x^2 = a^2$, rồi $\lim_{x \to a} x^k = a^k$ với mọi $k$ bằng quy nạp. Sau đó quy tắc tổng cho $\lim_{x \to a} p(x) = p(a)$ với mọi đa thức $p$. Chẳng hạn $\lim_{x \to 2} (x^2 + 3x) = 10$.
2. Một thương dạng $0/0$. Với $\lim_{x \to 2} \dfrac{x^3 - 8}{x - 2}$, quy tắc thương không áp dụng được, vì mẫu dần tới 0. Với $x \ne 2$, ta rút gọn được: $\dfrac{x^3 - 8}{x - 2} = x^2 + 2x + 4$, và giới hạn của đa thức này là $4 + 4 + 4 = 12$. Dạng đã rút gọn có cùng giá trị tại mọi $x \ne 2$, nên có cùng giới hạn.
3. Một căn thức dạng $0/0$. Với $x > -1$, $x \ne 0$, nhân cả tử và mẫu với $\sqrt{1 + x} + 1$:
$$ \frac{\sqrt{1 + x} - 1}{x} = \frac{(1 + x) - 1}{x\left(\sqrt{1 + x} + 1\right)} = \frac{1}{\sqrt{1 + x} + 1} . $$
Dạng cuối dần tới $\tfrac12$, khi ta đã biết $\sqrt{1 + x} \to 1$ khi $x \to 0$ (@ex:cont-sqrt ở dưới).
4. Một giới hạn tại vô cùng. Với $x \ne 0$,
$$ \frac{3x^2 + x}{x^2 + 5} = \frac{3 + 1/x}{1 + 5/x^2} , $$
và $1/x \to 0$ khi $x \to \infty$. Các quy tắc cho giới hạn $3/1 = 3$.
5. Một phép kẹp. Với hàm Dirichlet $D$ của @ex:cont-sequential-no-limit, hàm $x D(x)$ bằng $x$ tại $x$ hữu tỉ và bằng 0 tại $x$ vô tỉ. Vì $-|x| \le x D(x) \le |x|$ và $|x| \to 0$ khi $x \to 0$ nên @prop:cont-squeeze cho $\lim_{x \to 0} x D(x) = 0$, mặc dù bản thân $D$ không có giới hạn tại 0.
:::

Máy tính cho một góc nhìn khác về ví dụ 3. Trong số học `float64`, công thức $(\sqrt{1 + x} - 1)/x$ cho $0.49999987\dots$ với $x = 10^{-6}$, nhưng với $x = 10^{-12}$ nó cho $0.50004\dots$, và với $x = 10^{-16}$ nó cho 0. Nguyên nhân là hiện tượng triệt tiêu: $\sqrt{1 + x}$ và 1 trùng nhau ở gần hết các chữ số, và phép trừ chỉ để lại sai số làm tròn. Dạng $1/(\sqrt{1 + x} + 1)$ không có phép trừ và cho $0.5$ với độ chính xác đầy đủ. Giới hạn là một khẳng định về các số chính xác, và @exr:cont-cancellation tìm hiểu thêm điều này.

::: pitfall pit:cont-limit-rules-need-limits
Các quy tắc cần giới hạn của từng phần tồn tại, và quy tắc thương cần $M \ne 0$. Giới hạn của một tổng có thể tồn tại khi các phần không có giới hạn: với $H$ của @ex:cont-no-limit, cả $H(x)$ lẫn $1 - H(x)$ đều không có giới hạn tại 0, nhưng tổng của chúng bằng 1. Vậy từ “$f + g$ có giới hạn”, ta không suy ra được gì về $f$ và $g$. Một thương có tử và mẫu cùng dần tới 0 có thể có giới hạn bất kỳ, hoặc không có giới hạn: hãy so sánh $x/x$, $x^2/x$ và $x/x^2$ tại 0.
:::

::: check chk:cont-limit-algebra
1. Tìm $\lim_{x \to -1} \dfrac{x^2 + 3x + 2}{x + 1}$ và $\lim_{x \to 3} \dfrac{x^2 + 1}{x - 1}$.
2. Tìm $\lim_{x \to \infty} \dfrac{2x^3 - x}{5x^3 + 4x^2}$ và $\lim_{x \to -\infty} \dfrac{x + 1}{x^2 + 1}$.
3. Hãy cho hai hàm $f$ và $g$ không có giới hạn tại 0 sao cho $f(x) g(x)$ có giới hạn tại 0.
:::
