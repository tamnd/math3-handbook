---
title: O nhỏ và phần dư dạng Peano
source: content/N1-calculus/09-taylor/05-tay-little-o.md
source_hash: "f04fac20"
translator: agent
reviewed_by: ""
---

Ở gần $a$, các lũy thừa $(x - a)^n$ trở nên nhỏ nhanh hơn khi $n$ tăng, như @fig:tay-little-o cho thấy. Một ký hiệu ngắn gọn so sánh độ lớn của một hàm với các lũy thừa này. Nó cho phép ta phát biểu định lý Taylor với một giả thiết yếu hơn, và nó làm cho các phép tính với đa thức Taylor trở nên ngắn gọn.

::: figure fig:tay-little-o {fig=n1-little-o width=0.9}
(a) Các lũy thừa $h$, $h^2$ và $h^3$ trên $[-1, 1]$. (b) Cũng các lũy thừa đó trên $[-0.1, 0.1]$. Trên khoảng nhỏ, $h^2$ và $h^3$ gần như bằng 0 so với $h$: chúng là o nhỏ của $h$.
:::

::: definition def:little-o-at-point (O nhỏ và O lớn tại một điểm)
Cho $f$ và $g$ xác định trên một tập $D$, và cho $a$ là một điểm sao cho mỗi khoảng $(a - r, a + r)$ với $r > 0$ chứa một điểm của $D$ khác $a$, như trong @def:function-limit. Ta nói $f$ là **o nhỏ** của $g$ khi $x \to a$, và viết $f(x) = o(g(x))$, nếu với mỗi $\varepsilon > 0$ tồn tại $\delta > 0$ sao cho
$$ |f(x)| \le \varepsilon\, |g(x)| \quad \text{với mọi } x \in D \text{ mà } 0 < |x - a| < \delta . $$
Ta nói $f$ là **O lớn** của $g$ khi $x \to a$, và viết $f(x) = O(g(x))$, nếu tồn tại $C > 0$ và $\delta > 0$ sao cho $|f(x)| \le C |g(x)|$ với mọi $x \in D$ mà $0 < |x - a| < \delta$.
:::

::: lean def:little-o-at-point
:::

Nếu $g(x) \ne 0$ với $x \ne a$ gần $a$, thì $f(x) = o(g(x))$ nghĩa là $f(x)/g(x) \to 0$ khi $x \to a$, và $f(x) = O(g(x))$ nghĩa là $f/g$ bị chặn ở gần $a$. Hàm $o(g(x))$ không phải là một hàm cố định. Dấu $=$ ở đây là cách nói ngắn gọn cho "thuộc loại". Ta viết $f(x) = h(x) + o(g(x))$ khi $f(x) - h(x) = o(g(x))$. Với ký hiệu này, $f$ khả vi tại $a$ khi và chỉ khi $f(x) = f(a) + f'(a)(x - a) + o(x - a)$, theo @prop:linear-approximation.

::: proposition prop:tay-o-rules (Các quy tắc cho o nhỏ)
Cho $m$ và $n$ là các số tự nhiên, và mọi khẳng định đều xét khi $x \to a$.

1. Nếu $f(x) = o\big((x - a)^n\big)$ và $g(x) = o\big((x - a)^n\big)$ thì $f(x) + g(x) = o\big((x - a)^n\big)$.
2. Nếu $f(x) = o\big((x - a)^n\big)$ và $g(x) = O\big((x - a)^m\big)$ thì $f(x)\, g(x) = o\big((x - a)^{m+n}\big)$.
3. Nếu $m > n$ thì $(x - a)^m = o\big((x - a)^n\big)$, và $f(x) = o\big((x - a)^m\big)$ kéo theo $f(x) = o\big((x - a)^n\big)$.
:::

