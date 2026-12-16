---
title: Phương trình tích phân
source: content/N3-real-analysis/08-contractions/03-cmap-integral-equations.md
source_hash: "65a2d353"
translator: agent
reviewed_by: ""
---

Trong một phương trình tích phân, ẩn là một hàm, và nó xuất hiện dưới một dấu tích phân. Có hai dạng chuẩn. Ở dạng thứ nhất, tích phân chạy trên một đoạn cố định. Ở dạng thứ hai, cận trên của nó là biến số.

::: definition def:cmap-integral-equation (Phương trình tích phân loại hai)
Cho $g \in C[a, b]$ và $\lambda \in \mathbb{R}$. Cho $k$ là một hàm liên tục trên hình vuông $[a, b]^2$. **Phương trình tích phân** Fredholm với ẩn $f \in C[a, b]$ là
$$ f(x) = g(x) + \lambda \int_a^b k(x, y) f(y) \, dy \qquad (a \le x \le b) . $$ {#eq:cmap-fredholm}
Cho $k$ là một hàm liên tục trên tam giác $\Delta = \{ (t, s) : a \le s \le t \le b \}$. Phương trình tích phân Volterra là
$$ f(t) = g(t) + \lambda \int_a^t k(t, s) f(s) \, ds \qquad (a \le t \le b) . $$ {#eq:cmap-volterra}
Hàm $k$ là [nhân]{.idx} của phương trình.
:::

Chữ “loại hai” có nghĩa là ẩn cũng xuất hiện bên ngoài tích phân. Trong một phương trình loại một, chẳng hạn $\int_a^b k(x, y) f(y) \, dy = g(x)$, ẩn không xuất hiện bên ngoài, và các phương trình này hành xử tệ hơn nhiều.

## Phương trình Fredholm với nhân nhỏ

Cho $K$ là toán tử tích phân $Kf(x) = \int_a^b k(x, y) f(y) \, dy$ trên $C[a, b]$, với chuẩn max. @sec:nsp-operators đã chỉ ra rằng $K$ là một ánh xạ tuyến tính bị chặn với
$$ \lVert K \rVert \le \max_{x} \int_a^b |k(x, y)| \, dy \le M (b - a) , \qquad M = \max |k| . $$
Phương trình @eq:cmap-fredholm là $f - \lambda K f = g$, tức là phương trình @eq:cmap-linear với $T = \lambda K$. Vậy theo @prop:cmap-neumann, nó có đúng một nghiệm khi $|\lambda| \, \lVert K \rVert < 1$, và nghiệm là
$$ f = \sum_{n = 0}^\infty \lambda^n K^n g = g + \lambda K g + \lambda^2 K^2 g + \cdots . $$
Mỗi số hạng là một tích phân của $g$ với một nhân lặp, và các bước lặp $f_{n+1} = g + \lambda K f_n$ tính các tổng riêng.

::: example ex:cmap-fredholm (Một nhân hạng một)
Lấy $k(x, y) = xy$ trên $[0, 1]^2$ và $g = 1$, nên phương trình là $f(x) = 1 + \lambda \int_0^1 x y f(y) \, dy$. Ở đây $\lVert K \rVert = \tfrac12$, nên nguyên lý ánh xạ co cho một nghiệm khi $|\lambda| < 2$. Phương trình nói rằng $f(x) = 1 + \lambda c x$, với số $c = \int_0^1 y f(y) \, dy$. Thay dạng này vào định nghĩa của $c$:
$$ c = \int_0^1 y (1 + \lambda c y) \, dy = \tfrac12 + \tfrac{\lambda c}{3} , \qquad c = \frac{3}{2(3 - \lambda)} . $$
Vậy với mỗi $\lambda \ne 3$ có đúng một nghiệm, $f(x) = 1 + 3 \lambda x / \big( 2 (3 - \lambda) \big)$. Các số hạng của chuỗi là $K^n 1 = x/(2 \cdot 3^{n-1})$ với $n \ge 1$, nên chuỗi Neumann hội tụ khi $|\lambda| < 3$, vượt ra ngoài miền $|\lambda| < 2$ của nguyên lý ánh xạ co.
:::

Ví dụ cho thấy giới hạn của phương pháp. Điều kiện $|\lambda| \, \lVert K \rVert < 1$ là đủ chứ không cần, và với $|\lambda| > 3$ có nghiệm trong khi chuỗi phân kỳ. Fredholm tìm ra nghiệm với mọi $\lambda$ nằm ngoài một tập rời rạc bằng những cách khác, và N7 trình bày lý thuyết của ông.

## Phương trình Volterra

Với một phương trình Volterra, phương pháp dùng được với mọi $\lambda$. Cho $V$ là toán tử Volterra với nhân $k$:
$$ Vf(t) = \int_a^t k(t, s) f(s) \, ds . $$
Chuẩn của $\lambda V$ có thể lớn. Các lũy thừa của nó thì nhỏ, vì mỗi lần áp dụng $V$ thêm vào một thừa số $t - a$ và một thừa số từ tích phân của một lũy thừa.

::: theorem thm:cmap-volterra (Phương trình Volterra)
Cho $k$ liên tục trên tam giác $\Delta$, với $M = \max_\Delta |k|$. Khi đó $V$ là một ánh xạ tuyến tính bị chặn của $C[a, b]$, và
$$ |V^n f(t)| \le \frac{M^n (t - a)^n}{n!} \, \lVert f \rVert_\infty \qquad (a \le t \le b, \ n \ge 0) . $$ {#eq:cmap-volterra-bound}
Với mỗi $g \in C[a, b]$ và mỗi $\lambda \in \mathbb{R}$, phương trình @eq:cmap-volterra có đúng một nghiệm $f \in C[a, b]$. Với mỗi $f_0 \in C[a, b]$, các bước lặp $f_{n+1} = g + \lambda V f_n$ hội tụ đều về nghiệm đó trên $[a, b]$.
:::

::: proof
Trước hết, $Vf$ liên tục. Tam giác $\Delta$ compact, nên $k$ liên tục đều trên nó theo @thm:mcont-heine-cantor. Cho $\varepsilon > 0$, và lấy $\delta > 0$ sao cho $|k(t', s) - k(t, s)| < \varepsilon$ khi $|t' - t| < \delta$ và cả hai điểm nằm trong $\Delta$. Với $a \le t < t' \le b$ và $t' - t < \delta$,
$$ |Vf(t') - Vf(t)| \le \int_a^t |k(t', s) - k(t, s)| \, |f(s)| \, ds + \int_t^{t'} |k(t', s)| \, |f(s)| \, ds \le \big( (b - a) \varepsilon + M \delta \big) \lVert f \rVert_\infty . $$
Vế phải nhỏ khi $\varepsilon$ và $\delta$ nhỏ. Ánh xạ $V$ tuyến tính, và $|Vf(t)| \le M (t - a) \lVert f \rVert_\infty$, nên $V$ bị chặn.

Cận @eq:cmap-volterra-bound đúng với $n = 0$. Nếu nó đúng với $n$, thì
$$ |V^{n+1} f(t)| \le \int_a^t M \, \frac{M^n (s - a)^n}{n!} \, \lVert f \rVert_\infty \, ds = \frac{M^{n+1} (t - a)^{n+1}}{(n + 1)!} \, \lVert f \rVert_\infty . $$
Vậy $\lVert (\lambda V)^n \rVert \le c_n$ với $c_n = (|\lambda| M (b - a))^n / n!$. Chuỗi $\sum c_n$ hội tụ, tới $e^{|\lambda| M (b - a)}$. Theo @prop:cmap-neumann, $I - \lambda V$ là một song ánh của $C[a, b]$, điều này cho đúng một nghiệm $f$.

Với các bước lặp, quy nạp cho $f_n = \sum_{k < n} (\lambda V)^k g + (\lambda V)^n f_0$. Số hạng thứ nhất hội tụ về $f$, và số hạng thứ hai có chuẩn nhiều nhất là $c_n \lVert f_0 \rVert_\infty \to 0$.
:::

Ánh xạ $F(h) = g + \lambda V h$ không nhất thiết là một ánh xạ co với chuẩn max. Các lũy thừa của nó thì là ánh xạ co: $F^n(h) - F^n(h') = (\lambda V)^n (h - h')$, nên $F^n$ là một ánh xạ co ngay khi $c_n < 1$. @exr:cmap-power-contraction chỉ ra rằng một ánh xạ có một lũy thừa là ánh xạ co thì có một điểm bất động duy nhất. @sec:cmap-picard tìm một chuẩn mà với nó chính $F$ là một ánh xạ co.

::: example ex:cmap-volterra-cosh (Các bước lặp của một phương trình Volterra)
Lấy $f(t) = 1 + \int_0^t (t - s) f(s) \, ds$ trên $[0, b]$, nên $\lambda = 1$ và $k(t, s) = t - s$. Từ $f_0 = 1$,
$$ f_1(t) = 1 + \int_0^t (t - s) \, ds = 1 + \frac{t^2}{2} , \qquad f_2(t) = 1 + \frac{t^2}{2} + \frac{t^4}{24} , $$
và bằng quy nạp $f_n(t) = \sum_{k \le n} t^{2k}/(2k)!$. Giới hạn là $\cosh t$. Viết tích phân thành $t \int_0^t f(s) \, ds - \int_0^t s f(s) \, ds$. Theo @thm:ftc-first, một nghiệm của phương trình thỏa mãn $f'(t) = \int_0^t f(s) \, ds$ và $f'' = f$, với $f(0) = 1$ và $f'(0) = 0$. Vậy phương trình Volterra là một bài toán giá trị ban đầu ở dạng tích phân.
:::

::: check chk:cmap-integral-equations
1. Chứng minh rằng $f(x) = \tfrac12 \int_0^1 \sin(x + y) f(y) \, dy + x$ có đúng một nghiệm liên tục trên $[0, 1]$.
2. Tìm hai bước lặp đầu tiên của $f(t) = 1 + \int_0^t f(s) \, ds$ từ $f_0 = 1$, và nghiệm.
3. Với toán tử Volterra có $k = 1$ trên $[0, 1]$, tìm $V^n 1$ và $\lVert V^n \rVert$.
:::
