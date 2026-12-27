---
title: Tính liên tục
source: content/N1-calculus/05-continuity/04-cont-continuity.md
source_hash: "79745aa8"
translator: agent
reviewed_by: ""
---

Với một đa thức $p$, @ex:cont-limit-algebra đã tìm được $\lim_{x \to a} p(x) = p(a)$: giới hạn bằng giá trị. Với $H$ của @ex:cont-no-limit, điều này sai tại 0, và đồ thị của $H$ bị đứt tại đó. Ở phổ thông, hàm liên tục là hàm có đồ thị vẽ được mà không nhấc bút. Định nghĩa làm ý tưởng này trở nên chính xác, tại từng điểm một: khi $x$ thay đổi ít gần $a$ thì $f(x)$ thay đổi ít gần $f(a)$.

Lại lấy $f(x) = x^2$ tại $a = 1$. Để có $|x^2 - 1| < 0.01$, chỉ cần $|x - 1| < 0.0033$, theo cách chọn $\delta = \min(1, \varepsilon/3)$ của @ex:cont-limit-proofs. Đây là hình chữ nhật của @fig:cont-epsilon-delta, nhưng bây giờ tâm của hình chữ nhật là điểm $(a, f(a))$ của đồ thị, và điểm $x = a$ được phép xét.

::: definition def:continuous-at (Liên tục tại một điểm)
Cho $f : D \to \mathbb{R}$ và $a \in D$. Hàm $f$ **liên tục** tại $a$ nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ |f(x) - f(a)| < \varepsilon \quad\text{với mọi } x \in D \text{ mà } |x - a| < \delta . $$
Nếu $f$ không liên tục tại $a$ thì $f$ gián đoạn tại $a$, và $a$ là một điểm gián đoạn của $f$.
:::

::: lean def:continuous-at
:::

Định nghĩa này khác @def:function-limit ở hai chỗ: $a$ phải thuộc $D$, và $L$ là $f(a)$. Nếu $a$ là một điểm của $D$ mà có các điểm khác của $D$ gần nó tùy ý, thì hai định nghĩa trùng nhau: $f$ liên tục tại $a$ đúng khi $\lim_{x \to a} f(x) = f(a)$. Đây là dạng ta dùng nhiều nhất. Nếu gần $a$ không có điểm nào khác của $D$, như $a = 1$ trong $D = \{1, 2, 3\}$, thì một $\delta$ nhỏ chỉ để lại $x = a$, và mọi $f$ đều liên tục tại $a$.

::: definition def:continuous-on (Liên tục trên một tập)
Cho $f : D \to \mathbb{R}$ và $S \subseteq D$. Hàm $f$ liên tục trên $S$ nếu nó liên tục tại mọi điểm của $S$. Một **hàm liên tục** là một hàm liên tục tại mọi điểm của miền xác định của nó.
:::

::: lean def:continuous-on
:::

Nhờ @thm:sequential-criterion, tính liên tục là một khẳng định về dãy, và ta dùng nó theo cách này trong hầu hết các chứng minh.

::: corollary cor:cont-sequential (Liên tục theo dãy)
Hàm $f : D \to \mathbb{R}$ liên tục tại $a \in D$ khi và chỉ khi $f(x_n) \to f(a)$ với mọi dãy $(x_n)$ trong $D$ mà $x_n \to a$.
:::

::: proof
Các số hạng có $x_n = a$ cho $f(x_n) = f(a)$, nên chúng không làm thay đổi gì. Với các số hạng còn lại, dùng @thm:sequential-criterion với $L = f(a)$. Nếu gần $a$ không có điểm nào khác của $D$, thì mọi dãy trong $D$ dần tới $a$ đều bằng $a$ từ một chỉ số nào đó trở đi, và cả hai vế đều đúng.
:::

::: lean cor:cont-sequential
:::

Vậy một hàm liên tục giao hoán với giới hạn của dãy: $f(\lim x_n) = \lim f(x_n)$. Các quy tắc của @sec:cont-limit-algebra cho ta những hàm liên tục đầu tiên.

