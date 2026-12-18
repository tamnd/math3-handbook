---
title: Ứng dụng
source: content/N6-measure/07-fubini-tonelli/06-fub-uses.md
source_hash: "430d3c16"
translator: agent
reviewed_by: ""
---

Nhiều phép tính trở nên dễ khi ta viết một số dưới dạng tích phân rồi đổi thứ tự. Mục này đưa ra ba phép tính như vậy.

## Công thức bánh nhiều tầng

@fig:fub-layer-cake cho thấy miền dưới $f(x) = |\sin \pi x|$ trên $[0, 2]$. Cắt nó bằng các đường thẳng đứng, thì lát cắt tại $x$ có độ dài $f(x)$. Cắt nó bằng các đường nằm ngang, thì lát cắt tại độ cao $t$ là tập $\{f > t\}$, gồm hai khoảng với tổng độ dài $\lambda(t) = 2 - \frac{4}{\pi} \arcsin t$ khi $0 \le t \le 1$. Cả hai cách đều cho diện tích $\frac{4}{\pi}$: $\int_0^2 |\sin \pi x| \, dx = \frac{4}{\pi}$, và $\int_0^1 \lambda(t) \, dt = 2 - \frac{4}{\pi}\big(\frac{\pi}{2} - 1\big) = \frac{4}{\pi}$.

::: figure fig:fub-layer-cake {fig=n6-fub-layer-cake width=0.95}
Trái: miền dưới $f(x) = |\sin \pi x|$ trên $[0, 2]$, với lát cắt thẳng đứng tại $x = 0.3$ có độ dài $f(0.3)$, và lát cắt nằm ngang tại $t = 0.6$, tức tập $\{f > 0.6\}$ gồm hai khoảng trên trục $x$. Phải: hàm $\lambda(t) = m\{f > t\} = 2 - \frac{4}{\pi} \arcsin t$. Diện tích dưới nó cũng là $\frac{4}{\pi}$.
:::

