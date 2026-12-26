---
title: Các loại điểm gián đoạn
source: content/N1-calculus/05-continuity/05-cont-discontinuities.md
source_hash: "a46a7720"
translator: agent
reviewed_by: ""
---

Một bãi đỗ xe thu 2 euro cho mỗi giờ đã bắt đầu. Đỗ $t$ giờ tốn $f(t) = 2\lceil t \rceil$ euro với $t > 0$: 2 euro với $t = 1$, nhưng 4 euro với $t = 1.01$. Đồ thị là một bậc thang, và tại mỗi giờ tròn, giá nhảy lên 2. Hàm có các giới hạn một phía tại $t = 1$, cụ thể là 2 từ bên trái và 4 từ bên phải, và chúng khác nhau. Đây là cách thường gặp nhất để một hàm không liên tục, và là trường hợp đầu tiên trong ba trường hợp của @fig:cont-failures ở đầu chương.

::: definition def:jump-discontinuity (Gián đoạn bước nhảy)
Cho $f$ xác định trên một khoảng quanh $a$. Nếu cả hai giới hạn một phía $f(a^-) = \lim_{x \to a^-} f(x)$ và $f(a^+) = \lim_{x \to a^+} f(x)$ tồn tại và khác nhau thì $f$ có một **gián đoạn bước nhảy** tại $a$, và số $f(a^+) - f(a^-)$ là bước nhảy của $f$ tại $a$.
:::

::: lean def:jump-discontinuity
:::

::: definition def:cont-removable (Gián đoạn bỏ được)
Nếu $\lim_{x \to a} f(x) = L$ tồn tại nhưng $f(a) \ne L$ thì $f$ có một **gián đoạn bỏ được** tại $a$.
:::

::: lean def:cont-removable
:::

Cái tên nói lên điều ta làm được: đổi giá trị duy nhất $f(a)$ thành $L$, và hàm mới liên tục tại $a$. Tương tự, một hàm không xác định tại $a$ nhưng có giới hạn tại đó có thể được mở rộng thành một hàm liên tục tại $a$. Hàm $(x^2 - 1)/(x - 1)$ trở thành $x + 1$, với giá trị 2 tại 1. Không thể bỏ một bước nhảy theo cách này: không có giá trị nào tại $a$ gần cả $f(a^-)$ lẫn $f(a^+)$.

Mọi điểm gián đoạn khác đều có ít nhất một giới hạn một phía không tồn tại. Một điểm gián đoạn như vậy đôi khi được gọi là gián đoạn cốt yếu. Nó xảy ra khi hàm tăng không bị chặn, như $1/x$ gần 0 với giá trị bất kỳ tại 0, hoặc khi hàm dao động, như $\sin(1/x)$ trong @fig:cont-failures (c).

::: example ex:cont-classify (Phân loại điểm gián đoạn)
1. Hàm phần nguyên $\lfloor x \rfloor$, số nguyên lớn nhất $\le x$ (@def:reals-integer-part), liên tục tại mọi $a$ không phải số nguyên: trên khoảng $(\lfloor a \rfloor, \lfloor a \rfloor + 1)$ nó là hằng số. Tại một số nguyên $n$, nó có $f(n^-) = n - 1$ và $f(n^+) = n = f(n)$, một bước nhảy bằng 1.
2. Cho $f(x) = x^2$ với $x \ne 1$ và $f(1) = 2$. Giới hạn tại 1 bằng 1, và điểm gián đoạn là bỏ được, như trong @fig:cont-failures (b).
3. Hàm dấu, bằng $-1$ với $x < 0$, bằng $0$ tại 0 và bằng $1$ với $x > 0$, có một bước nhảy bằng 2 tại 0. Không có cách chọn giá trị tại 0 nào làm nó liên tục.
4. Cho $f(x) = 1/x$ với $x \ne 0$ và $f(0) = 0$. Khi đó $f(x) \to \infty$ khi $x \to 0^+$, nên giới hạn bên phải không tồn tại, và điểm gián đoạn là cốt yếu.
:::

Với một hàm tăng, chỉ loại thứ nhất có thể xảy ra. Một hàm tăng không thể dao động, và gần $a$ nó bị chặn bởi các giá trị của nó tại những điểm ở hai phía của $a$. Vậy nó có các giới hạn một phía, giống như một dãy đơn điệu bị chặn có giới hạn (@thm:monotone-convergence).