::: theorem thm:continuity-algebra (Tổng, tích và thương của các hàm liên tục)
Cho $f$ và $g$ liên tục tại $a \in D$. Khi đó $f + g$, $cf$ với mỗi số $c$, và $fg$ liên tục tại $a$. Nếu $g(a) \ne 0$ thì $f/g$ liên tục tại $a$.
:::

::: proof
Cho $x_n \to a$ trong $D$. Theo @cor:cont-sequential, $f(x_n) \to f(a)$ và $g(x_n) \to g(a)$. Khi đó @thm:limit-algebra cho $f(x_n) + g(x_n) \to f(a) + g(a)$, và tương tự cho $cf$ và $fg$, nên @cor:cont-sequential cho tính liên tục. Với $f/g$, miền xác định là tập các $x \in D$ mà $g(x) \ne 0$, và với một dãy trong miền này, $g(x_n) \to g(a) \ne 0$, nên $f(x_n)/g(x_n) \to f(a)/g(a)$.
:::

::: lean thm:continuity-algebra
:::

::: proposition prop:polynomials-continuous (Đa thức là hàm liên tục)
Mỗi đa thức $p(x) = c_0 + c_1 x + \dots + c_k x^k$ liên tục trên $\mathbb{R}$. Mỗi hàm hữu tỉ $p/q$, với $p$ và $q$ là đa thức, liên tục tại mọi $a$ mà $q(a) \ne 0$.
:::

::: proof
Một hàm hằng là liên tục, với $\delta$ bất kỳ. Hàm $x \mapsto x$ liên tục, với $\delta = \varepsilon$. Theo @thm:continuity-algebra và quy nạp theo $j$, mỗi lũy thừa $x^j = x \cdot x^{j - 1}$ liên tục, nên mỗi $c_j x^j$ liên tục, và tổng của chúng cũng vậy. Khẳng định về $p/q$ là phần thương của @thm:continuity-algebra.
:::

::: lean prop:polynomials-continuous
:::

Có những hàm không dựng được từ $x$ bằng bốn phép toán. Với chúng, ta trở lại định nghĩa.

::: example ex:cont-sqrt (Thêm hai hàm liên tục)
1. Giá trị tuyệt đối. Bất đẳng thức $\big||x| - |a|\big| \le |x - a|$ (suy từ bất đẳng thức tam giác, @thm:reals-triangle) cho thấy $\delta = \varepsilon$ thỏa mãn tại mọi $a$. Vậy $x \mapsto |x|$ liên tục trên $\mathbb{R}$.
2. Căn bậc hai trên $[0, \infty)$. Tại $a > 0$,
$$ \left|\sqrt x - \sqrt a\right| = \frac{|x - a|}{\sqrt x + \sqrt a} \le \frac{|x - a|}{\sqrt a} , $$
nên $\delta = \varepsilon\sqrt a$ thỏa mãn. Tại $a = 0$, $\sqrt x < \varepsilon$ khi $0 \le x < \varepsilon^2$, nên $\delta = \varepsilon^2$ thỏa mãn. $\delta$ phụ thuộc vào $a$: gần 0 nó phải nhỏ hơn. Chương 6 trở lại câu hỏi này với tính liên tục đều.
:::

Tiếp theo là phép hợp. Nếu $g$ liên tục tại $a$ và $f$ liên tục tại $g(a)$, thì khi $x$ thay đổi ít, $g(x)$ thay đổi ít, và do đó $f(g(x))$ thay đổi ít. @fig:cont-composition vẽ hai bước này.

::: figure fig:cont-composition {fig=n1-composition-continuity width=0.8}
Tính liên tục của $f \circ g$ tại $a$ qua hai bước. Đích là khoảng có nửa độ dài $\varepsilon$ quanh $f(b)$, với $b = g(a)$. Tính liên tục của $f$ tại $b$ cho một khoảng có nửa độ dài $\eta$ quanh $b$ mà $f$ đưa vào đích. Tính liên tục của $g$ tại $a$ cho một khoảng có nửa độ dài $\delta$ quanh $a$ mà $g$ đưa vào khoảng ở giữa.
:::