::: proposition prop:fub-layer-cake (Công thức bánh nhiều tầng)
Cho $\mu$ σ-hữu hạn và cho $f : X \to [0, \infty]$ đo được. Khi đó
$$ \int_X f \, d\mu = \int_0^\infty \mu\{f > t\} \, dt . $$ {#eq:fub-layer-cake}
:::

::: proof
Với mỗi $x$, $f(x) = \int_0^\infty \mathbf{1}_{\{t < f(x)\}} \, dt$. Tập $\{(x, t) : f(x) > t\}$ nằm trong $\mathcal{A} \otimes \mathcal{B}([0, \infty))$, vì $(x, t) \mapsto f(x) - t$ đo được ở nơi $f < \infty$, và $\{f = \infty\} \times [0, \infty)$ là một hình chữ nhật. Định lý Tonelli cho $\mu \otimes m$ đổi thứ tự:
$$ \int_X f \, d\mu = \int_X \int_0^\infty \mathbf{1}_{\{f(x) > t\}} \, dt \, d\mu(x) = \int_0^\infty \mu\{f > t\} \, dt . $$
:::

Ta gọi @eq:fub-layer-cake là **công thức bánh nhiều tầng**: miền dưới $f$ là một chồng các tầng, và tầng ở độ cao $t$ có diện tích $\mu\{f > t\} \, dt$.

Với $|f|$ thay cho $f$, vế phải là $\int_0^\infty \lambda_f(t) \, dt$, với hàm $\lambda_f$ của @prop:mfn-distribution-function. Vậy tích phân của $|f|$ chỉ phụ thuộc vào lượng không gian nằm trên mỗi mức.

## Tích chập

::: definition def:fub-convolution (Tích chập)
Cho $f$ và $g$ khả tích trên $\mathbb{R}^n$. **Tích chập của các hàm khả tích** $f$ và $g$ là
$$ (f * g)(x) = \int_{\mathbb{R}^n} f(x - y) \, g(y) \, dy $$
tại mỗi $x$ mà ở đó tích phân hội tụ tuyệt đối.
:::

Ví dụ, cho $f = g = \mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$. Khi đó $(f * g)(x) = m([0, 1] \cap [x - 1, x])$, hàm lều tăng từ $0$ tại $x = 0$ lên $1$ tại $x = 1$ và giảm về $0$ tại $x = 2$. Tích phân của nó là $1 = \int f \int g$. Trong P1 cùng công thức này cho mật độ của tổng hai biến ngẫu nhiên độc lập (@thm:convolution-density).

::: proposition prop:fub-convolution-l1
Cho $f$ và $g$ khả tích trên $\mathbb{R}^n$. Khi đó $(f * g)(x)$ hội tụ tuyệt đối với hầu hết mọi $x$, $f * g$ khả tích, và
$$ \int |f * g| \le \int |f| \int |g|, \qquad \int f * g = \int f \int g . $$ {#eq:fub-convolution}
:::

::: proof
Đặt $f = 0$ ở nơi $|f| = \infty$, và làm tương tự với $g$. Sau đó đổi $f$ và $g$ trên các tập không để chúng đo được Borel; chứng minh của @prop:mfn-borel-version dùng được trên $\mathbb{R}^n$ như trên $\mathbb{R}$. Việc này không đổi $f * g$ tại điểm nào. Ánh xạ $(x, y) \mapsto x - y$ liên tục, nên $(x, y) \mapsto f(x - y) g(y)$ đo được Borel trên $\mathbb{R}^{2n}$, và do đó đo được theo tích theo @prop:fub-borel-plane. Theo định lý Tonelli và tính bất biến tịnh tiến (@prop:lint-translation),
$$ \int \int |f(x - y)| \, |g(y)| \, dx \, dy = \int |g(y)| \Big( \int |f(x - y)| \, dx \Big) dy = \int |f| \int |g| < \infty . $$
Vậy hàm này khả tích trên $\mathbb{R}^{2n}$. Định lý Fubini cho phần còn lại: tích phân bên trong theo $y$ hội tụ tuyệt đối với hầu hết mọi $x$, và lấy tích phân theo thứ tự kia cho $\int f * g = \int f \int g$. Bất đẳng thức suy ra từ $|f * g(x)| \le \int |f(x - y)| \, |g(y)| \, dy$.
:::

## Tích phân của $e^{-x^2}$

::: example ex:fub-gaussian
Cho $I = \int_0^\infty e^{-x^2} \, dx$. Khi đó
$$ I^2 = \int_0^\infty \int_0^\infty e^{-x^2 - y^2} \, dy \, dx . $$
Với $x > 0$ cố định, đặt $y = xs$ trong tích phân bên trong, với $dy = x \, ds$:
$$ I^2 = \int_0^\infty \int_0^\infty x e^{-x^2 (1 + s^2)} \, ds \, dx . $$
Hàm dưới dấu tích phân dương, nên định lý Tonelli đổi được thứ tự. Bây giờ tích phân bên trong theo $x$ là sơ cấp:
$$ I^2 = \int_0^\infty \Big[ -\frac{e^{-x^2 (1 + s^2)}}{2(1 + s^2)} \Big]_{x=0}^{\infty} ds = \int_0^\infty \frac{ds}{2(1 + s^2)} = \frac{\pi}{4} . $$
Vậy $I = \frac{\sqrt{\pi}}{2}$ và $\int_{-\infty}^\infty e^{-x^2} \, dx = \sqrt{\pi}$. Ta chỉ dùng các phép đổi biến trên đường thẳng. Chương 11 đưa ra chứng minh thường gặp bằng tọa độ cực.
:::

::: check chk:fub-uses
1. Dùng @eq:fub-layer-cake để tìm $\int_0^1 x^2 \, dx$ từ $m\{x \in [0, 1] : x^2 > t\}$.
2. Tìm $\mathbf{1}_{[0, 1]} * \mathbf{1}_{[0, 2]}$ và kiểm tra @eq:fub-convolution.
3. Trong @ex:fub-gaussian, việc hàm dưới dấu tích phân dương được dùng ở đâu?
:::
