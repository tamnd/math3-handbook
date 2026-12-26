---
title: Đạo hàm cấp cao
source: content/N1-calculus/07-derivative/06-der-higher.md
source_hash: "bc3ea908"
translator: agent
reviewed_by: ""
---

Đạo hàm $f'$ của một hàm khả vi là một hàm mới, và hàm này có thể có đạo hàm của chính nó. Với hòn đá rơi, $s(t) = 5t^2$ cho tốc độ $s'(t) = 10t$, và đạo hàm của tốc độ là gia tốc $10$, tính bằng mét trên giây bình phương.

::: definition def:higher-derivative (Đạo hàm cấp cao)
Cho $f$ khả vi trên một khoảng mở $I$. Nếu $f'$ khả vi tại $a \in I$, đạo hàm của nó tại đó là **đạo hàm cấp hai** $f''(a) = (f')'(a)$. Tương tự, đạo hàm cấp $n$ là $f^{(n)} = \big(f^{(n - 1)}\big)'$, với $f^{(0)} = f$, $f^{(1)} = f'$ và $f^{(2)} = f''$. Ta nói $f$ khả vi $n$ lần trên $I$ khi $f^{(n)}$ tồn tại tại mọi điểm của $I$. Đây là các **đạo hàm cấp cao** của $f$.
:::

::: lean def:higher-derivative
:::

Leibniz viết $\frac{d^2 f}{dx^2}$ cho $f''$ và $\frac{d^n f}{dx^n}$ cho $f^{(n)}$. Dấu ngoặc trong $f^{(n)}$ phân biệt cấp của đạo hàm với số mũ: $f^{(2)}(x) = f''(x)$, còn $f^2(x)$ thường có nghĩa là $f(x)^2$.

::: example ex:der-higher (Đạo hàm cấp cao)
1. Với $p(x) = x^3 - 2x$: $p' = 3x^2 - 2$, $p'' = 6x$, $p''' = 6$, và $p^{(n)} = 0$ với $n \ge 4$. Tổng quát, một đa thức bậc $m$ có $p^{(m)}$ là hằng số, bằng $m!$ nhân với hệ số cao nhất, và $p^{(n)} = 0$ với $n > m$.
2. Với $f(x) = 1/x$ trên $(0, \infty)$: $f' = -x^{-2}$, $f'' = 2x^{-3}$, $f''' = -6x^{-4}$, và bằng quy nạp
$$ f^{(n)}(x) = \frac{(-1)^n \, n!}{x^{n + 1}} . $$
Bước quy nạp là $\big((-1)^n n! \, x^{-n - 1}\big)' = (-1)^n n! \, (-n - 1) x^{-n - 2} = (-1)^{n + 1} (n + 1)! \, x^{-n - 2}$. Ở đây ta đã dùng $(x^{-m})' = -m x^{-m - 1}$ với $m \ge 1$, công thức mà quy tắc thương cho ta: $(1/x^m)' = -m x^{m - 1}/x^{2m}$.
3. Với $f(x) = x^k$, trong đó $k \ge 1$ là số nguyên, và $n \le k$: $f^{(n)}(x) = k(k - 1)\cdots(k - n + 1) \, x^{k - n}$. Tại $x = 0$, giá trị này bằng 0 khi $n < k$, và $f^{(k)}(0) = k!$.
:::

Một hàm có thể khả vi trên một khoảng trong khi đạo hàm của nó không liên tục. @exr:der-x2-sin chỉ ra điều này cho $x^2 \sin(1/x)$. Vậy sự tồn tại của $f'$ và tính liên tục của nó là hai điều kiện khác nhau, và định nghĩa tiếp theo tính đến cả hai.

::: definition def:class-ck (Các lớp $C^k$)
Cho $I$ là một khoảng mở và $k \ge 0$ là một số nguyên. Một hàm $f$ trên $I$ thuộc lớp $C^k$ trên $I$ khi $f$ khả vi $k$ lần trên $I$ và $f^{(k)}$ liên tục trên $I$. Lớp $C^0$ gồm các hàm liên tục. Một hàm thuộc lớp $C^1$ được gọi là **khả vi liên tục**. Một hàm thuộc lớp $C^k$ với mọi $k$ là hàm thuộc lớp $C^\infty$, hay hàm **trơn**.
:::

::: lean def:class-ck
:::

Nếu $f$ thuộc lớp $C^{k+1}$ thì $f^{(k)}$ khả vi, do đó liên tục theo @thm:differentiable-continuous, nên $f$ thuộc lớp $C^k$. Cũng theo định lý đó, mỗi $f^{(j)}$ với $j < k$ đều liên tục. Vậy các lớp tạo thành một bậc thang
$$ C^\infty \subseteq \dots \subseteq C^2 \subseteq C^1 \subseteq C^0 . $$
Đa thức là hàm trơn trên $\mathbb{R}$, vì mọi đạo hàm của nó lại là đa thức. Hàm hữu tỉ là hàm trơn tại những nơi mẫu số khác 0, theo quy tắc thương và quy nạp. Chương 16 chỉ ra rằng $\exp$, $\sin$ và $\cos$ là các hàm trơn trên $\mathbb{R}$.

