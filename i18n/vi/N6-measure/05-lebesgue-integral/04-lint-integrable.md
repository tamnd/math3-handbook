---
title: Hàm khả tích
source: content/N6-measure/05-lebesgue-integral/04-lint-integrable.md
source_hash: "121d7d1c"
translator: agent
reviewed_by: ""
---

Một hàm nhận cả hai dấu có một phần diện tích nằm trên trục và một phần nằm dưới trục. Tích phân phải là phần thứ nhất trừ phần thứ hai. Trong @fig:lint-parts, hàm $f$ được tách thành phần nằm trên trục và phần nằm dưới trục, mỗi phần được vẽ như một hàm không âm. Mỗi phần có một tích phân theo @sec:lint-nonnegative, và ta lấy hiệu.

::: figure fig:lint-parts {fig=n6-lint-parts width=0.95}
Bên trái: $f(x) = \cos x + 0.4$ trên $[0, 2\pi]$. Ở giữa: phần dương $f^+ = \max(f, 0)$ của nó. Bên phải: phần âm $f^- = \max(-f, 0)$ của nó, được vẽ phía trên trục. Khi đó $f = f^+ - f^-$ và $|f| = f^+ + f^-$.
:::

## Định nghĩa

Với một hàm đo được $f : X \to \overline{\mathbb{R}}$, **phần dương** của $f$ là $f^+ = \max(f, 0)$ và **phần âm** là $f^- = \max(-f, 0)$. Cả hai đều không âm, và chúng đo được, vì $\{f^+ > t\}$ là $\{f > t\}$ khi $t \ge 0$ và là $X$ khi $t < 0$, và $f^- = (-f)^+$, và tại mỗi điểm một trong hai hàm bằng $0$. Vậy
$$ f = f^+ - f^- , \qquad |f| = f^+ + f^- . $$

::: definition def:lint-integrable (Hàm khả tích)
Một hàm đo được $f : X \to \overline{\mathbb{R}}$ là một **hàm khả tích** trên $(X, \mathcal{A}, \mu)$ nếu $\int |f| \, d\mu < \infty$.
:::

::: definition def:lint-integral (Tích phân của một hàm khả tích)
Tích phân của một hàm khả tích $f$ là
$$ \int f \, d\mu = \int f^+ \, d\mu - \int f^- \, d\mu . $$
:::

Cả hai số hạng đều không vượt quá $\int |f| \, d\mu < \infty$ theo @thm:lint-additive, nên hiệu có nghĩa. Với $f \ge 0$ ta có $f^- = 0$, và tích phân là tích phân của @def:lint-nonnegative. Trên $\mathbb{N}$ với độ đo đếm, $a$ khả tích đúng khi $\sum |a_n| < \infty$, và khi đó $\int a = \sum a_n^+ - \sum a_n^- = \sum a_n$. Vậy các dãy khả tích chính là các chuỗi hội tụ tuyệt đối. Dãy $a_n = (-1)^n / n^2$ khả tích. Dãy $a_n = (-1)^{n+1} / n$ thì không, mặc dù chuỗi của nó hội tụ tới $\log 2$: phần dương và phần âm của nó đều có tổng $\infty$, và tích phân không gán nghĩa nào cho $\infty - \infty$.

## Tính tuyến tính

::: theorem thm:lint-linear (Tính tuyến tính và tính đơn điệu)
Cho $f$ và $g$ khả tích, nhận giá trị thực, và cho $a, b \in \mathbb{R}$. Khi đó $af + bg$ khả tích, và
$$ \int (af + bg) \, d\mu = a \int f \, d\mu + b \int g \, d\mu . $$
Nếu $f \le g$ thì $\int f \, d\mu \le \int g \, d\mu$. Ngoài ra $\big| \int f \, d\mu \big| \le \int |f| \, d\mu$.
:::

::: proof
Từ $|af + bg| \le |a| |f| + |b| |g|$, @thm:lint-additive và quy tắc cho hằng số, $af + bg$ khả tích. Với $a \ge 0$, $(af)^\pm = a f^\pm$, và $(-f)^\pm = f^\mp$. Vậy $\int af = a \int f$ với mọi $a$ thực. Cho tổng, đặt $h = f + g$. Khi đó $h^+ - h^- = f^+ - f^- + g^+ - g^-$, nên
$$ h^+ + f^- + g^- = h^- + f^+ + g^+ . $$
Cả hai vế là tổng của các hàm không âm có tích phân hữu hạn. @thm:lint-additive cho cùng một số ở hai vế, và chuyển vế các số hạng cho $\int h = \int f + \int g$. Nếu $f \le g$ thì $\int g - \int f = \int (g - f) \ge 0$. Cuối cùng, $-|f| \le f \le |f|$ cho $-\int |f| \le \int f \le \int |f|$.
:::

