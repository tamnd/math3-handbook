---
title: Nghiệm và điểm bất động
source: content/N1-calculus/06-intervals/02-int-roots-fixed-points.md
source_hash: "eacf286c"
translator: agent
reviewed_by: ""
---

Định lý giá trị trung gian biến một câu hỏi về sự tồn tại thành việc tìm hai giá trị trái dấu. Mục này dùng định lý ba lần: cho nghiệm của đa thức, cho điểm bất động của ánh xạ, và cho các dây cung nằm ngang của một đồ thị.

Một đa thức bậc chẵn có thể không có nghiệm thực, như $x^2 + 1$. Một đa thức bậc lẻ thì luôn có. Với $p(x) = x^3 - 10x^2 - 5$, các giá trị tại $0$, $1$ và $5$ đều âm, nhưng khi $x$ lớn, số hạng $x^3$ lớn hơn tổng các số hạng còn lại, nên ở đó $p(x) > 0$. Khi $x$ âm và có trị tuyệt đối lớn, $x^3$ âm và trị tuyệt đối của nó lại lớn hơn trị tuyệt đối của tổng các số hạng còn lại, nên $p(x) < 0$.

::: proposition prop:odd-degree-root (Đa thức bậc lẻ có nghiệm thực)
Cho $p(x) = c_n x^n + c_{n-1} x^{n-1} + \dots + c_0$ với $n$ lẻ và $c_n \ne 0$. Khi đó $p(c) = 0$ với một số thực $c$ nào đó.
:::

::: proof
Chia cho $c_n$ để có $c_n = 1$. Đặt $S = |c_0| + |c_1| + \dots + |c_{n-1}|$ và $M = \max(1, 2S)$. Với $|x| \ge M$,
$$ \left| \frac{c_{n-1}}{x} + \frac{c_{n-2}}{x^2} + \dots + \frac{c_0}{x^n} \right| \le \frac{|c_{n-1}| + \dots + |c_0|}{|x|} = \frac{S}{|x|} \le \frac12 , $$
vì $|x|^j \ge |x|$ khi $j \ge 1$. Khi đó $p(x) = x^n (1 + r(x))$, trong đó $r(x)$ là tổng ở vế trái, và $1 + r(x) \ge \tfrac12 > 0$. Vậy $p(M)$ cùng dấu với $M^n > 0$, và $p(-M)$ cùng dấu với $(-M)^n < 0$, vì $n$ lẻ. Đa thức $p$ liên tục theo @prop:polynomials-continuous, và @thm:intermediate-value áp dụng trên $[-M, M]$ cho một nghiệm.
:::

::: lean prop:odd-degree-root
:::

Với $x^3 - 10x^2 - 5$, chứng minh cho $S = 15$ và $M = 30$. Khi đó $p(30) = 17995 > 0$ và $p(-30) = -36005 < 0$. Cận này còn rộng: nghiệm nằm giữa 10 và 11, vì $p(10) = -5$ và $p(11) = 116$.

Điểm bất động là ứng dụng thứ hai. Một ánh xạ biến một khoảng vào chính nó làm dịch chuyển hầu hết các điểm. Câu hỏi là có điểm nào đứng yên tại chỗ hay không.

::: definition def:int-fixed-point (Điểm bất động)
Cho $f : D \to \mathbb{R}$. Một điểm $p \in D$ với $f(p) = p$ là một **điểm bất động** của $f$.
:::

::: lean def:int-fixed-point
:::

Trên đồ thị, một điểm bất động là một điểm mà tại đó đồ thị gặp đường chéo $y = x$. @fig:int-fixed-point vẽ hai ánh xạ từ $[0, 1]$ vào $[0, 1]$. Một đồ thị trong hình vuông đơn vị bắt đầu ở cạnh trái, tại hoặc phía trên đường chéo, và kết thúc ở cạnh phải, tại hoặc phía dưới đường chéo. Nếu ta vẽ nó mà không nhấc bút, nó phải gặp đường chéo.

::: figure fig:int-fixed-point {fig=n1-fixed-point-diagonal width=0.9}
Các ánh xạ liên tục từ $[0, 1]$ vào $[0, 1]$ và đường chéo $y = x$. (a) $f(x) = 0.9 - 0.8x + 0.3x^2$ bắt đầu phía trên đường chéo, kết thúc phía dưới nó, và có một điểm bất động $p \approx 0.5505$. (b) $f(x) = x - 3(x - 0.2)(x - 0.5)(x - 0.85)$ có ba điểm bất động $0.2$, $0.5$ và $0.85$.
:::

::: proposition prop:fixed-point-interval (Điểm bất động trong một khoảng)
Cho $f : [a, b] \to [a, b]$ liên tục. Khi đó $f$ có một điểm bất động.
:::