::: theorem thm:composition-continuous (Hợp của các hàm liên tục)
Cho $g : D \to \mathbb{R}$ và $f : E \to \mathbb{R}$ với $g(x) \in E$ với mọi $x \in D$. Nếu $g$ liên tục tại $a$ và $f$ liên tục tại $b = g(a)$ thì $f \circ g$ liên tục tại $a$.
:::

::: proof
Cho $\varepsilon > 0$. Vì $f$ liên tục tại $b$ nên có một $\eta > 0$ sao cho $|f(y) - f(b)| < \varepsilon$ với mọi $y \in E$ mà $|y - b| < \eta$. Vì $g$ liên tục tại $a$, áp dụng với $\eta$ thay cho $\varepsilon$, nên có một $\delta > 0$ sao cho $|g(x) - b| < \eta$ với mọi $x \in D$ mà $|x - a| < \delta$. Với mỗi $x$ như vậy, đặt $y = g(x)$: khi đó $y \in E$ và $|y - b| < \eta$, nên $|f(g(x)) - f(g(a))| < \varepsilon$.
:::

::: lean thm:composition-continuous
:::

Chẳng hạn $\sqrt{1 + x^2}$ liên tục trên $\mathbb{R}$: nó là căn bậc hai của một đa thức có giá trị dương. Tương tự, $|p(x)|$ liên tục với mọi đa thức $p$. Tính liên tục cũng giữ dấu của một giá trị ở gần điểm đang xét, và Chương 6 dùng sự kiện này trong chứng minh định lý giá trị trung gian.

::: proposition prop:cont-sign (Hàm liên tục giữ dấu gần một điểm)
Cho $f$ liên tục tại $a$ với $f(a) > 0$. Khi đó có một $\delta > 0$ sao cho $f(x) > f(a)/2 > 0$ với mọi $x \in D$ mà $|x - a| < \delta$. Kết luận tương tự đúng khi đổi mọi dấu.
:::

::: proof
Áp dụng @def:continuous-at với $\varepsilon = f(a)/2$. Với $|x - a| < \delta$, ta có $f(x) > f(a) - \varepsilon = f(a)/2$.
:::

::: lean prop:cont-sign
:::

::: pitfall pit:cont-limit-of-composition
Với giới hạn, khác với tính liên tục, hàm ở ngoài phải liên tục. Cho $g(x) = 0$ với mọi $x$, và cho $f(y) = 1$ với $y \ne 0$ và $f(0) = 0$. Khi đó $\lim_{x \to 0} g(x) = 0$ và $\lim_{y \to 0} f(y) = 1$, nhưng $f(g(x)) = 0$ với mọi $x$, nên $\lim_{x \to 0} f(g(x)) = 0 \ne 1$. Quy tắc “$\lim f(g(x)) = f(\lim g(x))$” đúng khi $f$ liên tục tại giới hạn của $g$ (@exr:cont-limit-composition).
:::

::: remark rem:cont-domain-matters (Miền xác định là quan trọng)
Tính liên tục phụ thuộc vào miền xác định. Hàm $H$, xét như một hàm trên $\mathbb{R}$, không liên tục tại 0. Thu hẹp của nó trên $[0, \infty)$ là hằng số 1, một hàm liên tục. Hàm $1/x$ trên $D = \mathbb{R} \setminus \{0\}$ liên tục tại mọi điểm của miền xác định, nên nó là một hàm liên tục, mặc dù đồ thị của nó có hai nhánh. Nó không có giá trị tại 0, nên câu hỏi về tính liên tục tại 0 không đặt ra.
:::

::: check chk:cont-continuity
1. Hãy cho một $\delta$ cho tính liên tục của $x^2$ tại $a = 3$ với $\varepsilon = 0.1$.
2. Hàm $\dfrac{x + 1}{x^2 - 4}$ liên tục tại những điểm nào? Hãy nêu tên các kết quả bạn dùng.
3. Dùng @cor:cont-sequential và một dãy để chỉ ra rằng $H$ không liên tục tại 0.
:::
