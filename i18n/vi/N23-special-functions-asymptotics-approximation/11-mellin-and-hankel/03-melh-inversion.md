---
title: "Phép nghịch đảo và công thức Parseval"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/03-melh-inversion.md
source_hash: "91d7b1c2"
translator: agent
reviewed_by: ""
---

## Định lý nghịch đảo

Nhờ @eq:melh-fourier, ta có thể dùng những gì đã biết về biến đổi Fourier. Việc duy nhất phải làm là theo dõi thừa số $2\pi$ và lũy thừa $x^{-c}$.

::: theorem thm:melh-inversion (Định lý nghịch đảo Mellin) {lean="none: Mathlib có định lý nghịch đảo của biến đổi Mellin; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Cho $c$ thực. Cho $f$ liên tục trên $(0, \infty)$ với $\int_0^\infty |f(x)| \, x^{c-1} \, dx < \infty$, và giả sử $\int_{-\infty}^\infty |f^*(c + it)| \, dt < \infty$. Khi đó với mọi $x > 0$
$$ f(x) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} f^*(s) \, x^{-s} \, ds . $$ {#eq:melh-inversion}
:::

::: proof
Hàm $h_c(u) = f(e^{-u}) e^{-cu}$ liên tục. Với $x = e^{-u}$ ta có $\int |h_c(u)| \, du = \int_0^\infty |f(x)| x^{c-1} \, dx < \infty$. Theo @eq:melh-fourier, $\hat h_c(\xi) = f^*(c + 2\pi i\xi)$, và hàm này khả tích theo $\xi$. Vậy @thm:ftr-inversion, phần 2, đúng tại mọi $u$:
$$ f(e^{-u}) \, e^{-cu} = \int_{-\infty}^\infty f^*(c + 2\pi i\xi) \, e^{2\pi i u\xi} \, d\xi = \frac{1}{2\pi} \int_{-\infty}^\infty f^*(c + it) \, e^{iut} \, dt . $$
Ta nhân với $e^{cu} = x^{-c}$ và dùng $e^{iut} = x^{-it}$. Với $s = c + it$, $ds = i \, dt$, đây chính là @eq:melh-inversion.
:::

Tên gọi **định lý nghịch đảo Mellin** được dùng cho phát biểu này và cho các dạng có điều kiện yếu hơn của phát biểu này. Nếu $f^*$ không khả tích trên đường thẳng, ta có thể lấy giới hạn của các tích phân trên $|t| \le T$ tại những điểm mà ở gần đó $f$ có biến phân bị chặn, như trong @thm:lopc-bromwich. Một hệ quả của định lý là: hai hàm liên tục có cùng một biến đổi trên một đường thẳng $\operatorname{Re} s = c$ thì bằng nhau. Hiệu của hai hàm có biến đổi bằng 0, và hàm 0 khả tích.

::: example ex:melh-gamma-inversion (Hàm mũ viết thành một tích phân trên một đường thẳng)
Cho $f(x) = e^{-x}$ và $c > 0$. Theo @cor:eums-vertical, $\Gamma(c + it)$ giảm như $|t|^{c - 1/2} e^{-\pi|t|/2}$, nên hàm này khả tích, và
$$ e^{-x} = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Gamma(s) \, x^{-s} \, ds \qquad (x > 0, \; c > 0) . $$ {#eq:melh-exp-line}
Hàm dưới dấu tích phân nhỏ hơn nhiều so với điều ta có thể chờ đợi. Với $x = 1$ và $c = 1$, phần có $|t| \le 10$ cho $e^{-1}$ với sai số nhỏ hơn $10^{-6}$.
:::

## Công thức Parseval

Trên $L^2(\mathbb{R})$, biến đổi Fourier được định nghĩa như một giới hạn. Nhờ đó ta có một biến đổi Mellin cho cả những hàm mà tích phân @eq:melh-transform không nhất thiết hội tụ tại điểm nào.

::: theorem thm:melh-parseval (Công thức Parseval) {lean="none: Mathlib có định lý Plancherel cho biến đổi Fourier nhưng không có định lý ấy cho biến đổi Mellin"}
Cho $c$ thực, và cho $f$ đo được trên $(0, \infty)$ với $\int_0^\infty |f(x)|^2 x^{2c-1} \, dx < \infty$. Khi đó các hàm
$$ t \mapsto \int_{1/N}^{N} f(x) \, x^{c + it - 1} \, dx \qquad (N = 1, 2, 3, \dots) $$ {#eq:melh-truncated}
hội tụ trong $L^2(\mathbb{R})$ đến một hàm, mà ta gọi là $f^*(c + it)$, và
$$ \int_0^\infty |f(x)|^2 \, x^{2c-1} \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty |f^*(c + it)|^2 \, dt . $$ {#eq:melh-parseval}
Nếu $f(x) x^{c-1}$ cũng khả tích trên $(0, \infty)$, thì hàm $f^*(c + it)$ này hầu khắp nơi là giá trị của tích phân @eq:melh-transform.
:::

::: proof
Đặt $h(u) = f(e^{-u}) e^{-cu}$. Với $x = e^{-u}$ ta có $\int |h(u)|^2 \, du = \int_0^\infty |f(x)|^2 x^{2c-1} \, dx$. Vậy $h \in L^2(\mathbb{R})$. Gọi $h_N$ là hàm bằng $h$ trên $[-\ln N, \ln N]$ và bằng 0 ở ngoài khoảng này. Hàm $h_N$ thuộc $L^1 \cap L^2$, và $h_N \to h$ trong $L^2(\mathbb{R})$ theo @thm:mct-dominated. Như trong @eq:melh-fourier, hàm @eq:melh-truncated là $\hat h_N(\frac{t}{2\pi})$. Theo @thm:plch-plancherel, $\hat h_N$ hội tụ trong $L^2(\mathbb{R})$ đến biến đổi Plancherel $\mathcal{F}h$, và $\int |\mathcal{F}h(\xi)|^2 \, d\xi = \int |h(u)|^2 \, du$. Với $\xi = \frac{t}{2\pi}$, đây chính là @eq:melh-parseval.

Nếu $h$ cũng khả tích thì $\mathcal{F}h = \hat h$ hầu khắp nơi, theo phần 2 của chính định lý ấy.
:::

Như đối với mọi toán tử unita, có một dạng với hai hàm. Nếu $f$ và $g$ thỏa mãn điều kiện với cùng một $c$, thì
$$ \int_0^\infty \overline{f(x)} \, g(x) \, x^{2c-1} \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty \overline{f^*(c + it)} \, g^*(c + it) \, dt . $$ {#eq:melh-parseval-two}

::: example ex:melh-parseval (Kiểm tra các hằng số)
Cho $f(x) = e^{-x}$ và $c = \frac12$. Vế trái của @eq:melh-parseval là $\int_0^\infty e^{-2x} \, dx = \frac12$. Ở vế phải, @thm:gz-reflection cho $|\Gamma(\frac12 + it)|^2 = \Gamma(\frac12 + it) \Gamma(\frac12 - it) = \frac{\pi}{\cosh \pi t}$. Vì $\int_{-\infty}^\infty \frac{dt}{\cosh \pi t} = 1$, vế phải là $\frac{1}{2\pi} \cdot \pi = \frac12$.
:::

::: check chk:melh-inversion
1. Hàm nào ứng với $\frac{\pi}{\sin \pi s}$ trên đường thẳng $\operatorname{Re} s = \frac12$, và hàm nào ứng với biểu thức ấy trên đường thẳng $\operatorname{Re} s = -\frac12$?
2. Với những $c$ nào thì $f(x) = \frac{1}{1 + x}$ thỏa mãn điều kiện của @thm:melh-parseval? Với những $c$ nào thì hàm này thỏa mãn điều kiện thứ nhất của @thm:melh-inversion?
3. Hàm $f$ với $f = 1$ trên $(0, 1]$ và $f = 0$ trên $(1, \infty)$ có $f^*(s) = \frac1s$ với $\operatorname{Re} s > 0$. Điều kiện nào của @thm:melh-inversion không được thỏa mãn, và bạn được công thức nào từ @thm:melh-parseval với $c = 1$?
:::