::: proof
Đặt $g(x) = f(x) - x$, đây là một hàm liên tục trên $[a, b]$. Vì $f(a) \ge a$ và $f(b) \le b$, ta có $g(a) \ge 0 \ge g(b)$. Theo @thm:intermediate-value, có một $p \in [a, b]$ với $g(p) = 0$, tức là $f(p) = p$.
:::

::: lean prop:fixed-point-interval
:::

::: example ex:int-fixed-points (Điểm bất động)
1. Cho $f(x) = (x^2 + 1)/3$ trên $[0, 1]$. Với $0 \le x \le 1$, ta có $\tfrac13 \le f(x) \le \tfrac23$, nên $f$ biến $[0, 1]$ vào chính nó, và $f$ có một điểm bất động. Phương trình $x^2 + 1 = 3x$ cho $p = (3 - \sqrt5)/2 \approx 0.382$; nghiệm còn lại $(3 + \sqrt5)/2$ không thuộc $[0, 1]$.
2. Ánh xạ $f(x) = x^2$ trên $[0, 1]$ có hai điểm bất động $0$ và $1$. Mệnh đề bảo đảm có ít nhất một điểm, chứ không phải đúng một điểm.
3. Phản ví dụ. Ánh xạ $x \mapsto x + 1$ trên $\mathbb{R}$ không có điểm bất động; $\mathbb{R}$ không phải là một khoảng đóng và bị chặn. Ánh xạ $x \mapsto x/2$ trên $(0, 1]$ không có điểm bất động; khoảng này không đóng. Ánh xạ trên $[0, 1]$ với $f(x) = 1$ khi $x < \tfrac12$ và $f(x) = 0$ khi $x \ge \tfrac12$ không có điểm bất động; nó không liên tục.
:::

Ứng dụng thứ ba là về dây cung. Một con đường trên đồi bắt đầu và kết thúc ở cùng một độ cao. Có dây cung nằm ngang nào của mặt cắt, dài bằng một nửa con đường, hay không? @fig:int-chord vẽ những dây cung như vậy cho một mặt cắt.

::: figure fig:int-chord {fig=n1-universal-chord width=0.8}
Đồ thị của $f(x) = 4x(1 - x)(0.4 + x)$ trên $[0, 1]$, với $f(0) = f(1) = 0$. Nó có một dây cung nằm ngang dài $\tfrac12$, có hai đầu nằm trên đồ thị ở cùng một độ cao, và một dây cung dài $\tfrac13$.
:::

::: proposition prop:int-half-chord (Một dây cung nằm ngang dài bằng một nửa)
Cho $f$ liên tục trên $[0, 1]$ với $f(0) = f(1)$. Khi đó có một $x \in [0, \tfrac12]$ với $f(x + \tfrac12) = f(x)$.
:::

::: proof
Đặt $g(x) = f(x + \tfrac12) - f(x)$ với $x \in [0, \tfrac12]$. Hàm này liên tục, và
$$ g(0) + g(\tfrac12) = \big(f(\tfrac12) - f(0)\big) + \big(f(1) - f(\tfrac12)\big) = f(1) - f(0) = 0 . $$
Vậy $g(0)$ và $g(\tfrac12)$ hoặc có một số bằng $0$, hoặc trái dấu. Trong cả hai trường hợp, @thm:intermediate-value cho một $x \in [0, \tfrac12]$ với $g(x) = 0$.
:::

::: lean prop:int-half-chord
:::

Cùng ý tưởng đó với $g(x) = f(x + \tfrac1n) - f(x)$ cho một dây cung dài $1/n$ với mỗi $n \ge 1$. Với những độ dài không có dạng $1/n$, khẳng định có thể sai; @exr:int-universal-chord trình bày cả hai phần.

::: pitfall pit:int-into-itself
@prop:fixed-point-interval cần một ánh xạ từ $[a, b]$ vào chính khoảng $[a, b]$ đó. Ánh xạ $f(x) = x + 1$ liên tục trên $[0, 1]$, có giá trị trong khoảng đóng $[1, 2]$, và không có điểm bất động. Chứng minh hỏng ngay từ đầu: $f(b) \le b$ là sai.
:::

::: check chk:int-roots-fixed-points
1. Tìm số $M$ trong chứng minh của @prop:odd-degree-root cho $p(x) = x^3 + 4x - 2$, và kiểm tra dấu của $p(M)$ và $p(-M)$.
2. Chứng minh rằng $f(x) = 1 - x^3$ có một điểm bất động trong $[0, 1]$, và định vị nó trong một khoảng có độ dài $\tfrac14$.
3. Vì sao @prop:fixed-point-interval không áp dụng được cho $f(x) = 2x$ trên $[0, 1]$, mặc dù $f$ có điểm bất động 0?
:::