::: proof
1. Cho $\varepsilon > 0$, lấy $\delta$ ứng với $\varepsilon/2$ cho cả $f$ và $g$, và lấy số nhỏ hơn trong hai số đó. Khi đó $|f + g| \le \varepsilon |x - a|^n$.
2. Giả sử $|g(x)| \le C |x - a|^m$ khi $0 < |x - a| < \delta_1$. Cho $\varepsilon > 0$, lấy $\delta_2$ sao cho $|f(x)| \le (\varepsilon/C) |x - a|^n$. Khi $|x - a|$ nhỏ hơn cả hai số, $|f g| \le \varepsilon |x - a|^{m+n}$.
3. Ta có $|x - a|^m = |x - a|^{m-n} |x - a|^n \le \varepsilon |x - a|^n$ khi $|x - a| < \min(1, \varepsilon)$, vì $m - n \ge 1$. Phần thứ hai suy ra từ đó, vì $|x - a|^m \le |x - a|^n$ khi $|x - a| < 1$.
:::

::: lean prop:tay-o-rules
:::

Với mỗi $n$, dạng Lagrange cho $R_n(x) = O\big((x - a)^{n+1}\big)$ khi $f^{(n+1)}$ bị chặn ở gần $a$, và do đó $R_n(x) = o\big((x - a)^n\big)$. Định lý tiếp theo nhận được cùng kết luận chỉ từ $n$ đạo hàm, và đạo hàm cuối cùng chỉ cần tồn tại tại điểm $a$.

::: theorem thm:taylor-peano (Định lý Taylor với phần dư dạng Peano)
Cho $n \ge 1$, cho $f$ khả vi $n - 1$ lần trên một khoảng mở $I$ chứa $a$, và giả sử $f^{(n)}(a)$ tồn tại. Khi đó
$$ f(x) = T_n(x) + o\big((x - a)^n\big) \quad \text{khi } x \to a . $$ {#eq:tay-peano}
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 1$, khẳng định là $f(x) - f(a) - f'(a)(x - a) = o(x - a)$, chính là định nghĩa của $f'(a)$.

Cho $n \ge 2$, và giả sử định lý đúng với $n - 1$ và mọi hàm. Khi đó $f$ khả vi trên $I$, hàm $f'$ khả vi $n - 2$ lần trên $I$, và $(f')^{(n-1)}(a) = f^{(n)}(a)$ tồn tại. Lấy đạo hàm @eq:tay-polynomial theo từng số hạng: đạo hàm của $T_n$ của $f$ là $T_{n-1}$ của $f'$. Vậy $R_n' = f' - T_{n-1} f'$ là phần dư cấp $n - 1$ của $f'$, và định lý với $n - 1$ cho $R_n'(t) = o\big((t - a)^{n-1}\big)$.

Cho $\varepsilon > 0$. Lấy $\delta > 0$ sao cho $|R_n'(t)| \le \varepsilon |t - a|^{n-1}$ khi $0 < |t - a| < \delta$. Cho $0 < |x - a| < \delta$. Vì $R_n(a) = 0$, @thm:mean-value cho một $\xi$ nằm thực sự giữa $a$ và $x$ với $R_n(x) = R_n'(\xi)(x - a)$. Khi đó
$$ |R_n(x)| \le \varepsilon |\xi - a|^{n-1} |x - a| \le \varepsilon |x - a|^n . $$
Vậy $R_n(x) = o\big((x - a)^n\big)$.
:::

::: lean thm:taylor-peano
:::

Dạng Peano không cho cận nào với một $x$ cho trước. Nó chỉ cho biết $R_n(x)$ dần tới 0 nhanh đến mức nào khi $x \to a$. Đổi lại, nó cần ít giả thiết hơn: với $n = 2$, hàm $f'$ chỉ cần khả vi tại $a$.

Một đa thức xấp xỉ $f$ tới cấp $o\big((x - a)^n\big)$ chính là đa thức Taylor. Điều này cho phép ta tìm đa thức Taylor mà không cần đạo hàm.