::: proposition prop:cont-monotone-one-sided (Giới hạn một phía của hàm đơn điệu)
Cho $f$ tăng trên một khoảng mở $I$, nghĩa là $f(x) \le f(y)$ mỗi khi $x < y$ trong $I$, và cho $a \in I$. Khi đó cả hai giới hạn một phía tồn tại, và
$$ f(a^-) = \sup\{f(x) : x \in I,\ x < a\} \le f(a) \le \inf\{f(x) : x \in I,\ x > a\} = f(a^+) . $$
Vậy $f$ hoặc liên tục tại $a$, hoặc có một gián đoạn bước nhảy tại $a$ với bước nhảy $f(a^+) - f(a^-) > 0$.
:::

::: proof
Tập $\{f(x) : x < a\}$ khác rỗng và bị chặn trên bởi $f(a)$, nên nó có cận trên đúng $s \le f(a)$ (@def:reals-supremum). Cho $\varepsilon > 0$. Vì $s - \varepsilon$ không phải là một cận trên nên có một $c < a$ trong $I$ với $f(c) > s - \varepsilon$. Với mỗi $x$ mà $c < x < a$, vì hàm tăng nên $s - \varepsilon < f(c) \le f(x) \le s$. Với $\delta = a - c$, điều này chứng minh $\lim_{x \to a^-} f(x) = s$. Giới hạn bên phải là cận dưới đúng, theo cùng lập luận với thứ tự đảo ngược. Nếu hai giới hạn một phía bằng nhau thì cả hai đều bằng $f(a)$, vì $f(a)$ nằm giữa chúng, và @prop:cont-two-sides cho tính liên tục tại $a$. Nếu không thì có một bước nhảy.
:::

::: lean prop:cont-monotone-one-sided
:::

Một hàm giảm có cùng tính chất, vì $-f$ là hàm tăng. Một hàm tăng vẫn có thể có nhiều bước nhảy: $\lfloor x \rfloor$ có một bước nhảy tại mỗi số nguyên, và @exr:cont-jumps-at-rationals dựng một hàm có bước nhảy tại mỗi số hữu tỉ. Nhưng nó không thể có nhiều hơn đếm được bước nhảy.

::: proposition prop:monotone-discontinuities-countable (Hàm đơn điệu có không quá đếm được điểm gián đoạn)
Một hàm đơn điệu trên một khoảng mở $I$ có nhiều nhất đếm được điểm gián đoạn.
:::

::: proof
Cho $f$ tăng; với $f$ giảm, dùng $-f$. Theo @prop:cont-monotone-one-sided, mỗi điểm gián đoạn $a$ là một bước nhảy, nên khoảng mở $J_a = (f(a^-), f(a^+))$ khác rỗng. Theo @thm:reals-rationals-dense, ta chọn được một số hữu tỉ $r(a)$ trong $J_a$. Với hai điểm gián đoạn $a < b$, lấy một điểm $c$ với $a < c < b$; khi đó
$$ f(a^+) \le f(c) \le f(b^-) , $$
nên mọi điểm của $J_a$ đều nhỏ hơn mọi điểm của $J_b$. Các khoảng này rời nhau, và do đó $r(a) \ne r(b)$. Ánh xạ $a \mapsto r(a)$ là một đơn ánh từ tập các điểm gián đoạn vào $\mathbb{Q}$. Tập các số hữu tỉ đếm được (Chương 10 của F1), và do đó tập các điểm gián đoạn đếm được.
:::

::: lean prop:monotone-discontinuities-countable
:::

Chứng minh không liệt kê các điểm gián đoạn, mà chỉ cho một đơn ánh vào $\mathbb{Q}$. @exr:cont-monotone-jumps cho một chứng minh thứ hai bằng cách đếm các bước nhảy lớn.

::: pitfall pit:cont-jump-needs-both-limits
Một hàm gián đoạn tại $a$ không phải lúc nào cũng có bước nhảy tại đó. Từ “bước nhảy” đòi hỏi cả hai giới hạn một phía tồn tại. Hàm $\sin(1/x)$, với giá trị bất kỳ tại 0, không có bước nhảy tại 0, và $1/x$ cũng vậy. Mệnh đề về hàm đơn điệu có ích chính vì nó loại trừ các trường hợp này.
:::

::: check chk:cont-discontinuities
1. Phân loại điểm gián đoạn tại 0 của $f(x) = x/|x|$ với $f(0) = 0$, và của $g(x) = x^2/|x|$ với $g(0) = 1$.
2. Với $f(x) = \lfloor 2x \rfloor$, hãy liệt kê các điểm gián đoạn trong $[0, 2]$ và các bước nhảy tại đó.
3. Một hàm tăng trên $(0, 1)$ có thể có gián đoạn bỏ được không? Hãy dùng @prop:cont-monotone-one-sided.
:::
