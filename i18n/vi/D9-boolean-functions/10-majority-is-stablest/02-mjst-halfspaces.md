---
title: "Các nửa không gian trong không gian Gauss"
source: content/D9-boolean-functions/10-majority-is-stablest/02-mjst-halfspaces.md
source_hash: "c97cae7c"
translator: agent
reviewed_by: ""
---

Trong chương này, $\gamma_n$ là độ đo Gauss chuẩn tắc trên $\mathbb{R}^n$ của Chương 9, $\Phi$ là hàm phân phối của $N(0, 1)$, và $\varphi = \Phi'$ là mật độ của nó, $\varphi(u) = e^{-u^2/2}/\sqrt{2\pi}$. Ta đặt $\Phi^{-1}(0) = -\infty$ và $\Phi^{-1}(1) = +\infty$. Một cặp vectơ ngẫu nhiên $(G, G')$ trong $\mathbb{R}^n$ tương quan với hệ số $\rho$ theo nghĩa của @def:gsip-correlated. Như Chương 9 chỉ ra, ta có thể lấy $G$ và $W$ độc lập có phân phối $\gamma_n$ và $G' = \rho G + \sqrt{1 - \rho^2} \, W$. Khi đó $G'$ cũng có phân phối $\gamma_n$, và với một hàm $f$ trên $\mathbb{R}^n$, số $\mathbb{E}[f(G) f(G')]$ là độ ổn định với nhiễu Gauss của $f$.

Một *nửa không gian* là một tập $H = \{ z \in \mathbb{R}^n : \langle w, z \rangle \le c \}$ với một vectơ đơn vị $w$ và $c \in [-\infty, \infty]$. Với $c = -\infty$, tập này rỗng, và với $c = \infty$, tập này là $\mathbb{R}^n$. Độ đo và độ ổn định của nó chỉ phụ thuộc vào $c$, như ta chỉ ra ngay sau đây.

::: definition def:mjst-lambda (Hàm góc phần tư) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $-1 < \rho < 1$ và $a, b \in [0, 1]$. Cho $(U, V)$ có phân phối chuẩn hai chiều tiêu chuẩn với hệ số tương quan $\rho$ (@def:bivariate-normal). **Hàm góc phần tư** là
$$ \Lambda_\rho(a, b) = \Pr\big[ U \le \Phi^{-1}(a), \ V \le \Phi^{-1}(b) \big] . $$
Ta viết $\varphi_\rho(s, t)$ cho mật độ $f_\rho(s, t)$ của $(U, V)$ trong @def:bivariate-normal.
:::

Vậy $\Lambda_\rho(a, b)$ là xác suất của một góc phần tư, giao của hai nửa mặt phẳng có xác suất $a$ và $b$. @fig:mjst-quadrant vẽ hai góc phần tư như vậy với $\rho = \frac{1}{2}$.

::: proposition prop:mjst-lambda (Các tính chất của hàm góc phần tư) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $-1 < \rho < 1$, $\sigma = \sqrt{1 - \rho^2}$, $a, b \in [0, 1]$, $s = \Phi^{-1}(a)$ và $t = \Phi^{-1}(b)$.

1. Cho $w$ là một vectơ đơn vị trong $\mathbb{R}^n$, $H = \{ \langle w, z \rangle \le s \}$ và $H' = \{ \langle w, z \rangle \le t \}$. Khi đó $\gamma_n(H) = a$, $\gamma_n(H') = b$, và $\Pr[G \in H, \ G' \in H'] = \Lambda_\rho(a, b)$ với mỗi cặp $(G, G')$ tương quan với hệ số $\rho$.
2. $\Lambda_\rho(a, b) = \Lambda_\rho(b, a)$, $\Lambda_\rho(a, 0) = 0$, $\Lambda_\rho(a, 1) = a$, $\Lambda_0(a, b) = ab$, và
$$ \Lambda_\rho(a, b) = a - \Lambda_{-\rho}(a, 1 - b) . $$ {#eq:mjst-reflection}
3. $\Lambda_\rho(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin \rho}{2\pi}$.
4. Với $0 < a, b < 1$,
$$ \frac{\partial}{\partial a} \Lambda_\rho(a, b) = \Phi\Big( \frac{t - \rho s}{\sigma} \Big) , \qquad \frac{\partial}{\partial \rho} \Lambda_\rho(a, b) = \varphi_\rho(s, t) . $$ {#eq:mjst-derivatives}
Vậy $\lvert \Lambda_\rho(a, b) - \Lambda_\rho(a', b') \rvert \le \lvert a - a' \rvert + \lvert b - b' \rvert$ với mọi $a, a', b, b' \in [0, 1]$.
5. Với $0 < a, b < 1$,
$$ \Lambda_\rho(a, b) = ab + \frac{1}{2\pi} \int_0^{\arcsin \rho} \exp\Big( -\frac{s^2 - 2st \sin u + t^2}{2 \cos^2 u} \Big) \, du . $$ {#eq:mjst-angle}
Do đó $\Lambda_\rho(a, b) \ge ab$ với $\rho \ge 0$, và $\Lambda_\rho(a, b) \le ab$ với $\rho \le 0$, với mọi $a, b \in [0, 1]$.
:::

::: proof
*Phần 1.* Vectơ $(G, G')$ trong $\mathbb{R}^{2n}$ bằng $B(G, W)$ với một ma trận $B$, nên theo phần 2 của @prop:lind-gaussian-linear, nó là một vectơ Gauss. Cặp $(\langle w, G \rangle, \langle w, G' \rangle)$ cũng vậy. Các hiệp phương sai của cặp này là $\lvert w \rvert^2 = 1$, $\rho \lvert w \rvert^2 = \rho$ và $1$, vì $G$ và $W$ độc lập. Theo phần 3 của @prop:jd-bivariate-normal, $(Z_1, \rho Z_1 + \sigma Z_2)$ là một vectơ Gauss có cùng trung bình và cùng các hiệp phương sai, nên theo @def:lind-gaussian-vector, cặp này có phân phối của $(U, V)$. Bây giờ $\gamma_n(H) = \Pr[U \le s] = \Phi(s) = a$, và theo @def:mjst-lambda, xác suất để cả hai biến cố cùng xảy ra là $\Lambda_\rho(a, b)$.

*Phần 2.* Mật độ $f_\rho(x, y)$ đối xứng theo $x$ và $y$. Biến cố $V \le -\infty$ là rỗng, và biến cố $V \le \infty$ là chắc chắn. Với $\rho = 0$, mật độ là $\varphi(x) \varphi(y)$. Để có @eq:mjst-reflection, ta viết
$$ \Lambda_\rho(a, b) = \Pr[U \le s] - \Pr[U \le s, \ V > t] = a - \Pr[U \le s, \ -V < -t] . $$
Theo phần 3 của @prop:jd-bivariate-normal, $(U, -V)$ có phân phối của $(Z_1, -\rho Z_1 - \sigma Z_2)$. Ở đây $-Z_2$ cũng có phân phối chuẩn tắc và độc lập với $Z_1$, nên $(U, -V)$ có mật độ $f_{-\rho}$. Ngoài ra $\Phi(-t) = 1 - b$, nên $-t = \Phi^{-1}(1 - b)$. Biến cố $-V = -t$ có xác suất $0$, và xác suất cuối cùng là $\Lambda_{-\rho}(a, 1 - b)$.

*Phần 3.* Ở đây $s = t = 0$, và khẳng định này chính là @lem:nstb-sheppard.

*Phần 4.* Theo phần 1 của @prop:jd-bivariate-normal,
$$ \Lambda_\rho(a, b) = \int_{-\infty}^{s} \varphi(x) \, \Phi\Big( \frac{t - \rho x}{\sigma} \Big) dx . $$ {#eq:mjst-lambda-x}
Hàm dưới dấu tích phân liên tục theo $x$, nên đạo hàm theo $s$ là $\varphi(s) \Phi((t - \rho s)/\sigma)$. Hàm ngược của $\Phi$ có đạo hàm $ds/da = 1/\varphi(s)$, và quy tắc dây chuyền cho công thức thứ nhất.

Với công thức thứ hai, ta cố định $s$ và $t$, và cho $\lvert \rho \rvert \le r < 1$. Vì $d\sigma/d\rho = -\rho/\sigma$,
$$ \frac{\partial}{\partial \rho} \, \frac{t - \rho x}{\sigma} = \frac{-x \sigma^2 + \rho(t - \rho x)}{\sigma^3} = \frac{\rho t - x}{\sigma^3} . $$
Vậy đạo hàm theo $\rho$ của hàm dưới dấu tích phân trong @eq:mjst-lambda-x là $\varphi(x) \varphi((t - \rho x)/\sigma) (\rho t - x)/\sigma^3$. Giá trị tuyệt đối của đạo hàm này không vượt quá $\varphi(x)(\lvert t \rvert + \lvert x \rvert)/(1 - r^2)^{3/2}$, một hàm khả tích. Theo @thm:mct-parameter-derivative, ta có thể lấy đạo hàm dưới dấu tích phân. Bây giờ phần 1 của @prop:jd-bivariate-normal cho $f_\rho(x, t) = \varphi(x) \varphi((t - \rho x)/\sigma)/\sigma$, và
$$ \frac{\partial}{\partial x} f_\rho(x, t) = -\frac{x - \rho t}{\sigma^2} \, f_\rho(x, t) . $$
Vậy đạo hàm của hàm dưới dấu tích phân là $\frac{\partial}{\partial x} f_\rho(x, t)$. Tích phân của nó từ $-\infty$ đến $s$ là $f_\rho(s, t)$, vì $f_\rho(x, t) \to 0$ khi $x \to -\infty$.

Để có cận, ta cố định $b \in (0, 1)$. Hàm $a \mapsto \Lambda_\rho(a, b)$ liên tục trên $[0, 1]$, kể cả tại hai đầu mút nhờ tính liên tục của xác suất, và ở bên trong, đạo hàm của nó nằm trong $[0, 1]$. Theo định lý giá trị trung bình (@thm:mean-value), $\lvert \Lambda_\rho(a, b) - \Lambda_\rho(a', b) \rvert \le \lvert a - a' \rvert$. Với $b = 0$ và $b = 1$, điều này suy ra từ phần 2. Nhờ tính đối xứng, điều tương tự đúng theo $b$, và bất đẳng thức tam giác nối hai bước lại.

*Phần 5.* Hàm $\rho \mapsto \Lambda_\rho(a, b)$ có đạo hàm liên tục $\varphi_\rho(s, t)$ trên $(-1, 1)$, và giá trị của nó tại $\rho = 0$ là $ab$. Vậy $\Lambda_\rho(a, b) = ab + \int_0^\rho \varphi_r(s, t) \, dr$. Ta đặt $r = \sin u$, nên $dr = \cos u \, du$ và $\sqrt{1 - r^2} = \cos u$. Khi đó
$$ \varphi_{\sin u}(s, t) \cos u = \frac{1}{2\pi} \exp\Big( -\frac{s^2 - 2st \sin u + t^2}{2 \cos^2 u} \Big) , $$
và điều này cho @eq:mjst-angle. Hàm dưới dấu tích phân dương. Vậy tích phân có dấu của $\rho$, và hai bất đẳng thức đúng với $0 < a, b < 1$. Với $a$ hoặc $b$ thuộc $\{0, 1\}$, phần 2 cho $\Lambda_\rho(a, b) = ab$.
:::

Sách của O'Donnell có phần 1, phần 2 và công thức thứ nhất của phần 4 dưới dạng bài tập, với ký hiệu $\Lambda_\rho$ [@odonnell2014, Exercise 11.19].

::: example ex:mjst-two-values (Hai giá trị tại hệ số tương quan một phần hai)
Cho $\rho = \frac{1}{2}$. Phần 3 cho $\Lambda_{1/2}(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{1}{12} = \frac{1}{3}$. Với $a = b = \frac{1}{10}$, ta có $s = t = \Phi^{-1}(0.1) = -1.28155$. Một chương trình trong `examples/D9/stablest` tính @eq:mjst-angle và @eq:mjst-lambda-x bằng các quy tắc Gauss-Legendre, và hai kết quả khớp nhau đến $10^{-12}$:
$$ \Lambda_{1/2}(0.1, 0.1) = 0.032402 . $$
Giá trị này nằm giữa $ab = 0.01$ cho các bản sao độc lập và $\min(a, b) = 0.1$ cho các bản sao bằng nhau.
:::

::: figure fig:mjst-quadrant {fig=d9-mjst-quadrant width=0.9 panels=2}
Biến cố của $\Lambda_\rho(a, b)$ với $\rho = \frac{1}{2}$, được tô màu, cùng ba elip mà trên đó mật độ $\varphi_\rho$ không đổi. (a) $a = b = \frac{1}{2}$, góc phần tư $u \le 0$, $v \le 0$, với xác suất $\frac{1}{3}$. (b) $a = b = \frac{1}{10}$, góc phần tư $u \le -1.28155$, $v \le -1.28155$, với xác suất $0.03240$.
:::

Vậy theo phần 1 với $H' = H$, một nửa không gian có độ đo $a$ có độ ổn định $\Lambda_\rho(a, a)$. Các tập khác có cùng độ đo thì kém hơn, và ví dụ sau đây chỉ ra một tập như vậy.

::: example ex:mjst-two-sets (Một nửa đường thẳng và một khoảng)
Cho $n = 1$ và $\rho = \frac{1}{2}$. Nửa đường thẳng $H = (-\infty, 0]$ và khoảng $I = [-c, c]$ với $c = \Phi^{-1}(\frac{3}{4}) = 0.67449$ đều có độ đo $\frac{1}{2}$. Theo phần 1, $\Pr[G \in H, G' \in H] = \frac{1}{3}$. Với khoảng, chương trình lấy tổng của $f_{1/2}$ trên hình vuông $[-c, c]^2$ và tìm được
$$ \Pr[G \in I, \ G' \in I] = 0.27660 < 0.33333 . $$
Khoảng có hai đầu mút mà qua đó một điểm có thể ra khỏi nó, còn nửa đường thẳng chỉ có một.
:::

::: check chk:mjst-halfspaces

Cho $\rho = -\frac{1}{2}$. Hãy tìm $\Lambda_{-1/2}(\frac{1}{2}, \frac{1}{2})$ từ phần 3, và kiểm tra giá trị này bằng @eq:mjst-reflection và phần 3 tại $\rho = \frac{1}{2}$.
:::