::: proposition prop:taylor-uniqueness (Tính duy nhất của đa thức Taylor)
Cho $p$ và $q$ là các đa thức bậc không quá $n$ với $p(x) - q(x) = o\big((x - a)^n\big)$ khi $x \to a$. Khi đó $p = q$. Nói riêng, nếu $f$ thỏa mãn các giả thiết của @thm:taylor-peano và $f(x) = p(x) + o\big((x - a)^n\big)$ thì $p = T_n$.
:::

::: proof
Viết $p(x) - q(x) = \sum_{k=0}^{n} c_k (x - a)^k$, và giả sử có một $c_k \ne 0$. Gọi $m$ là $k$ nhỏ nhất với $c_k \ne 0$. Khi đó
$$ \frac{p(x) - q(x)}{(x - a)^m} = c_m + c_{m+1}(x - a) + \dots + c_n (x - a)^{n-m} \to c_m \ne 0 $$
khi $x \to a$. Nhưng vế trái bằng $(x - a)^{n-m} \big(p(x) - q(x)\big)/(x - a)^n$, và biểu thức này dần tới 0. Đây là một mâu thuẫn, nên $p = q$. Với khẳng định thứ hai, $p - T_n = (f - T_n) - (f - p) = o\big((x - a)^n\big)$ theo @thm:taylor-peano và @prop:tay-o-rules.
:::

::: lean prop:taylor-uniqueness
:::

::: example ex:tay-uniqueness (Đa thức Taylor không cần đạo hàm)
1. Thay $u = -x^2$ vào $1/(1 - u) = 1 + u + \dots + u^m + u^{m+1}/(1 - u)$. Khi đó
$$ \frac{1}{1 + x^2} = 1 - x^2 + x^4 - \dots + (-1)^m x^{2m} + (-1)^{m+1} \frac{x^{2m+2}}{1 + x^2} . $$
Số hạng cuối là $o(x^{2m+1})$. Theo @prop:taylor-uniqueness, tổng là $T_{2m+1}$ tại 0, và do đó $f^{(2m)}(0) = (-1)^m (2m)!$ và $f^{(2m+1)}(0) = 0$. Tính trực tiếp các đạo hàm này thì dài.
2. Theo @ex:tay-polynomials và @thm:taylor-peano, $\sqrt{1 + x} = 1 + \tfrac12 x - \tfrac18 x^2 + o(x^2)$ và $1/(1 - x) = 1 + x + x^2 + o(x^2)$. Nhân lại, và đưa mọi số hạng bậc 3 và 4 vào $o(x^2)$ theo @prop:tay-o-rules:
$$ \frac{\sqrt{1 + x}}{1 - x} = 1 + \frac32 x + \frac{11}{8} x^2 + o(x^2) . $$
Vậy đây là $T_2$ của thương tại 0.
:::

::: example ex:tay-limit (Giới hạn từ đa thức Taylor)
Theo @ex:tay-uniqueness, $\sqrt{1 + x} - 1 - x/2 = -\tfrac18 x^2 + o(x^2)$. Vậy
$$ \lim_{x \to 0} \frac{\sqrt{1 + x} - 1 - x/2}{x^2} = \lim_{x \to 0} \Big( -\frac18 + \frac{o(x^2)}{x^2} \Big) = -\frac18 . $$
@ex:mvt-lhopital tìm giới hạn này bằng quy tắc L'Hôpital qua hai bước. Đa thức Taylor cho thấy ngay số hạng nào quyết định giới hạn.
:::

::: check chk:tay-little-o
1. $x^2 \sin(1/x)$ có bằng $o(x)$ khi $x \to 0$ không? Nó có bằng $O(x^2)$ không?
2. Tìm $T_2$ của $(1 + x)^2 / (1 - x)$ tại 0 bằng @prop:taylor-uniqueness.
3. Tìm $\lim_{x \to 0} \big(1/(1 - x) - 1 - x\big)/x^2$.
:::
