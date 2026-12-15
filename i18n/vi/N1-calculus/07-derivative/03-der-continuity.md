---
title: Hàm khả vi thì liên tục
source: content/N1-calculus/07-derivative/03-der-continuity.md
source_hash: "dbb4e78d"
translator: agent
reviewed_by: ""
---

Một bước nhảy của đồ thị $f$ tại $a$ làm tỉ sai phân trở nên lớn. Với hàm bậc thang $H$ của Chương 5, có $H(x) = 0$ khi $x < 0$ và $H(x) = 1$ khi $x \ge 0$, tỉ sai phân tại 0 là $\big(H(h) - H(0)\big)/h = -1/h$ với $h < 0$. Nó không bị chặn gần 0, nên $H$ không có đạo hàm tại 0. Định lý dưới đây nói rằng đây là trường hợp tổng quát.

::: theorem thm:differentiable-continuous (Hàm khả vi thì liên tục)
Nếu $f$ khả vi tại $a$ thì $f$ liên tục tại $a$.
:::

::: proof
Với $h \ne 0$ gần 0,
$$ f(a + h) - f(a) = \frac{f(a + h) - f(a)}{h} \cdot h . $$
Khi $h \to 0$, thừa số thứ nhất dần tới $f'(a)$ và thừa số thứ hai dần tới 0. Theo @prop:cont-limit-algebra, tích dần tới $f'(a) \cdot 0 = 0$. Vậy $\lim_{h \to 0} f(a + h) = f(a)$, và đó chính là tính liên tục của $f$ tại $a$.
:::

::: lean thm:differentiable-continuous
:::

Mệnh đề đảo là sai. Một hàm liên tục có thể không có đạo hàm theo ba cách, và @fig:der-corner minh họa hai trong số đó.

::: figure fig:der-corner {fig=n1-corner width=1}
Hai hàm liên tục không có đạo hàm tại 0. (a) $|x|$: các cát tuyến từ bên phải đều có hệ số góc 1, các cát tuyến từ bên trái có hệ số góc $-1$, và không có một đường thẳng duy nhất nào là tiếp tuyến. (b) $\sqrt[3]{x}$: các cát tuyến qua gốc tọa độ ngày càng dốc hơn, và đồ thị có một tiếp tuyến thẳng đứng, không phải là đường thẳng dạng $y = mx + c$ nào.
:::

**Điểm góc.** Với $f(x) = |x|$ tại 0, tỉ sai phân là $|h|/h$, bằng $1$ khi $h > 0$ và bằng $-1$ khi $h < 0$. Các giới hạn một phía tồn tại và khác nhau, nên giới hạn không tồn tại (@prop:cont-two-sides). Đạo hàm bên phải $f'_+(0) = 1$ và đạo hàm bên trái $f'_-(0) = -1$ là hệ số góc của hai nửa đồ thị. Tổng quát, $f$ khả vi tại một điểm trong $a$ khi và chỉ khi cả hai đạo hàm một phía tồn tại và bằng nhau, cũng theo @prop:cont-two-sides.

**Tiếp tuyến thẳng đứng.** Với $f(x) = \sqrt[3]{x}$ tại 0, tỉ sai phân là $\sqrt[3]{h}/h = 1/\sqrt[3]{h^2}$, và nó dần tới $\infty$ khi $h \to 0$. Các cát tuyến tiến về trục tung. Ta nói đồ thị có một tiếp tuyến thẳng đứng tại 0, nhưng $f$ không khả vi tại đó: đạo hàm là một số thực, mà $\infty$ không phải là số thực. Điều tương tự đúng với $\sqrt x$ tại 0 từ bên phải.

**Dao động.** Với $g(x) = x \sin(1/x)$ và $g(0) = 0$ (Chương 16 định nghĩa $\sin$; ta chỉ dùng $|\sin t| \le 1$ và các giá trị trong @ex:cont-sequential-no-limit), tỉ sai phân tại 0 là
$$ \frac{g(h) - g(0)}{h} = \sin\frac 1h , $$
và nó không có giới hạn khi $h \to 0$ (@ex:cont-sequential-no-limit). Vậy $g$ liên tục tại 0 (@ex:cont-x-sin) nhưng không khả vi tại đó. Thêm một thừa số $x$ làm thay đổi điều này. Với $k(x) = x^2 \sin(1/x)$ và $k(0) = 0$, tỉ sai phân tại 0 là $h \sin(1/h)$, và $|h \sin(1/h)| \le |h|$. Theo @prop:cont-squeeze, nó dần tới 0, nên $k'(0) = 0$. @exr:der-x2-sin chỉ ra rằng $k'$ tồn tại tại mọi điểm nhưng không liên tục tại 0.

Những trường hợp trên chỉ xảy ra tại từng điểm riêng lẻ. Năm 1872, Weierstrass đưa ra một hàm liên tục trên $\mathbb{R}$ không có đạo hàm tại bất kỳ điểm nào [@oconnor1998w]. Đồ thị của nó có điểm góc ở mọi tỉ lệ. Chương 14 xây dựng một hàm như vậy dưới dạng tổng của một chuỗi các hàm liên tục.

::: pitfall pit:der-formula-at-point
Một công thức cho $f'(x)$ tại các điểm $x \ne a$ không nói gì về $f'(a)$. Cho $f(x) = x^2$ với $x \ne 0$ và $f(0) = 1$. Với $x \ne 0$, hàm trùng với $x^2$ gần $x$, nên $f'(x) = 2x$, và $2x \to 0$ khi $x \to 0$. Nhưng $f$ không liên tục tại 0, nên theo @thm:differentiable-continuous nó không có đạo hàm tại đó. Tại một điểm đặc biệt, hãy quay lại tỉ sai phân của @def:derivative.
:::

::: check chk:der-continuity
1. Tìm các đạo hàm một phía của $f(x) = |x^2 - 4|$ tại 2. Hàm $f$ có khả vi tại 2 không?
2. Cho $f(x) = x^2$ với $x \le 1$ và $f(x) = 2x - 1$ với $x > 1$. Hàm $f$ có khả vi tại 1 không?
3. Hàm $x|x|$ có khả vi tại 0 không? Hãy dùng tỉ sai phân.
:::
