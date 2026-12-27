---
title: Đạo hàm không thể có bước nhảy
source: content/N1-calculus/08-mean-value/05-mvt-darboux.md
source_hash: "d44bcba5"
translator: agent
reviewed_by: ""
---

Đạo hàm không nhất thiết liên tục. Với $k(x) = x^2 \sin(1/x)$ và $k(0) = 0$, Chương 7 đã tìm được $k'(0) = 0$, và @exr:der-x2-sin chỉ ra rằng $k'$ không có giới hạn tại 0. Nhưng đạo hàm vẫn có tính chất giá trị trung gian như các hàm liên tục. Darboux chứng minh điều này năm 1875 [@darboux1875].

::: proposition prop:darboux (Định lý Darboux)
Cho $f$ khả vi trên $[a, b]$, với các đạo hàm một phía tại $a$ và $b$, và cho $k$ là một số nằm ngặt giữa $f'(a)$ và $f'(b)$. Khi đó có một $c \in (a, b)$ sao cho $f'(c) = k$.
:::

::: proof
Giả sử $f'(a) < k < f'(b)$; trường hợp còn lại suy ra bằng cách xét $-f$ và $-k$. Đặt $g(x) = f(x) - kx$. Khi đó $g$ liên tục trên $[a, b]$, với $g'(a) = f'(a) - k < 0$ và $g'(b) = f'(b) - k > 0$. Theo @thm:extreme-value, $g$ đạt giá trị nhỏ nhất trên $[a, b]$ tại một điểm $c$ nào đó. Giá trị nhỏ nhất không đạt tại $a$. Thật vậy, thương $\big(g(a + h) - g(a)\big)/h$ dần tới $g'(a) < 0$ khi $h \to 0^+$, nên nó âm với mọi $h > 0$ đủ nhỏ, và khi đó $g(a + h) < g(a)$. Tương tự, thương $\big(g(b - h) - g(b)\big)/(-h)$ dần tới $g'(b) > 0$, nên $g(b - h) < g(b)$ với mọi $h > 0$ đủ nhỏ, và giá trị nhỏ nhất không đạt tại $b$. Vậy $c \in (a, b)$, và theo @thm:fermat-extremum, $g'(c) = 0$, tức là $f'(c) = k$.
:::

::: lean prop:darboux
:::

Chứng minh không dùng tính liên tục của $f'$, tính chất có thể không có. Nó chỉ dùng định lý giá trị lớn nhất nhỏ nhất cho $g$, hàm liên tục theo @thm:differentiable-continuous. Định lý giá trị trung gian cho hàm liên tục có một chứng minh bằng phương pháp chia đôi; chứng minh ở đây thì khác.

Một sự kiện thứ hai về đạo hàm được suy ra từ định lý giá trị trung bình. Đó là một cách kiểm tra đạo hàm tại một điểm, và nó thường dễ hơn việc tính thương.

::: proposition prop:mvt-derivative-limit (Giới hạn của đạo hàm)
Cho $f$ liên tục trên $[c, c + \delta)$ và khả vi trên $(c, c + \delta)$. Nếu $f'(x) \to L$ khi $x \to c^+$, thì đạo hàm bên phải $f'_+(c)$ tồn tại và bằng $L$. Điều tương tự đúng cho phía bên trái.
:::

::: proof
Với $0 < h < \delta$, @thm:mean-value trên $[c, c + h]$ cho một điểm $\xi_h \in (c, c + h)$ với
$$ \frac{f(c + h) - f(c)}{h} = f'(\xi_h) . $$
Cho $\varepsilon > 0$, và lấy $\eta \in (0, \delta)$ sao cho $|f'(x) - L| < \varepsilon$ khi $c < x < c + \eta$. Với $0 < h < \eta$, điểm $\xi_h$ nằm trong $(c, c + \eta)$, nên thương sai khác $L$ ít hơn $\varepsilon$. Vậy thương dần tới $L$ khi $h \to 0^+$.
:::

::: lean prop:mvt-derivative-limit
:::

Chẳng hạn, cho $f(x) = x^2$ khi $x \le 1$ và $f(x) = 2x - 1$ khi $x > 1$. Hàm $f$ này liên tục tại 1, và $f'(x)$ dần tới 2 từ cả hai phía. Vậy $f'(1) = 2$, mà không cần tính thương nào. Hai mệnh đề trên cùng nhau cho biết loại gián đoạn mà một đạo hàm có thể có.

::: corollary cor:mvt-no-jump (Đạo hàm không có bước nhảy)
Cho $f$ khả vi trên một khoảng mở $I$, và cho $c \in I$. Nếu $f'$ có giới hạn bên phải $L$ tại $c$, thì $L = f'(c)$, và điều tương tự đúng cho phía bên trái. Vậy $f'$ không có điểm gián đoạn bước nhảy và không có điểm gián đoạn bỏ được trong $I$.
:::

::: proof
Theo @prop:mvt-derivative-limit, đạo hàm bên phải của $f$ tại $c$ là $L$. Vì $f$ khả vi tại $c$, đạo hàm bên phải của nó là $f'(c)$. Vậy $L = f'(c)$.
:::

::: lean cor:mvt-no-jump
:::

Vậy hàm bậc thang $H$ của Chương 5 không là đạo hàm của bất kỳ hàm nào trên $\mathbb{R}$: nó có một bước nhảy tại 0. Các điểm gián đoạn duy nhất của một đạo hàm là những điểm mà tại đó một giới hạn một phía không tồn tại, như với $k'$ tại 0. Với $k$, Chương 16 cho $k'(x) = 2x \sin(1/x) - \cos(1/x)$ khi $x \ne 0$, và hàm này dao động giữa các giá trị gần $-1$ và $1$ khi $x \to 0$. Theo định lý Darboux, $k'$ nhận mọi giá trị nằm giữa $-1$ và $1$ trên mỗi khoảng $(0, \delta)$.

::: check chk:mvt-darboux
1. Có hàm $f$ nào trên $\mathbb{R}$ với $f'(x) = 0$ khi $x < 0$ và $f'(x) = 1$ khi $x \ge 0$ không?
2. Cho $f(x) = |x|^3$. Dùng @prop:mvt-derivative-limit để tìm $f'(0)$.
3. Cho $f$ khả vi trên $\mathbb{R}$ với $f'(0) = -1$ và $f'(2) = 3$. Chứng minh rằng $f'(c) = 0$ với một $c \in (0, 2)$ nào đó.
:::