Định lý cần giá trị thực, vì $f + g$ không có nghĩa tại một điểm có $f = \infty$ và $g = -\infty$. Các kết quả sau cho thấy những điểm như vậy tạo thành một tập không, nên chúng không gây hại gì.

## Bất đẳng thức Markov

Một hàm không âm có tích phân nhỏ thì không thể lớn trên một tập lớn. @fig:lint-markov cho thấy lý do: hình chữ nhật cao $t$ trên tập $\{f \ge t\}$ nằm dưới đồ thị của $f$.

::: figure fig:lint-markov {fig=n6-lint-markov width=0.7}
Hàm $f(x) = x^2$ trên $[0, 2]$ và độ cao $t = 1$. Tập $\{f \ge 1\}$ là $[1, 2]$, và hình chữ nhật tô màu $t \cdot m\{f \ge t\} = 1$ nằm dưới đồ thị. Vậy nó không vượt quá $\int_0^2 x^2 \, dx = \frac83$.
:::

::: proposition prop:lint-markov (Bất đẳng thức Markov)
Cho $f$ đo được và $t > 0$. Khi đó
$$ \mu\{|f| \ge t\} \le \frac1t \int |f| \, d\mu . $$
:::

::: proof
Hàm đơn giản $t \mathbf{1}_{\{|f| \ge t\}}$ không vượt quá $|f|$, nên tích phân $t \, \mu\{|f| \ge t\}$ của nó không vượt quá $\int |f| \, d\mu$.
:::

Đây là **bất đẳng thức Markov cho độ đo**. Trường hợp một xác suất là bất đẳng thức của P1, và N3 đã dùng cùng chặn này cho các hàm bậc thang (@eq:leb-chebyshev).

::: proposition prop:lint-finite-ae (Hàm khả tích hữu hạn hầu khắp nơi)
Nếu $f$ khả tích thì $\mu\{|f| = \infty\} = 0$.
:::

::: proof
Với mỗi $n$, $\{|f| = \infty\} \subseteq \{|f| \ge n\}$, nên độ đo của nó không vượt quá $\frac1n \int |f| \, d\mu$ theo @prop:lint-markov. Cho $n \to \infty$.
:::

## Tập không không được tính

::: proposition prop:lint-zero-ae (Tích phân bằng không)
1. Cho $f \ge 0$ đo được. Khi đó $\int f \, d\mu = 0$ khi và chỉ khi $f = 0$ hầu khắp nơi.
2. Cho $f$ và $g$ đo được với $f = g$ hầu khắp nơi. Nếu $f, g \ge 0$ thì $\int f \, d\mu = \int g \, d\mu$. Nếu $f$ khả tích thì $g$ khả tích và $\int g \, d\mu = \int f \, d\mu$.
:::

::: proof
1. Nếu $\int f = 0$ thì $\mu\{f \ge 1/n\} \le n \int f = 0$ với mỗi $n$ theo @prop:lint-markov, và $\{f > 0\}$ là hợp của các tập này. Ngược lại, cho $\mu\{f > 0\} = 0$ và cho $0 \le \varphi \le f$ là hàm đơn giản. Mỗi giá trị khác không của $\varphi$ được nhận trên một tập con của $\{f > 0\}$, nên $\int \varphi = 0$. Vậy $\int f = 0$.

2. Gọi $N$ là một tập không với $f = g$ ngoài $N$. Trước hết cho $f, g \ge 0$. Khi đó $f = f \mathbf{1}_{N^c} + f \mathbf{1}_N$, và $f \mathbf{1}_N = 0$ ngoài $N$, nên tích phân của nó bằng $0$ theo phần 1. Theo @thm:lint-additive, $\int f = \int f \mathbf{1}_{N^c} = \int g \mathbf{1}_{N^c} = \int g$. Trong trường hợp tổng quát, $f^\pm = g^\pm$ ngoài $N$. Vậy $\int |g| = \int |f| < \infty$, và ta áp dụng trường hợp đầu cho các phần.
:::

Vậy ta có thể thay đổi một hàm khả tích trên một tập không, hoặc để nó không xác định ở đó, mà tích phân không đổi. Cùng với @prop:lint-finite-ae, mỗi hàm khả tích bằng hầu khắp nơi một hàm nhận giá trị thực, và @thm:lint-linear áp dụng được cho những hàm đó. Đặc biệt $\int |f| \, d\mu = 0$ khi và chỉ khi $f = 0$ hầu khắp nơi. Chương 8 biến điều này thành không gian $L^1$, mà các phần tử là các lớp hàm trùng nhau hầu khắp nơi.

::: check chk:lint-integrable
1. Tìm $f^+$ và $f^-$ cho $f(x) = x^3 - x$ trên $[-2, 2]$.
2. Hàm $f(x) = 1/x$ có khả tích trên $[1, \infty)$ với độ đo Lebesgue không? Còn $1/x^2$ thì sao?
3. Cho $\int |f| \, dm = 5$. Hãy cho một chặn trên của $m\{|f| \ge 10\}$.
:::
