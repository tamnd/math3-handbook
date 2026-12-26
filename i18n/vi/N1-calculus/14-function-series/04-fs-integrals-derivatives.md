---
title: Tích phân và đạo hàm của giới hạn
source: content/N1-calculus/14-function-series/04-fs-integrals-derivatives.md
source_hash: "aae02577"
translator: agent
reviewed_by: ""
---

Các hàm lều $g_n$ của @sec:fs-pointwise có tích phân bằng 1 và dần tới 0 tại mỗi điểm. Chuẩn của chúng là $\lVert g_n \rVert_{[0, 1]} = 2n$, nên sự hội tụ còn rất xa mới đều. Khi hội tụ đều, phần diện tích giữa đồ thị của $f_n$ và của $f$ nằm trong một dải có chiều cao $2\lVert f_n - f \rVert$ trên $[a, b]$, nên nó dần tới 0. Định lý dưới đây làm rõ điều này cho các hàm liên tục, trường hợp của @thm:continuous-integrable.

::: theorem thm:uniform-limit-integral (Tích phân của giới hạn đều)
Cho $f_n$ liên tục trên $[a, b]$, và cho $f_n \to f$ đều trên $[a, b]$. Khi đó $f$ liên tục, và
$$ \left| \int_a^x f_n - \int_a^x f \right| \le (b - a)\, \lVert f_n - f \rVert_{[a, b]} \quad\text{với mọi } x \in [a, b] . $$ {#eq:fs-integral-bound}
Nói riêng, $\int_a^b f_n \to \int_a^b f$, và các hàm $x \mapsto \int_a^x f_n$ hội tụ đều trên $[a, b]$ về $x \mapsto \int_a^x f$.
:::

::: proof
Giới hạn $f$ liên tục theo @thm:uniform-limit-continuous, nên mọi tích phân đều tồn tại theo @thm:continuous-integrable. Đặt $\varepsilon_n = \lVert f_n - f \rVert_{[a, b]}$. Khi đó $-\varepsilon_n \le f_n(t) - f(t) \le \varepsilon_n$ với $t \in [a, x]$. Tích phân tuyến tính và giữ nguyên bất đẳng thức (@thm:integral-properties), nên
$$ -(x - a)\varepsilon_n \le \int_a^x f_n - \int_a^x f \le (x - a)\varepsilon_n , $$
và $x - a \le b - a$ cho @eq:fs-integral-bound. Vế phải của @eq:fs-integral-bound không phụ thuộc vào $x$ và dần tới 0 theo @prop:fs-uniform-norm.
:::

::: lean thm:uniform-limit-integral
:::

::: example ex:fs-integral-limits (Giới hạn của tích phân)
1. Với $f_n(x) = \sqrt{x^2 + 1/n^2}$ của @ex:fs-uniform trên $[0, 1]$, định lý cho $\int_0^1 f_n \to \int_0^1 x \,dx = \tfrac12$, với sai số không vượt quá $1/n$. Ta không cần công thức nào cho $\int_0^1 f_n$.
2. Định lý cho một điều kiện đủ, không phải điều kiện cần. Trên $[0, 1]$, $\int_0^1 x^n\,dx = 1/(n + 1) \to 0 = \int_0^1 f$, với $f$ là giới hạn điểm, dù sự hội tụ không đều.
:::

Đạo hàm cần nhiều hơn. Sự hội tụ đều của $f_n$ nói rằng các đồ thị đến gần nhau; nó không nói gì về hệ số góc của chúng. @fig:fs-uniform-not-derivative vẽ $f_n(x) = \sin(nx)/n$, với $\sin$ lấy từ Chương 16. Vì $|\sin| \le 1$, ta có $\lVert f_n \rVert \le 1/n$, nên $f_n \to 0$ đều trên $\mathbb{R}$. Nhưng $f_n'(x) = \cos(nx)$, và dãy này không có giới hạn tại hầu hết các điểm; tại $x = 0$, nó bằng 1 với mọi $n$, trong khi giới hạn 0 có đạo hàm bằng 0.

::: figure fig:fs-uniform-not-derivative {fig=n1-uniform-not-derivative width=1}
(a) $\sin(nx)/n$ trên $[0, \pi]$ với $n = 4$ (nét đứt) và $n = 16$, nằm trong dải giữa $-\tfrac14$ và $\tfrac14$. Khi $n$ tăng, các sóng dẹt dần, và $f_n \to 0$ đều. (b) Các đạo hàm $\cos(nx)$ với cùng các giá trị $n$. Chúng dao động giữa $-1$ và $1$ với mọi $n$, và không dần tới đạo hàm 0 của giới hạn.
:::

Vậy giả thiết phải đặt lên các đạo hàm. Ta phát biểu định lý cho các hàm có đạo hàm liên tục (lớp $C^1$ của @def:class-ck), khi đó định lý cơ bản của giải tích cho một chứng minh ngắn. @exr:fs-derivative-mvt bỏ điều kiện liên tục của các đạo hàm.

::: theorem thm:uniform-limit-derivative (Đạo hàm của giới hạn)
Cho mỗi $f_n$ có đạo hàm liên tục trên $[a, b]$, cho $f_n' \to g$ đều trên $[a, b]$, và cho $(f_n(c))$ hội tụ với một $c \in [a, b]$ nào đó. Khi đó $(f_n)$ hội tụ đều trên $[a, b]$ về một hàm $f$, và $f$ khả vi trên $[a, b]$ với $f' = g$.
:::

::: proof
Đặt $L = \lim f_n(c)$. Theo @thm:ftc-second, $f_n(x) = f_n(c) + \int_c^x f_n'$ với $x \in [a, b]$, trong đó $\int_c^x = -\int_x^c$ khi $x < c$. Giới hạn $g$ liên tục theo @thm:uniform-limit-continuous. Định nghĩa
$$ f(x) = L + \int_c^x g . $$
Với $x \in [a, b]$, theo cận của @thm:uniform-limit-integral trên khoảng giữa $c$ và $x$,
$$ |f_n(x) - f(x)| \le |f_n(c) - L| + \left| \int_c^x (f_n' - g) \right| \le |f_n(c) - L| + (b - a)\lVert f_n' - g \rVert_{[a, b]} . $$
Vế phải không phụ thuộc vào $x$ và dần tới 0, nên $f_n \to f$ đều. Vì $g$ liên tục, @thm:ftc-first cho $f'(x) = g(x)$ với $x \in [a, b]$.
:::

::: lean thm:uniform-limit-derivative
:::

::: example ex:fs-derivative-limit (Một giới hạn có đạo hàm đã biết)
Cho $f_n(x) = x + \dfrac{x^2}{2} + \dfrac{x^3}{3} + \cdots + \dfrac{x^n}{n}$ trên $[-\tfrac12, \tfrac12]$. Khi đó $f_n(0) = 0$, và $f_n'(x) = 1 + x + \cdots + x^{n-1}$. Với $|x| \le \tfrac12$,
$$ \left| f_n'(x) - \frac{1}{1 - x} \right| = \frac{|x|^n}{1 - x} \le \frac{2^{-n}}{1/2} = 2^{1-n} , $$
nên $f_n' \to 1/(1 - x)$ đều. Theo @thm:uniform-limit-derivative, $f_n$ hội tụ đều về một hàm $f$ với $f(0) = 0$ và $f'(x) = 1/(1 - x)$. Chương 16 chỉ ra rằng $f(x)$ chính là $-\ln(1 - x)$.
:::

::: pitfall pit:fs-smooth-to-corner
Giới hạn đều của các hàm khả vi không nhất thiết khả vi. Các hàm $\sqrt{x^2 + 1/n^2}$ của @ex:fs-uniform có đạo hàm tại mọi điểm, và chúng hội tụ đều về $|x|$, là hàm không có đạo hàm tại 0. Các đạo hàm $x/\sqrt{x^2 + 1/n^2}$ của chúng dần tới $-1$ khi $x < 0$, tới 0 tại 0 và tới 1 khi $x > 0$, một giới hạn có bước nhảy, nên chúng không thể hội tụ đều. @thm:uniform-limit-derivative không áp dụng được, và kết luận của nó không đúng.
:::

::: check chk:fs-integrals-derivatives
1. Chứng minh rằng $\dfrac{x}{1 + x^n} \to x$ đều trên $[0, \tfrac12]$, và tìm $\lim_n \int_0^{1/2} \dfrac{x}{1 + x^n}\,dx$.
2. Cho $f_n(x) = x^n/n$ trên $[0, 1]$. Dãy $f_n$ có hội tụ đều không? Các đạo hàm $f_n'$ có hội tụ đều không?
3. Trong chứng minh của @thm:uniform-limit-derivative, ta dùng giả thiết $(f_n(c))$ hội tụ ở đâu? Cho một ví dụ chỉ ra rằng giả thiết này là cần thiết.
:::