Mỗi bậc của thang là một bậc thật sự: với mỗi $k$ có một hàm thuộc lớp $C^k$ nhưng không thuộc lớp $C^{k+1}$. Các hàm $x^k |x|$ cho ta những ví dụ như vậy.

::: example ex:der-ck-ladder (Thêm một đạo hàm ở mỗi bậc)
1. $f(x) = x|x|$ bằng $x^2$ khi $x \ge 0$ và bằng $-x^2$ khi $x < 0$. Vậy $f'(x) = 2x$ khi $x > 0$ và $f'(x) = -2x$ khi $x < 0$. Tại 0, tỉ sai phân là $h|h|/h = |h|$, dần tới 0, nên $f'(0) = 0$. Gộp lại, $f'(x) = 2|x|$ trên $\mathbb{R}$. Hàm này liên tục, nên $f$ thuộc lớp $C^1$. Nhưng $2|x|$ không có đạo hàm tại 0, nên $f$ không khả vi hai lần, và không thuộc lớp $C^2$.
2. $f(x) = x^2 |x| = |x|^3$. Tương tự, $f'(x) = 3x|x|$ trên $\mathbb{R}$; tại 0, tỉ sai phân là $h|h|$, với giới hạn 0. Theo trường hợp thứ nhất, $f'' = 6|x|$, hàm này liên tục nhưng không có đạo hàm tại 0. Vậy $f$ thuộc lớp $C^2$ và không thuộc lớp $C^3$.
3. Bằng quy nạp, $x^k |x|$ thuộc lớp $C^k$ và không thuộc lớp $C^{k+1}$ trên $\mathbb{R}$.
:::

@fig:der-ck-ladder vẽ trường hợp thứ hai. Điểm góc của $|x|$ vẫn còn trong $|x|^3$, nhưng chỉ lộ ra sau hai lần lấy đạo hàm. Mỗi lần lấy đạo hàm làm đồ thị kém trơn đi một bậc, cho đến khi điểm góc xuất hiện.

::: figure fig:der-ck-ladder {fig=n1-ck-ladder width=1}
Hàm $|x|^3$ và các đạo hàm của nó. (a) $|x|^3$, trông trơn tại 0. (b) Đạo hàm $3x|x|$ của nó, vẫn có tiếp tuyến tại 0. (c) Đạo hàm cấp hai $6|x|$ của nó, với một điểm góc tại 0. Vậy $|x|^3$ thuộc lớp $C^2$ nhưng không có đạo hàm cấp ba tại 0.
:::

Quy tắc tích mở rộng được cho đạo hàm cấp cao. Nếu $f$ và $g$ khả vi hai lần thì
$$ (fg)'' = (f'g + fg')' = f''g + 2f'g' + fg'' . $$
Các hệ số $1, 2, 1$ là các hệ số của $(x + y)^2$, và @exr:der-leibniz chứng minh quy tắc Leibniz cho $(fg)^{(n)}$ với các hệ số nhị thức.

::: pitfall pit:der-ck-check-point
Để xác định một hàm cho bởi nhiều công thức có thuộc lớp $C^k$ hay không, hãy kiểm tra điểm nối giữa các công thức bằng tỉ sai phân, ở mọi cấp. Với $f(x) = x^2$ khi $x \le 0$ và $f(x) = x^3$ khi $x > 0$, hai công thức có đạo hàm $2x$ và $3x^2$, cả hai đều bằng 0 tại 0, và tỉ sai phân tại 0 dần tới 0 từ cả hai phía. Vậy $f'$ tồn tại và liên tục, và $f$ thuộc lớp $C^1$. Các đạo hàm cấp hai $2$ và $6x$ có giới hạn 2 và 0 tại 0, và $f''(0)$ không tồn tại: tỉ sai phân $f'(h)/h$ bằng $2$ khi $h < 0$ và bằng $3h$ khi $h > 0$.
:::

::: check chk:der-higher
1. Tính $f^{(n)}(x)$ với $f(x) = 1/(1 - x)$ trên $(-\infty, 1)$.
2. Hàm $f(x) = x^3$ khi $x \ge 0$ và $f(x) = 0$ khi $x < 0$ có thuộc lớp $C^2$ không? Có thuộc lớp $C^3$ không?
3. Chứng minh rằng $(fg)''' = f'''g + 3f''g' + 3f'g'' + fg'''$ với $f$ và $g$ khả vi ba lần.
:::
